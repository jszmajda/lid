# Arrow: linked-intent-dev / update-lid

The behavioral `update-lid` skill (invokable as `/update-lid`) — bootstraps a project into a LID-ready state and idempotently reconciles drift, mode changes, and version-walks on later runs. A leaf under the `LID` sub-HLD.

## Status

**AUDITED** — last audited 2026-06-07 (git SHA `65a143750760`). All 77 specs `[x]`.

## References

### HLD
- `docs/high-level-design.md` § Architecture / Plugins (linked-intent-dev plugin); § Versioning; § Key Design Decisions / *Repository conventions every node follows* (content in `project-structure`)

### LLD
- `docs/intent/linked-intent-dev/update-lid/update-lid-design.md` — this segment's leaf LLD.
- `docs/intent/linked-intent-dev/linked-intent-dev-design.md` — parent `LID` sub-HLD for plugin-level concerns (plugin structure, mode detection, spec ID format, capability flags).

### EARS
- `docs/intent/linked-intent-dev/update-lid/update-lid-specs.md` (77 specs, prefix `LID-UPDATE-*`)
- `plugins/linked-intent-dev/skills/update-lid/references/workflow-doc.md` (shipped vendoring asset, release-assembled)

### Tests / Evals
- `plugins/linked-intent-dev/skills/update-lid/evals/evals.json` — 29 fixtures; 3 and 24 cover fixing a malformed `## LID` block directly (LID-UPDATE-004, -060); 8–13 cover workflow-doc vendoring (LID-UPDATE-048–053: no offer at bootstrap, user-requested vendoring, a preserved decline, version-walk re-sync, modified-doc surfacing, Aider bridge); 14–20 the version walk (037, 042, 054, 055, 057); 21–23 the newcomer tour offer (058, 059, with `ONB-TOUR-*` assertions); 25 a project whose LID directives have no `## LID` block and no recorded version, walked from the start (004, 038–040, 060); 26 the question about what the project is for before a mode is proposed (062–064); 27 setup in Lite on request (009, 062, 064, 065, 074); 28 the move from Lite to Full (068–073)
- `plugins/linked-intent-dev/skills/update-lid-workspace/` (skill-creator iteration outputs, untracked; iteration-4, 2026-08-08, 52/52 with-skill assertions, new-fixture baseline 63%; the 1.4.0 roster ran 11 configurations on the fixtures unchanged since, and fixtures 2, 6 and 8-10, revised afterward for on-demand vendoring, were piloted on claude-sonnet-5-5; from 2026-10-17 to 2026-11-20 fifteen more configurations ran fixtures 0–13 as they stood before 5, 9, and 11 were revised)

### Code (skill prompt and references)
- `plugins/linked-intent-dev/skills/update-lid/SKILL.md` + `references/agents-md-template.md`

No command stub — the skill is directly invokable as `/update-lid` per Claude Code's skills model.

## Architecture

**Purpose:** Put a project into a LID-ready state and keep it there. Owns the state-dispatch table (bootstrap / append-directives / add-LID-block / version-walk / reconcile / mode-transition), setting up Lite and the move from Lite to Full, `## LID` block management (`- Mode:` / `- Version:` / `- Upkeep:`), detection signals, version-walk against the CHANGELOG's `Migration` sections, arrow-maintenance coordination, and show-what-changed verification.

## Spec Coverage

| Category (spec-file section) | Implemented | Active gap | Deferred |
|---|---|---|---|
| Invocation (001) | 1 | 0 | 0 |
| State Dispatch (002–006, 058–061) | 9 | 0 | 0 |
| Instruction-File Anchor (045, 046) | 2 | 0 | 0 |
| Mode Interaction (007–010) | 4 | 0 | 0 |
| Mode Transitions (011–014, 075) | 5 | 0 | 0 |
| Lite Mode (063–073, 076, 077) | 13 | 0 | 0 |
| Upkeep Record (074) | 1 | 0 | 0 |
| Directory Structure (015–017, 035, 062) | 5 | 0 | 0 |
| Legacy Artifact Handling (018, 019) | 2 | 0 | 0 |
| Idempotency (020, 021) | 2 | 0 | 0 |
| Detection Signals (022–024) | 3 | 0 | 0 |
| Arrow-Maintenance Coordination (025, 026) | 2 | 0 | 0 |
| Memory→Intent Directive (047) | 1 | 0 | 0 |
| Workflow-Doc Vendoring (048–053) | 6 | 0 | 0 |
| Verification / Show-What-Changed (027–029) | 3 | 0 | 0 |
| Scope Declaration (Scoped mode) (030–034) | 5 | 0 | 0 |
| Version Walk (036–044, 054–057) | 13 | 0 | 0 |
| **Total** | **77** | **0** | **0** |

**Summary:** All 77 specs implemented. Setup asks what the project is for before it proposes a mode (`062`, `063`), and says what Lite gives up before it is chosen (`064`). The version walk fires only on major.minor lag (`LID-UPDATE-037`, `039`); a project newer than the installed plugin, patch included, gets a suggestion to update the LID plugins and no changes (`054`); a malformed `- Version:` is read for what parses and walked (`055`); reconcile-conventions records the installed version when it applies an update (`057`); and the skill is model-invocable (`056`). On a project with no LID directives the skill makes the newcomer tour offer as `tour-offer.md` states it, unless a calling skill passed the mode (`058`, `059`).

## Key Findings

1. **`@spec` annotations live in the spec header, not the skill prompt (LID-on-LID inversion).** `docs/intent/linked-intent-dev/update-lid/update-lid-specs.md` carries the `**Implementing artifacts**:` header `project-structure` § Spec-file headers states (PROJ-STRUCT-090, 091); the `SKILL.md` body stays clean.
2. **Reliance cycle with `tour`.** `update-lid` shows the tour offer as the tour states it (`## Relies on`: `tour` § Offering the tour), and the tour explains `/update-lid`. The edge update-lid → tour is left out of `blockedBy` in `index.yaml`; the cycle is open for the user to resolve.

## Work Required

No must-fix items. Future work cascades from HLD-level changes when they land.
