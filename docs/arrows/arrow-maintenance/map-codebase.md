# Arrow: map-codebase (arrow-maintenance plugin)

The `/map-codebase` brownfield-bootstrap skill — five-phase sweep (sweep → lens selection → slicing → reconciliation → artifact generation) with mandatory STOPs, ending in the terminal `/update-lid` + flesh-out prompt. A leaf under the `arrow-maintenance` sub-HLD.

## Status

**MAPPED** — bootstrapped from existing LID docs 2026-04-25 (git SHA `b64c439`); not yet audited. 41 of 42 SCALE-MAP specs `[x]`; SCALE-MAP-020 `[D]`, superseded by SCALE-MAP-031.

## References

### Sub-HLD
- `docs/intent/arrow-maintenance/arrow-maintenance-design.md` — the overlay schema and arrow-doc format the bootstrap output conforms to.

### LLD
- `docs/intent/arrow-maintenance/map-codebase/map-codebase-design.md`

### EARS
- `docs/intent/arrow-maintenance/map-codebase/map-codebase-specs.md` (42 specs, prefix `SCALE-MAP-*`)

### Tests / Evals
- `plugins/arrow-maintenance/skills/map-codebase/evals/evals.json` — 8 fixtures: brownfield small codebase, partial-LID dispatch, redirect on a fully LID project without an overlay, the tour offer (with `ONB-TOUR-*` assertions), inferred `## Relies on` entries in skeleton LLDs (SCALE-MAP-038–041), lens then slicing after the sweep, index entries with the HLD and flesh-out prompt, and the first arrow doc then stop
- `plugins/arrow-maintenance/skills/map-codebase-workspace/iteration-1/` — `skill-creator` iteration outputs (untracked)

### Code
- `plugins/arrow-maintenance/skills/map-codebase/SKILL.md` + `references/` (`brownfield-bootstrap.md`, `subagent-sweep-prompt.md`, `reconciliation-template.md`, `skeleton-hld-template.md`) — user-invoked only (`disable-model-invocation: true`); no command file

## Spec Coverage

| Spec range | Implemented | Active gap | Deferred |
|---|---|---|---|
| SCALE-MAP-001..037 | 36 | 0 | 1 (020, superseded by 031) |
| SCALE-MAP-038..041 (inferred `## Relies on` entries in skeleton LLDs) | 4 | 0 | 0 |
| SCALE-MAP-042 (arrow docs in the overlay's format) | 1 | 0 | 0 |
| **Total** | **41** | **0** | **1** |

## Key Findings

1. **Reliance cycle with `tour`.** `map-codebase` shows the tour offer as the tour states it (`## Relies on`: `tour` § Offering the tour), and the tour explains `/map-codebase`. The edge map-codebase → tour is left out of `blockedBy` in `index.yaml`; the cycle is open for the user to resolve.
2. **The eval suite has no `tested_with` list.** `project-structure`'s eval-suite conventions, which the HLD binds to every suite, ask for one, empty until a run is on record (PROJ-STRUCT-097).

## Work Required

### Should Fix
1. Add the suite's top-level `tested_with` list (PROJ-STRUCT-097).
