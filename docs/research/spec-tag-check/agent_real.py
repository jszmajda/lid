#!/usr/bin/env python3
"""Run a blinded agent on a few specs of a real project, in the same sealed container as agent_probe.py.

    with-token.sh agent_real.py --image READY --arm recipe --specs A-001,B-002 --out DIR

READY is a Docker image with Claude Code, and with the project at /work, its packages downloaded and its tests built.
Each run changes only its own container, which goes away when the run ends.
"""

import argparse
import json
import subprocess
import time
import uuid
from pathlib import Path

import agent_probe as p

EXTRA = ("\n- code that is built and tested, but that the program never uses\n\nIn this project a requirement's ID in a comment "
         "directly above code counts as a tag, with or without `@spec`, so don't report a missing `@spec` marker or a missing tag "
         "on a helper.\n\nCheck only these specs: {specs}. You can read anything, but report only faults that concern them.")


def run(image, arm, specs, model, effort, out, minutes):
    tools, how = p.ARMS[arm]
    head, tail = p.FAULTS.split("\n\nSome projects have")
    how = how.replace("Work in a copy of the project outside this folder, never here. Write a throwaway script there",
                      "This folder is already a throwaway copy, so work in it. Write a throwaway script")
    prompt = head + EXTRA.format(specs=", ".join(specs)) + "\n\nSome projects have" + tail + "\n\n" + how
    name = f"st-run-{uuid.uuid4().hex[:8]}"
    cmd = ["docker", "run", "--rm", "-i", "--name", name, "--network", p.NET, "--memory", "3500m", "--tmpfs", "/cfg:uid=1000,gid=1000",
           "-w", "/work", "-e", "CLAUDE_CODE_OAUTH_TOKEN", "-e", f"HTTPS_PROXY=http://{p.PROXY}:3128",
           "-e", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1", "-e", "CARGO_NET_OFFLINE=true",
           "-e", "BASH_MAX_TIMEOUT_MS=1800000", "-e", "BASH_DEFAULT_TIMEOUT_MS=600000", image,
           "claude", "-p", "--model", model, "--effort", effort, "--tools", ",".join(tools), "--permission-mode", "bypassPermissions",
           "--settings", '{"autoMemoryEnabled": false}', "--output-format", "stream-json", "--verbose", "--json-schema", json.dumps(p.SCHEMA)]
    t0 = time.time()
    try:
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=minutes * 60)
        text, err = r.stdout, r.stderr
    except subprocess.TimeoutExpired as e:
        p.sh("docker", "kill", name)
        text, err = (e.stdout or b"").decode(errors="replace"), f"stopped after {minutes} minutes"
    stem = out / f"{arm}-{specs[0]}-{time.strftime('%H%M%S')}"
    stem.with_suffix(".jsonl").write_text(text)
    lines = [json.loads(l) for l in text.splitlines() if l.startswith("{") and l.endswith("}")]
    end = next((l for l in reversed(lines) if l.get("type") == "result"), {})
    start = next((l for l in lines if l.get("subtype") == "init"), {})
    rec = {"specs": specs, "arm": arm, "model": start.get("model"), "effort": effort, "seconds": round(time.time() - t0),
           "turns": end.get("num_turns"), "list_price_usd": end.get("total_cost_usd"), "usage": end.get("usage"),
           "found": (end.get("structured_output") or {}).get("findings"),
           "error": None if end.get("structured_output") else (str(end.get("result") or err))[-400:]}
    stem.with_suffix(".json").write_text(json.dumps(rec, indent=1))
    return rec


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--image", required=True)
    a.add_argument("--arm", choices=p.ARMS, required=True)
    a.add_argument("--specs", action="append", required=True)
    a.add_argument("--model", default="claude-sonnet-5-6")
    a.add_argument("--effort", default="medium")
    a.add_argument("--minutes", type=int, default=60)
    a.add_argument("--out", type=Path, required=True)
    a = a.parse_args()
    p.seal()
    a.out.mkdir(parents=True, exist_ok=True)
    for group in a.specs:
        r = run(a.image, a.arm, group.split(","), a.model, a.effort, a.out, a.minutes)
        print(json.dumps({k: v for k, v in r.items() if k not in ("found", "usage")}), len(r["found"] or []), "found", flush=True)
