#!/usr/bin/env python3
"""Make each break in a copy of a Rust project, run every test, and record which tests notice. No model.

    run_breaks.py --work COPY --breaks breaks.json --out results.jsonl

Run it in a sandbox with no network: broken code can do what a guard was there to stop. breaks.json is a list of
{"id", "edits": [{"file", "old", "new"}]}. Tests that fail or vary before anything is changed are set aside. It can be
stopped and started again: breaks that already have a result are skipped.
"""

import argparse
import json
import os
import re
import signal
import subprocess
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path


def build(work):
    p = subprocess.run(["cargo", "test", "--workspace", "--locked", "--offline", "--no-run", "--message-format=json"], cwd=work,
                       capture_output=True, text=True)
    if p.returncode:
        return None
    found = []
    for l in p.stdout.splitlines():
        try:
            j = json.loads(l)
        except ValueError:
            continue
        if j.get("reason") == "compiler-artifact" and j.get("executable") and j["profile"]["test"]:
            found.append((os.path.dirname(j["manifest_path"]), os.path.relpath(j["target"]["src_path"], work), j["executable"]))
    return found


def failing(work, limit, aside=None):
    """The tests that fail, or None when it doesn't build. Given `aside`, it stops at the first one that isn't in it."""
    programs = build(work)
    if programs is None:
        return None
    running, stop = [], threading.Event()

    def one(e):
        if stop.is_set():
            return []
        q = subprocess.Popen([e[2]], cwd=e[0], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL, text=True)
        running.append(q)
        try:
            out = q.communicate(timeout=limit)[0]
        except subprocess.TimeoutExpired:
            q.kill()
            q.communicate()
            return [f"{e[1]}::(ran out of time)"]
        if stop.is_set():
            return []
        failed = re.findall(r"^test (\S+)(?: - should panic)? \.\.\. FAILED", out, re.M)
        return [f"{e[1]}::{x}" for x in failed or (["(crashed)"] if q.returncode else [])]
    found = []
    with ThreadPoolExecutor(6) as pool:
        for w in as_completed([pool.submit(one, e) for e in programs]):
            found += w.result()
            if aside is not None and set(found) - aside:
                stop.set()  # one test noticing is enough, so don't wait for the slow ones
                for q in running:
                    if q.poll() is None:
                        q.kill()
    return sorted(set(found))


def edited(work, edits):
    """The changed files, or why the break can't be used."""
    spans, new = {}, {}
    if not edits:
        return None, "no edits"
    for e in edits:
        name = re.sub(r"^(/work/|\./)", "", e["file"])  # an agent may write the path as its container shows it
        f = Path(work, name)
        if name.startswith("/") or ".." in name or not f.is_file():
            return None, "no such file"
        if "/tests/" in name:
            return None, "changes a test"
        t = f.read_text()
        if t.count(e["old"]) != 1:
            return None, f"text appears {t.count(e['old'])} times"
        if e["old"] == e["new"]:
            return None, "changes nothing"
        i = t.index(e["old"])
        spans.setdefault(name, []).append((i, i + len(e["old"]), e["new"]))
    for f, L in spans.items():
        L.sort(reverse=True)
        if any(L[n][0] < L[n + 1][1] for n in range(len(L) - 1)):
            return None, "edits overlap"
        t = Path(work, f).read_text()
        for a, b, x in L:
            t = t[:a] + x + t[b:]
        new[f] = t
    return new, None


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--work", type=Path, required=True)
    a.add_argument("--breaks", type=Path, required=True)
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--limit", type=int, default=180, help="seconds each test program may run")
    a = a.parse_args()
    signal.signal(signal.SIGTERM, lambda *_: exit("stopped"))  # so a break is undone before it ends
    done = {json.loads(l)["id"] for l in a.out.read_text().splitlines()} if a.out.exists() else set()
    todo = [b for b in json.loads(a.breaks.read_text()) if b["id"] not in done]
    t0 = time.time()
    before = [failing(a.work, a.limit) for _ in range(3)]
    if None in before:
        raise SystemExit("the project doesn't build before any break")
    aside = set().union(*before)
    a.out.with_suffix(".before").write_text(json.dumps({"seconds": round(time.time() - t0, 1), "set_aside": sorted(aside)}))
    print(f"{len(todo)} breaks to run; {len(aside)} tests set aside because they fail or vary already", flush=True)
    with a.out.open("a") as out:
        for b in todo:
            t0 = time.time()
            new, why = edited(a.work, b.get("edits"))
            rec = {"id": b["id"], "usable": new is not None, "why": why}
            if new is not None:
                old = {f: Path(a.work, f).read_text() for f in new}
                try:
                    for f, t in new.items():
                        Path(a.work, f).write_text(t)
                    r = failing(a.work, a.limit, aside)
                finally:
                    for f, t in old.items():
                        Path(a.work, f).write_text(t)
                rec.update(built=r is not None, noticed_by=None if r is None else sorted(set(r) - aside))
            rec["seconds"] = round(time.time() - t0, 1)
            out.write(json.dumps(rec) + "\n")
            out.flush()
    print("done", flush=True)
