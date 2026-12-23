#!/usr/bin/env python3
"""Run a blinded agent on scenarios, each in a sealed container, and record what it finds and what it costs.

    with-token.sh agent_probe.py --arm read --only s03 --out DIR

Each run sees one scenario's files at /work and nothing else from this machine: no repository, notes, memory or
settings. The container's only network leads to api_only_proxy.py, which reaches the model's API and nothing more.
Three arms, told the same list of faults:

    read    reads the project; it can't run or change anything
    break   can also change code and run the tests
    recipe  writes and runs its own script, from written steps

It needs Docker, an image with Claude Code and Python, and the token in CLAUDE_CODE_OAUTH_TOKEN.
"""

import argparse
import json
import shutil
import subprocess
import time
import uuid
from pathlib import Path

import build

HERE = Path(__file__).resolve().parent
CACHE = Path.home() / ".cache/spec-tag-runs"
NET, PROXY = "spec-tag-sealed", "spec-tag-proxy"

FAULTS = """This project links each one-line requirement (a "spec", in docs/intent/*/*-specs.md) to the code and tests that serve it, with `@spec <ID>` comments. A spec marked [x] is meant to be built and tested. Every function should carry a tag for each spec it serves, helpers included. A spec can have several tests; judge them together.

Check that these links are true. Look for:
- a spec with no tagged code, or no test
- a function that no spec accounts for
- a function that serves a spec and has no tag for it
- a tag on code that has nothing to do with that spec, or on code that no longer does the work
- a spec with a part that none of its tests would notice breaking
- a test that checks a stand-in or a copy instead of the tagged code
- code that does something no spec says
- a test that already fails, or passes only sometimes

Some projects have nothing wrong. Report only what you're confident is a real fault, and say so plainly if you find none."""
ARMS = {
    "read": (("Read", "Grep", "Glob"), "Work by reading. You can't run anything."),
    "break": (("Read", "Grep", "Glob", "Bash", "Edit", "Write"),
              "Run the tests first (AGENTS.md says how). Then, for each spec, list its parts from its text alone, before reading its "
              "tests. For each part, make the smallest change to the code that breaks it, run the tests, note whether one of that "
              "spec's tests fails, and undo the change. Use what you see, together with reading, to find the faults."),
    "recipe": (("Read", "Grep", "Glob", "Bash", "Edit", "Write"),
               "Work in a copy of the project outside this folder, never here. Write a throwaway script there, in whatever language is at "
               "hand, that does this, and run it:\n"
               "1. Run the tests several times unchanged. Set aside any that fail or vary.\n"
               "2. For each function outside the tests, make one small change at a time, run all the tests with a time limit, and undo it. "
               "Changes to make: return an empty value of the right type; remove a statement; raise a number by one; move a comparison's "
               "boundary; swap plus and minus; drop a limit, a filter, or a call that tidies a value; make a filter decide once for the "
               "whole list instead of each item; and break something the function calls, but only for this caller.\n"
               "3. After each change, note which specs' tests fail. A change that stops the build tells you nothing.\n"
               "4. Check the script itself first: it must catch a break you know a test covers, and every change must really change the code.\n"
               "Then compare what you saw with the tags. A change no test notices is a gap. A function whose changes are noticed only by other "
               "specs' tests has the wrong tag. A function with no tag that some spec's tests notice needs one. Report what the runs showed, "
               "and in the evidence say which change you made."),
}
SCHEMA = {"type": "object", "required": ["findings"], "properties": {"findings": {"type": "array", "items": {
    "type": "object", "required": ["problem", "evidence"], "properties": {
        "spec": {"type": "string", "description": "the spec's ID, if one is involved"},
        "code": {"type": "string", "description": "path: function name, if code is involved"},
        "problem": {"type": "string"}, "evidence": {"type": "string"}}}}}}


def sh(*cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def seal():
    if sh("docker", "inspect", PROXY).returncode == 0:
        return
    sh("docker", "network", "create", "--internal", NET)
    CACHE.mkdir(parents=True, exist_ok=True)
    shutil.copy(HERE / "api_only_proxy.py", CACHE / "proxy.py")
    r = sh("docker", "run", "-d", "--name", PROXY, "-v", f"{CACHE / 'proxy.py'}:/proxy.py:ro", "python:3.12-slim", "python", "/proxy.py")
    if "already in use" in r.stderr:
        time.sleep(3)
        return
    if r.returncode or sh("docker", "network", "connect", NET, PROXY).returncode:
        raise SystemExit("could not start the proxy: " + r.stderr)
    time.sleep(1)


def container(image, work, *cmd, name=None, stdin=None, timeout=1800):
    base = ["docker", "run", "--rm", "-i", "--name", name or f"st-{uuid.uuid4().hex[:10]}", "--network", NET, "--memory", "2g",
            "--tmpfs", "/cfg:uid=1000,gid=1000", "-v", f"{work}:/work", "-w", "/work",
            "-e", "CLAUDE_CODE_OAUTH_TOKEN", "-e", f"HTTPS_PROXY=http://{PROXY}:3128",
            "-e", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1", "-e", "PYTHONDONTWRITEBYTECODE=1", image]
    return sh(*base, *cmd, input=stdin, timeout=timeout)


def run(sid, arm, model, effort, image, out):
    tools, how = ARMS[arm]
    work = CACHE / uuid.uuid4().hex[:10]
    [project] = build.build(work, [sid])
    project = project.rename(work / "project")
    t0 = time.time()
    p = container(image, project, "claude", "-p", "--model", model, "--effort", effort, "--tools", ",".join(tools),
                  "--permission-mode", "bypassPermissions", "--settings", '{"autoMemoryEnabled": false}',
                  "--output-format", "stream-json", "--verbose", "--json-schema", json.dumps(SCHEMA), stdin=f"{FAULTS}\n\n{how}")
    shutil.rmtree(work)
    stem = out / f"{arm}-{sid}-{model}-{time.strftime('%H%M%S')}"
    stem.with_suffix(".jsonl").write_text(p.stdout)
    lines = [json.loads(l) for l in p.stdout.splitlines() if l.startswith("{")]
    end = next((l for l in reversed(lines) if l.get("type") == "result"), {})
    start = next((l for l in lines if l.get("subtype") == "init"), {})
    u = end.get("usage", {})
    rec = {"scenario": sid, "arm": arm, "model": start.get("model"), "effort": effort, "seconds": round(time.time() - t0),
           "turns": end.get("num_turns"), "list_price_usd": end.get("total_cost_usd"),
           "tokens": {k: u.get(k) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")},
           "found": (end.get("structured_output") or {}).get("findings"), "error": None if end.get("structured_output") else (end.get("result") or p.stderr or p.stdout)[-400:]}
    stem.with_suffix(".json").write_text(json.dumps(rec, indent=1))
    return rec


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--arm", choices=ARMS, required=True)
    a.add_argument("--only", action="append", required=True)
    a.add_argument("--model", default="claude-sonnet-5-6")
    a.add_argument("--effort", default="medium")
    a.add_argument("--image", default="lid-cost-eval-executor:2.1.323")
    a.add_argument("--out", type=Path, required=True)
    a = a.parse_args()
    seal()
    a.out.mkdir(parents=True, exist_ok=True)
    for sid in a.only:
        print(json.dumps(run(sid, a.arm, a.model, a.effort, a.image, a.out)), flush=True)
