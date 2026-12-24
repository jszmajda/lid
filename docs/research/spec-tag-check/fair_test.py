#!/usr/bin/env python3
"""Run the experiment in protocol.md, one phase at a time. Every phase can be stopped and started again.

    fair_test.py PHASE --home DIR [--project finance]

DIR holds a folder for each project: `config.json` says where its copies are, and everything a phase produces lands
beside it. Phases, in order:

    draw      choose the specs and their groups from the published seed, and list each spec's parts
    read      the blinded reader, three runs
    step4     the agent that breaks each part, three runs
    own       test step 4's breaks
    merge     put findings about the same gap together
    gaps      write one break for each gap
    settle    test those breaks
    judge     two judges
    score     work out the results; prints counts only

Once frozen.sha256 exists, nothing runs unless every file in it still matches.

Agents run sealed, with the project mounted read-only. The phases that use Claude need the token in
CLAUDE_CODE_OAUTH_TOKEN, and judging also needs OPENROUTER_API_KEY.
"""

import argparse
import json
import os
import random
import re
import subprocess
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import agent_openrouter
import agent_probe as p
import ears_parts

HERE = Path(__file__).resolve().parent
SAY = HERE / "instructions"
IMAGE = "lid-cost-eval-executor:2.1.323"
SONNET, OPUS, ASTRA, FABLE = "claude-sonnet-5-6", "claude-opus-5-6", "openai/gpt-6.3-astra", "claude-fable-5-2"
RUNS, MINUTES = (1, 2, 3), 45
EDITS = {"type": "array", "items": {"type": "object", "required": ["file", "old", "new"], "properties": {
    k: {"type": "string"} for k in ("file", "old", "new")}}}


def rows(name, required, **fields):
    text = {"type": "string"}
    return {"type": "object", "required": [name], "properties": {name: {"type": "array", "items": {
        "type": "object", "required": required, "properties": {k: v or text for k, v in fields.items()}}}}}


FOUND = rows("findings", ["spec", "problem", "evidence"], spec=None, code=None, problem=None, evidence=None)
PARTS = rows("parts", ["id", "kind", "what"], id=None, kind={"type": "string", "enum": ["break", "not built", "not a part"]}, what=None, edits=EDITS)
MERGED = rows("gaps", ["gap", "spec", "part", "statement", "findings"], gap=None, spec=None, part=None, statement=None,
              findings={"type": "array", "items": {"type": "string"}})
BROKEN = rows("items", ["gap", "kind", "what"], gap=None, kind={"type": "string", "enum": ["break", "can't be settled this way"]}, what=None, edits=EDITS)
JUDGED = rows("verdicts", ["gap", "verdict", "why"], gap=None, verdict={"type": "string", "enum": ["real", "minor", "wrong"]}, why=None)


def claude(project, ask, schema, model, log):
    name = f"st-run-{uuid.uuid4().hex[:8]}"
    cmd = ["docker", "run", "--rm", "-i", "--name", name, "--network", p.NET, "--memory", "2g", "--tmpfs", "/cfg:uid=1000,gid=1000",
           "-v", f"{project}:/work:ro", "-w", "/work", "-e", "CLAUDE_CODE_OAUTH_TOKEN", "-e", f"HTTPS_PROXY=http://{p.PROXY}:3128",
           "-e", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1", IMAGE, "claude", "-p", "--model", model, "--effort", "medium",
           "--tools", "Read,Grep,Glob", "--permission-mode", "bypassPermissions", "--settings", '{"autoMemoryEnabled": false}',
           "--output-format", "stream-json", "--verbose", "--json-schema", json.dumps(schema)]
    t0 = time.time()
    try:
        r = subprocess.run(cmd, input=ask, capture_output=True, text=True, timeout=MINUTES * 60)
        text, err = r.stdout, r.stderr
    except subprocess.TimeoutExpired as e:
        p.sh("docker", "kill", name)
        text, err = (e.stdout or b"").decode(errors="replace"), "ran out of time"
    log.write_text(text)
    end = next((json.loads(l) for l in reversed(text.splitlines()) if l.startswith("{") and '"type":"result"' in l), {})
    return {"answer": end.get("structured_output"), "usd": end.get("total_cost_usd") or 0, "seconds": round(time.time() - t0),
            "error": None if end.get("structured_output") else str(end.get("result") or err)[-300:]}


def openrouter(project, ask, schema, model, log):
    ask += ("\n\nWhen you're done, end your final message with one JSON object in a ```json block, and nothing after it, that fits this "
            "schema: " + json.dumps(schema))
    r = agent_openrouter.ask(Path(project), model, ask, "medium", "lid-alt-eval:opencode-1.18.32-44fb6c7ae9fc", MINUTES, log)
    return {"answer": r["answer"], "usd": r["cost_usd"], "seconds": r["seconds"], "error": r["error"]}


def once(out, project, ask, schema, model, key, every=()):
    """One agent's answer, kept in a file. It has to cover `every` item it was given. A failure gets one more try."""
    if out.exists() and json.loads(out.read_text())["answer"] is not None:
        return json.loads(out.read_text())
    out.parent.mkdir(parents=True, exist_ok=True)
    usd = seconds = 0
    for attempt in (1, 2):
        r = (openrouter if "/" in model else claude)(project, ask, schema, model, out.with_suffix(f".{attempt}.jsonl"))
        usd, seconds = usd + r["usd"], seconds + r["seconds"]
        if r["answer"] is not None and key in r["answer"]:
            left = set(every) - {i for q in r["answer"][key] for i in q.get("findings", [q.get("id", q.get("gap"))])}
            if not left:
                break
            r["error"] = f"{len(left)} left out"
        r["answer"] = None
    r.update(model=model, attempts=attempt, usd=usd, seconds=seconds)
    out.write_text(json.dumps(r, indent=1))
    print(f"{out.parent.parent.name} {out.parent.name}/{out.stem}: {'failed twice, ' + str(r['error'])[:80] if r['answer'] is None else str(len(r['answer'][key])) + ' ' + key}, "
          f"${r['usd']:.2f}, {r['seconds']}s", flush=True)
    return r


def each(jobs, at_once=3):
    """Every agent has to finish, or the run stops here. Starting the phase again retries only the ones that didn't."""
    with ThreadPoolExecutor(at_once) as pool:
        bad = sum(r["answer"] is None for r in pool.map(lambda j: once(*j), jobs))
    if bad:
        raise SystemExit(f"stopped: {bad} of {len(jobs)} agents failed twice")


def tested(c, breaks, name, before):
    """Run breaks in the project's sandbox, and give each one's result. `before` gets the tests set aside, and the time that took."""
    todo, out = Path(c["sandbox"], f"{name}.json"), Path(c["sandbox"], "out", f"{name}.jsonl")
    todo.write_text(json.dumps(breaks))
    if len({b["id"] for b in breaks}) < len(breaks):
        raise SystemExit("two breaks have the same name")
    if breaks:
        r = subprocess.run(["diff", "-rq", c["reading"], f"{c['sandbox']}/work"], capture_output=True, text=True)
        if any(l.endswith(" differ") for l in r.stdout.splitlines()):
            raise SystemExit("the copy that gets broken doesn't match the one the agents read")
        watch = subprocess.Popen(["nice", "-n", "5", f"{c['sandbox']}/go.sh", "/usr/bin/python3", "-B", f"{c['sandbox']}/tools/run_breaks.py",
                                  "--work", f"{c['sandbox']}/work", "--breaks", str(todo), "--out", str(out)])
        while watch.poll() is None:
            s = os.statvfs("/System/Volumes/Data")
            if s.f_bavail * s.f_frsize < 10 * 2**30:
                watch.terminate()
                raise SystemExit("stopped: less than 10 GB free")
            time.sleep(10)
        if watch.returncode:
            raise SystemExit("the tests couldn't be run")
        before.write_text(out.with_suffix(".before").read_text())
    got = {r["id"]: r for r in map(json.loads, out.read_text().splitlines())} if out.exists() else {}
    bad = [r["why"] or "doesn't build" for r in got.values() if not r["usable"] or not r["built"]]
    print(f"{name}: {len(got)} breaks tested, {len(bad)} couldn't be used")
    if len(bad) > max(3, len(got) / 5):
        raise SystemExit(f"stopped: too many breaks couldn't be used: {sorted(set(bad))[:5]}")
    return got


def result(r):
    """What a break's test run says, in words a judge can use."""
    if not r or not r["usable"] or not r["built"]:
        return None
    return "every test still passed" if not r["noticed_by"] else "at least one test failed: " + ", ".join(
        x.split("::", 1)[-1] for x in r["noticed_by"][:3])


def findings(home, group):
    """Everything any method found in one group, as (where it came from, spec, text, its own break's result)."""
    groups = json.loads((home / "groups.json").read_text())
    specs, all_ = groups[group], []
    own = json.loads((home / "own.json").read_text())
    for k in RUNS:
        r = json.loads((home / f"read/run{k}-g{group}.json").read_text())["answer"]
        for f in (r or {}).get("findings", []):
            all_.append((f"read{k}", f["spec"], f"{f.get('code', '')}: {f['problem']} {f['evidence']}", None))
        r = json.loads((home / f"step4/run{k}-g{group}.json").read_text())["answer"]
        for q in (r or {}).get("parts", []):
            spec, res = q["id"].split("#")[0], own.get(f"run{k}:{q['id']}")
            if spec not in specs:
                continue
            if q["kind"] == "not built":
                all_.append((f"steps{k}", spec, f"The code doesn't do a part that the spec asks for. {q['what']}", None))
            elif q["kind"] == "break" and res and res["usable"] and res["built"] and not res["noticed_by"]:
                all_.append((f"steps{k}", spec, f"No test covers this: {q['what']}", {"change": q["edits"], "result": result(res)}))
    for u in json.loads((home / "unused.json").read_text()):
        for spec in sorted(set(u["specs"]) & set(specs)):
            for k in RUNS:
                all_.append((f"steps{k}", spec, f"The program never uses `{u['name']}` in {u['file']}, which carries this spec's ID.", None))
    return all_


def draw(home, c, seed):
    eligible = sorted((home / "eligible.txt").read_text().split())
    picked = random.Random(f"{seed}:{home.name}").sample(eligible, 25)
    (home / "groups.json").write_text(json.dumps([picked[i:i + 5] for i in range(0, 25, 5)]))
    parts = {}
    for f in sorted(Path(c["reading"]).glob("docs/intent/**/*-specs.md")):
        for l in f.read_text().splitlines():
            m = ears_parts.SPEC.match(l)
            if m and m[2] in picked:
                parts[m[2]] = {"text": m[3], "parts": ears_parts.parts(m[3])}
    if set(parts) != set(picked):
        raise SystemExit("a drawn spec couldn't be read")
    (home / "parts.json").write_text(json.dumps(parts))
    print(f"{home.name}: 25 specs of {len(eligible)}, {sum(len(v['parts']) for v in parts.values())} parts")


def phase(name, home, c):
    groups = json.loads((home / "groups.json").read_text())
    G, project = range(len(groups)), c["reading"]
    if name == "read":
        say = (SAY / "reader.md").read_text()
        each([(home / f"read/run{k}-g{g}.json", project, say.replace("{specs}", ", ".join(groups[g])), FOUND, SONNET, "findings") for k in RUNS for g in G])
    if name == "step4":
        say, parts = (SAY / "step4-breaks.md").read_text(), json.loads((home / "parts.json").read_text())
        ask = lambda g: say + "".join(f"\n\n{s}: {parts[s]['text']}\n" + "\n".join(
            f"  {s}#{i}: {q['cue']}, at \"{q['word']}\", in \"...{q['near']}...\" ({q['break']})" for i, q in enumerate(parts[s]["parts"], 1)) for s in groups[g])
        each([(home / f"step4/run{k}-g{g}.json", project, ask(g), PARTS, SONNET, "parts",
               [f"{s}#{i}" for s in groups[g] for i in range(1, len(parts[s]["parts"]) + 1)]) for k in RUNS for g in G])
    if name == "own":
        breaks = []
        for k in RUNS:
            for g in G:
                r = json.loads((home / f"step4/run{k}-g{g}.json").read_text())["answer"]
                breaks += [{"id": f"run{k}:{q['id']}", "edits": q.get("edits")} for q in (r or {}).get("parts", []) if q["kind"] == "break"]
        (home / "own.json").write_text(json.dumps(tested(c, breaks, f"{c['prefix']}own", home / "own-before.json")))
    if name == "merge":
        jobs = []
        for g in G:
            f = findings(home, g)
            random.Random(f"merge:{home.name}:{g}").shuffle(f)
            (home / f"merge-key-g{g}.json").write_text(json.dumps({f"F{i:03d}": x for i, x in enumerate(f, 1)}))
            jobs.append((home / f"merge/g{g}.json", project, (SAY / "merge.md").read_text() + "".join(
                f"\n\nF{i:03d} ({x[1]}): {x[2]}" for i, x in enumerate(f, 1)), MERGED, OPUS, "gaps", [f"F{i:03d}" for i in range(1, len(f) + 1)]))
        each(jobs)
    if name == "gaps":
        each([(home / f"gaps/g{g}.json", project, (SAY / "gap-breaks.md").read_text() + items(home, g), BROKEN, SONNET, "items", names(home, g)) for g in G])
    if name == "settle":
        breaks = [{"id": f"g{g}:{q['gap']}", "edits": q.get("edits")} for g in G
                  for q in (json.loads((home / f"gaps/g{g}.json").read_text())["answer"] or {}).get("items", []) if q["kind"] == "break"]
        (home / "settled.json").write_text(json.dumps(tested(c, breaks, f"{c['prefix']}settle", home / "settle-before.json")))
    if name == "judge":
        jobs = []
        for g in G:
            ask = (SAY / "judge.md").read_text() + items(home, g, results=True)
            jobs += [(home / f"judge/{who}-g{g}.json", project, ask, JUDGED, model, "verdicts", names(home, g)) for who, model in (("opus", OPUS), ("astra", ASTRA))]
        each(jobs)
        split = [(g, v) for g in G for v in disputed(home, g)]
        if split and home.name == "game":
            only = {g: {v for h, v in split if h == g} for g, _ in split}
            each([(home / f"judge/fable-g{g}.json", project, (SAY / "judge.md").read_text() + items(home, g, True, only[g]),
                   JUDGED, FABLE, "verdicts", only[g]) for g in sorted(only)])
        print(f"{home.name}: the judges disagree on {len(split)}")


def gaps_of(home, g):
    return [q for q in (json.loads((home / f"merge/g{g}.json").read_text())["answer"] or {}).get("gaps", []) if q["statement"] and "missing tag" not in
            (q["gap"] + " " + q["part"]).lower()]


def names(home, g):
    return [q["gap"] for q in gaps_of(home, g)]


def items(home, g, results=False, only=None):
    key = json.loads((home / f"merge-key-g{g}.json").read_text())
    settled = json.loads((home / "settled.json").read_text()) if results else {}
    wrote = {q["gap"]: q for q in (json.loads((home / f"gaps/g{g}.json").read_text())["answer"] or {}).get("items", [])} if results else {}
    out = ""
    for q in gaps_of(home, g):
        if only is not None and q["gap"] not in only:
            continue
        out += f"\n\n{q['gap']} ({q['spec']}, {q['part']}): {q['statement']}"
        tries = [(wrote.get(q["gap"], {}).get("edits"), result(settled.get(f"g{g}:{q['gap']}")))]
        tries += [(x[3]["change"], x[3]["result"]) for x in (key.get(f) for f in q["findings"]) if x and x[3]]
        for edits, res in [t for t in tries if t[1]][:3] if results else []:
            out += f"\n  Test result: {res}, with this change: " + json.dumps(edits)[:1800]
    return out


def verdicts(home, g, who):
    f = home / f"judge/{who}-g{g}.json"
    return {v["gap"]: v["verdict"] for v in (json.loads(f.read_text())["answer"] or {}).get("verdicts", [])} if f.exists() else {}


def disputed(home, g):
    a, b = verdicts(home, g, "opus"), verdicts(home, g, "astra")
    return [q["gap"] for q in gaps_of(home, g) if a.get(q["gap"]) != b.get(q["gap"])]


def score(home, ruled):
    """Each gap with its verdict and who found it. ruled holds the maintainer's calls, for gaps the judges split on."""
    groups, out = json.loads((home / "groups.json").read_text()), []
    for g in range(len(groups)):
        key, a, third = json.loads((home / f"merge-key-g{g}.json").read_text()), verdicts(home, g, "opus"), verdicts(home, g, "fable")
        split = set(disputed(home, g))
        for q in gaps_of(home, g):
            v = a.get(q["gap"]) if q["gap"] not in split else third.get(q["gap"]) or ruled.get(f"{home.name}:g{g}:{q['gap']}", "open")
            out.append({"project": home.name, "group": g, "gap": q["gap"], "spec": q["spec"], "verdict": v, "by": sorted({key[f][0] for f in q["findings"] if f in key})})
    return out


def mean(x):
    x = list(x)
    return sum(x) / len(x) if x else 0


def added(gaps):
    """Real gaps that a reader finds, that a second reader adds, and that steps 1 to 4 add, averaged over the runs."""
    real = [set(t["by"]) for t in gaps if t["verdict"] == "real"]
    more = lambda a, b: sum(a in x and b not in x for x in real)
    return (mean(sum(f"read{k}" in x for x in real) for k in RUNS), mean(more(f"read{j}", f"read{k}") for k in RUNS for j in RUNS if j != k),
            mean(more(f"steps{k}", f"read{k}") for k in RUNS))


def report(top, table):
    """The three rules, the two extra questions, and how sure the first rule's answer is. Counts only."""
    projects = sorted({t["project"] for t in table})
    load = lambda name, f: json.loads((top / name / f).read_text())
    for scope in [[x] for x in projects] + [projects]:
        T = [t for t in table if t["project"] in scope]
        reader, second, steps = added(T)
        found = [t["verdict"] for t in T for k in RUNS if f"steps{k}" in t["by"]]
        usd = minutes = 0
        cues, unused = {}, 0
        for name in scope:
            G, own, parts = range(len(load(name, "groups.json"))), load(name, "own.json"), load(name, "parts.json")
            usd += mean(sum(load(name, f"step4/run{k}-g{g}.json")["usd"] for g in G) for k in RUNS)
            minutes += (load(name, "own-before.json")["seconds"] + sum(r["seconds"] for r in own.values()) / len(RUNS)) / 60
            for i, r in own.items():
                spec, n = i.split(":", 1)[1].split("#")
                if r["usable"] and r["built"]:
                    c = cues.setdefault(parts[spec]["parts"][int(n) - 1]["cue"], [0, 0])
                    c[0], c[1] = c[0] + (not r["noticed_by"]), c[1] + 1
            unused += len({s for u in load(name, "unused.json") for s in u["specs"]} & set(parts))
        blocks = [[t for t in T if (t["project"], t["group"]) == b] for b in sorted({(x, g) for x in scope for g in range(len(load(x, "groups.json")))})]
        pick, lead = random.Random("range"), []
        for _ in range(4000):
            _, x, y = added([t for _ in blocks for t in pick.choice(blocks)])
            lead.append(y - x)
        lead.sort()
        print(f"\n{' and '.join(scope)}: {len(T)} gaps, " + ", ".join(f"{sum(t['verdict'] == v for t in T)} {v}" for v in ("real", "minor", "wrong", "open")))
        print(f"  a reader finds {reader:.1f} real gaps; a second reader adds {second:.1f}; steps 1 to 4 add {steps:.1f}")
        print(f"  rule 1: {steps - second:+.1f} against a second reader (needs +5), 95% range {lead[100]:+.1f} to {lead[-101]:+.1f}")
        print(f"  rule 2: {found.count('real')} of {len(found)} findings from steps 1 to 4 are real (needs nine in ten); {found.count('open')} open")
        print(f"  rule 3: ${usd:.2f} and {minutes:.0f} minutes a run" + (f", so ${usd / steps:.2f} and {minutes / steps:.1f} minutes for each gap added" if steps else ""))
        print(f"  unnoticed breaks by kind of part: " + ", ".join(f"{c} {a} of {b}" for c, (a, b) in sorted(cues.items())))
        print(f"  specs with code the program never uses: {unused}")


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("phase", choices=["draw", "read", "step4", "own", "merge", "gaps", "settle", "judge", "score"])
    a.add_argument("--home", type=Path, required=True)
    a.add_argument("--project", action="append")
    a.add_argument("--seed")
    a.add_argument("--runs", type=int, default=3, help="1 for a dry run")
    a = a.parse_args()
    RUNS = tuple(range(1, a.runs + 1))
    if (HERE / "frozen.sha256").exists() and subprocess.run(["shasum", "-a", "256", "-c", "--quiet", "frozen.sha256"], cwd=HERE).returncode:
        raise SystemExit("a frozen file has changed")
    if a.phase in ("read", "step4", "merge", "gaps", "judge"):
        p.seal()
    if a.phase == "judge":
        agent_openrouter.seal()
    table = []
    for home in sorted(x.parent for x in a.home.glob("*/config.json")):
        if a.project and home.name not in a.project:
            continue
        c = json.loads((home / "config.json").read_text())
        if a.phase == "draw":
            draw(home, c, a.seed)
        elif a.phase == "score":
            f = a.home / "ruled.json"
            table += score(home, json.loads(f.read_text()) if f.exists() else {})
        else:
            phase(a.phase, home, c)
    if a.phase == "score":
        (a.home / "table.json").write_text(json.dumps(table, indent=1))
        report(a.home, table)
