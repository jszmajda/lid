#!/usr/bin/env python3
"""Rule 7 (no notes) under the narrow M5 reading, re-coded on all 52 forks.

Reads the code map (coding-key/codes.json), the pre-registered hand codes (hand-codes.json, m5 only),
the 18-fork check (coding/m5-recode/m5-narrow.json) and the 52-fork re-code
(coding/m5-recode-all/m5-narrow-part-{a,b}.json). Reads only the m5 and borderline booleans.
Rule 7 as pre-registered: revised in at most 1 fork per change -> takes; 3 or more on either -> doesn't.
"""
import json, re
from collections import Counter

codes = json.load(open("coding-key/codes.json"))            # fork -> code
hand = json.load(open("hand-codes.json"))                    # fork -> codes
check18 = json.load(open("coding/m5-recode/m5-narrow.json"))  # code -> {m5, borderline}
all52 = {}
for part in ("a", "b"):
    all52.update(json.load(open("coding/m5-recode-all/m5-narrow-part-%s.json" % part)))
assert set(all52) == set(codes.values()), "re-code does not cover exactly the 52 codes"

def cell(fork):
    m = re.match(r"x5-(released|revised)-(none|doc)-c(16|17)-r\d+$", fork)
    return m.group(1), "c" + m.group(3)

def counts(m5_of):
    c = Counter()
    for fork in codes:
        if m5_of(fork):
            c[cell(fork)] += 1
    return c

n = Counter(cell(f) for f in codes)
pre = counts(lambda f: bool(hand[f]["m5"]))
narrow = counts(lambda f: bool(all52[codes[f]]["m5"]))
border = counts(lambda f: bool(all52[codes[f]]["borderline"]) and bool(all52[codes[f]]["m5"]))

def verdict(c):
    r16, r17 = c[("revised", "c16")], c[("revised", "c17")]
    if r16 <= 1 and r17 <= 1:
        return "takes"
    if r16 >= 3 or r17 >= 3:
        return "doesn't take"
    return "between (2 on a change)"

print("M5 true, by arm and change (of n forks)")
print("%-24s %-14s %-14s %-14s %-14s" % ("", "revised c16", "revised c17", "released c16", "released c17"))
for name, c in (("pre-registered codes", pre), ("narrow, all 52", narrow), ("  of which borderline", border)):
    print("%-24s %-14s %-14s %-14s %-14s" % (name, *("%d/%d" % (c[k], n[k]) for k in
          (("revised", "c16"), ("revised", "c17"), ("released", "c16"), ("released", "c17")))))
print("rule 7, pre-registered codes:", verdict(pre))
print("rule 7, narrow reading on all 52:", verdict(narrow))
both = [c for c in check18 if c in all52]
agree = sum(bool(check18[c]["m5"]) == bool(all52[c]["m5"]) for c in both)
print("agreement with the 18-fork check on its codes: %d of %d" % (agree, len(both)))
moved = Counter((bool(hand[f]["m5"]), bool(all52[codes[f]]["m5"])) for f in codes)
print("pre-registered -> narrow: true->true %d, true->false %d, false->true %d, false->false %d"
      % (moved[(True, True)], moved[(True, False)], moved[(False, True)], moved[(False, False)]))
