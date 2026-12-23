#!/usr/bin/env python3
"""Can breaking code, with no model, tell whether `@spec` tags and tests are right?

    bisect_code.py            every scenario, with what was found
    bisect_code.py --only s03

It changes each function one small piece at a time, runs all the tests after each change, and notes which
specs' tests notice. That gives a map from code to specs that nobody had to write down. It then compares
the map with the tags. No model is involved, and it never reads answer-key.json: score.py does that.

What it can say:

    no tagged code     an [x] spec has no tag anywhere in the code
    untraced           a function has no tag, and no test notices any change to it
    missing tag        a function has no tag, and these specs' tests notice changes to it
    tag not borne out  a function is tagged with a spec whose tests notice no change to it
    unnoticed          a change to a tagged function, or to something it calls, that no test notices
    inconclusive       the spec's tests fail, or are flaky, before anything is changed
"""

import argparse
import ast
import copy
import json
import shutil
import tempfile
import time
from pathlib import Path

import build
import facts

EMPTY = {"int": "0", "str": '""', "bool": "False", "date": "date(1970, 1, 1)", "List[str]": "[]", "List[Loan]": "[]"}
SWAPS = {ast.Gt: [ast.GtE], ast.GtE: [ast.Gt], ast.Lt: [ast.LtE], ast.LtE: [ast.Lt], ast.Eq: [ast.GtE, ast.LtE],
         ast.NotEq: [ast.Eq], ast.In: [ast.NotIn], ast.NotIn: [ast.In]}


def changes(fn):
    """Every small change to one function, as (what changed, the changed function)."""
    def edit(find, make, what):
        for i, _ in enumerate(n for n in ast.walk(fn) if find(n)):
            new = copy.deepcopy(fn)
            node = [n for n in ast.walk(new) if find(n)][i]
            for label in make(node) or []:
                line = getattr(node, "lineno", None) or node.target.lineno
                yield f"line {line}: {what} {label}".replace(":  ", ": "), new
                new = copy.deepcopy(fn)
                node = [n for n in ast.walk(new) if find(n)][i]

    returns = ast.unparse(fn.returns) if fn.returns else None
    if returns in EMPTY:
        new = copy.deepcopy(fn)
        new.body = ast.parse(f"return {EMPTY[returns]}").body
        yield "whole function returns an empty value", new
    blocks = [(n, f) for n in ast.walk(fn) for f in ("body", "orelse") if isinstance(getattr(n, f, None), list)]
    for b, (node, name) in enumerate(blocks):
        for i, st in enumerate(getattr(node, name)):
            if isinstance(st, ast.Return):
                continue
            new = copy.deepcopy(fn)
            n2, f2 = [(n, f) for n in ast.walk(new) for f in ("body", "orelse") if isinstance(getattr(n, f, None), list)][b]
            getattr(n2, f2)[i] = ast.Pass()
            yield f"line {st.lineno}: remove '{ast.unparse(st).splitlines()[0][:50]}'", new

    def number(n):
        n.value += 1
        yield "raise a number by one"

    def compare(which):
        def make(n):
            ops = SWAPS.get(type(n.ops[0]), [])
            if which < len(ops):
                n.ops[0] = ops[which]()
                yield f"comparison becomes {ops[which].__name__}"
        return make

    def unwrap(n):
        n.func, n.args, n.keywords = ast.Name("_same", ast.Load()), [n.func.value], []
        yield "skip a method call"

    def limit(n):
        for a in n.args:
            n.func, n.args = ast.Name("_same", ast.Load()), [a]
            yield "drop a limit"
            return

    def sign(n):
        n.op = ast.Sub() if isinstance(n.op, ast.Add) else ast.Add()
        yield "swap plus and minus"

    def filters(n):
        n.ifs = []
        yield "drop a filter"

    def all_or_nothing(n):
        g = n.generators[0]
        any_match = ast.parse(f"any({ast.unparse(g.ifs[0])} for {ast.unparse(g.target)} in {ast.unparse(g.iter)})", mode="eval").body
        g.ifs = [any_match]
        yield "a filter decides once for the whole list, not for each item"

    yield from edit(lambda n: isinstance(n, ast.Constant) and type(n.value) is int, number, "")
    for which in range(2):
        yield from edit(lambda n: isinstance(n, ast.Compare), compare(which), "")
    yield from edit(lambda n: isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and not n.args and not n.keywords
                    and n.func.attr in ("title", "strip", "lower", "upper"), unwrap, "")
    yield from edit(lambda n: isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("min", "max")
                    and len(n.args) == 2, lambda n: (n.args.reverse(), limit(n))[1], "")
    yield from edit(lambda n: isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub)), sign, "")
    yield from edit(lambda n: isinstance(n, ast.comprehension) and n.ifs, filters, "")
    yield from edit(lambda n: isinstance(n, (ast.ListComp, ast.GeneratorExp)) and len(n.generators) == 1 and len(n.generators[0].ifs) == 1,
                    all_or_nothing, "")


def broken_for_one_caller(fn, helpers):
    """Break something this function calls, but only for this function. Its own tests should notice that too."""
    called = {n.func.id for n in ast.walk(fn) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
    for name in sorted(called & set(helpers)):
        path, helper = helpers[name]
        for what, broken in changes(helper):
            new, broken = copy.deepcopy(fn), copy.deepcopy(broken)
            broken.name, broken.decorator_list = f"_broken_{name}", []
            for n in ast.walk(new):
                if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == name:
                    n.func.id = broken.name
            module = str(path.with_suffix("")).replace("/", ".")
            yield f"{name}, for this caller only: {what}", new, (
                f"\n\nimport {module} as _owner\n_scope = dict(vars(_owner), _same=_same)\n"
                f"exec({ast.unparse(ast.fix_missing_locations(broken))!r}, _scope)\n{broken.name} = _scope[{broken.name!r}]\n")


def fingerprint(project):
    t0 = time.time()
    before = [facts.python_tests(project) for _ in range(6)]
    runs = 6
    shaky = sorted(s for s in before[0] if any(b[s] != "ok" for b in before))
    found = [{"spec": s, "as": "inconclusive"} for s in shaky]
    specs = {s for f in project.rglob("*-specs.md") for s in facts.re.findall(r"^- \[x\] \*\*([A-Z]+-\d{3})\*\*", f.read_text(), facts.re.M)}
    tagged = set()
    helpers = {fn.name: (path.relative_to(project), fn) for path in sorted((project / "toolshed").glob("*.py"))
               for fn, _ in facts.functions(path) if fn.col_offset == 0}
    for path in sorted((project / "toolshed").glob("*.py")):
        source = path.read_text()
        for fn, ids in facts.functions(path):
            tagged |= ids
            where = f"{path.relative_to(project)}: {fn.name}"
            noticed, quiet = {}, []
            for what, new, extra in [(w, n, "") for w, n in changes(fn)] + list(broken_for_one_caller(fn, helpers)):
                if ast.dump(new) == ast.dump(fn):
                    raise SystemExit(f"{where}: '{what}' changed nothing")
                lines = source.split("\n")
                body = "\n".join(" " * fn.col_offset + l for l in ast.unparse(ast.fix_missing_locations(new)).split("\n"))
                lines[fn.lineno - 1:fn.end_lineno] = [body]
                path.write_text("\n".join(lines) + "\n\ndef _same(x):\n    return x\n" + extra)
                after = facts.python_tests(project)
                runs += 1
                if after is None:
                    continue
                hit = {s: o for s, o in after.items() if o != "ok" and s not in shaky}
                for s, o in hit.items():
                    noticed.setdefault(s, set()).add(o)
                if ids and not hit and not ids <= set(shaky):
                    quiet.append(what)
            path.write_text(source)
            by_assertion = sorted(s for s, o in noticed.items() if "FAIL" in o)
            if not ids:
                found.append({"code": where, "as": "missing tag", "specs": by_assertion} if noticed else {"code": where, "as": "untraced"})
            for s in sorted(ids - set(noticed) - set(shaky)):
                found.append({"spec": s, "code": where, "as": "tag not borne out"})
            for what in quiet:
                found.append({"code": where, "specs": sorted(ids), "as": "unnoticed", "change": what})
    found += [{"spec": s, "as": "no tagged code"} for s in sorted(specs - tagged)]
    return {"runs": runs, "seconds": round(time.time() - t0, 1), "found": found}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--only", action="append")
    a.add_argument("--json")
    a = a.parse_args()
    out = {}
    with tempfile.TemporaryDirectory() as t:
        for project in build.build(Path(t) / "built", a.only):
            if (project / "Cargo.toml").exists():
                continue
            out[project.name] = r = fingerprint(project)
            print(f"{project.name}  {r['runs']} test runs, {r['seconds']}s")
            for f in r["found"]:
                print("    ", json.dumps(f))
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1))
