# Arrow: bidirectional-differential

The first `lid-experimental` experiment — audits EARS↔code coherence by spawning two parallel fresh `claude -p` sessions per spec (A-direction reconstructs code from EARS; B-direction reconstructs EARS from stripped code) and classifies the drift between their outputs and the real artifacts.

## Status

**AUDITED** — last audited 2026-06-07 (git SHA `65a143750760`); bootstrapped 2026-04-25. All 25 EXP-BIDIFF specs `[x]`.

## References

### HLD
- `docs/high-level-design.md` § Key Design Decisions / Experimental features as a separate plugin (governs all experiments under `lid-experimental`)

### LLD
- `docs/intent/lid-experimental/bidirectional-differential/bidirectional-differential-design.md` (sub-LLD)
- `docs/intent/lid-experimental/lid-experimental-design.md` § Active Experiments / bidirectional-differential (parent container's pointer); § Overlay Artifacts (the layout the audit records follow)

### EARS
- `docs/intent/lid-experimental/bidirectional-differential/bidirectional-differential-specs.md` (25 specs, prefix `EXP-BIDIFF-*`)

### Tests / Evals
- `plugins/lid-experimental/skills/bidirectional-differential/evals/evals.json` (5 fixtures: `bd-coherent-bounded-matrix`, `bidirectional-drift-missing-subdecision`, `b-only-drift-unstated-invariant`, `settled-possible-bug-starts-at-tests`, `a-only-drift-advisory-vs-lld-stated-choice`; no run recorded in `tested_with`)
- `plugins/lid-experimental/skills/bidirectional-differential-workspace/iteration-1/` — workspace runs against the first three eval fixtures (untracked)

### Code (skill prompt and references)
- `plugins/lid-experimental/skills/bidirectional-differential/SKILL.md`
- `plugins/lid-experimental/skills/bidirectional-differential/references/` — `audit-protocol.md` (full six-step protocol; includes stripping rules and split-result mechanics referenced from individual specs), `classification-codes.md`, `scoping-conversation.md`, `audit-report-template.md`
- `plugins/lid-experimental/commands/differential-audit.md` — the `/differential-audit` alias, a command file under a name no skill uses

### Reserved output namespace
- `docs/arrows/_experiments/bidirectional-differential/{segment-name}/{EARS-ID}.md` — per-EARS audit records produced by `/differential-audit` runs. Currently unpopulated in this repo.

## Architecture

**Purpose:** Detect EARS↔code drift that formal/structural engines (type systems, CodeQL, test-witness, LemmaScript) cannot see — operational-halo drift, decomposition gaps, missing sub-decisions, unstated invariants. Two-direction blind reconstruction: A-direction generates code from EARS only; B-direction reconstructs EARS from stripped code only. Within-direction variance plus between-direction alignment yields one of six classification codes (`BD-COHERENT`, `A-ONLY-DRIFT`, `B-ONLY-DRIFT`, `BIDIRECTIONAL-DRIFT`, `INCONSISTENT-BLIND`, `UNANNOTATABLE`).

**Key Components:**
1. Scoping conversation — natural-language → arrow → EARS mapping; cost-estimate confirmation before spawning subprocesses.
2. Six-step audit protocol — input resolution, identifier stripping, parallel `claude -p` spawns (N runs per direction, default 3), classification, per-EARS audit-record write.
3. Reserved output subtree — `docs/arrows/_experiments/bidirectional-differential/`, which the overlay reserves for experiments and its audit leaves alone (`arrow-maintenance` § *Experiment-produced Artifacts*, SCALE-MAINT-046), laid out as `lid-experimental` § *Overlay Artifacts* states.

## Spec Coverage

| Category | Spec range | Implemented | Active gap | Deferred |
|---|---|---|---|---|
| All BIDIFF | EXP-BIDIFF-001..026 (no -004) | 25 | 0 | 0 |

**Summary:** 25 of 25 specs implemented, including EXP-BIDIFF-023 to 026: A-runs are compared with the code by behavior, an approach counting only where a design doc speaks to it; a finding's Action names the first layer its repair changes, an `A-ONLY-DRIFT` result is advisory only when the design docs say nothing about any choice the A-runs diverge on and nothing a reader would expect pinned depends on it (and is then left as is, with a reason), and the summary marks the findings the design docs settle; command mode offers to carry their repair as one `linked-intent-dev` change, and ambient mode hands them to the change in progress, which repairs them before it completes.

## Key Findings

1. **Hard precondition.** Invoking `/differential-audit` with no overlay aborts with the prescribed message (EXP-BIDIFF-005, EXP-BIDIFF-019) and spawns no `claude -p` sessions.
2. **Output namespace unused.** `docs/arrows/_experiments/bidirectional-differential/` does not yet exist in this repo. The first real audit run creates it.
3. **Reliance.** The `## Relies on` section declares reliance on the `arrow-maintenance` sub-HLD's overlay decisions (the index, the arrow docs, and their format), citing the specs that carry them out in `maintenance` (SCALE-MAINT-002, 011, 027, 045) and `map-codebase` (SCALE-MAP-013, 016, 042); on `maintenance` (command mode creates a missing overlay), `update-lid` (the LID-ready state the abort sends the user to), and `core` (where EARS and `@spec` annotations live, the Phase 6 entry point, settled versus open findings, and the repair offered as one change), each unpinned since the segment's only checks are model-graded evals; and on Claude Code's print mode and Anthropic's API prices, owners outside the repository. The `lid-experimental` sub-HLD declares, for its experiments, reliance on the overlay's reservation of `_experiments/` (SCALE-MAINT-046), and the HLD binds `project-structure`'s repository conventions to every node. So `blockedBy` holds `core`, `maintenance`, `map-codebase`, `project-structure`, and `update-lid`. The tour's topic on the differential relies on this segment, so these edges close cycles through `tour`; the edges core → tour, map-codebase → tour, update-lid → tour, and project-structure → tour, left out of the lists, break them.
4. **No skill-creator eval verification yet.** The five fixtures in `evals/evals.json` have no run in `tested_with`; the workspace runs in `bidirectional-differential-workspace/iteration-1/` are from the implementation landing.

## Work Required

### Nice to Have
1. Run the eval suite (`plugins/lid-experimental/skills/bidirectional-differential/evals/evals.json`) to validate that the five fixtures classify as expected against the current SKILL.md.
