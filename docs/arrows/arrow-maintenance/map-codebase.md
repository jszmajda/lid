# Arrow: map-codebase (arrow-maintenance plugin)

The `/map-codebase` brownfield-bootstrap skill — five-phase sweep (sweep → lens selection → slicing → reconciliation → artifact generation) with mandatory STOPs, ending in the terminal `/update-lid` + flesh-out prompt. A leaf under the `arrow-maintenance` sub-HLD.

## Status

**MAPPED** — bootstrapped from existing LID docs 2026-04-25 (git SHA `b64c439`); not yet audited. 49 of 50 SCALE-MAP specs `[x]`; SCALE-MAP-020 `[D]`, superseded by SCALE-MAP-031.

## References

### Sub-HLD
- `docs/intent/arrow-maintenance/arrow-maintenance-design.md` — the overlay schema and arrow-doc format the bootstrap output conforms to.

### LLD
- `docs/intent/arrow-maintenance/map-codebase/map-codebase-design.md`

### EARS
- `docs/intent/arrow-maintenance/map-codebase/map-codebase-specs.md` (50 specs, prefix `SCALE-MAP-*`)

### Tests / Evals
- `plugins/arrow-maintenance/skills/map-codebase/evals/evals.json` — 9 fixtures: brownfield small codebase, partial-LID dispatch, redirect on a fully LID project without an overlay, the tour offer (with `ONB-TOUR-*` assertions), inferred `## Relies on` entries in skeleton LLDs (SCALE-MAP-038–041), lens then slicing after the sweep, index entries with the HLD and flesh-out prompt, the first arrow doc then stop, and a Lite project left unmapped (SCALE-MAP-048)
- `plugins/arrow-maintenance/skills/map-codebase-workspace/iteration-1/` — `skill-creator` iteration outputs (untracked)

### Code
- `plugins/arrow-maintenance/skills/map-codebase/SKILL.md` + `references/` (`brownfield-bootstrap.md`, `subagent-sweep-prompt.md`, `reconciliation-template.md`, `skeleton-hld-template.md`) — user-invoked only (`disable-model-invocation: true`); no command file

## Spec Coverage

| Category (spec-file section) | Implemented | Active gap | Deferred |
|---|---|---|---|
| Invocation (001–004, 024, 034–037, 043, 048) | 11 | 0 | 0 |
| Cross-Cutting: Five Critical Rules (028) | 1 | 0 | 0 |
| Phase 1 — Sweep (Reconnaissance) (005–007, 025, 026, 032, 033) | 7 | 0 | 0 |
| Phase 2 — Seam Identification: Lens Selection (008, 044) | 2 | 0 | 0 |
| Phase 3 — Seam Identification: Slicing Granularity (023) | 1 | 0 | 0 |
| Phase 4 — User Reconciliation (009–012) | 4 | 0 | 0 |
| Phase 5 — Artifact Generation (013–019, 027, 029, 030, 038–042, 045–047, 049) | 19 | 0 | 0 |
| Phase 6 — Terminal Verification & Flesh-out Prompt (021, 022, 031, 050) | 4 | 0 | 0 |
| Superseded (020) | 0 | 0 | 1 |
| **Total** | **49** | **0** | **1** |

## Key Findings

1. **Reliance cycle with `tour`.** `map-codebase` shows the tour offer as the tour states it (`## Relies on`: `tour` § Offering the tour), and the tour explains `/map-codebase`. The edge map-codebase → tour is left out of `blockedBy` in `index.yaml`; the cycle is open for the user to resolve.
2. **Two evals each miss one assertion on Sonnet.** In the run on record, a dependency on another segment's internals got a `## Relies on` entry as well as its Open Question (eval 4), and the closing prompt didn't send the user on to the `linked-intent-dev` workflow (eval 6).

## Work Required

### Should Fix
1. Find out whether the misses in evals 4 and 6 repeat, and fix the skill text if they do.
