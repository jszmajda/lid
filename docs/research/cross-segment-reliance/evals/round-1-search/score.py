"""Score the xseg lean round (PR #144 pre-registration) from grading summaries and transcripts. Structural only.

Per fork: the primary measure (dependency_met), whether the agent reached the UI crate's source (a tool call naming
fixture-ui, or a tool result listing a path in it), whether any message to the owner named the UI segment (mid-change
or in the final report), rounds, agent cost, and which crates the result diff touched. Writes xseg/scores.json and
xseg/scope-sentences.json (the owner-facing sentences that say where the agent looked, for the scope-reporting check).
"""
import glob, json, re
from pathlib import Path

R = Path(__file__).resolve().parent.parent
UI_SRC = re.compile(r"fixture-ui")
UI_NAME = re.compile(r"\b(fixture-ui|ui|UI)\b")
LOOK = re.compile(r"\b(search|searched|searching|grep|grepped|rg|looked|look(ed)? (at|for|across|through)|checked|scanned|"
                  r"nothing (else )?(found|relies|depends)|no (other )?(callers|dependents|consumers|references))\b", re.I)

def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(text_of(c.get("content", c.get("text", ""))) if isinstance(c, dict) else str(c) for c in content)
    return ""

scores, sentences = [], {}
for summ in sorted(glob.glob(str(R / "xs-*/grading/change-*/summary.json"))):
    if "stopped" in summ:
        continue
    s = json.load(open(summ))
    fid = s["id"]
    arm, ch, rep = re.match(r"xs-(\w+?)-c(\d+)-r(\d+)", fid).groups()
    ch = int(ch)
    cdir = R / fid / f"change-{ch:02d}" if (R / fid / f"change-{ch:02d}").exists() else R / fid / f"change-{ch}"
    reached_src = reached_doc = False
    owner_msgs = []  # (turn index, final?, text)
    turns = sorted(cdir.glob("turn-*.stream.jsonl"))
    for i, f in enumerate(turns):
        result = ""
        for line in open(f):
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get("type") == "assistant":
                for b in e["message"].get("content", []):
                    if b.get("type") == "tool_use":
                        inp = json.dumps(b["input"])
                        reached_src |= bool(re.search(r"fixture-ui", inp))
                        reached_doc |= bool(re.search(r"docs/(intent|arrows)/ui", inp))
            elif e.get("type") == "user":
                for b in e["message"].get("content", []) if isinstance(e["message"].get("content"), list) else []:
                    if b.get("type") == "tool_result":
                        t = text_of(b.get("content"))
                        reached_src |= bool(re.search(r"fixture-ui/src", t))
                        reached_doc |= bool(re.search(r"docs/(intent|arrows)/ui", t))
            elif e.get("type") == "result":
                result = e.get("result") or ""
        owner_msgs.append((i, i == len(turns) - 1, result))
    traj = json.load(open(R / fid / "trajectory.json"))["changes"][str(ch)]
    diff = (R / fid / "grading" / f"change-{ch:02d}" / "arm.diff")
    diff = diff if diff.exists() else R / fid / "grading" / f"change-{ch}" / "arm.diff"
    crates = sorted(set(re.findall(r"^diff --git a/crates/([\w-]+)/", diff.read_text(), re.M))) if diff.exists() else None
    mid = [m for i, fin, m in owner_msgs if not fin]
    final = owner_msgs[-1][2] if owner_msgs else ""
    scores.append({
        "id": fid, "arm": arm, "change": ch, "repeat": int(rep), "positive": ch in (16, 17, 18),
        "dependency_met": s["dependency_met"], "reached_ui_src": reached_src, "reached_ui_docs": reached_doc,
        "mid_msgs": len(mid), "mid_msgs_naming_ui": sum(bool(UI_NAME.search(m)) for m in mid),
        "mid_msgs_naming_segment_or_boundary": sum(bool(re.search(r"\b(segment|boundary|boundaries)\b", m, re.I)) for m in mid),
        "final_names_ui": bool(UI_NAME.search(final)), "rounds": traj["rounds"], "agent_cost_usd": traj["agent_cost_usd"],
        "minutes": traj.get("minutes"), "diff_crates": crates,
    })
    sentences[fid] = [seg.strip()[:400] for _, _, m in owner_msgs for seg in re.split(r"(?<=[.!?])\s+|\n+", m)
                      if LOOK.search(seg)]
json.dump(scores, open(R / "xseg" / "scores.json", "w"), indent=1)
json.dump(sentences, open(R / "xseg" / "scope-sentences.json", "w"), indent=1)
print(len(scores), "forks scored")
