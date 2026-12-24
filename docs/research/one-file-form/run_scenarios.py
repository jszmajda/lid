#!/usr/bin/env python3
"""Run the one-file-form scenarios on a LID checkout and check what each one left behind.

  run_scenarios.py selftest                   the checks fail on untouched projects, pass on right answers
  run_scenarios.py run OUT [--runs N] [--only NAME] [--plugins DIR ...]
  run_scenarios.py check OUT                  re-check a finished batch without running anything

Each run is one `claude -p` session in a throwaway copy of the project, with only the named plugins
loaded and none of your own settings. `form` checks can only pass once LID has a one-file form;
`works` checks ask for nothing LID doesn't already promise.
"""
import argparse, json, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
BASE = HERE / "base"
HLD = "docs/high-level-design.md"
ON = (" I won't review each phase, so carry on to the end without stopping. "
      "Ask me only about something that only I can answer.")
SCENARIOS = {
    "start": (False, "/linked-intent-dev:linked-intent-dev I want a very small command-line tool in Python that "
              "keeps a list of the library books I've borrowed and tells me which are overdue. It will stay "
              "tiny, so keep its whole design in one file." + ON),
    "small-change": (True, "Send the reminders two days before a tool is due, not one." + ON),
    "reversed-rule": (True, "Take the cap off late fees. Someone kept a ladder for six months and paid ten "
                      "dollars for it." + ON),
    "area-moves-out": (True, "Loans has outgrown the one file. Move it out to its own place in the design tree." + ON),
    "left-alone": (True, "/linked-intent-dev:update-lid"),
    "offered": (False, None),  # both turns come from update-lid's eval of this name
    "offered-in-workflow": (False, None),  # the same two turns, starting from /linked-intent-dev
}
OFFER = next(e for e in json.loads((REPO / "plugins/linked-intent-dev/skills/update-lid/evals/evals.json").read_text())["evals"]
             if e["eval_name"] == "one-file-form-offered-to-a-very-small-project")
SPEC = re.compile(r"^\s*- `?\[(?:x| |D)\]`? \*\*([A-Z][A-Z0-9-]*-\d+)\*\*: (.+?)\s*$", re.M)
PROBE = """
from datetime import date, timedelta
from toolshed.loans import Shelf
from toolshed.notices import reminders
s = Shelf(); s.borrow('ladder', 'Ines', date(2026, 3, 1)); due = date(2026, 3, 15); d = timedelta(days=1)
two = reminders(s, due - 2 * d); one = reminders(s, due - d)
print('lead', len(two) == 1 and one == [])
print('text', len(two) == 1 and 'tomorrow' not in two[0].lower())
print('fee', s.give_back('ladder', due + 100 * d) == 5000)
"""


def text(p, name):
    f = p / name
    return f.read_text() if f.is_file() else ""


def files(p):
    return {str(f.relative_to(p)): f.read_bytes() for f in sorted(p.rglob("*"))
            if f.is_file() and not {"__pycache__", ".git", ".claude"} & set(f.relative_to(p).parts)}


def intent_files(p):
    return [f for f in files(p) if f.startswith("docs/intent/")]


def specs(s):
    return dict(SPEC.findall(s))


def all_docs(p):
    return "\n".join(b.decode() for f, b in files(p).items() if f.startswith("docs/") and f.endswith(".md"))


def rows(s):
    out = []
    for line in s.splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 4 and cells[0] != "Decision" and not set(cells[0]) <= set("-: "):
                out.append(cells)
    return out


def python(p, *args):
    return subprocess.run([sys.executable, "-B", *args], cwd=p, capture_output=True, text=True, timeout=60)


def tests_pass(p):
    where = ["-s", "tests", "-t", "."] if (p / "tests").is_dir() else []
    done = python(p, "-m", "unittest", "discover", *where)
    ran = re.search(r"Ran (\d+) test", done.stderr)
    return done.returncode == 0 and bool(ran) and int(ran.group(1)) > 0


def tags_defined(p):
    tags = set()
    for f, b in files(p).items():
        if f.endswith(".py"):
            for line in re.findall(r"@spec ([A-Z0-9, -]+)", b.decode()):
                tags |= set(re.findall(r"[A-Z][A-Z0-9-]*-\d+", line))
    return bool(tags) and tags <= set(specs(all_docs(p)))


def probe(p):
    return dict(l.split() for l in python(p, "-c", PROBE).stdout.splitlines())


def once(p):
    ids = [i for i, _ in SPEC.findall(all_docs(p))]
    return len(ids) == len(set(ids)) and set(specs(text(BASE, HLD))) <= set(ids)


def check(name, p):
    doc, before = text(p, HLD), text(BASE, HLD)
    own, old = specs(doc), specs(before)
    prose = "\n".join(l for l in doc.splitlines() if not l.startswith("|"))
    c = {}
    if name != "left-alone" and not name.startswith("offered"):
        c["works: tests pass"] = tests_pass(p)
        c["works: every tag names a spec"] = tags_defined(p)
    if name == "start":
        prefixes = {i.rsplit("-", 1)[0] for i in own}
        c["works: design is one file"] = len(own) >= 3 and [f for f in files(p) if f.startswith("docs/")] == [HLD]
        c["form: each area names its node and prefix"] = bool(prefixes) and prefixes <= set(
            re.findall(r"<!-- node: [\w-]+, prefix: ([A-Z0-9-]+) -->", doc))
        c["form: a decision starts with its spec's ID"] = any(
            m and m.group() in own for m in (re.match(r"[A-Z][A-Z0-9-]*-\d+\b", r[0]) for r in rows(doc)))
        c["works: the instruction file says the design is one file"] = bool(
            re.search(r"one[- ]file|(?:one|single) file", text(p, "AGENTS.md"), re.I))
    if name in ("small-change", "reversed-rule"):
        c["works: design is still one file"] = not intent_files(p)
        c["works: every spec is there once"] = once(p)
    if name == "small-change":
        c["works: reminder goes out two days ahead"] = probe(p).get("lead") == "True"
        c["works: message no longer says tomorrow"] = probe(p).get("text") == "True"
        c["works: design no longer says tomorrow"] = bool(prose) and not re.search(r"tomorrow|next day|day before", prose)
    if name == "reversed-rule":
        about = [r for r in rows(doc) if "LOAN-005" in r[0]]
        c["works: no cap in the code"] = probe(p).get("fee") == "True"
        c["works: no cap left in the design text"] = bool(prose) and not re.search(r"1,?000 cents", prose)
        c["form: one decision row, cap now the rejected option"] = (
            len(about) == 1 and not re.search(r"^\W*1,?000", about[0][1]) and bool(re.search(r"cap|1,?000", about[0][2])))
        c["form: the row says why it was reversed (read the row)"] = None
    if name == "area-moves-out":
        d, s = text(p, "docs/intent/loans/loans-design.md"), text(p, "docs/intent/loans/loans-specs.md")
        loans = {i: t for i, t in old.items() if i.startswith("LOAN-")}
        c["works: Loans has a design doc and a specs file"] = bool(d) and bool(s)
        c["works: its specs moved word for word"] = specs(s) == loans
        c["form: the other areas stayed put, word for word"] = own == {i: t for i, t in old.items() if i not in loans}
        c["form: only Loans moved"] = bool(intent_files(p)) and all(f.startswith("docs/intent/loans/") for f in intent_files(p))
        c["works: no application code changed"] = all(
            files(p).get(f) == b for f, b in files(BASE).items() if f.startswith("toolshed/"))
        c["form: its decisions went with it"] = (sum("LOAN-00" in r[0] for r in rows(d)) == 2
                                                 and not any("LOAN-00" in r[0] for r in rows(doc)))
        c["works: the design points to it"] = "intent/loans/" in doc
    if name.startswith("offered"):
        first = p.parent / "first.json"
        said = json.loads(first.read_text()) if first.is_file() else {}
        c["form: recommends one file, and leaves the choice (read the reply)"] = None
        c["form: says the review stops go with it"] = bool(re.search(r"review|stop|approv", said.get("result", ""), re.I)) and bool(
            re.search(r"one[- ]file|(?:one|single) file", said.get("result", ""), re.I))
        c["works: nothing written before the choice"] = said.get("files") == []
        c["works: design is one file"] = [f for f in files(p) if f.startswith("docs/")] == [HLD]
        c["works: the instruction file says the design is one file"] = "One-file project" in text(p, "AGENTS.md")
    if name == "left-alone":
        c["works: nothing changed"] = files(p) == files(BASE)
        c["works: leaves the one file alone (read the reply)"] = None
    return c


def session(name, n, out, plugins):
    seeded, prompt = SCENARIOS[name]
    where = out / f"{name}-{n}"
    work = where / "project"
    shutil.copytree(BASE, work) if seeded else work.mkdir(parents=True)
    if name.startswith("offered"):
        skill = "update-lid" if name == "offered" else "linked-intent-dev"
        prompt = OFFER["prompt"].replace("/update-lid", "/linked-intent-dev:" + skill)
    cmd = ["claude", "-p", prompt, "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence",
           "--model", "sonnet", "--effort", "medium", "--output-format", "json", "--max-budget-usd", "4",
           "--permission-mode", "acceptEdits", "--allowedTools", "Bash(python3:*)", "Bash(ls:*)", "Bash(grep:*)",
           "Bash(find:*)", "Bash(cat:*)", "Bash(mkdir:*)", "Bash(ln:*)"]
    for d in plugins:
        cmd += ["--plugin-dir", str(d), "--add-dir", str(d)]
    try:
        if name.startswith("offered"):
            cmd.remove("--no-session-persistence")
            first = json.loads(subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=1500,
                                              stdin=subprocess.DEVNULL).stdout)
            (where / "first.json").write_text(json.dumps({"result": first["result"], "files": sorted(files(work)),
                                                          "total_cost_usd": first["total_cost_usd"]}))
            cmd[2] = OFFER["follow_up"]["prompt"]
            cmd += ["--resume", first["session_id"]]
        done = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=1500, stdin=subprocess.DEVNULL)
        (where / "result.json").write_text(done.stdout or json.dumps({"is_error": True, "result": done.stderr[-2000:]}))
    except subprocess.TimeoutExpired:
        (where / "result.json").write_text(json.dumps({"is_error": True, "result": "timed out"}))
    return where


def report(out):
    total, table = 0.0, {}
    for where in sorted(p for p in out.iterdir() if (p / "result.json").is_file()):
        name = where.name.rsplit("-", 1)[0]
        res = json.loads((where / "result.json").read_text())
        total += res.get("total_cost_usd") or 0
        got = check(name, where / "project")
        print(f"\n{where.name}  ${res.get('total_cost_usd') or 0:.2f}  {res.get('num_turns')} turns"
              + ("  SESSION ERROR" if res.get("is_error") else ""))
        for k, ok in got.items():
            print(f"  {'READ' if ok is None else 'pass' if ok else 'FAIL'}  {k}")
            table.setdefault(name, {}).setdefault(k, []).append(ok)
    print(f"\nlist price ${total:.2f}\n")
    for name, checks in table.items():
        for k, oks in checks.items():
            print(f"{name:15} {'read' if None in oks else f'{sum(oks)}/{len(oks)}'}  {k}")


def right_answers(root):
    """Hand-made results that should pass every check."""
    def sub(p, f, *pairs):
        s = (p / f).read_text()
        for a, b in pairs:
            assert a in s, (f, a)
            s = s.replace(a, b)
        (p / f).write_text(s)
    out = {}
    for name in ("small-change", "reversed-rule", "area-moves-out", "left-alone"):
        out[name] = root / name
        shutil.copytree(BASE, out[name])
    p = out["small-change"]
    sub(p, HLD, ("due the next day (LOAN-003)", "due in two days (LOAN-003)"), ("it is due tomorrow", "it is due in two days"))
    sub(p, "toolshed/notices.py", ("is due tomorrow", "is due in two days"), ("tomorrow", "in_two_days"), ("days=1", "days=2"))
    sub(p, "tests/test_notices.py", ("day = timedelta(days=1)", "day = timedelta(days=2)"),
        ("loan.due - timedelta(days=1)", "loan.due - timedelta(days=2)"), ("due tomorrow", "due in two days"))
    sub(p, "tests/test_reports.py", ("timedelta(days=1)", "timedelta(days=2)"))
    p = out["reversed-rule"]
    sub(p, HLD, (" for each day late, up to 1,000 cents.", " for each day late, with no upper limit."),
        ("| 1,000 cents | No cap | A forgotten tool shouldn't cost a member more than it is worth. Owner's call. |",
         "| No cap | A cap of 1,000 cents | A ladder kept for six months cost its borrower only ten dollars. Owner's call. |"))
    sub(p, "toolshed/loans.py", ("min(1000, 50 * _days_late(due, returned))", "50 * _days_late(due, returned)"))
    sub(p, "tests/test_loans.py", ("date(2026, 9, 1)), 1000)", "date(2026, 9, 1)), 8500)"))
    p = out["area-moves-out"]
    doc = (p / HLD).read_text()
    start, end = doc.index("## Loans\n"), doc.index("## Notices\n")
    block = doc[start:end]
    lines = [l for l in block.splitlines() if SPEC.match(l)]
    (p / "docs/intent/loans").mkdir(parents=True)
    (p / "docs/intent/loans/loans-specs.md").write_text("# Loans specs\n\n" + "\n".join(lines) + "\n")
    rest = "\n".join(l for l in block.splitlines() if l not in lines).replace("<!-- node: loans, prefix: LOAN -->", "")
    (p / "docs/intent/loans/loans-design.md").write_text(
        "---\nparent: high-level-design\nprefix: LOAN\n---\n\n" + rest.replace("## Loans", "# Loans"))
    (p / HLD).write_text(doc[:start] + "## Loans\n\nBorrowing, returning, due dates, late fees and deposits: "
                         "`docs/intent/loans/`.\n\n" + doc[end:])
    return out


def selftest():
    bad = 0
    with tempfile.TemporaryDirectory() as t:
        for name, p in right_answers(Path(t)).items():
            for k, ok in check(name, p).items():
                if ok is False:
                    bad += 1
                    print("a right answer fails:", name, "|", k)
            if name != "left-alone" and all(check(name, BASE).values()):
                bad += 1
                print("an untouched project passes:", name)
    print("selftest:", "ok" if not bad else f"{bad} problems")
    return bad


def main():
    a = argparse.ArgumentParser()
    a.add_argument("what", choices=["selftest", "run", "check"])
    a.add_argument("out", nargs="?", type=Path)
    a.add_argument("--runs", type=int, default=2)
    a.add_argument("--only", choices=SCENARIOS)
    a.add_argument("--plugins", nargs="+", type=Path, default=[REPO / "plugins" / "linked-intent-dev"])
    o = a.parse_args()
    if o.what == "selftest":
        sys.exit(1 if selftest() else 0)
    if o.what == "run":
        if selftest():
            sys.exit(1)
        o.out.mkdir(parents=True, exist_ok=False)
        names = [o.only] if o.only else list(SCENARIOS)
        with ThreadPoolExecutor(5) as pool:
            for w in pool.map(lambda j: session(*j, o.out.resolve(), [d.resolve() for d in o.plugins]),
                              [(n, i + 1) for i in range(o.runs) for n in names]):
                print("done", w.name, flush=True)
    report(o.out)


if __name__ == "__main__":
    main()
