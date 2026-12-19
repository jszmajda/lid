# Arrow: review-depth

Experimental declared review depth — the user declares, in their own prose, the phase depth they personally review; consolidated reviews below the declared phase depth, write-at-detection fork log. Opt-in via the `lid-experimental` plugin; core per-phase stops remain the default.

## Status

**MAPPED** — sampled 2026-07-05, not yet audited. All 13 EXP-DEPTH specs `[x]` (pure-prose experiment skill; dogfooding verification).

## References

- **Design**: `docs/intent/lid-experimental/review-depth/review-depth-design.md`
- **EARS**: `docs/intent/lid-experimental/review-depth/review-depth-specs.md` (13 specs, prefix `EXP-DEPTH`)
- **Artifact**: `plugins/lid-experimental/skills/review-depth/SKILL.md`
- **Working state**: `docs/arrows/_experiments/review-depth/` (fork logs; reserved namespace, audit-excluded, laid out as `docs/intent/lid-experimental/lid-experimental-design.md` § Overlay Artifacts states)
- **Related decisions**: `docs/decisions/inspection-instrument-selection.md` (the no-configuration stance the user-authored declaration preserves)

## Spec Coverage

| Spec | Status | Verified by |
|---|---|---|
| EXP-DEPTH-001 … -013 | `[x]` | SKILL.md body coverage; dogfooding (pure-prose experiment, no eval harness) |

## Notes

The fail-open rule and the consolidated stops rely on the core workflow's cascade and checkpoint decisions (`## Relies on`: `core` § Cascade discipline, § Decisions other nodes rely on, § Workflow checkpoints; LID-CORE-005, 028, 029, 125), so `blockedBy` holds `core`. The fork logs sit in the overlay's `_experiments/` subtree, whose reservation the `lid-experimental` sub-HLD relies on for its experiments (`arrow-maintenance` § Experiment-produced Artifacts; SCALE-MAINT-046, carried out by `maintenance`), and the HLD binds `project-structure`'s repository conventions to every node, so `blockedBy` also holds `maintenance` and `project-structure`.

Promotion bar and retirement criteria live in the LLD (§ Promotion and retirement). The fork taxonomy is expected to accrete from real fork logs during dogfooding; the boundary review's grouping vocabulary forms from those, not from pre-design.
