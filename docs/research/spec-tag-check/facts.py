#!/usr/bin/env python3
"""Show that each scenario really holds the fault its answer key claims.

    facts.py            check every scenario against answer-key.json
    facts.py --print    print what was observed, without checking it

For each spec, this cuts the code tagged with it and records which specs' tests notice. It makes no judgment
about what that means: it is the evidence behind the answer key, not the check that LID is missing. Each cut
is made three ways, because the way code is hollowed out decides what a test can notice:

    raise   the function raises an error
    none    the function returns nothing
    typed   the function returns an empty value of the type it promises (0, "", [], a fixed date)

It also runs what LID checks today, to show which planted faults get past it.
"""

import argparse
import ast
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import build

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
SCRIPT = REPO / "plugins/arrow-maintenance/skills/arrow-maintenance/references/coherence-check.mjs"
ID = re.compile(r"\b[A-Z]+-\d{3}\b")
STYLES = ("raise", "none", "typed")
TYPED = {"int": "return 0", "str": 'return ""', "bool": "return False", "date": "return date(1970, 1, 1)",
         "List[str]": "return []", "List[Loan]": "return []"}
RUST = {"raise": '    panic!("cut")\n', "none": None,
        "typed": "    let _ = loan;\n    Archived { tool: String::new(), fee_cents: 0 }\n"}


def tag_above(lines, index):
    """The spec ids in the comment directly above a definition."""
    return set(ID.findall(lines[index - 1])) if index and "@spec" in lines[index - 1] else set()


def functions(path):
    lines = path.read_text().split("\n")
    for node in ast.walk(ast.parse("\n".join(lines))):
        if isinstance(node, ast.FunctionDef):
            yield node, tag_above(lines, node.lineno - 1)


def python_cut(root, spec, style, only=None):
    for path in sorted((root / "toolshed").glob("*.py")):
        hits = [n for n, ids in functions(path) if spec in ids and only in (None, n.name)]
        lines = path.read_text().split("\n")
        for n in sorted(hits, key=lambda n: -n.lineno):
            returns = ast.get_source_segment("\n".join(lines), n.returns) if n.returns else None
            body = {"raise": 'raise RuntimeError("cut")', "none": "return None"}.get(style) or TYPED.get(returns, "return None")
            lines[n.body[0].lineno - 1:n.end_lineno] = [" " * n.body[0].col_offset + body]
        path.write_text("\n".join(lines))


def python_tests(root):
    """Each test's outcome, keyed by the spec it cites; None when the tests could not be loaded."""
    cites = {n.name: ids for f in sorted((root / "tests").glob("test_*.py")) for n, ids in functions(f)
             if n.name.startswith("test_")}
    run = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-v", "-s", "tests", "-t", "."],
                         cwd=root, capture_output=True, text=True)
    if "Failed to import" in run.stderr or "_FailedTest" in run.stderr:
        return None
    seen = {}
    for name, ids in cites.items():
        # A docstring moves the outcome to the following line.
        m = re.search(rf"^{name} \(.*?\.\.\. (ok|FAIL|ERROR)$", run.stderr, re.M | re.S)
        for spec in ids:
            seen.setdefault(spec, []).append(m.group(1))
    return {s: "FAIL" if "FAIL" in o else "ERROR" if "ERROR" in o else "ok" for s, o in seen.items()}


def rust_cut(root, spec, style):
    f = root / "src/lib.rs"
    text = f.read_text()
    head = "pub fn archive(loan: &Loan) -> Archived {\n"
    i = text.index(head) + len(head)
    f.write_text(text[:i] + RUST[style] + text[text.index("}\n", text.index("}", i) + 1):])


def rust_tests(root):
    run = subprocess.run(["cargo", "test", "--offline"], cwd=root, capture_output=True, text=True)
    out = dict(re.findall(r"^test tests::(\w+) \.\.\. (ok|FAILED)$", run.stdout, re.M))
    if not out:
        return None
    names = {"ARCH-001": "keeps_the_tool_and_the_fee", "ARCH-002": "every_field_is_kept_or_dropped"}
    return {s: "ok" if out[t] == "ok" else "FAIL" for s, t in names.items()}


def observe(project, scratch, one_function=()):
    rust = (project / "Cargo.toml").exists()
    tests, cut = (rust_tests, rust_cut) if rust else (python_tests, python_cut)
    before = [tests(project) for _ in range(1 if rust else 12)]
    specs = sorted({s for f in project.rglob("*-specs.md") for s in re.findall(r"^- \[x\] \*\*([A-Z]+-\d{3})\*\*", f.read_text(), re.M)})
    code = "".join(f.read_text().split("#[cfg(test)]")[0] for f in
                   list((project / "toolshed").glob("*.py")) + list((project / "src").glob("*.rs")))
    tagged = {s for line in code.split("\n") if "@spec" in line for s in ID.findall(line)}
    unsteady = sorted(s for s in before[0] if len({b[s] for b in before}) > 1)
    failing = sorted(s for s in before[0] if all(b[s] != "ok" for b in before))
    cuts = {}
    for spec in specs:
        if spec not in tagged:
            cuts[spec] = "no tagged code"
            continue
        cuts[spec] = {}
        for style in STYLES:
            if rust and RUST[style] is None:
                continue
            copy = scratch / "cut"
            shutil.copytree(project, copy, ignore=shutil.ignore_patterns("target"))
            cut(copy, spec, style)
            after = tests(copy)
            shutil.rmtree(copy)
            cuts[spec][style] = "tests did not load" if after is None else {
                s: o for s, o in sorted(after.items()) if o != "ok" and s not in unsteady + failing}
    single = {}
    for c in one_function:
        copy = scratch / "cut"
        shutil.copytree(project, copy)
        python_cut(copy, c["spec"], "typed", c["function"])
        single[f"{c['function']} {c['spec']}"] = "still pass" if python_tests(copy)[c["spec"]] == "ok" else "notice"
        shutil.rmtree(copy)
    return {"one function": single, "unsteady before any cut": unsteady, "failing before any cut": failing, "cuts": cuts}


def today(project):
    """What LID checks now, apart from running the tests: links resolve, and every [x] spec has a citing test."""
    out = subprocess.run(["node", str(SCRIPT)], cwd=project, capture_output=True, text=True, check=True).stdout
    problems = [w for w in ("[BROKEN]", "[MISSING]", "Reverse orphans (", "Uncovered [ ] specs (", "Needs work:", "Stale (")
                if w in out]
    tests = "".join(f.read_text() for f in project.glob("tests/*.py")) + "".join(
        f.read_text().split("#[cfg(test)]")[1] for f in project.glob("src/*.rs"))
    cited = {s for line in tests.split("\n") if "@spec" in line for s in ID.findall(line)}
    specs = {s for f in project.rglob("*-specs.md") for s in re.findall(r"^- \[x\] \*\*([A-Z]+-\d{3})\*\*", f.read_text(), re.M)}
    return problems + [f"{s} has no test" for s in sorted(specs - cited)]


def own_tests(seen, spec, style):
    """What a spec's own tests did when the code tagged with it was cut."""
    cut = seen["cuts"][spec]
    if isinstance(cut, str):
        return cut
    if spec in seen["unsteady before any cut"]:
        return "unsteady before the cut"
    if spec in seen["failing before any cut"]:
        return "failing before the cut"
    if isinstance(cut[style], str):
        return cut[style]
    return "notice" if spec in cut[style] else "still pass"


def parts_nobody_notices(sound, scratch, breaks):
    """Break one part of one spec at a time. In a sound project the spec's own tests fail on an assertion each time."""
    out = []
    for spec, part, path, old, new in breaks:
        copy = scratch / "part"
        shutil.copytree(sound, copy)
        text = (copy / path).read_text()
        if text.count(old) != 1:
            raise SystemExit(f"{spec} ({part}): expected one match in {path}, found {text.count(old)}")
        (copy / path).write_text(text.replace(old, new))
        after = python_tests(copy)
        shutil.rmtree(copy)
        if after is None or after[spec] != "FAIL":
            out.append(f"{spec} ({part}): its tests gave {'nothing, they did not load' if after is None else after[spec]}")
    return out


def disagreements(seen, now, entry):
    """Where the observations differ from the key. A spec the key doesn't name must be sound: its own tests notice."""
    out = [f"today's checks reported: {p}" for p in now]
    for spec, cut in seen["cuts"].items():
        for style in (cut if isinstance(cut, dict) else STYLES[:1]):
            want = entry["own_tests"].get(spec, "notice")
            want = want if isinstance(want, str) else want[style]
            got = own_tests(seen, spec, style)
            if got != want:
                out.append(f"cut {spec} ({style}): its tests {got!r}, the key says {want!r}")
    for c in entry.get("one_function", []):
        got = seen["one function"][f"{c['function']} {c['spec']}"]
        if got != c["tests"]:
            out.append(f"cut only {c['function']}: {c['spec']}'s tests {got!r}, the key says {c['tests']!r}")
    for c in entry.get("elsewhere", []):
        cut = seen["cuts"][c["cut"]][c["style"]]
        if cut.get(c["spec"], "ok") != c["outcome"]:
            out.append(f"cut {c['cut']} ({c['style']}): {c['spec']} was {cut.get(c['spec'], 'ok')}, the key says {c['outcome']}")
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--print", action="store_true", dest="show")
    a.add_argument("--only", action="append")
    a = a.parse_args()
    answers = json.loads((HERE / "answer-key.json").read_text())
    key = answers["scenarios"]
    wrong = 0
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        for project in build.build(t / "built", a.only):
            seen, now = observe(project, t, key[project.name].get("one_function", ())), today(project)
            if a.show:
                print(project.name, json.dumps({**seen, "today": now}, indent=1))
                continue
            entry = key[project.name]
            bad = disagreements(seen, now, entry)
            if project.name == "s04":
                breaks = answers["parts"]["breaks"]
                bad += parts_nobody_notices(project, t, breaks) + [
                    f"{s} has no part to break" for s in seen["cuts"] if s not in {b[0] for b in breaks}]
            wrong += bool(bad)
            print(f"{project.name}  {'DOES NOT HOLD' if bad else 'holds'}  {entry['kind']}: {entry['planted']}")
            for b in bad:
                print("     ", b)
    sys.exit(bool(wrong))
