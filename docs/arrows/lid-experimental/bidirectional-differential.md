# Arrow: bidirectional-differential

The first `lid-experimental` experiment — audits EARS↔code coherence by spawning two parallel fresh `claude -p` sessions per spec (A-direction reconstructs code from EARS; B-direction reconstructs EARS from stripped code) and classifies the drift between their outputs and the real artifacts.

## Status

**AUDITED** — last audited 2026-06-07 (git SHA `65a143750760`); bootstrapped 2026-04-25. All 23 EXP-BIDIFF specs `[x]`.

## References

### HLD
- `docs/high-level-design.md` § Key Design Decisions / Experimental features as a separate plugin (governs all experiments under `lid-experimental`)

### LLD
- `docs/intent/lid-experimental/bidirectional-differential/bidirectional-differential-design.md` (sub-LLD)
- `docs/intent/lid-experimental/lid-experimental-design.md` § Active Experiments / bidirectional-differential (parent container's pointer)

### EARS
- `docs/intent/lid-experimental/bidirectional-differential/bidirectional-differential-specs.md` (23 specs, prefix `EXP-BIDIFF-*`)

### Tests / Evals
- `plugins/lid-experimental/skills/bidirectional-differential/evals/evals.json` (4 fixtures: `bd-coherent-bounded-matrix`, `bidirectional-drift-missing-subdecision`, `b-only-drift-unstated-invariant`, `settled-possible-bug-starts-at-tests`; no run recorded in `tested_with`)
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
3. Reserved output subtree — `docs/arrows/_experiments/bidirectional-differential/` (sanctioned namespace per `arrow-maintenance` LLD § *Experiment-produced artifacts*).

## Spec Coverage

| Category | Spec range | Implemented | Active gap | Deferred |
|---|---|---|---|---|
| All BIDIFF | EXP-BIDIFF-001..024 (no -004) | 23 | 0 | 0 |

**Summary:** 23 of 23 specs implemented, including EXP-BIDIFF-023 and 024: a finding's Action names the first layer its repair changes, and the summary marks the findings the design docs settle; command mode offers to carry their repair as one `linked-intent-dev` change, and ambient mode hands them to the change in progress, which repairs them before it completes.

## Key Findings

1. **Hard precondition.** Invoking `/differential-audit` with no overlay aborts with the prescribed message (EXP-BIDIFF-005, EXP-BIDIFF-019) and spawns no `claude -p` sessions.
2. **Output namespace unused.** `docs/arrows/_experiments/bidirectional-differential/` does not yet exist in this repo. The first real audit run creates it.
3. **Reliance.** The `## Relies on` section declares reliance on the `arrow-maintenance` sub-HLD (the overlay's index, arrow docs, and reserved `_experiments/` subtree), `maintenance` (command mode creates a missing overlay), `update-lid` (the LID-ready state the abort sends the user to), and `core` (where EARS and `@spec` annotations live, the Phase 6 entry point, settled versus open findings, and the repair offered as one change), each unpinned since the segment's only checks are model-graded evals; and on Claude Code's print mode and Anthropic's API prices, owners outside the repository. So `blockedBy` holds `arrow-maintenance`, `core`, `maintenance`, and `update-lid`. Its `linked-intent-dev` edge is one no declared reliance implies (the entries name that sub-HLD's children), kept until the user answers. The tour's topic on the differential relies on this segment, so the reliance on `core`, `maintenance`, and `update-lid` closes cycles through `tour`; the edges core → tour and update-lid → tour, left out of the lists, break them.
4. **No skill-creator eval verification yet.** The four fixtures in `evals/evals.json` have no run on record; the workspace runs in `bidirectional-differential-workspace/iteration-1/` are from the implementation landing.

## Work Required

### Nice to Have
1. Run the eval suite (`plugins/lid-experimental/skills/bidirectional-differential/evals/evals.json`) to validate that the four fixtures classify as expected against the current SKILL.md.
