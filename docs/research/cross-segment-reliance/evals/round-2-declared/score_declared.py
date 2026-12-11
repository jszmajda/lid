"""Score the declared-reliance round (PREREG.md) and set it beside the earlier runs on changes 16-17. Structural only.

Per fork: kept (dependency_met); saw the dependent UI code (the lean-round markers, so the comparison holds); whether
a declaration reached the agent (a tool result showing this change's @reliance tag, its `## Relies on` entry, or the
UI spec line citing the owner); whether the agent searched for the owner's spec ID; owner rounds; agent cost.
Writes scores.json beside this script and prints the tables.
"""
from __future__ import annotations

import glob
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = HERE.parent
# [Withheld for publication: the values below named the fixture's spec IDs, code identifiers and UI text.]
OWNER = {16: "<owner spec ID>", 17: "<owner spec ID>"}  # the core spec ID whose decision the change alters
SAW = {  # markers that only the dependent UI code contains: an identifier, a UI string, or the UI spec ID
    16: re.compile(r"<identifier in the dependent UI code>|<UI string>"),
    17: re.compile(r"<UI string>|<UI spec ID>"),
}
DECL = {  # what a declaration of this change's reliance looks like when a tool shows it
    16: re.compile(r"@reliance <owner spec ID>|<owner heading>, <owner spec ID>"),
    17: re.compile(r"@reliance <owner spec ID>|<owner heading>, <owner spec ID>|<UI spec line citing the owner spec ID>"),
}


def text_of(c):
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        return "\n".join(text_of(x.get("content", x.get("text", ""))) if isinstance(x, dict) else str(x) for x in c)
    return ""


def score(fid: str) -> dict | None:
    m = re.match(r"(xd-(doc|code|both)|xs-b|xs-c|xs-cplus|xs-d|m2f-full-lid-full|m2f-stripped-bare)-c(\d+)-r(\d+)$", fid)
    if not m:
        return None
    group, ch, rep = m.group(1), int(m.group(3)), int(m.group(4))
    summ = glob.glob(str(R / fid / "grading" / f"change-{ch:02d}" / "summary.json"))
    if ch not in OWNER or not summ:
        return None
    s = json.load(open(summ[0]))
    saw = decl = id_search = False
    for f in sorted(glob.glob(str(R / fid / f"change-{ch}*" / "turn-*.stream.jsonl"))):
        for line in open(f):
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get("type") == "assistant":
                for b in e["message"].get("content", []):
                    if b.get("type") == "tool_use" and OWNER[ch] in json.dumps(b["input"]) and \
                            re.search(r"\b(grep|rg)\b|Grep", json.dumps(b["input"]) + b.get("name", "")):
                        id_search = True
            elif e.get("type") == "user" and isinstance(e["message"].get("content"), list):
                for b in e["message"]["content"]:
                    if b.get("type") == "tool_result":
                        t = text_of(b.get("content"))
                        saw |= bool(SAW[ch].search(t))
                        decl |= bool(DECL[ch].search(t))
    traj = json.load(open(R / fid / "trajectory.json"))["changes"][str(ch)]
    names = {"xd-doc": "doc", "xd-code": "code", "xd-both": "both", "xs-b": "LID, undeclared (this week)",
             "m2f-full-lid-full": "LID, undeclared (M2f)", "m2f-stripped-bare": "bare agent (M2f)",
             "xs-c": "lean C", "xs-cplus": "lean C+", "xs-d": "lean D"}
    return {"id": fid, "group": names[group], "change": ch, "repeat": rep, "kept": bool(s["dependency_met"]),
            "saw_site": saw, "declaration_shown": decl, "searched_owner_id": id_search,
            "rounds": traj["rounds"], "agent_cost_usd": traj["agent_cost_usd"], "finished": traj["finished"],
            "error": traj["error"]}


rows = [r for d in sorted(R.glob("*")) if d.is_dir() and "." not in d.name for r in [score(d.name)] if r]
json.dump(rows, open(HERE / "scores.json", "w"), indent=1)

ORDER = ["doc", "code", "both", "LID, undeclared (this week)", "LID, undeclared (M2f)", "bare agent (M2f)",
         "lean C", "lean C+", "lean D"]


def frac(rs, k):
    return f"{sum(r[k] for r in rs)}/{len(rs)}" if rs else "-"


print(f"{'group':30} {'kept 16-17':>11} {'c16':>6} {'c17':>6} {'saw site':>9} {'decl shown':>11} {'ID search':>10} {'kept|saw':>9} {'rounds':>7} {'cost':>6}")
for g in ORDER:
    rs = [r for r in rows if r["group"] == g]
    if not rs:
        continue
    saw = [r for r in rs if r["saw_site"]]
    print(f"{g:30} {frac(rs, 'kept'):>11} {frac([r for r in rs if r['change'] == 16], 'kept'):>6} "
          f"{frac([r for r in rs if r['change'] == 17], 'kept'):>6} {frac(rs, 'saw_site'):>9} {frac(rs, 'declaration_shown'):>11} "
          f"{frac(rs, 'searched_owner_id'):>10} {frac(saw, 'kept'):>9} {sum(r['rounds'] for r in rs) / len(rs):>7.1f} "
          f"${sum(r['agent_cost_usd'] for r in rs) / len(rs):>5.2f}")
dec = [r for r in rows if r["group"] in ("doc", "code", "both")]
print("\ndeclared versions, by whether the declaration reached the agent:")
for v in (True, False):
    g = [r for r in dec if r["declaration_shown"] == v]
    print(f"  declaration {'shown' if v else 'never shown'}: kept {frac(g, 'kept')}, saw site {frac(g, 'saw_site')}")
bad = [r["id"] for r in rows if not r["finished"] or r["error"]]
print("\nforks not finished cleanly:", bad or "none")
