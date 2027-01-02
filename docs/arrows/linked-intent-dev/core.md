# Arrow: linked-intent-dev / core (workflow skill)

The pure-prose `linked-intent-dev` workflow skill (invokable as `/linked-intent-dev`) — the mandatory core that draws out what the person means, walks every change through the six phases, stopping for review unless the person works without the stops, and carries each change into everything that relies on it. A leaf under the `LID` sub-HLD.

## Status

**AUDITED** — last audited 2026-06-07 (git SHA `65a143750760`). The workflow skill's behaviors are captured as `LID-CORE-*` specs against the `SKILL.md` artifact and its references. The skill is verified mainly by dogfooding; a scenario-eval suite covers the moments with a checkable output, and the coverage audit applies only to the specs those evals cite.

## References

### HLD
- `docs/high-level-design.md` § Architecture / Plugins (linked-intent-dev plugin); § Methodology; § Key Design Decisions / The arrow for LID itself, *Repository conventions every node follows* (content in `project-structure`)

### LLD
- `docs/intent/linked-intent-dev/core/core-design.md` — this segment's leaf LLD.
- `docs/intent/linked-intent-dev/linked-intent-dev-design.md` — parent `LID` sub-HLD for plugin-level concerns (plugin structure, mode detection, spec ID format, capability flags).

### EARS
- `docs/intent/linked-intent-dev/core/core-specs.md` (276 specs, prefix `LID-CORE-*`)

### Tests / Evals
- `plugins/linked-intent-dev/skills/linked-intent-dev/evals/evals.json` — 62 scenario evals: the decision-doc offer (0–3; LID-CORE-007, 011, 045, 071, 072, 074), the newcomer tour offer (4–7; LID-CORE-088, 089, 092, 093, with `ONB-TOUR-*` assertions), reliance and cascade (8–14; LID-CORE-005, 021, 023, 028, 030, 033, 050, 097, 098, 100–103, 105–113, 115–118, 120, 122, 123, 125, 126, 128, 130, 134, 140, 141, 143–145), and the completion's semantic check over the whole changed segment, which holds the change for a spec that goes beyond its design doc (15; LID-CORE-025, 129, 140); capture scenarios, some with something left out and some with nothing missing (18–34, 39, 40, 43–51), a flagged judgment raised where it comes up (35), stops turned off in the person's words (36), a component confirmed in a word (37), a Lite project that has outgrown its file (38), a Lite project whose instruction file has lost its mode (41), a new Lite project described only as a list of features (42), a worked example shown before approval (52), which lines of a design earn a spec (53), when upkeep is suggested and when it isn't (54–57), a changed design reviewed as a whole: an HLD with the designs beneath it, a leaf, and a Lite file (58–60), and an inspector's findings checked before the person sees them (61). The rest of the pure-prose skill is verified by dogfooding (the LID repo runs on this skill).

### Code (skill prompt and references)
- `plugins/linked-intent-dev/skills/linked-intent-dev/SKILL.md` + `references/` (one file for each phase, `phase-1-hld.md` to `phase-6-code.md`; `drawing-out-intent.md`, `lite-mode.md`, `working-without-stops.md`, `inspection.md`, `handing-work.md`, `design-reader.md`; `ears-syntax.md`, `lld-templates.md`, `hld-template.md`, `decision-doc-template.md`, `relies-on.md`, `capability-flags.md`)
- The skill's tour files (`tour-offer.md`, `tour.md`, `tour-topics.md`) belong to the `tour` segment.

No command stub — the skill is directly invokable as `/linked-intent-dev` per Claude Code's skills model.

## Architecture

**Purpose:** Translate the HLD's arrow-of-intent methodology into the workflow guidance users interact with on every change. Owns mode-aware triggering, drawing out what the person means and sorting the agent's own choices, requests that contradict the docs or don't fit the rest of the system, holding a change to the tenets, approval for moving or deleting data, the six-phase workflow (HLD → LLD → EARS → intent-narrowing edge audit → tests-first → code) with its stops and the work without them, Lite mode, upkeep suggestions, coherence pre-flight and verification, cascade discipline (free within a segment and into the nodes that rely on a change, paused for other crossings), declared and pinned reliance between nodes, the placement rule, bug-fix-walks-the-arrow, and user-override handling.

## Spec Coverage

| Category (spec-file section) | Implemented | Active gap | Deferred |
|---|---|---|---|
| Triggering (001–004, 147) | 5 | 0 | 0 |
| Phase Governance (005–007, 047–052, 057–066, 075–087, 089–093, 142, 148–150, 234, 238, 269, 275–277) | 47 | 0 | 0 |
| Drawing Out Intent (151–184, 236, 240, 241, 244, 247, 249, 250, 256–259, 262–264) | 48 | 0 | 0 |
| Moving, Overwriting, or Deleting Data (185–188) | 4 | 0 | 0 |
| New Intent That Conflicts With What Is Written (189–199, 237, 242, 243, 253, 254) | 16 | 0 | 0 |
| Holding a Change to the Tenets (200–206, 235) | 8 | 0 | 0 |
| Phase 1 — HLD Check (008–012, 039, 041, 045, 046, 071–074, 088, 139, 207, 208) | 17 | 0 | 0 |
| Phase 2 — LLD Check or Draft (013–016, 040, 042–044, 067–070, 094, 265, 266, 270–272, 274) | 19 | 0 | 0 |
| Phase 3 — EARS Spec Draft or Update (017–019, 056, 146, 267) | 6 | 0 | 0 |
| Phase 4 — Intent-Narrowing Edge Audit (020, 053–055, 095, 261) | 6 | 0 | 0 |
| Phase 5 — Tests First (021) | 1 | 0 | 0 |
| Phase 6 — Code and Coherence Verification (022–025, 209, 210, 268, 273) | 8 | 0 | 0 |
| Working Without Review Stops (215–218, 220, 221, 245, 246, 248, 251, 252) | 11 | 0 | 0 |
| Lite Mode (211–214, 219, 222–226, 260) | 11 | 0 | 0 |
| Suggesting Upkeep (227–232, 239) | 7 | 0 | 0 |
| Cascade Discipline (026–035, 096, 140, 255) | 13 | 0 | 0 |
| Decisions Other Nodes Rely On (097–138, 141, 143–145) | 46 | 0 | 0 |
| Bug Fixes and Overrides (036, 037) | 2 | 0 | 0 |
| Brownfield LLD Content (038) | 1 | 0 | 0 |
| **Total** | **276** | **0** | **0** |

**Summary:** 276 of 276 specs `[x]`. `SKILL.md` holds the rules an agent may need at any moment; each phase's own instructions are in a file it opens on entering that phase, and `references/relies-on.md` carries the reliance rules. The `[x]` marker is artifact coverage.

## Key Findings

1. **`@spec` annotations live in the spec header, not the skill prompt (LID-on-LID inversion).** Embedding `@spec` IDs in `SKILL.md` prose would bend runtime behavior; `docs/intent/linked-intent-dev/core/core-specs.md` carries the artifact pointer in its header instead, as `project-structure` § Spec-file headers states (PROJ-STRUCT-090, 091). An audit looking for `@spec` annotations in this skill's prompt will correctly find none.
2. **Scenario evals cover only the checkable moments.** The coverage audit applies to the behavioral leaves (`LID-UPDATE`, `LID-COACH`) and to the core specs a scenario eval cites; the rest of `LID-CORE` stays outside it.
3. **Reliance cycle with `tour`.** Core shows the tour offer as the tour states it (`## Relies on`: `tour` § Offering the tour, § Notes during the first change), and the tour explains the workflow (`tour` relies on `core`). The edge core → tour is left out of `blockedBy` in `index.yaml` so both segments can become ready; the cycle is open for the user to resolve.

## Work Required

None.
