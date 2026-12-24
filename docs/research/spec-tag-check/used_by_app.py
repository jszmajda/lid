#!/usr/bin/env python3
"""Ask the compiler which functions of a Rust project the program itself never uses. No model.

    used_by_app.py --work COPY --out unused.json

It marks every function as deprecated, compiles everything except the tests, reads from the compiler's warnings who uses
what, and follows the uses from main. A function that implements a trait counts as used, because the compiler doesn't
say who calls it. For each unused function it lists the specs named in the comments directly above it.
"""

import argparse
import collections
import json
import re
import subprocess
from pathlib import Path

import rust_items

ID = re.compile(r"\b[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-\d{3}\b")


def named_above(F, it):
    lines, i, ids = F["t"].split("\n"), rust_items.line(F, it["linestart"]) - 1, set()
    while i > 0 and re.match(r"\s*(//|#\[|\*|/\*)", lines[i - 1]):
        i -= 1
        ids |= set(ID.findall(lines[i]))
    return sorted(ids)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--work", type=Path, required=True)
    a.add_argument("--out", type=Path, required=True)
    a = a.parse_args()
    files, functions = rust_items.load(str(a.work))
    fn, marks = [], collections.defaultdict(list)
    for i, (f, F, it) in enumerate(functions):
        around = [x for x in F["its"] if x["kind"] in ("impl", "trait") and x["body"] and x["body"][0] < it["start"] < x["body"][1]]
        trait = bool(around and around[-1]["kind"] == "impl" and " for " in (around[-1]["name"] or ""))
        fn.append({"file": f, "name": it["name"], "from": rust_items.line(F, it["linestart"]), "to": rust_items.line(F, it["end"]),
                   "root": trait or it["name"] == "main", "specs": named_above(F, it)})
        if not trait:
            marks[f].append((it["linestart"], i))
    try:
        for f, L in marks.items():
            t = files[f]["t"]
            for at, i in sorted(L, reverse=True):
                t = t[:at] + f'#[deprecated(note = "FN{i}Z")] ' + t[at:]
            Path(a.work, f).write_text(t)
        p = subprocess.run(["cargo", "check", "--workspace", "--lib", "--bins", "--locked", "--offline", "--message-format=json",
                            "--config", 'build.rustflags=["--cap-lints","warn"]'], cwd=a.work, capture_output=True, text=True)
    finally:
        for f in marks:
            Path(a.work, f).write_text(files[f]["t"])
    uses, errors = collections.defaultdict(set), 0
    for l in p.stdout.splitlines():
        try:
            m = json.loads(l).get("message")
        except ValueError:
            continue
        if not isinstance(m, dict):
            continue
        errors += m["level"] == "error"
        k = re.search(r"FN(\d+)Z", m["message"])
        for s in m["spans"] if k else []:
            here = [i for i, x in enumerate(fn) if x["file"] == s["file_name"] and x["from"] <= s["line_start"] <= x["to"]]
            if s["is_primary"] and here:
                uses[min(here, key=lambda i: fn[i]["to"] - fn[i]["from"])].add(int(k[1]))
    if errors or p.returncode:
        raise SystemExit(f"it didn't compile with the marks in: {errors} errors")
    seen, todo = set(), [i for i, x in enumerate(fn) if x["root"]]
    while todo:
        i = todo.pop()
        if i not in seen:
            seen.add(i)
            todo += uses[i]
    unused = [{k: x[k] for k in ("file", "name", "from", "specs")} for i, x in enumerate(fn) if i not in seen]
    a.out.write_text(json.dumps(unused, indent=1))
    print(f"{len(fn)} functions; the program never uses {len(unused)}, {sum(bool(x['specs']) for x in unused)} of them with a spec named above")
