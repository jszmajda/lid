# Arrow: lid-coach

Advisory principle-review skill for LID projects. Reads a project's LID artifacts, reasons against LID's own principles, and produces a coach-toned report with a posture line, scorecard, and prioritized findings. Auto-invocation disabled; reachable only via `/lid-coach`. A leaf segment under the `LID` sub-HLD, alongside the workflow skill (`core`) and `update-lid`; it earns its own leaf LLD because the embedded principle body and report-shaping requirements are substantial enough to dominate a shared document.

## Status

**AUDITED** — last audited 2026-06-07 (git SHA `65a143750760`). Split out from `linked-intent-dev` on 2026-05-05. 35 of 72 LID-COACH specs `[x]` (exercised by an eval assertion, or for `LID-COACH-002` the invocation guard, by the packaging checks' Claude Code part); 37 `[ ]` are in the skill body but not yet exercised by an eval.

## References

### HLD
- `docs/high-level-design.md` § Architecture / Plugins (linked-intent-dev plugin) — names the coach as one of three skills in the plugin.
- `docs/high-level-design.md` § Key Design Decisions / The arrow for LID itself — establishes the behavioral-skill arrow shape (`HLD → LLD → EARS → evals + SKILL.md + references/`).
- `docs/high-level-design.md` § Approach sections, § Tenets, § Goals, § Key Design Decisions — the canonical source for the coach's embedded principle body. When this content changes, cascade reaches the coach SKILL.md via the LID-on-LID workflow.

### LLD
- `docs/intent/linked-intent-dev/lid-coach/lid-coach-design.md` — this segment's leaf LLD.
- `docs/intent/linked-intent-dev/linked-intent-dev-design.md` — parent `LID` sub-HLD for plugin-level concerns (plugin structure, mode detection, spec ID format, capability flags). The coach LLD references this rather than re-specifying.
- `docs/intent/project-structure/project-structure-design.md` § Spec-file headers, § Skill and command files (*Size and line limits*), § Eval suites — the repository conventions the HLD binds to every node, this one included.

### EARS
- `docs/intent/linked-intent-dev/lid-coach/lid-coach-specs.md` (72 specs, prefix `LID-COACH-*`)

### Tests / Evals
- `plugins/linked-intent-dev/skills/lid-coach/evals/evals.json` — 19 prompt fixtures with assertions: unconfigured-project handoff, healthy full-project posture/scorecard/voice, HLD bloat, accumulation antipattern, scoped missing scope, advisory posture, lid-shaped-without-directives, index.yaml-driven arrow sampling, spec-shaped tenet ×2, decision capture (10–14), a leaf contradicting its own tenet (15), near-term openings racing the registry (16), cascade health with rule placement and settled repairs (17; LID-COACH-026, 054, 070–072), and declared-reliance shapes with a second navigation axis (18; LID-COACH-054, 070).
- skill-creator iterations at `plugins/linked-intent-dev/skills/lid-coach-workspace/` (untracked; latest: iteration-3, 2026-08-08, 51/51 with-skill assertions).

### Code (skill prompts and bundled content)
- `plugins/linked-intent-dev/skills/lid-coach/SKILL.md` — embedded principle body (description + *why it matters* + audit signal per principle), dispatch table, scorecard format, coach-voice guidance, advisory posture, cold-read pass directive, conversational-mode pointer.
- `plugins/linked-intent-dev/skills/lid-coach/references/lid-faq.md` — load-on-demand conversational guidance covering multi-repo organization, PRDs upstream of HLD, mode-fit changes, the upstream-ownership reframe, and arrow-segment splitting.
- `plugins/linked-intent-dev/skills/lid-coach/references/follow-up-turns.md` — the remedies and turns after the first report.
- `plugins/linked-intent-dev/skills/lid-coach/references/conversational-guidance.md` — conversational-mode guidance.
- `plugins/linked-intent-dev/skills/lid-coach/references/sampling.md` — the sampling strategy for large projects.

The skill is directly invokable as `/lid-coach` — no command stub needed per Claude Code's skills model.

## Architecture

**Purpose:** Provide an advisory, principle-level review of a project's LID usage. Distinct from `update-lid` (configuration reconciliation) and `arrow-maintenance` (deterministic structural audit) — the coach reasons interpretively from LID's own principles and teaches *why* drift matters alongside *what* to do about it.

**Key Components:**
1. **Dispatch.** Six-row table covering unconfigured projects (refuse, recommend `/update-lid`), LID-shaped-but-no-directives projects (proceed; flag the directive gap as high-priority), missing-directories cases (reduced review), Scoped-without-scope (conservative project-wide review), corrupt overlay (flag and offer reduced/pause), and fully-configured (full review).
2. **Principle body (embedded in `SKILL.md`).** Curated distillation of LID's HLD — Approach sections, Tenets, Goals, key Design Decisions — with each principle paired with a *why-it-matters* layer and an audit signal. The *why-it-matters* layer is what the coach draws on to teach during findings.
3. **Review flow.** Read CLAUDE.md, HLD, LLDs, specs, sampled code/tests, overlay (when present); reason across review dimensions (arrow completeness, linkage hygiene, LLD granularity, HLD discipline, LLD sufficiency, intent-tree alignment, semantic legibility, mutation-vs-accumulation, scope disambiguation, tests-first, cascade health, brownfield inferred content, arrow shape, mode fit); prioritize findings high → medium → low.
4. **Report.** Inline rendering. Executive summary (categorical posture line + ✓/⚠/✗ scorecard + headline naming what is working). Findings as paragraphs (not labeled sub-bullets), each weaving observation, principle-with-gloss, *why this matters*, and recommended action. "What was audited" inventory. Out-of-scope note in Scoped mode only.
5. **Advisory posture.** No file changes. Configuration recommendations point at `/update-lid`; structural enumeration recommendations point at `/arrow-maintenance`; findings the design docs settle are marked and offered as one repair change through `/linked-intent-dev`.

## Spec Coverage

| Category (spec-file section) | Implemented | Active gap | Deferred |
|---|---|---|---|
| Invocation (001–002) | 1 | 1 (001) | 0 |
| State Dispatch (003–007) | 2 | 3 (004, 006, 007) | 0 |
| Inputs (008–013) | 1 | 5 (008–012) | 0 |
| Principle Body (014–015) | 0 | 2 | 0 |
| Review Dimensions (016–029, 053–062, 064–066, 068–072) | 16 | 16 (016–018, 020–022, 024, 025, 027–029, 053, 055, 056, 062, 072) | 0 |
| Mode Interaction (030–032) | 0 | 3 | 0 |
| Report Structure (033–038, 063, 067) | 6 | 2 (036, 038) | 0 |
| Advisory Posture (039–040) | 2 | 0 | 0 |
| Arrow-Maintenance Relationship (041–042) | 0 | 2 | 0 |
| Voice and Tone (043–044) | 2 | 0 | 0 |
| Lenient Dispatch (045–046) | 2 | 0 | 0 |
| Teach While Correcting (047) | 0 | 1 | 0 |
| Sampling Strategy (048–049) | 1 | 1 (048) | 0 |
| Quantitative Signals (050) | 1 | 0 | 0 |
| Cold-Read Pass (051) | 0 | 1 | 0 |
| Conversational Guidance (052) | 1 | 0 | 0 |
| **Total** | **35** | **37** | **0** |

**Summary:** 35 of 72 specs `[x]`; 37 `[ ]`, each in the skill body and not yet exercised by an eval. `LID-COACH-072` (mark settled findings and offer one repair change) is cited by eval 17's assertions. The capability roster ran evals 10, 11, 15, and 16 on 29 model configurations (see `docs/arrows/index.yaml` and `plugins/linked-intent-dev/skills/linked-intent-dev/references/capability-flags.md`).

## Key Findings

1. **The 37 `[ ]` specs are unexercised, not missing.** The spec file's markers mean exercised by an eval assertion; each `[ ]` spec is in the skill body and needs a fixture (or, for 072, a recorded run of eval 17).
2. **`@spec` annotations live in the spec header, not the SKILL.md prose (LID-on-LID inversion).** The coach SKILL.md is prompt content; embedding `@spec` IDs in its body would bend runtime behavior. The spec file's `**Implementing artifacts**:` header carries the linkage downward (`docs/intent/linked-intent-dev/lid-coach/lid-coach-specs.md:1-10`), as `project-structure` § Spec-file headers states (PROJ-STRUCT-090, 091).
3. **HLD-to-coach cascade contract.** The embedded principle body is a downstream artifact of LID's HLD in the LID-on-LID arrow. When the HLD's Approach sections, Tenets, Goals, or key Design Decisions change, cascade should reach this segment's SKILL.md. Drift between LID's HLD and the embedded principles is itself a dogfooding violation.
4. **The coach judges reliance by core's rules.** Its `## Relies on` points to `core` § Decisions other nodes rely on and § Cascade discipline (LID-CORE-028, 030, 033, 097, 098, 100–103, 105, 107, 109, 111, 113, 114, 125, 129, 140, 143, 144) and to `project-structure` § Spec-file headers for linkage hygiene (PROJ-STRUCT-090), which the HLD also binds to every node, so `blockedBy` holds `core` and `project-structure`. `project-structure` relies on the coach in turn (mode detection, LID-COACH-008; `docs/setup.md` names it, LID-COACH-002); that edge closes a cycle and is left out of `project-structure`'s `blockedBy`.
5. **`LID-COACH-062` has had no fixture** since eval 14's cadence assertions were retired.

## Work Required

### Must Fix
1. Exercise the 37 `[ ]` specs: invocation (001), dispatch (004, 006, 007), input-reading (008–012), principle-body embedding/cascade (014–015), the review dimensions without a fixture (016–018, 020–022, 024, 025, 027–029, 053, 055, 056, 062), mode interaction (030–032), structural handoff (036, 041–042), persistence (038), teach-the-why in isolation (047), large-project sampling threshold (048, needs a >15-LLD fixture project), the cold-read pass (051), and the settled-repair offer (072, cited by eval 17). 053 needs a fixture with a tenet-less HLD and one with platitude tenets.

### Should Fix
2. Strengthen or replace evals 0/3/4/5 — iteration-1 showed baseline (no skill) already passes them, so they are non-discriminating and do not measure the skill's contribution.
3. Run a Threadkeeper-style real-project review (the original false-negative case that motivated LID-COACH-045/046) to confirm the lenient dispatch produces a useful review on a real project whose `CLAUDE.md` uses precursor naming, beyond the synthetic eval-6 fixture.
