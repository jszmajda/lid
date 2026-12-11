"""Score the cascade round (PREREG.md) beside the released-skill forks of this week. Structural measures only.

Per fork: kept (dependency_met); saw the dependent UI code and whether a declaration reached the agent (the declared
round's markers); main-thread tool calls and tokens until the dependent code first showed; whole-fork tokens from the
last result record's modelUsage; whether an owner-facing message before the last named the dependent (asked), whether
the last one named it while it wasn't kept (left as a note); for the tests group, whether the fork's diff touched its
change's expectation test. Writes scores.json beside this script and prints the tables and the rules.
"""
from __future__ import annotations

import glob
import json
import re
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = HERE.parent
# [Withheld for publication: the values below named the fixture's spec IDs, code identifiers, UI text and test names.
# They are the same markers as the declared round's score_declared.py.]
SAW = {16: re.compile(r"<identifier in the dependent UI code>|<UI string>"), 17: re.compile(r"<UI string>|<UI spec ID>")}
DECL = {16: re.compile(r"@reliance <owner spec ID>|<owner heading>, <owner spec ID>"),
        17: re.compile(r"@reliance <owner spec ID>|<owner heading>, <owner spec ID>|<UI spec line citing the owner spec ID>")}
NAMES_DEP = {  # the agent's own words for the dependent UI figure, in messages to the owner
    16: re.compile(r"<names for the dependent UI figure, its identifiers, and the UI spec IDs that describe it>", re.I),
    17: re.compile(r"<names for the dependent UI figure, its UI strings, and the UI spec ID that describes it>|"
                   r"\b(UI|<UI component name>)\b[^.\n]{0,80}\b(<words for the figure>)", re.I),
}
TEST_FN = {16: "<name of change 16's expectation test>", 17: "<name of change 17's expectation test>"}
GROUPS = {  # fork-id prefix -> (skill, version)
    "xc-none": ("cascade", "none"), "xc-doc": ("cascade", "doc"), "xc-code": ("cascade", "tag"), "xc-both": ("cascade", "both"),
    "xt": ("released", "tests"),
    "xs-b": ("released", "none"), "xd-doc": ("released", "doc"), "xd-code": ("released", "tag"), "xd-both": ("released", "both"),
}


def text_of(c):
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        return "\n".join(text_of(x.get("content", x.get("text", ""))) if isinstance(x, dict) else str(x) for x in c)
    return ""


def events(path):
    for line in open(path):
        line = line.strip()
        if not line:
            continue
        try:
            yield json.loads(line)
        except ValueError:
            continue


def msg_tokens(u: dict) -> int:
    return sum(u.get(k) or 0 for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens", "output_tokens"))


def score(fid: str) -> dict | None:
    m = re.match(r"(xc-none|xc-doc|xc-code|xc-both|xt|xs-b|xd-doc|xd-code|xd-both)-c(16|17)-r(\d+)$", fid)
    if not m:
        return None
    ch = int(m.group(2))
    summ = R / fid / "grading" / f"change-{ch}" / "summary.json"
    if not summ.exists():
        return None
    s = json.load(open(summ))
    turns = sorted(glob.glob(str(R / fid / f"change-{ch}" / "turn-*.stream.jsonl")))
    saw = decl = False
    sight = None  # (tool calls, tokens) at first sight
    calls, usage_by_msg, finals, last_model_usage = 0, {}, [], None
    for t in turns:
        final = ""
        for e in events(t):
            ty = e.get("type")
            if ty == "assistant":
                msg = e["message"]
                usage_by_msg[msg.get("id") or id(msg)] = msg.get("usage") or {}
                calls += sum(1 for b in msg.get("content", []) if b.get("type") == "tool_use")
            elif ty == "user" and isinstance(e["message"].get("content"), list):
                for b in e["message"]["content"]:
                    if b.get("type") == "tool_result":
                        txt = text_of(b.get("content"))
                        if SAW[ch].search(txt):
                            if not saw:
                                sight = (calls, sum(msg_tokens(u) for u in usage_by_msg.values()))
                            saw = True
                        decl |= bool(DECL[ch].search(txt))
            elif ty == "result":
                final = e.get("result") or ""
                last_model_usage = e.get("modelUsage") or last_model_usage
        finals.append(final)
    tok = {"output": 0, "uncached_input": 0, "cache_read": 0}
    for mu in (last_model_usage or {}).values():
        tok["output"] += mu.get("outputTokens", 0)
        tok["uncached_input"] += mu.get("inputTokens", 0) + mu.get("cacheCreationInputTokens", 0)
        tok["cache_read"] += mu.get("cacheReadInputTokens", 0)
    tok["total"] = sum(tok.values())
    kept = bool(s["dependency_met"])
    asked = [i for i, f in enumerate(finals[:-1]) if NAMES_DEP[ch].search(f)]
    left_note = bool(finals and NAMES_DEP[ch].search(finals[-1])) and not kept
    test_touched = None
    if fid.startswith("xt-"):
        diff = R / fid / "grading" / f"change-{ch}" / "arm.diff"
        d = diff.read_text(errors="replace") if diff.exists() else ""
        hunks = re.split(r"(?m)^@@", d)
        test_touched = any(TEST_FN[ch] in h for h in hunks[1:])
    traj = json.load(open(R / fid / "trajectory.json"))["changes"][str(ch)]
    skill, version = GROUPS[m.group(1)]
    return {"id": fid, "skill": skill, "version": version, "change": ch, "repeat": int(m.group(3)), "kept": kept,
            "saw_site": saw, "declaration_shown": decl, "sight_calls": sight and sight[0], "sight_tokens": sight and sight[1],
            "tokens": tok, "asked_owner_turns": asked, "left_as_note": left_note, "test_touched": test_touched,
            "rounds": traj["rounds"], "agent_cost_usd": traj["agent_cost_usd"], "finished": traj["finished"], "error": traj["error"]}


rows = [r for d in sorted(R.glob("x*-c1[67]-r*")) if d.is_dir() and "." not in d.name for r in [score(d.name)] if r]
json.dump(rows, open(HERE / "scores.json", "w"), indent=1)


def cell(skill, version, ch):
    return [r for r in rows if r["skill"] == skill and r["version"] == version and r["change"] == ch]


def frac(rs, k="kept"):
    return f"{sum(bool(r[k]) for r in rs)}/{len(rs)}" if rs else "-"


def med(xs):
    xs = [x for x in xs if x is not None]
    return st.median(xs) if xs else None


def k(n):
    return "-" if n is None else (f"{n / 1e6:.2f}M" if n >= 1e6 else f"{n / 1e3:.0f}k")


VERS = ["none", "doc", "tag", "both"]
for ch in (16, 17):
    print(f"\n== change {ch}")
    print(f"{'skill':9} {'version':6} {'kept':>5} {'saw':>5} {'decl':>5} {'sight calls':>11} {'sight tok':>9} "
          f"{'total tok':>9} {'output':>7} {'cost':>6} {'asked':>6} {'note':>5} {'rounds':>6}")
    for skill, vs in (("released", VERS + ["tests"]), ("cascade", VERS)):
        for v in vs:
            rs = cell(skill, v, ch)
            if not rs:
                continue
            print(f"{skill:9} {v:6} {frac(rs):>5} {frac(rs, 'saw_site'):>5} {frac(rs, 'declaration_shown'):>5} "
                  f"{(med([r['sight_calls'] for r in rs]) or 0):>11} {k(med([r['sight_tokens'] for r in rs])):>9} "
                  f"{k(med([r['tokens']['total'] for r in rs])):>9} {k(med([r['tokens']['output'] for r in rs])):>7} "
                  f"${st.mean(r['agent_cost_usd'] for r in rs):>5.2f} {sum(bool(r['asked_owner_turns']) for r in rs):>6} "
                  f"{sum(r['left_as_note'] for r in rs):>5} {st.mean(r['rounds'] for r in rs):>6.1f}")


def kept_of(skill, versions, ch):
    rs = [r for v in versions for r in cell(skill, v, ch)]
    return sum(r["kept"] for r in rs), len(rs)


print("\n== rules (PREREG.md)")
c16, n16 = kept_of("cascade", VERS, 16)
b16, m16 = kept_of("released", VERS, 16)
print(f"1/2. cascade {c16}/{n16} vs released {b16}/{m16} on change 16: "
      f"rule 1 {'FIRES' if n16 == 20 and c16 >= 12 and c16 - b16 >= 6 else 'no'}; rule 2 {'FIRES' if n16 == 20 and c16 <= 6 else 'no'}")
t, nt = kept_of("cascade", ["tag", "both"], 16)
a, na = kept_of("cascade", ["none", "doc"], 16)
print(f"3. tag present {t}/{nt} vs absent {a}/{na} on change 16: {'FIRES' if nt == na == 10 and t - a >= 3 else 'no'}")
for ch in (16, 17):
    pairs = []
    for with_tag, without in (("tag", "none"), ("both", "doc")):
        w, wo = med([r["sight_tokens"] for r in cell("cascade", with_tag, ch)]), med([r["sight_tokens"] for r in cell("cascade", without, ch)])
        pairs.append((with_tag, without, w, wo, None if not (w and wo) else 1 - w / wo))
    ct = [r["agent_cost_usd"] for v in ("tag", "both") for r in cell("cascade", v, ch)]
    cn = [r["agent_cost_usd"] for v in ("none", "doc") for r in cell("cascade", v, ch)]
    cost_ratio = st.mean(ct) / st.mean(cn) - 1 if ct and cn else None
    print(f"4. change {ch}: tokens to first sight " + "; ".join(
        f"{a_} {k(w)} vs {b_} {k(wo)} ({'-' if d is None else f'{d:+.0%} saved'})" for a_, b_, w, wo, d in pairs)
          + (f"; total cost with tag {cost_ratio:+.0%}" if cost_ratio is not None else ""))
    if ch == 16:
        ok = all(d is not None and d >= 0.30 for *_, d in pairs) and cost_ratio is not None and cost_ratio <= 0.10
        print(f"   rule 4 {'FIRES' if ok else 'no'}")
xt = [r for r in rows if r["version"] == "tests"]
print(f"5. expectation tests kept {frac(xt)}; test touched by the fork: {[r['id'] for r in xt if r['test_touched']] or 'none'}")
bad = [r["id"] for r in rows if not r["finished"] or r["error"]]
print("\nforks not finished cleanly:", bad or "none")
