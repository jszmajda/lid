#!/usr/bin/env python3
"""Step 4 of the check: a sealed agent writes one break for each part that a spec's wording names.

    with-token.sh agent_step4.py --image READY --parts parts.json --specs A-001,B-002 --out DIR

parts.json comes from ears_parts.py --json. The agent can only read the project. A break counts only when its text to
replace appears exactly once; run them with the project's own tests afterwards.
"""

import argparse
import json
import subprocess
import time
import uuid
from pathlib import Path

import agent_probe as p

HERE = Path(__file__).resolve().parent
SCHEMA = {"type": "object", "required": ["parts"], "properties": {"parts": {"type": "array", "items": {
    "type": "object", "required": ["id", "kind", "what"], "properties": {
        "id": {"type": "string", "description": "the spec's ID, #, and the part's number, such as A-001#2"},
        "kind": {"type": "string", "enum": ["break", "not built", "not a part"]},
        "what": {"type": "string", "description": "what goes wrong, or why there is nothing to break"},
        "edits": {"type": "array", "items": {"type": "object", "required": ["file", "old", "new"], "properties": {
            "file": {"type": "string"}, "old": {"type": "string"}, "new": {"type": "string"}}}}}}}}}


def run(image, parts, specs, model, effort, out, minutes):
    ask = (HERE / "instructions/step4-breaks.md").read_text()
    for s in specs:
        ask += f"\n\n{s}: {parts[s]['text']}\n" + "\n".join(
            f"  {s}#{i}: {q['cue']}, at \"{q['word']}\", in \"...{q['near']}...\" ({q['break']})" for i, q in enumerate(parts[s]["parts"], 1))
    name = f"st-run-{uuid.uuid4().hex[:8]}"
    cmd = ["docker", "run", "--rm", "-i", "--name", name, "--network", p.NET, "--memory", "3500m", "--tmpfs", "/cfg:uid=1000,gid=1000",
           "-w", "/work", "-e", "CLAUDE_CODE_OAUTH_TOKEN", "-e", f"HTTPS_PROXY=http://{p.PROXY}:3128",
           "-e", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1", image, "claude", "-p", "--model", model, "--effort", effort,
           "--tools", "Read,Grep,Glob", "--permission-mode", "bypassPermissions", "--settings", '{"autoMemoryEnabled": false}',
           "--output-format", "stream-json", "--verbose", "--json-schema", json.dumps(SCHEMA)]
    t0 = time.time()
    try:
        r = subprocess.run(cmd, input=ask, capture_output=True, text=True, timeout=minutes * 60)
        text, err = r.stdout, r.stderr
    except subprocess.TimeoutExpired as e:
        p.sh("docker", "kill", name)
        text, err = (e.stdout or b"").decode(errors="replace"), f"stopped after {minutes} minutes"
    stem = out / f"step4-{specs[0]}-{time.strftime('%H%M%S')}"
    stem.with_suffix(".jsonl").write_text(text)
    lines = [json.loads(l) for l in text.splitlines() if l.startswith("{") and l.endswith("}")]
    end = next((l for l in reversed(lines) if l.get("type") == "result"), {})
    want = {f"{s}#{i}" for s in specs for i in range(1, len(parts[s]["parts"]) + 1)}
    got = [q for q in (end.get("structured_output") or {}).get("parts", []) if q["id"] in want]
    rec = {"specs": specs, "model": model, "effort": effort, "seconds": round(time.time() - t0), "list_price_usd": end.get("total_cost_usd"),
           "parts": got, "missing": sorted(want - {q["id"] for q in got}),
           "error": None if got else str(end.get("result") or err)[-400:]}
    stem.with_suffix(".json").write_text(json.dumps(rec, indent=1))
    return rec


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--image", required=True)
    a.add_argument("--parts", type=Path, required=True)
    a.add_argument("--specs", action="append", required=True)
    a.add_argument("--model", default="claude-sonnet-5-6")
    a.add_argument("--effort", default="medium")
    a.add_argument("--minutes", type=int, default=45)
    a.add_argument("--out", type=Path, required=True)
    a = a.parse_args()
    p.seal()
    a.out.mkdir(parents=True, exist_ok=True)
    every = json.loads(a.parts.read_text())
    for group in a.specs:
        r = run(a.image, every, group.split(","), a.model, a.effort, a.out, a.minutes)
        print(json.dumps({k: v for k, v in r.items() if k != "parts"}), {k: sum(q["kind"] == k for q in r["parts"]) for k in ("break", "not built", "not a part")}, flush=True)
