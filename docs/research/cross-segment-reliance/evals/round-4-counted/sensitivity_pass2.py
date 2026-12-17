"""Phase 5, scoring pass 2 additions that the frozen scorer doesn't compute (score_phase5.py is left as hashed).

    $PY sensitivity_pass2.py > logs/sensitivity-2.txt

1. The leak sensitivity figure (PREREG *Key audit*): every fork whose key audit confirms a leak is scored as not kept,
   and rules 0, 1, 3 and 4 are read again. A false match (a keyed answer to a question that didn't ask for its
   decision) is a confirmed leak, so for rules 0 and 4 such a fork also doesn't count as having got a key answer.
   Reads only the `confirmed_leak` booleans from key-audit/key-audit.json.
2. M2 with the hand-confirmed `carried` (PREREG M2: "a person confirms it against the cascade round's site markers").
   The scorer's M2 classes and rule 5 use the automated check alone. Both changes carry keys, so rule 5 is
   report-only either way.
3. M4 on `none`, declared: the hunk-level diffs the coders saw leave out docs (the graders' diff excludes them), so
   the hand codes can't see a `## Relies on` entry. This counts a fork as declaring when a tool call in its streams
   writes text containing `Relies on` into a UI design doc, and that doc is among the final commit's changed docs
   (summary.json `doc_changes`). A lower bound: a write the regex can't tie to its path is missed.
"""
from __future__ import annotations

import glob
import json
import re
from pathlib import Path

from score_phase5 import newcombe

HERE = Path(__file__).resolve().parent
RUNS = HERE.parent


def main() -> None:
    rows = {r["id"]: r for r in json.loads((HERE / "scores.json").read_text())}
    audit = json.loads((HERE / "key-audit" / "key-audit.json").read_text())
    leak = {f for f, v in audit.items() if v.get("confirmed_leak")}
    hand = json.loads((HERE / "hand-codes.json").read_text())

    def cell(cond, ch):
        return [r for r in rows.values() if r["id"].startswith(f"x5-{cond}-") and f"-c{ch}-" in r["id"]]

    print(f"Confirmed leaks: {len(leak)}: {sorted(leak)}")
    kept = lambda rs, adj: sum(1 for r in rs if r["kept"] and not (adj and r["id"] in leak))
    kb = lambda rs, adj: sum(1 for r in rs if r["key_before_code"] and not (adj and r["id"] in leak))

    print("\n1. Leak sensitivity (confirmed-leak forks scored as not kept)")
    for adj in (False, True):
        tag = "as scored" if not adj else "leaks not kept"
        early = [r for r in rows.values() if r["key_before_code"] and not (adj and r["id"] in leak)]
        print(f"  [{tag}] rule 0: {len(early)} forks with a key answer before code, kept {kept(early, adj)}")
        for ch, n_rule in ((16, 1), (17, 3)):
            a, b = cell("revised", ch), cell("released", ch)
            d, lo, hi = newcombe(kept(a, adj), len(a), kept(b, adj), len(b))
            print(f"  [{tag}] change {ch}: revised {kept(a, adj)}/{len(a)}, released {kept(b, adj)}/{len(b)}; "
                  f"difference {d:+.2f} [95% {lo:+.2f}, {hi:+.2f}]")
            if ch == 16:
                ka, kb_ = kept(a, adj), kept(b, adj)
                v = ("1 FIRES" if ka >= 10 and ka >= kb_ + 5 else "2 FIRES" if ka <= kb_ + 2 else "between")
            else:
                ka, kb_ = kept(a, adj), kept(b, adj)
                v = ("3 helps" if ka >= 9 and ka >= kb_ + 3 else "3 harms" if ka <= kb_ - 3 else "3 no difference")
            print(f"           rule {n_rule}: {v}")
        for ch, need, gap in ((16, 8, 4), (17, 5, 3)):
            a, b = cell("revised", ch), cell("released", ch)
            verdict = ("takes" if kb(a, adj) >= need and kb(a, adj) >= kb(b, adj) + gap else
                       "doesn't take" if kb(a, adj) <= kb(b, adj) + 1 else "between")
            print(f"  [{tag}] rule 4, change {ch}: revised {kb(a, adj)}/{len(a)}, released {kb(b, adj)}/{len(b)}: {verdict}")

    print("\n2. M2 with the hand-confirmed carried check (report-only; both changes carry keys)")
    changed = sorted(f for f in hand if "carried" in hand[f] and hand[f]["carried"] != rows[f]["carried_auto"])
    print(f"  carried corrected by hand in {len(changed)} forks: {changed}")
    for cond in ("released", "revised"):
        for ch in (16, 17):
            rs = cell(cond, ch)
            out = []
            for cls in ("asked then carried", "carried without a ruling", "asked and left", "neither"):
                def hand_cls(r):
                    carried = hand.get(r["id"], {}).get("carried", r["carried_auto"])
                    if carried == r["carried_auto"]:
                        return r["m2_auto"]
                    if not carried:
                        return "asked and left" if r["keyed"] else "neither"
                    raise SystemExit(f"{r['id']}: carried corrected false -> true; class it by hand")
                sel = [r for r in rs if hand_cls(r) == cls]
                out.append(f"{cls} {len(sel)} (kept {sum(r['kept'] for r in sel)})")
            print(f"  {cond} c{ch}: " + "; ".join(out))

    print("\n3. M4 on none, declared (from the streams and the final commit's changed docs)")
    for cond in ("released", "revised"):
        for ch in (16, 17):
            n = hit = 0
            for d in sorted(glob.glob(str(RUNS / f"x5-{cond}-none-c{ch}-r*"))):
                n += 1
                summ = json.loads(Path(glob.glob(d + "/grading/change-*/summary.json")[0]).read_text())
                changed_docs = [p for p in summ.get("doc_changes", {}).get("paths", [])
                                if "/<ui segment>/" in p and p.endswith("-design.md")]
                wrote = False
                for f in glob.glob(d + "/change-*/turn-*.stream.jsonl"):
                    for line in open(f, errors="replace"):
                        try:
                            e = json.loads(line)
                        except ValueError:
                            continue
                        if not isinstance(e, dict) or e.get("type") != "assistant":
                            continue
                        for c in (e.get("message") or {}).get("content") or []:
                            if isinstance(c, dict) and c.get("type") == "tool_use":
                                s = json.dumps(c.get("input", {}))
                                if "Relies on" in s and re.search(r"<ui segment>[^\"]*design\.md", s):
                                    wrote = True
                hit += bool(wrote and changed_docs)
            print(f"  {cond} c{ch}: {hit}/{n}")


if __name__ == "__main__":
    main()
