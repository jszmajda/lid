#!/usr/bin/env python3
"""List the parts of each spec that a test should cover, from its wording alone. No model.

    ears_parts.py SPECS.md [SPECS.md ...] [--only ID,ID] [--json OUT]

EARS gives a requirement a shape (when, while, if, where, shall), and ordinary words give away the rest: each, only, up
to, never, numbers and lists. Each cue becomes one part, with the way to break it. The script doesn't know what a spec
means. It can miss a part with no cue, and list one that doesn't matter.
"""

import argparse
import json
import re

CUES = [  # (name, pattern, how to break it); patterns see text with `code`, "quotes" and (asides) handled below
    ("when", r"\b(?:when|whenever|on|after|before|upon)\b(?=[^.;]*\bshall\b)", "do it without the trigger, or ignore the trigger"),
    ("while", r"\b(?:while|during|until)\b", "keep doing it outside that state"),
    ("if", r"\b(?:if|unless)\b", "ignore the condition"),
    ("where", r"\bwhere\b(?=[^.;]*\bshall\b)", "do it whether or not the feature is there"),
    ("shall not", r"\b(?:shall not|shall never|never|must not|no longer|rather than|without)\b", "do the forbidden thing"),
    ("shall", r"\bshall\b(?! not| never)", "skip it, or get it slightly wrong"),
    ("each", r"\b(?:each|every|all|any|both)\b", "do it for the first only, or leave one out"),
    ("only", r"\b(?:only|solely|exactly|exclud\w+|except)\b", "do it for the others too"),
    ("limit", r"\b(?:up to|at most|at least|no more than|no fewer than|within|bounded|cap(?:ped)?|maximum|minimum)\b|[≤≥<>]=?", "drop the limit, or move it by one"),
    ("number", r"(?<![\w.-])\$?\d[\d,.]*%?(?![\w-])", "change the number"),
    ("order", r"\b(?:ascending|descending|order(?:ed)?|sorted|first|then|last|latest|earliest|stacked)\b", "change the order"),
]
SPEC = re.compile(r"\s*[-*] `?\[(.)\]`? \**`?([A-Z][A-Z0-9-]*-\d{3})`?\**:?\s*(.*)")


def parts(text):
    plain = re.sub(r"\*\*|\*", "", text)
    plain = re.sub(r"[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-\d{3}", "SPECID", plain)  # a cited spec isn't a number
    out = []
    for name, pattern, how in CUES:
        for m in re.finditer(pattern, plain, re.I):
            a, b = max(0, m.start() - 45), min(len(plain), m.end() + 75)
            out.append({"at": m.start(), "cue": name, "word": m.group(0), "near": plain[a:b].strip(), "break": how})
    for m in re.finditer(r"((?:[^,;:.()]{2,50}, ){1,8}(?:and|or) [^,;:.()]{2,50})|((?<=[(:])[^()]*?\w/\w[^()]*)", plain):
        items = [i.strip() for i in re.split(r", (?:and |or )?|/| and | or ", m.group(0)) if i.strip()]
        out.append({"at": m.start(), "cue": "list", "word": f"{len(items)} items", "near": m.group(0).strip()[:160], "break": "leave one item out"})
    return sorted(out, key=lambda p: p["at"])


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("files", nargs="+")
    a.add_argument("--only")
    a.add_argument("--json")
    a = a.parse_args()
    want, out = set(a.only.split(",")) if a.only else None, {}
    for f in a.files:
        for line in open(f):
            m = SPEC.match(line)
            if m and m[1] == "x" and (want is None or m[2] in want):
                out[m[2]] = {"text": m[3], "parts": parts(m[3])}
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1, ensure_ascii=False)
    for k, v in sorted(out.items()):
        print(f"{k}: {len(v['parts'])} parts: " + ", ".join(f"{p['cue']} '{p['word']}'" for p in v["parts"]))
    n = [len(v["parts"]) for v in out.values()]
    print(f"{len(out)} specs, {sum(n)} parts, {sum(not x for x in n)} specs with none")
