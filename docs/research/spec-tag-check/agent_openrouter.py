#!/usr/bin/env python3
"""Give the reading task to a model on OpenRouter, sealed the same way as agent_real.py. This spends OpenRouter credit.

    OPENROUTER_API_KEY=... agent_openrouter.py --project FOLDER --model openai/gpt-6.1-terra --specs A-001,B-002 --out DIR

It uses the alternate-model harness's image (tools/alt-model-evals) with opencode. The model can read and search the
project, and nothing else: it can't run commands, edit files or reach the web. The container's network leads only to
OpenRouter.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import time
import urllib.request
import uuid
from pathlib import Path

import agent_probe as p
import agent_real

HERE = Path(__file__).resolve().parent
NET, PROXY = "spec-tag-sealed-openrouter", "spec-tag-proxy-openrouter"
ANSWER = ("\n\nWhen you're done, end your final message with one JSON object in a ```json block, and nothing after it: "
          '{"findings": [{"spec": "the spec\'s ID", "code": "path: function name", "problem": "...", "evidence": "..."}]}. '
          "Use an empty list if you found none.")


def prices(model):
    """Dollars a token, from OpenRouter's public list. The sealed harness can't look prices up, so it reports no cost."""
    with urllib.request.urlopen("https://openrouter.ai/api/v1/models", timeout=30) as r:
        found = {m["id"]: m["pricing"] for m in json.load(r)["data"]}
    if model not in found:
        raise SystemExit(f"{model} isn't on OpenRouter")
    q = {k: float(found[model].get(k) or 0) for k in ("prompt", "completion", "input_cache_read", "input_cache_write")}
    q["input_cache_write"] = q["input_cache_write"] or q["prompt"]
    return q


def seal():
    if p.sh("docker", "start", PROXY).returncode == 0:
        return
    p.sh("docker", "network", "create", "--internal", NET)
    p.CACHE.mkdir(parents=True, exist_ok=True)
    shutil.copy(HERE / "api_only_proxy.py", p.CACHE / "proxy-openrouter.py")
    r = p.sh("docker", "run", "-d", "--name", PROXY, "-e", "ALLOWED=openrouter.ai:443", "-v",
             f"{p.CACHE / 'proxy-openrouter.py'}:/proxy.py:ro", "python:3.12-slim", "python", "/proxy.py")
    if r.returncode or p.sh("docker", "network", "connect", NET, PROXY).returncode:
        raise SystemExit("could not start the proxy: " + r.stderr)
    time.sleep(1)


def ask(project, model, prompt, effort, image, minutes, log):
    """One sealed, read-only session. Returns the JSON object that ends the model's answer, and what it cost."""
    price = prices(model)
    box = p.CACHE / f"or-{uuid.uuid4().hex[:8]}"
    box.mkdir(parents=True)
    off = {t: False for t in ("bash", "edit", "write", "patch", "webfetch", "websearch", "task", "skill")}
    (box / "opencode.json").write_text(json.dumps({
        "autoupdate": False, "share": "disabled", "agent": {"title": {"disable": True}}, "tools": off,
        "permission": {"bash": "deny", "edit": "deny", "webfetch": "deny"},
        "provider": {"openrouter": {"options": {"apiKey": "{env:OPENROUTER_API_KEY}"},
                                    "models": {model: {"options": {"reasoning": {"effort": effort}}}}}}}))
    (box / "ask.md").write_text(prompt)
    name = f"st-or-{uuid.uuid4().hex[:8]}"
    cmd = ["docker", "run", "--rm", "--name", name, "--network", NET, "--memory", "2g", "--read-only", "--tmpfs", "/tmp", "--tmpfs",
           "/home/eval:uid=1000,gid=1000", "--user", "1000:1000", "-v", f"{project}:/work/project:ro", "-v", f"{box}:/work/ask:ro",
           "-w", "/work/project", "-e", "OPENROUTER_API_KEY", "-e", "HOME=/home/eval", "-e", "OPENCODE_CONFIG=/work/ask/opencode.json",
           "-e", f"HTTPS_PROXY=http://{PROXY}:3128", "-e", "LANG=C.UTF-8", image, "sh", "-c",
           'exec opencode run --pure --auto --format json -m "$0" "$(cat /work/ask/ask.md)"', "openrouter/" + model]
    t0 = time.time()
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=minutes * 60)
        text, err = r.stdout, r.stderr
    except subprocess.TimeoutExpired as e:
        p.sh("docker", "kill", name)
        text, err = (e.stdout or b"").decode(errors="replace"), "ran out of time"
    clean = lambda x: x.replace(os.environ["OPENROUTER_API_KEY"], "[key]")
    log.write_text(clean(text))
    parts = [json.loads(l).get("part") or {} for l in text.splitlines() if l.startswith("{") and l.endswith("}")]
    done = [q for q in parts if q.get("type") == "step-finish"]
    said = "\n".join(q.get("text", "") for q in parts if q.get("type") == "text")
    try:
        answer = json.loads(re.findall(r"```json\s*(\{.*?\})\s*```", said, re.S)[-1])
    except (IndexError, ValueError):
        answer = None
    tok = lambda *k: sum(_dig(q.get("tokens") or {}, k) for q in done)
    cost = (tok("input") * price["prompt"] + tok("cache", "write") * price["input_cache_write"] + tok("cache", "read") * price["input_cache_read"]
            + (tok("output") + tok("reasoning")) * price["completion"])
    return {"answer": answer, "cost_usd": round(cost, 4), "seconds": round(time.time() - t0), "steps": len(done),
            "error": None if answer is not None else clean(said or err or text)[-500:]}


def run(project, model, specs, effort, image, out, minutes):
    head, tail = p.FAULTS.split("\n\nSome projects have")
    prompt = head + agent_real.EXTRA.format(specs=", ".join(specs)) + "\n\nSome projects have" + tail + "\n\n" + p.ARMS["read"][1] + ANSWER
    stem = out / f"read-{specs[0]}-{time.strftime('%H%M%S')}"
    r = ask(project, model, prompt, effort, image, minutes, stem.with_suffix(".jsonl"))
    rec = {"specs": specs, "arm": "read", "model": model, "effort": effort, **{k: r[k] for k in ("seconds", "steps", "cost_usd", "error")},
           "found": (r["answer"] or {}).get("findings")}
    stem.with_suffix(".json").write_text(json.dumps(rec, indent=1))
    return rec


def _dig(d, keys):
    for k in keys:
        d = d.get(k) if isinstance(d, dict) else None
    return d or 0


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--project", type=Path, required=True)
    a.add_argument("--model", required=True)
    a.add_argument("--specs", action="append", required=True)
    a.add_argument("--effort", default="medium")
    a.add_argument("--image", default="lid-alt-eval:opencode-1.18.32-44fb6c7ae9fc")
    a.add_argument("--minutes", type=int, default=30)
    a.add_argument("--max-cost", type=float, default=5.0, help="stop starting runs once this much has been spent, in dollars")
    a.add_argument("--out", type=Path, required=True)
    a = a.parse_args()
    seal()
    a.out.mkdir(parents=True, exist_ok=True)
    spent = 0.0
    for group in a.specs:
        if spent >= a.max_cost:
            print(f"stopped at ${spent:.2f}")
            break
        r = run(a.project.resolve(), a.model, group.split(","), a.effort, a.image, a.out, a.minutes)
        spent += r["cost_usd"]
        print(json.dumps({k: v for k, v in r.items() if k != "found"}), len(r["found"] or []), "found", flush=True)
