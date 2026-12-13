# Arrow: linked-intent-dev / core (workflow skill)

The pure-prose `linked-intent-dev` workflow skill (invokable as `/linked-intent-dev`) — the mandatory core that walks every change through the six-phase arrow with mandatory stops, and enforces cascade discipline. A leaf under the `LID` sub-HLD.

## Status

**AUDITED** — last audited 2026-06-07 (git SHA `65a143750760`). The workflow skill's behaviors are captured as `LID-CORE-*` specs against the `SKILL.md` artifact. No automated eval suite — the skill is guidance the agent consults, not a deterministic harness run; per the eval-metadata convention the coverage audit does not apply to this leaf.

## References

### HLD
- `docs/high-level-design.md` § Architecture / Plugins (linked-intent-dev plugin); § Methodology; § Key Design Decisions / The arrow for LID itself

### LLD
- `docs/intent/linked-intent-dev/core/core-design.md` — this segment's leaf LLD.
- `docs/intent/linked-intent-dev/linked-intent-dev-design.md` — parent `LID` sub-HLD for plugin-level concerns (mode detection, spec ID format, LID-on-LID linkage inversion, eval-metadata schema).

### EARS
- `docs/intent/linked-intent-dev/core/core-specs.md` (142 specs, prefix `LID-CORE-*`)

### Tests / Evals
- `plugins/linked-intent-dev/skills/linked-intent-dev/evals/evals.json` — four two-turn scenario evals for the decision-doc offer (LID-CORE-011, 045, 071–074). The rest of the pure-prose skill is verified by dogfooding (the LID repo runs on this skill).

### Code (skill prompt and references)
- `plugins/linked-intent-dev/skills/linked-intent-dev/SKILL.md` + `references/` (`ears-syntax.md`, `lld-templates.md`, `hld-template.md`, `decision-doc-template.md`, `capability-flags.md`)

No command stub — the skill is directly invokable as `/linked-intent-dev` per Claude Code's skills model.

## Architecture

**Purpose:** Translate the HLD's arrow-of-intent methodology into the workflow guidance users interact with on every change. Owns mode-aware triggering, the six-phase workflow (HLD → LLD → EARS → intent-narrowing edge audit → tests-first → code) with mandatory stops, coherence pre-flight and verification, cascade discipline (free within a segment and into the nodes that rely on a change, paused for other crossings), declared and pinned reliance between nodes, the placement rule, bug-fix-walks-the-arrow, and user-override handling.

## Spec Coverage

| Category | Spec range | Implemented | Active gap | Deferred |
|---|---|---|---|---|
| Triggering | LID-CORE-001..004 | 4 | 0 | 0 |
| Phase Governance | LID-CORE-005..007 | 3 | 0 | 0 |
| Phase 1–6 | LID-CORE-008..025 | 17 | 1 | 0 |
| Cascade Discipline | LID-CORE-026..035, 140 | 5 | 6 | 0 |
| Bug Fixes / Overrides | LID-CORE-036..037 | 2 | 0 | 0 |
| Brownfield | LID-CORE-038 | 1 | 0 | 0 |
| Later additions (node shape, instruments, delegation, divergence probe, misplaced EARS, judgment list, capability flags, terms, decision-doc offer, capability-flag self-matching) | LID-CORE-039..087 | 48 | 1 | 0 |
| Newcomer tour offer | LID-CORE-088..093 | 6 | 0 | 0 |
| Skill layout | LID-CORE-142 | 1 | 0 | 0 |
| Decisions other nodes rely on (placement, Phase 4 dependents, index, declaring, pinning, rules binding many nodes, finding, listing, carrying, boundary advice) | LID-CORE-094..139, 141, 143, 144 | 0 | 49 | 0 |
| **Total** | | **87** | **57** | **0** |

**Summary:** 87 of 144 specs `[x]`; 57 `[ ]` are the reliance, cascade, and repair specs from #81/#135 (LID-CORE-094..141, 143 and 144, and the revised 023, 028, 030, 031, 033, 035, 040), which the `SKILL.md` does not yet embody. The `[x]` marker is artifact coverage; the scenario evals exercise the decision-doc offer and the newcomer tour offer, and the coverage audit applies only to the specs they cite.

## Key Findings

1. **`@spec` annotations live in the spec header, not the skill prompt (LID-on-LID inversion).** Embedding `@spec` IDs in `SKILL.md` prose would bend runtime behavior; `docs/intent/linked-intent-dev/core/core-specs.md` carries the artifact pointer in its header instead. An audit looking for `@spec` annotations in this skill's prompt will correctly find none.
2. **No eval suite for a pure-prose skill is expected, not drift.** The coverage audit applies only to behavioral leaves (`LID-UPDATE`, `LID-COACH`).

## Work Required

Bring the `SKILL.md`, the workflow doc, and the LLD and HLD templates in line with LID-CORE-094..141, 143, 144 and the revised 023, 028, 030, 031, 033, 035, 040 (#81, #135).
