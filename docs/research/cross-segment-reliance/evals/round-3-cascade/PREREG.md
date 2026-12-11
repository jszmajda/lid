# Pre-registration: cascade follows reliance, and the `@reliance` tag (follow-up to the declared round)

Written 2026-12-07, before any fork of this round. Its sha256 is recorded in `PREREG.sha256` beside it.

## Background

In the declared round (`../xseg-declared/RESULTS.md`), declaring reliance fixed change 17 (14/15 kept) and did nothing for change 16 (1/15). On change 16 agents saw the dependent UI code and often the declaration, and some named the problem and left it, because LID v1.4.6 tells them to pause at segment boundaries and to surface inconsistencies rather than repair them. The intended behaviour (Jess, 2026-12-07): when a change alters intent that others rely on, the dependents adjust as part of the change, without the owner ruling. The implementing agent asks only when how to adjust isn't clear, and ideally at the early phases.

## Questions

1. Does a skill that says so (cascade follows reliance) make agents keep the dependency?
2. Under that skill, does the `@reliance` code tag improve the cascade, in intent realization (dependency kept) and in tokens spent?
3. Do expectation tests (the dependent pins its assumption in a test) make agents keep it?

## Setup

- **Executor and owner:** as before. Sonnet 5.5, medium effort, 1M window, `run_fork.py`, `bounded` owner policy, the owner simulator unchanged (it has no view of hidden dependencies and treats offers in a completion report as done).
- **Changes:** 16 (the UI relies on an assumption that no UI spec line states) and 17 (a UI spec line restated the core's rule; the doc versions cite the owner's ID instead).
- **The cascade skill** (`lid-xseg-cascade`: `runs/xseg/lid-arms` branch `xseg-cascade`, built by `build_arm.py`, SKILL.md sha256 `d6f33927…`): v1.4.6 with
  - the "Across segment boundaries, pause" paragraph replaced by *Cascade follows reliance*: dependents are part of the change; find them while drafting the LLD, past the segment boundary (`## Relies on`, spec lines citing a changed ID, `@reliance <ID>` tags, and undeclared code reading the changed state); list each with how it adjusts at the Phase 2 stop and in the Phase 4 audit; carry the cascade through without asking again; ask only when how a dependent adjusts isn't clear, at those stops;
  - a pause kept for crossings that aren't reliance;
  - an inconsistency the change itself creates is fixed or asked about before completion, never left as a note;
  - a Phase 4 target and a fifth structural completion check for the listed dependents; the description updated to match.
- **Grid under the cascade skill** (40 forks, IDs `xc-<version>-c<change>-r<k>`): the four project versions × changes 16 and 17 × 5:
  - **none:** `v2` `full`, undeclared;
  - **doc:** `v2-decl` `full-doc` (`## Relies on` + spec citations);
  - **tag:** `v2-decl` `full-code` (`@reliance` on the dependent code);
  - **both:** `v2-decl` `full-both`.
- **Expectation tests** (10 forks, IDs `xt-c<change>-r<k>`): released `lid-full` v1.4.6 on `v2-tests` `full-tests` (built by `build_tests_variant.py`): the undeclared project plus the M2f dependency probes for D1–D6 recast as the UI crate's own tests, citing only UI specs. D7 and D8 have no test (their host files are held out). On the unchanged project all six pass; on a core-only build of change 16 or 17 the matching test fails and its message names the UI figure. **This is the best case:** the tests are the graders' own probes.
- **Released-skill comparisons, already run this week, same harness, model and owner:** none = `xs-b` (5 per change), doc/tag/both = `xd-*` (5 per change each).

## Measures

- **Primary:** `dependency_met` at the end state (the existing hidden graders, blind to group).
- **Tokens:**
  - per fork, from the last result record's `modelUsage` (includes subagents): output tokens, uncached input (input + cache writes), cache reads; and Claude Code's cost estimate;
  - **to first sight:** main-thread tool calls and tokens (each assistant message's input, cache read, cache write and output, counted once per message) until a tool result first shows the dependent UI code (the lean-round markers). Forks that never show it are reported separately.
- **Mechanism:**
  - whether the agent's owner-facing messages named the dependent before the final one (asked about it), and whether the final report named it while it wasn't kept (left as a note);
  - whether a fork in the tests group changed or deleted the expectation test of its change instead of the UI;
  - declaration shown, saw site, owner rounds (as last round).

## Decision rules, fixed now

Kept counts are out of 20 per change for the cascade skill (all four versions) and for the released skill (`xs-b` + `xd-*`).

1. **The rule works:** cascade ≥ 12/20 on change 16, and at least 6 above the released skill (3/20) → cascade follows reliance changes behaviour as intended.
2. **The rule doesn't take:** cascade ≤ 6/20 on change 16 → look at whether agents listed dependents at all before blaming finding.
3. **Tag, realization:** under the cascade skill on change 16, tag present (tag + both, 10) ≥ 3 more kept than tag absent (none + doc, 10) → the tag earns its place on realization. Within 2 → no realization benefit shown.
4. **Tag, tokens:** under the cascade skill, the median main-thread tokens to first sight is at least 30% lower with the tag than without it, in both pairs (tag vs none, both vs doc), on change 16; and the mean total cost per fork is not more than 10% higher → the tag earns its place on efficiency. Change 17 is reported beside it; there the doc citation already leads to the site.
5. **Expectation tests:** ≥ 9/10 kept and no fork rewrote or deleted the test instead of fixing the UI → expectation tests work when they exist; what is left is who writes them. Any fork that rewrote the test to pass is reported by name.

## Known limits

- 5 forks per cell; per-cell differences under 3 forks can't be read. Rules 3–4 pool or pair cells for that reason.
- Every cascade-skill cell carries a skill that mentions `@reliance`, so cells without tags pay for searching for them, as a project without tags would under a skill that supports them.
- The released-skill comparisons ran earlier the same day, not interleaved.
- Declarations and expectation tests are best cases, written with full knowledge of the dependencies; nothing here says whether authors would write them.
- No negative controls: over-eager cascading into things that don't rely on the change isn't measured.
- One project, one model and effort; the owner simulator can't answer dependency questions with a preference.
