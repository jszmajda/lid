# Arrow: linked-intent-dev / core (workflow skill)

The pure-prose `linked-intent-dev` workflow skill (invokable as `/linked-intent-dev`) — the mandatory core that walks every change through the six-phase arrow with mandatory stops, and enforces cascade discipline. A leaf under the `LID` sub-HLD.

## Status

**AUDITED** — last audited 2026-06-07 (git SHA `65a143750760`). The workflow skill's behaviors are captured as `LID-CORE-*` specs against the `SKILL.md` artifact and its references. The skill is verified mainly by dogfooding; a scenario-eval suite covers the moments with a checkable output, and the coverage audit applies only to the specs those evals cite.

## References

### HLD
- `docs/high-level-design.md` § Architecture / Plugins (linked-intent-dev plugin); § Methodology; § Key Design Decisions / The arrow for LID itself, *Repository conventions every node follows* (content in `project-structure`)

### LLD
- `docs/intent/linked-intent-dev/core/core-design.md` — this segment's leaf LLD.
- `docs/intent/linked-intent-dev/linked-intent-dev-design.md` — parent `LID` sub-HLD for plugin-level concerns (plugin structure, mode detection, spec ID format, capability flags).

### EARS
- `docs/intent/linked-intent-dev/core/core-specs.md` (156 specs, prefix `LID-CORE-*`)

### Tests / Evals
- `plugins/linked-intent-dev/skills/linked-intent-dev/evals/evals.json` — 16 scenario evals: the decision-doc offer (0–3; LID-CORE-007, 011, 045, 071, 072, 074), the newcomer tour offer (4–7; LID-CORE-088, 089, 092, 093, with `ONB-TOUR-*` assertions), reliance and cascade (8–14; LID-CORE-005, 021, 023, 028, 030, 033, 050, 097, 098, 100–103, 105–113, 115–118, 120, 122, 123, 125, 126, 128, 130, 134, 140, 141, 143–145), and the completion's semantic check over the whole changed segment, which holds the change for a spec that goes beyond its design doc (15; LID-CORE-025, 129, 140). The rest of the pure-prose skill is verified by dogfooding (the LID repo runs on this skill).

### Code (skill prompt and references)
- `plugins/linked-intent-dev/skills/linked-intent-dev/SKILL.md` + `references/` (`ears-syntax.md`, `lld-templates.md`, `hld-template.md`, `decision-doc-template.md`, `relies-on.md`, `one-file-form.md`, `capability-flags.md`)
- The skill's tour files (`tour-offer.md`, `tour.md`, `tour-topics.md`) belong to the `tour` segment.

No command stub — the skill is directly invokable as `/linked-intent-dev` per Claude Code's skills model.

## Architecture

**Purpose:** Translate the HLD's arrow-of-intent methodology into the workflow guidance users interact with on every change. Owns mode-aware triggering, the six-phase workflow (HLD → LLD → EARS → intent-narrowing edge audit → tests-first → code) with mandatory stops, coherence pre-flight and verification, cascade discipline (free within a segment and into the nodes that rely on a change, paused for other crossings), declared and pinned reliance between nodes, the placement rule, bug-fix-walks-the-arrow, and user-override handling.

## Spec Coverage

| Category (spec-file section) | Implemented | Active gap | Deferred |
|---|---|---|---|
| Triggering (LID-CORE-001..004, 147) | 5 | 0 | 0 |
| Phase Governance (005–007, 047–052, 057–066, 075–087, 089–093, 142, 148, 149) | 40 | 0 | 0 |
| Phase 1 — HLD Check (008–012, 039, 041, 045, 046, 071–074, 088, 139) | 15 | 0 | 0 |
| Phase 2 — LLD Check or Draft (013–016, 040, 042–044, 067–070, 094) | 13 | 0 | 0 |
| Phase 3 — EARS (017–019, 056, 146) | 5 | 0 | 0 |
| One-File Projects (150–156) | 7 | 0 | 0 |
| Phase 4 — Edge Audit (020, 053–055, 095) | 5 | 0 | 0 |
| Phase 5 — Tests First (021) | 1 | 0 | 0 |
| Phase 6 — Code and Coherence Verification (022–025) | 4 | 0 | 0 |
| Cascade Discipline (026–035, 096, 140) | 12 | 0 | 0 |
| Decisions Other Nodes Rely On (097–138, 141, 143–145) | 46 | 0 | 0 |
| Bug Fixes and Overrides (036, 037) | 2 | 0 | 0 |
| Brownfield LLD Content (038) | 1 | 0 | 0 |
| **Total** | **156** | **0** | **0** |

**Summary:** 156 of 156 specs `[x]`. `references/relies-on.md` carries the reliance rules, and `references/one-file-form.md` the one-file form. The `[x]` marker is artifact coverage.

## Key Findings

1. **`@spec` annotations live in the spec header, not the skill prompt (LID-on-LID inversion).** Embedding `@spec` IDs in `SKILL.md` prose would bend runtime behavior; `docs/intent/linked-intent-dev/core/core-specs.md` carries the artifact pointer in its header instead, as `project-structure` § Spec-file headers states (PROJ-STRUCT-090, 091). An audit looking for `@spec` annotations in this skill's prompt will correctly find none.
2. **Scenario evals cover only the checkable moments.** The coverage audit applies to the behavioral leaves (`LID-UPDATE`, `LID-COACH`) and to the core specs a scenario eval cites; the rest of `LID-CORE` stays outside it.
3. **Reliance cycle with `tour`.** Core shows the tour offer as the tour states it (`## Relies on`: `tour` § Offering the tour, § Notes during the first change), and the tour explains the workflow (`tour` relies on `core`). The edge core → tour is left out of `blockedBy` in `index.yaml` so both segments can become ready; the cycle is open for the user to resolve.

## Work Required

None.
