"""Build the `xseg-cascade` arm branch in runs/xseg/lid-arms: LID v1.4.6 with the cross-segment pause replaced by
"cascade follows reliance" (the LID author, 2026-12-07): when a change alters intent others rely on, every dependent is part of
the change and adjusts without the owner ruling; questions only when how to adjust is unclear, raised at the early
stops; an inconsistency the change itself creates is never left as a note. The pause stays for non-reliance crossings.

    python3 build_arm.py <lid-arms repo>
"""
import hashlib
import subprocess
import sys
from pathlib import Path

repo = Path(sys.argv[1])
S = "plugins/linked-intent-dev/skills/linked-intent-dev/SKILL.md"

EDITS = [  # (exact old text, new text); each old text occurs exactly once in v1.4.6
    ("Enforces cascade discipline within arrow segments and pauses across segment boundaries.",
     "Enforces cascade discipline: a change carries through to everything that relies on it, across segment boundaries too."),
    ("- Interactions between this LLD's specs and a sibling segment's specs (who owns what state?).\n",
     "- Interactions between this LLD's specs and a sibling segment's specs (who owns what state?).\n"
     "- Dependents of what this change alters: everything that relies on the changed intent (see *Cascade follows "
     "reliance*), each with how it adjusts. Where how a dependent should adjust isn't clear, it is a question for this stop.\n"),
    ("4. No spec file references a deleted spec ID.\n",
     "4. No spec file references a deleted spec ID.\n"
     "5. Every dependent listed at the Phase 2 stop or in the Phase 4 edge audit has been adjusted, or the user ruled on how it adjusts.\n"),
    ("**Across segment boundaries, pause.** A change whose effect crosses into another LLD's territory is flagged; ask "
     "before propagating into the adjacent segment. Real LLDs are uneven; aggressive cross-boundary cascade propagates "
     "incoherence from under-specified regions into well-specified ones.",
     "**Cascade follows reliance, across segments too.** When a change alters intent that other parts of the project "
     "rely on, every dependent is part of the change. Find them while drafting the LLD (Phase 2), and look past the "
     "segment boundary: design docs whose `## Relies on` section names the changed intent, spec lines that cite a "
     "changed spec ID, code tagged `@reliance <ID>` with a changed ID (the tag sits beside `@spec` on code that relies "
     "on another segment's spec), and code anywhere that reads the state or values the change alters, declared or not. "
     "Say where you looked. List each dependent with how it adjusts to stay true to what it relies on, at the Phase 2 "
     "stop and in the Phase 4 edge audit, then carry the cascade through its docs, specs, tests, and code without asking "
     "again. Bring a question to the user only when how a dependent should adjust isn't clear, and raise it at those "
     "stops, not after the code.\n\n"
     "**Across segment boundaries, pause for anything that isn't reliance.** A change that would push a new decision, "
     "term, or obligation into another segment's own intent (changing what that segment is for, not keeping one of its "
     "dependents in step) is flagged; ask before propagating it. Real LLDs are uneven; that kind of cross-boundary "
     "cascade propagates incoherence from under-specified regions into well-specified ones."),
    ("When you notice, surface it; do not auto-repair.",
     "When you notice, surface it; do not auto-repair. An inconsistency your own change creates is not one of these: it "
     "is part of the change. Fix it, or, if how to fix it isn't clear, ask before calling the change done; never leave "
     "it as a note in your report."),
]


def git(*a, **kw):
    return subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True, text=True, **kw).stdout


back = git("rev-parse", "--abbrev-ref", "HEAD").strip()
assert not git("status", "--porcelain").strip(), "arms repo has uncommitted changes"
git("checkout", "-q", "-B", "xseg-cascade", "v1.4.6")
try:
    p = repo / S
    s = p.read_text(encoding="utf-8")
    for old, new in EDITS:
        assert s.count(old) == 1, (old[:60], s.count(old))
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    git("commit", "-q", "-am", "eval arm xseg-cascade")
    print("xseg-cascade", git("rev-parse", "HEAD").strip(), "SKILL.md sha256", hashlib.sha256(s.encode()).hexdigest())
finally:
    git("checkout", "-q", back)
