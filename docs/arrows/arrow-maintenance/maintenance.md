# Arrow: maintenance (arrow-maintenance plugin)

The dual-mode `/arrow-maintenance` skill — ambient catch-and-recommend on arrow-adjacent prompts plus the command-mode audit-and-update pass. A leaf under the `arrow-maintenance` sub-HLD.

## Status

**MAPPED** — bootstrapped from existing LID docs 2026-04-25 (git SHA `b64c439`); not yet audited. All 50 SCALE-MAINT specs `[x]`.

## References

### Sub-HLD
- `docs/intent/arrow-maintenance/arrow-maintenance-design.md` — the overlay artifact definition, progressive-disclosure navigation model, and lifecycle events this skill operates.

### LLD
- `docs/intent/arrow-maintenance/maintenance/maintenance-design.md`

### EARS
- `docs/intent/arrow-maintenance/maintenance/maintenance-specs.md` (50 specs, prefix `SCALE-MAINT-*`; there is no SCALE-MAINT-038)

### Tests / Evals
- `plugins/arrow-maintenance/skills/arrow-maintenance/evals/evals.json` — 12 fixtures: audit-existing-overlay (incl. the assertion that the report names every check, clean ones too), bootstrap-overlay, redirect-on-no-lid-docs, misplaced-ears-flagged (check 6, SCALE-MAINT-031), reliance entries audited with a settled repair offered (SCALE-MAINT-032–034, 037, 039, 040), work ordering derived from reliance (SCALE-MAINT-034–036, 040–042; a follow-up eval graded in part on `changes1.patch`), a reliance cycle's edge left out (SCALE-MAINT-043), an entry relying on a grouping node's decision taking its edges from the leaf specs it cites (SCALE-MAINT-036, 044), the coverage check asking for tests, never eval assertions, in a project with no eval suites (SCALE-MAINT-005), a rule an ancestor states pinned by a test naming it in each node it binds, the stating node's unpinned entry raising no finding (SCALE-MAINT-033), a Lite project audited without an overlay (SCALE-MAINT-047, 048, 050, 051), and a segment renamed across every reference to it (SCALE-MAINT-017, 028, 030)
- `plugins/arrow-maintenance/skills/arrow-maintenance-workspace/` (untracked; latest: iteration-2, 2026-08-08, evals 0–3, 15/15 with-skill assertions; audit fixtures are git-initialized so `audited_sha` is verifiable)

### Code
- `plugins/arrow-maintenance/skills/arrow-maintenance/SKILL.md` + `references/` (`index-schema.md`, `arrow-doc-template.md`, `audit-checklist.md`, `lifecycle-events.md`, `README-template.md`, `coherence-check.mjs`) — invoked by its own name; no command file (`project-structure` § *Skill and command files*)

## Spec Coverage

| Category (spec-file section) | Implemented | Active gap | Deferred |
|---|---|---|---|
| Invocation Dispatch (001–003, 047) | 4 | 0 | 0 |
| Audit Checks (004–010, 032–037, 039–044, 046, 048–050) | 23 | 0 | 0 |
| Fix and Update (011–014) | 4 | 0 | 0 |
| `unmapped.docs` Cleanup (015, 016) | 2 | 0 | 0 |
| Lifecycle Events (017, 018, 028–031) | 6 | 0 | 0 |
| Derived Views (019, 020, 045) | 3 | 0 | 0 |
| Report Output (021, 022) | 2 | 0 | 0 |
| Authority and Timestamps (023, 024, 051) | 3 | 0 | 0 |
| Coherence-Script Delegation (025, 026) | 2 | 0 | 0 |
| Index.yaml Integrity during Overlay Bootstrap (027) | 1 | 0 | 0 |
| **Total** | **50** | **0** | **0** |

Ambient-mode behavior is verified by dogfooding per the dual-mode variant (no EARS).

## Key Findings

1. **Work ordering.** `blockedBy` holds `core` (the reliance rules the audit checks, `@spec` placement) and `project-structure` (the spec-file headers the reference-coherence audit reads, the eval-suite conventions the coverage audit reads inside LID's own repository, and the repository conventions the HLD binds to every node). Eval 5 grades first-turn assertions on `changes1.patch` under those eval-suite conventions (PROJ-STRUCT-095), which take the patch from the alternate-model runner, so the HLD's rule declares that reliance. `blocks` holds `bidirectional-differential` and `tour`, which rely on the overlay this skill creates and audits, and `review-depth`, whose fork logs sit in the `_experiments/` subtree the audit leaves alone (SCALE-MAINT-046), reliance the `lid-experimental` sub-HLD declares for its experiments.

## Work Required

### Should Fix
1. Strengthen eval-3's misplaced-EARS assertions: the surfaced-finding and reference-not-flagged clauses pass baselines outright and the no-auto-move clause only stochastically; add assertions for report-vs-state fidelity and for never flipping `[x]` markers unilaterally.
