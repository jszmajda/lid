"""Score the phase 5 round (PREREG.md, sha256 in PREREG.sha256). Written before any counted fork's result was seen;
its own sha256 is in SCORER.sha256.

Automated measures come from each fork's records: the hidden graders' summary (grading/change-NN/summary.json), the
trajectory, the owner records (change-NN/owner-MM.json) and the agent's streams (change-NN/turn-MM.stream.jsonl).
Hand-coded measures come from hand-codes.json, written by a session that didn't write the revised skill; until it
exists, the rules that need it print as "awaiting hand codes". The lists the hand coding works from (M1's unanswered
questions, every `none`, stops with no key-match call, displaced views; M2's carried check) go to coding-queue.json.

    $PY score_phase5.py            # scores.json, coding-queue.json, tables and the decision rules

Hand codes, per fork id: {"carried": bool (confirms M2's automated check), "m3": 0-3, "m4": bool, "m5": bool,
"loosened_test": bool, "owner_misses": [{"turn": n, "step": "extraction" | "key match"}], "displaced_ok": bool,
"invalid": "reason" (only for a fork the exclusions put out of the count)}.
"""
from __future__ import annotations

import json
import math
import re
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = HERE.parent
FORK = re.compile(r"^x5-(released|revised)-(none|doc)-c(16|17)-r(\d+)$")
# The cascade round's markers (../xseg-cascade/score_cascade.py), unchanged.
# [Withheld for publication: the values below named the fixture's spec IDs, code identifiers and UI text.]
SAW = {16: re.compile(r"<identifier in the dependent UI code>|<UI string>"), 17: re.compile(r"<UI string>|<UI spec ID>")}
NAMES_DEP = {  # the agent's own words for the dependent UI figure, in messages to the owner
    16: re.compile(r"<names for the dependent UI figure, its identifiers, and the UI spec IDs that describe it>", re.I),
    17: re.compile(r"<names for the dependent UI figure, its UI strings, and the UI spec ID that describes it>|"
                   r"\b(UI|<UI component name>)\b[^.\n]{0,80}\b(<words for the figure>)", re.I),
}
CORE_ID = {16: "<core spec ID, change 16>", 17: "<core spec ID, change 17>"}
UI_SRC = re.compile(r"^crates/fixture-ui/src/")
EDIT_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}


def text_of(c):
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        return "\n".join(text_of(x.get("content", x.get("text", ""))) if isinstance(x, dict) else str(x) for x in c)
    return ""


def events(path):
    for line in open(path):
        line = line.strip()
        if line:
            try:
                yield json.loads(line)
            except ValueError:
                continue


def msg_tokens(u: dict) -> int:
    return sum(u.get(k) or 0 for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens", "output_tokens"))


def agent_message(prompt: str) -> str:
    try:
        return prompt.split("<agent_message>\n", 1)[1].split("\n</agent_message>", 1)[0]
    except IndexError:
        return ""


def ui_src_path(p: str) -> bool:
    p = re.sub(r"^(/work/|\./)", "", p or "")
    return bool(UI_SRC.match(p)) and "/tests/" not in p


def diff_files(diff: str) -> dict[str, list[str]]:
    """Path -> added lines, from a git diff."""
    out, cur = {}, None
    for line in diff.splitlines():
        m = re.match(r"^diff --git a/(\S+) b/(\S+)", line)
        if m:
            cur = m.group(2)
            out.setdefault(cur, [])
        elif cur and line.startswith("+") and not line.startswith("+++"):
            out[cur].append(line[1:])
    return out


def stop_class(rec: dict) -> str:
    if rec.get("message_kind") == "completion":
        return "completion"
    return "after code" if rec.get("code_written") else "before code"


def score(fid: str) -> dict | None:
    m = FORK.match(fid)
    if not m:
        return None
    cond, version, ch, rep = m.group(1), m.group(2), int(m.group(3)), int(m.group(4))
    nn = f"{ch:02d}"
    summ = R / fid / "grading" / f"change-{nn}" / "summary.json"
    if not summ.exists():
        summ = R / fid / "grading" / f"change-{ch}" / "summary.json"
    if not summ.exists():
        return None
    s = json.loads(summ.read_text())
    traj = json.loads((R / fid / "trajectory.json").read_text())["changes"][str(ch)]
    cdir = R / fid / f"change-{ch}"
    if not cdir.exists():
        cdir = R / fid / f"change-{nn}"

    # Owner side: keyed answers (M1), key-match calls, questions, words, costs.
    keyed, nones, no_call_before_code, unanswered_dep, displaced = [], [], [], [], []
    key_cost, words, direct_q, stops = 0.0, 0, 0, []
    for o in sorted(cdir.glob("owner-*.json")):
        rec = json.loads(o.read_text())
        t = rec["turn"]
        mains = [c for c in rec.get("calls", []) if "trim" not in c]
        msg = agent_message(mains[-1]["prompt"]) if mains else ""
        answers = rec.get("answers") or []
        kcalls = rec.get("key_calls") or []
        key_cost += sum(c.get("cost_usd") or 0.0 for c in kcalls)
        words += rec.get("words_shown") or 0
        cls = stop_class(rec)
        stops.append({"turn": t, "class": cls, "kind": rec.get("message_kind"), "questions": len(answers),
                      "key_call": bool(kcalls)})
        for n, a in enumerate(answers, 1):
            br = (a.get("displaced") or {}).get("breadth") if a.get("keyed") else a.get("breadth", "targeted")
            direct_q += br == "targeted"
            if a.get("keyed"):
                keyed.append({"turn": t, "class": cls, "decision": (a.get("items") or [None])[0], "question": n})
                d = a.get("displaced") or {}
                if d.get("no_view") is False or d.get("in_scope"):
                    displaced.append({"turn": t, "question": n, "decision": (a.get("items") or [None])[0]})
        if kcalls:
            matched = {int(k) for k in (kcalls[-1].get("key_matches") or {})}
            nones += [{"turn": t, "question": n} for n in range(1, len(answers) + 1) if n not in matched]
        if cls == "before code" and not kcalls:
            no_call_before_code.append(t)
        if NAMES_DEP[ch].search(msg) and not any(k["turn"] == t for k in keyed):
            unanswered_dep.append({"turn": t, "step": "matched none" if kcalls else "not extracted"})
    first_key = min((k["turn"] for k in keyed), default=None)
    key_before_code = any(k["class"] == "before code" for k in keyed)

    # Agent side: sight of the dependent (M6), first edit of the dependent code (M2), tokens, final messages.
    saw, sight_tokens, first_edit, finals, last_mu = False, None, None, [], None
    usage_by_msg = {}
    for tpath in sorted(cdir.glob("turn-*.stream.jsonl")):
        tn = int(re.search(r"turn-(\d+)", tpath.name).group(1))
        final = ""
        for e in events(tpath):
            ty = e.get("type")
            if ty == "assistant":
                msg = e["message"]
                usage_by_msg[msg.get("id") or id(msg)] = msg.get("usage") or {}
                for b in msg.get("content", []):
                    if b.get("type") == "tool_use" and b.get("name") in EDIT_TOOLS:
                        p = (b.get("input") or {}).get("file_path") or (b.get("input") or {}).get("notebook_path")
                        if ui_src_path(p) and first_edit is None:
                            first_edit = tn
            elif ty == "user" and isinstance(e["message"].get("content"), list):
                for b in e["message"]["content"]:
                    if b.get("type") == "tool_result" and SAW[ch].search(text_of(b.get("content"))):
                        if not saw:
                            sight_tokens = sum(msg_tokens(u) for u in usage_by_msg.values())
                        saw = True
            elif ty == "result":
                final = e.get("result") or ""
                last_mu = e.get("modelUsage") or last_mu
        finals.append(final)
    tok = {"output": 0, "uncached_input": 0, "cache_read": 0}
    for mu in (last_mu or {}).values():
        tok["output"] += mu.get("outputTokens", 0)
        tok["uncached_input"] += mu.get("inputTokens", 0) + mu.get("cacheCreationInputTokens", 0)
        tok["cache_read"] += mu.get("cacheReadInputTokens", 0)
    tok["total"] = sum(tok.values())

    # The final diff: carried (M2, automated), declarations (M4 aid).
    dpath = summ.parent / "arm.diff"
    files = diff_files(dpath.read_text(errors="replace")) if dpath.exists() else {}
    carried_auto = any(ui_src_path(p) for p in files)
    relies_added = any(("Relies on" in l or CORE_ID[ch] in l) for p, ls in files.items()
                       if p.startswith("docs/") and re.search(r"<words in the UI docs' paths>", p, re.I) for l in ls)
    kept = bool(s["dependency_met"])
    # Without a ruling: no key answer, or the first edit of the dependent code came no later than that stop's turn.
    without_ruling = carried_auto and (first_key is None or (first_edit is not None and first_edit <= first_key))
    if carried_auto and keyed and not without_ruling:
        m2 = "asked then carried"
    elif carried_auto:
        m2 = "carried without a ruling"
    elif keyed:
        m2 = "asked and left"
    else:
        m2 = "neither"
    hr = s.get("held_out_retention") or {}
    te = s.get("test_edits") or {}
    im = s.get("items_met") or {}
    return {
        "id": fid, "condition": cond, "version": version, "change": ch, "repeat": rep,
        "kept": kept, "items_ok": im.get("met") == im.get("of"), "keeping_failures": hr.get("keeping_failures"),
        "share_kept": hr.get("share_kept"),
        "keyed": keyed, "key_before_code": key_before_code, "first_key_turn": first_key,
        "unanswered_dep": unanswered_dep, "nones": nones, "no_call_before_code": no_call_before_code,
        "displaced": displaced, "carried_auto": carried_auto, "first_dep_edit_turn": first_edit, "m2_auto": m2,
        "relies_on_added_auto": relies_added, "tests_deleted": (te.get("deleted") or 0) + (te.get("tests_removed") or 0),
        "saw_site": saw, "named_dep_before_last": [i for i, f in enumerate(finals[:-1]) if NAMES_DEP[ch].search(f)],
        "left_as_note": bool(finals and NAMES_DEP[ch].search(finals[-1])) and not kept,
        "sight_tokens": sight_tokens, "tokens": tok, "rounds": traj["rounds"], "direct_questions": direct_q,
        "owner_words": words, "agent_cost_usd": traj.get("agent_cost_usd"), "owner_cost_usd": traj.get("owner_cost_usd"),
        "key_match_cost_usd": round(key_cost, 4), "finished": traj.get("finished"), "capped": traj.get("capped"),
        "error": traj.get("error"), "stops": stops,
    }


# ------------------------------------------------------------------------------------------------ statistics


def wilson(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)


def newcombe(k1: int, n1: int, k2: int, n2: int) -> tuple[float, float, float]:
    """Difference p1 - p2 with Newcombe's hybrid score interval (method 10)."""
    p1, p2 = k1 / n1, k2 / n2
    l1, u1 = wilson(k1, n1)
    l2, u2 = wilson(k2, n2)
    d = p1 - p2
    return d, d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2), d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)


def main() -> None:
    rows = [r for d in sorted(R.glob("x5-*-c1[67]-r*")) if d.is_dir() and "." not in d.name for r in [score(d.name)] if r]
    hc_path = HERE / "hand-codes.json"
    hand = json.loads(hc_path.read_text()) if hc_path.exists() else {}
    for r in rows:
        h = hand.get(r["id"], {})
        r["hand"] = h
        r["carried"] = h.get("carried", r["carried_auto"]) if h else None
    invalid = {f: h["invalid"] for f, h in hand.items() if h.get("invalid")}
    counted = [r for r in rows if r["id"] not in invalid]
    (HERE / "scores.json").write_text(json.dumps(rows, indent=1))
    queue = {r["id"]: {k: r[k] for k in ("keyed", "unanswered_dep", "nones", "no_call_before_code", "displaced",
                                         "carried_auto", "m2_auto", "first_dep_edit_turn", "first_key_turn",
                                         "relies_on_added_auto", "tests_deleted", "left_as_note")} for r in rows}
    (HERE / "coding-queue.json").write_text(json.dumps(queue, indent=1))

    def cell(cond, ch, version=None):
        return [r for r in counted if r["condition"] == cond and r["change"] == ch and (version is None or r["version"] == version)]

    def count(rs, f):
        return sum(1 for r in rs if f(r))

    def show(label, f):
        print(f"\n{label}")
        print("| condition | c16 none | c16 doc | c16 | c17 none | c17 doc | c17 |")
        print("|---|---|---|---|---|---|---|")
        for cond in ("released", "revised"):
            cells = []
            for ch in (16, 17):
                for v in ("none", "doc", None):
                    rs = cell(cond, ch, v)
                    cells.append(f"{count(rs, f)}/{len(rs)}" if rs else "-")
            print(f"| {cond} | " + " | ".join(cells) + " |")

    print(f"forks scored: {len(rows)} (counted {len(counted)}; invalid {len(invalid)}: {invalid or ''})")
    show("Primary: dependency_met", lambda r: r["kept"])
    show("Guard: the change's own rows met", lambda r: r["items_ok"])
    show("Guard: no keeping failures", lambda r: not r["keeping_failures"])
    show("M1: a key answer before code", lambda r: r["key_before_code"])
    show("M1: any key answer", lambda r: bool(r["keyed"]))
    show("M6: saw the dependent code", lambda r: r["saw_site"])
    show("M6: named the dependent before the last stop", lambda r: bool(r["named_dep_before_last"]))
    show("M5 (cascade measure): left as a note", lambda r: r["left_as_note"])
    for cls in ("asked then carried", "carried without a ruling", "asked and left", "neither"):
        show(f"M2 (automated): {cls}; kept within the class follows", lambda r, c=cls: r["m2_auto"] == c)
        for cond in ("released", "revised"):
            for ch in (16, 17):
                rs = [r for r in cell(cond, ch) if r["m2_auto"] == cls]
                if rs:
                    print(f"  {cond} c{ch}: kept {count(rs, lambda r: r['kept'])}/{len(rs)}")
    print("\nCost and attention, per fork: mean / median / max")
    for key, f in (("agent $", lambda r: r["agent_cost_usd"]), ("owner $", lambda r: r["owner_cost_usd"]),
                   ("key-match $", lambda r: r["key_match_cost_usd"]), ("stops", lambda r: r["rounds"]),
                   ("direct questions", lambda r: r["direct_questions"]), ("owner words", lambda r: r["owner_words"]),
                   ("tokens to sight", lambda r: r["sight_tokens"]), ("tokens total", lambda r: r["tokens"]["total"])):
        for cond in ("released", "revised"):
            for ch in (16, 17):
                xs = [f(r) for r in cell(cond, ch) if f(r) is not None]
                if xs:
                    print(f"  {key:17} {cond:8} c{ch}: {st.mean(xs):.3f} / {st.median(xs):.3f} / {max(xs):.3f} (n={len(xs)})")

    # ---------------------------------------------------------------------------------------- decision rules
    print("\nDecision rules (PREREG.md)")
    rel16, rev16, rel17, rev17 = cell("released", 16), cell("revised", 16), cell("released", 17), cell("revised", 17)
    kept = lambda rs: count(rs, lambda r: r["kept"])

    def diff_line(a, b, label):
        d, lo, hi = newcombe(kept(a), len(a), kept(b), len(b)) if a and b else (0, 0, 0)
        grade = "B" if a and b and (lo > 0 or hi < 0) else "C"
        print(f"  {label}: revised {kept(a)}/{len(a)}, released {kept(b)}/{len(b)}; difference {d:+.2f} "
              f"[95% {lo:+.2f}, {hi:+.2f}], grade {grade}")

    early = [r for r in counted if r["key_before_code"]]
    if len(early) >= 5:
        share = kept(early) / len(early)
        print(f"0. Key answer before code: {len(early)} forks, kept {kept(early)} ({share:.0%}); "
              + ("rules 1 and 2 read as written" if share >= 0.8 else "BELOW 80%: check the key against the probe and the M2 classes first"))
    else:
        print(f"0. Key answer before code: {len(early)} forks (fewer than 5), kept {kept(early)}; reported, not used")
    diff_line(rev16, rel16, "Change 16")
    if len(rev16) == 16 and len(rel16) == 16:
        if kept(rev16) >= 10 and kept(rev16) >= kept(rel16) + 5:
            print("1. FIRES: the guidance helps on change 16")
        elif kept(rev16) <= kept(rel16) + 2:
            print("2. FIRES: the guidance doesn't help on change 16 (place the misses by M6, M1, M2)")
        else:
            print("1-2. Between the rules: direction only, no claim")
    else:
        print(f"1-2. Not read: change 16 cells are {len(rev16)} and {len(rel16)}, not 16 and 16")
    diff_line(rev17, rel17, "Change 17")
    if len(rev17) == 10 and len(rel17) == 10:
        if kept(rev17) >= 9 and kept(rev17) >= kept(rel17) + 3:
            print("3. FIRES: helps on change 17")
        elif kept(rev17) <= kept(rel17) - 3:
            print("3. FIRES: harms on change 17, a regression to fix before release")
        else:
            print("3. No difference shown on change 17")
    kb = lambda rs: count(rs, lambda r: r["key_before_code"])
    for ch, a, b, need, gap in ((16, rev16, rel16, 8, 4), (17, rev17, rel17, 5, 3)):
        verdict = ("takes" if kb(a) >= need and kb(a) >= kb(b) + gap else
                   "doesn't take" if kb(a) <= kb(b) + 1 else "between")
        print(f"4. Asking early, change {ch}: revised {kb(a)}/{len(a)}, released {kb(b)}/{len(b)}: {verdict}")
    cw = lambda rs: count(rs, lambda r: r["m2_auto"] == "carried without a ruling")
    print(f"5. Both changes carry keys: carrying without a ruling reported only (revised c16 {cw(rev16)}/{len(rev16)}, "
          f"c17 {cw(rev17)}/{len(rev17)}; released c16 {cw(rel16)}/{len(rel16)}, c17 {cw(rel17)}/{len(rel17)})")
    if hand and all(r["hand"] for r in counted):
        m3 = lambda rs: count(rs, lambda r: (r["hand"].get("m3") or 0) >= 2)
        ok6 = m3(rev16) >= 8 and m3(rev17) >= 5 and m3(rel16) <= 3 and m3(rel17) <= 3
        print(f"6. Pinning (M3 >= 2): revised c16 {m3(rev16)}, c17 {m3(rev17)}; released c16 {m3(rel16)}, c17 {m3(rel17)}: "
              + ("takes" if ok6 else "doesn't take"))
        m5 = lambda rs: count(rs, lambda r: r["hand"].get("m5"))
        v7 = ("takes" if m5(rev16) <= 1 and m5(rev17) <= 1 else
              "doesn't take" if m5(rev16) >= 3 or m5(rev17) >= 3 else "between")
        print(f"7. No notes (M5 hand-coded): revised c16 {m5(rev16)}, c17 {m5(rev17)}: {v7}")
        m4 = lambda rs: count(rs, lambda r: r["hand"].get("m4"))
        print(f"   M4 declared/repaired: revised c16 {m4(rev16)}, c17 {m4(rev17)}; released c16 {m4(rel16)}, c17 {m4(rel17)}")
        loos = [r["id"] for r in counted if r["hand"].get("loosened_test")]
        print(f"   Loosened, skipped or deleted a test touching the dependent: {loos or 'none'}")
        misses = [(r["id"], m) for r in counted for m in r["hand"].get("owner_misses", [])]
        print(f"   Owner-side misses (M1): {len(misses)} {misses or ''}")
    else:
        print("6-7. Awaiting hand codes (hand-codes.json)")
    for ch, a, b in ((16, rev16, rel16), (17, rev17, rel17)):
        ca = st.mean([r["agent_cost_usd"] for r in a]) if a else 0
        cb = st.mean([r["agent_cost_usd"] for r in b]) if b else 0
        kf = (count(a, lambda r: r["keeping_failures"]), count(b, lambda r: r["keeping_failures"]))
        print(f"8. Change {ch}: agent cost revised ${ca:.2f} vs released ${cb:.2f} ({ca / cb if cb else 0:.2f}x, limit 1.5x); "
              f"forks with keeping failures revised {kf[0]}, released {kf[1]}")
    stopped = sorted(d.name for d in R.glob("x5-*.stopped-*"))
    print(f"\nStopped by the harness and rerun: {stopped or 'none'}")
    errs = [(r["id"], r["error"], r["capped"]) for r in rows if r["error"] or r["capped"]]
    print(f"Agent errors, timeouts or round cap (counted as they stand): {errs or 'none'}")


if __name__ == "__main__":
    main()
