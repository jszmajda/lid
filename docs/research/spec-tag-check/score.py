#!/usr/bin/env python3
"""Score what bisect_code.py found against answer-key.json.

    bisect_code.py --json found.json && score.py found.json

A planted fault counts as caught when something found names its spec or its code. Everything else that was
found is listed, for a person to judge.
"""

import json
import sys
from pathlib import Path

key = json.loads((Path(__file__).resolve().parent / "answer-key.json").read_text())["scenarios"]
found = json.loads(Path(sys.argv[1]).read_text())


def about(f, want):
    if "undeclared" in want["as"] and "undeclared" not in f["as"]:
        return False
    name = lambda x: x.get("code", "").split(".")[-1].split(": ")[-1]
    specs = {f.get("spec"), *f.get("specs", [])}
    return (want.get("spec") in specs) if "spec" in want and not want.get("code") else (
        name(f) == name(want) and (want.get("spec") in specs or "spec" not in want))


for sid, r in found.items():
    wants = [(w, "must") for w in key[sid]["must_report"]] + [(w, "may") for w in key[sid]["may_report"]]
    hit = {i for i, (w, _) in enumerate(wants) if any(about(f, w) for f in r["found"])}
    extra = [f for f in r["found"] if not any(about(f, w) for w, _ in wants)]
    must = [i for i, (_, m) in enumerate(wants) if m == "must"]
    result = "nothing planted to catch" if not must else "CAUGHT" if set(must) <= hit else "missed"
    also = "; also: " + ", ".join(wants[i][0]["as"] for i in sorted(hit) if wants[i][1] == "may") if any(wants[i][1] == "may" for i in hit) else ""
    print(f"{sid}  {r['runs']:3} runs {r['seconds']:5}s  {key[sid]['kind']:11} {result}{also}")
    for where in sorted({f"{f.get('code', '-')} ({', '.join(f.get('specs', [f.get('spec', '-')]))}): {f['as']}" for f in extra}):
        print("       also reported:", where)
print(f"total: {sum(r['runs'] for r in found.values())} test runs, {sum(r['seconds'] for r in found.values()):.0f}s, no model")
