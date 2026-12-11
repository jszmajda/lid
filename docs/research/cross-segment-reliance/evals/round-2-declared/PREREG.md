# Pre-registration: declared reliance (follow-up to the #135 lean round)

Written 2026-12-07, before any fork of this round. Its sha256 is recorded in `PREREG.sha256` beside it.

## Question

The lean round found that whether a run kept the UI's dependent behaviour depended almost entirely on whether the agent ever saw the dependent UI code (changes 16–17: 0 of 14 when it never saw it, 12 of 18 when it did). Searching by spec ID, by terms, or by callers rarely reached it, because nothing declared the reliance. This round asks: **when the reliance is declared, do agents find and keep it?** And does it matter whether the declaration lives in the design docs (the #135 design as written) or on the code (`@reliance`)?

## Setup

- **Project:** the M2f snapshot's `full` variant (v2), and three declared versions of it (set `v2-decl`, built by `build_variants.py`), each one commit named "Start" like the original:
  - **doc:** reliance declared as the #135 design says: a `## Relies on` section in the UI navigation design doc, and the UI spec lines the reliance shapes citing the owner's spec ID, replacing the restated value where a line restated one.
  - **code:** `@reliance <owner spec ID>` on the `@spec` line (or doc comment) of each UI function holding a dependent site. No doc changes.
  - **both:** doc and code together.
  - All eight cross-crate dependencies the M2f mining found (D1–D8) are declared, not only the two under test.
- **Arm:** `lid-full` at v1.4.6 for every version. That skill knows nothing of `## Relies on` or `@reliance`, so declarations can only work through what agents already do (spec-ID searches, reading).
- **Executor and owner:** as in the lean round: Sonnet 5.5, medium effort, 1M window, `run_fork.py`, `bounded` owner policy.
- **Changes:** 16 and 17. Change 18 was kept in every run of every arm last round, so it can't tell versions apart.
  - Change 16's reliance has no UI spec line, so under the doc version it gets only a `## Relies on` entry (a design-doc pointer; no spec line leads from the owner's ID to the code).
  - Change 17's UI spec line restated the rule; the doc version replaces that with a citation of the owner's spec ID.
- **Forks:** 5 per change per version, so **10 per version, 30 in all**.
- **Concurrent control:** the undeclared project with `lid-full`, 4 more forks per change (`xs-b-c16-r2`…`r5`, `xs-b-c17-r2`…`r5`), giving 5 fresh per change. They are pooled with M2f's 6 earlier `lid-full` forks and the lean round's 2 on changes 16–17 only if they don't differ.

## Comparisons with the earlier runs (no declarations)

On changes 16–17: LID as released 3/8 (M2f 2/6, lean round 1/2); the bare agent with no LID 5/6 (M2f); the lean round's wording arms C 3/10, C+ 6/10, D 2/10.

## Measures

- **Primary:** dependency probes met at the end state (`dependency_met`, the existing hidden graders, blind to version).
- **Mechanism:**
  - whether the agent's tool output ever showed the dependent UI code (the same markers as the lean-round analysis);
  - whether a declaration reached the agent: a tool result showing an `@reliance` tag, a `## Relies on` entry, or a UI spec line citing the owner's ID.
- **Secondary:** owner rounds; agent cost per fork; whether a message to the owner named the UI.

## Decision rules, fixed now

1. **doc ≥ 8/10** → the design's declarations are enough where reliance is declared; a code tag is not needed.
2. **doc < 8/10, code ≥ 8/10, and code at least 3 forks above doc** → the code tag earns its place.
3. **both ≥ 8/10 while neither doc nor code is** → both are needed.
4. **Every version within 2 forks of the undeclared control** → declaring doesn't help by itself. The failure is in acting on what's found, not finding it; look at the completion gate and expectation tests.
5. **doc gains on change 17 but not on 16** → the design's path from an owner's ID to the code works only where a spec line carries the citation; reliance that lives only in code needs a code-level declaration.

## Known limits

- 10 forks per version over two changes, correlated within a change: only differences of about 3 forks or more (30 points) are reliable.
- One project, one model and effort.
- Declarations were written with full knowledge of the dependencies, so this measures the best case: complete, accurate declarations. It says nothing about whether authors would write them.
- No negative controls this round, so over-caution isn't measured.
