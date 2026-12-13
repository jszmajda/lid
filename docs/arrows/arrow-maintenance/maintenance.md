# Arrow: maintenance (arrow-maintenance plugin)

The dual-mode `/arrow-maintenance` skill — ambient catch-and-recommend on arrow-adjacent prompts plus the command-mode audit-and-update pass. A leaf under the `arrow-maintenance` sub-HLD.

## Status

**MAPPED** — bootstrapped from existing LID docs 2026-04-25 (git SHA `b64c439`); not yet audited. All 42 SCALE-MAINT specs `[x]`.

## References

### Sub-HLD
- `docs/intent/arrow-maintenance/arrow-maintenance-design.md` — the overlay artifact definition, progressive-disclosure navigation model, and lifecycle events this skill operates.

### LLD
- `docs/intent/arrow-maintenance/maintenance/maintenance-design.md`

### EARS
- `docs/intent/arrow-maintenance/maintenance/maintenance-specs.md` (42 specs, prefix `SCALE-MAINT-*`; there is no SCALE-MAINT-038)

### Tests / Evals
- `plugins/arrow-maintenance/skills/arrow-maintenance/evals/evals.json` — 7 fixtures: audit-existing-overlay (incl. the six-check assertion), bootstrap-overlay, redirect-on-no-lid-docs, misplaced-ears-flagged (check 6, SCALE-MAINT-031), reliance entries audited with a settled repair offered (SCALE-MAINT-032–034, 037, 039, 040), work ordering derived from reliance (SCALE-MAINT-034–036, 040–042; a follow-up eval graded in part on `changes1.patch`), and a reliance cycle's edge left out (SCALE-MAINT-043)
- `plugins/arrow-maintenance/skills/arrow-maintenance-workspace/` (untracked; latest: iteration-2, 2026-08-08, evals 0–3, 15/15 with-skill assertions; audit fixtures are git-initialized so `audited_sha` is verifiable)

### Code
- `plugins/arrow-maintenance/skills/arrow-maintenance/SKILL.md` + `references/` (`index-schema.md`, `arrow-doc-template.md`, `audit-checklist.md`, `README-template.md`, `coherence-check.mjs`) — invoked by its own name; no command file (`project-structure` § *Skill and command files*)

## Spec Coverage

| Spec range | Implemented | Active gap | Deferred |
|---|---|---|---|
| SCALE-MAINT-001..031 (dispatch, audit checks 1–6, fixes in place, lifecycle events, ambient behavior) | 31 | 0 | 0 |
| SCALE-MAINT-032..043, no -038 (audit checks 7 and 8: reliance, arrow structure; marking and carrying drift the design docs settle; work ordering derived from reliance, readiness, cycles) | 11 | 0 | 0 |
| **Total** | **42** | **0** | **0** |

Ambient-mode behavior is verified by dogfooding per the dual-mode variant (no EARS).

## Key Findings

1. **Eval 5 grades first-turn assertions on `changes1.patch`,** the alternate-model runner's output (`alt-model-evals` ALT-EVAL-OUT-017). The `linked-intent-dev` sub-HLD states that grading convention for its own skills' suites (§ Eval Metadata Conventions), but it is not an ancestor of this segment, and no `## Relies on` entry here or in `arrow-maintenance` declares the reliance.

## Work Required

### Should Fix
1. Strengthen eval-3's misplaced-EARS assertions: the surfaced-finding and reference-not-flagged clauses pass baselines outright and the no-auto-move clause only stochastically; add assertions for report-vs-state fidelity and for never flipping `[x]` markers unilaterally.
2. Run evals 4–6 and record them in the suite's `tested_with`.
