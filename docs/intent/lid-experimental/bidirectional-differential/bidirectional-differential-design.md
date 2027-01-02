---
parent: lid-experimental
prefix: EXP-BIDIFF
---

# Bidirectional Differential

Sub-LLD under `docs/intent/lid-experimental/lid-experimental-design.md`. Experimental LID skill that audits EARS↔code coherence via parallel blind LLM reconstructions. Distributed as a standalone plugin: `plugins/lid-experimental/`, installed via `/plugin install lid-experimental@jszmajda-lid`. Opt-in; not part of the default LID install.

## Context and Design Philosophy

Bidirectional differential runs two fresh Claude sessions in parallel against a single EARS-and-code pair. One reconstructs code from the EARS (A-direction); the other reconstructs the EARS from stripped code (B-direction). The relationship between A's diff against the real code and B's diff against the real EARS classifies the coherence of the pair. The audit surfaces intent the code encodes but the EARS doesn't state, and requirements the EARS states but the code under-pins.

The mechanism is deliberately simple: plain text in, plain text out, language-agnostic, no binary to install beyond Claude Code itself. The audit is **advisory, not a gate** — findings concentrate human review on specific drift cases, acting on an open finding is always user-judged, and the audit edits no design doc, spec, test, or code; its only writes are its own records.

Four principles shape every design choice below:

1. **Scope is a user choice, not a heuristic.** The skill opens with a conversation because deciding what to audit is the user's judgment call — no auto-selection or prior-driven recommendation is applied. The conversation interprets natural-language descriptions ("the login flow") into concrete arrows and confirms alignment before spawning anything.
2. **Arrow-maintenance is a hard precondition.** This skill is heavier maintenance than arrow-maintenance itself. A project without the discipline to keep arrow overlays clean will not act on differential audit findings either. The hard abort protects users from adopting this layer before the layer beneath it is in place.
3. **Experiment artifacts live in a reserved sibling subtree.** Audit records land under `docs/arrows/_experiments/bidirectional-differential/` — they do not mutate existing arrow overlay files. Retirement is `rm -rf`; promotion is a single move.
4. **Repair walks the full arrow.** The audit technique compares EARS and code, but the LID arrow is HLD → LLD → EARS → Tests → Code. When drift is found, the recommended repair path starts by validating the discovered intent with the user, then checks LLD coherence, then cascades EARS → Tests → Code. A finding the design docs already settle (a possible bug where the EARS and its LLD state the behavior the code misses) needs no validation: its repair starts at tests, then code. A finding's Action names the first layer its repair changes: the EARS, which takes the intent the user validates, or the tests, for a finding the design docs settle. The finding's severity, not its Action, says whether the code is likely wrong. The summary marks those findings. In command mode the skill offers to carry their repairs straight away as one change through the `linked-intent-dev` workflow; in ambient mode it hands them to the change in progress, which repairs them before it completes. Tests are a first-class layer; the skill does not recommend a code change without first ensuring tests exist to assert the intended behavior. An advisory `A-ONLY-DRIFT` result needs no repair: it records a choice the code made that no intent covers, and is left as is with a one-line reason. So it is advisory only when every choice the A-runs diverge on really is arbitrary: the design docs (the EARS's LLD and the nodes above it) say nothing about it, and it has no consequence a reader of the EARS would expect pinned down. If either fails for any of them, the drift is intent the EARS leaves unstated, and it takes `reconcile-EARS` and the repair path above.

**Tool dependency.** The protocol shells out to `claude -p` for context-free subagent sessions. First-iteration support is Claude-Code-only; porting to other agentic coding tools depends on each tool exposing an equivalent one-shot mode.

**Cost shape.** Per-EARS audit: ~6 short `claude -p` calls (3 per direction at default N=3) — a few cents of Anthropic API spend at Sonnet rates. Per-arrow (5–20 EARS): a fraction of a dollar. Per-codebase (hundreds of EARS): tens of dollars. Wall-clock is left unspecified — LLM-based subprocess timing is too variable to commit a number to. The scoping conversation exists to prevent casual invocation of the per-codebase shape.

## Mechanism

For each scoped EARS + its `@spec`-annotated code:

- **A-direction**. Spawn a fresh `claude -p` session with *only* the EARS text and a one-line codebase description. Ask it to write a naive implementation. Compare against the real code. Differences = places the code has content the EARS doesn't pin down.
- **B-direction**. Spawn a parallel fresh session with *only* the stripped code (see §Stripping rules) and a one-line EARS-syntax reminder. Ask it to reconstruct the EARS. Compare against the real EARS. Differences = places the code embeds intent the EARS doesn't state.

The **relationship between A's diff and B's diff** classifies the coherence of the pair. Running N independent sessions per direction (default N=3) catches LLM non-determinism and allows a split-result rule (below).

**Comparing by behavior.** A-runs are compared with the real code, and with each other, by what the code does on the same inputs, not by its text or the approach it takes: two implementations that compute the same function match, whatever algorithm or data structure each uses. An approach counts only where a design doc (the EARS's LLD or a node above it) speaks to it. There it is intent, and A-runs that take another route diverge from the real code even when their output matches.

### Classification codes

| Code | Meaning | Default action |
|---|---|---|
| `BD-COHERENT` | Both directions converge on the real artifact. Intent and code are mutually self-reconstructable. | `acknowledged-coherent` |
| `A-ONLY-DRIFT` | A-runs diverge from real code, in behavior (valid readings of the EARS that behave differently) or in an approach a design doc speaks to; B-runs converge on real EARS. EARS leaves open a choice the code made. | `advisory` when the choice is arbitrary: the design docs say nothing about it and nothing a reader would expect pinned depends on it. Otherwise `reconcile-EARS`. |
| `B-ONLY-DRIFT` | A-runs converge on real code; B-runs elevate unstated invariants (order-preservation, empty-input behavior). Code encodes intent the EARS doesn't state. | `reconcile-EARS` |
| `BIDIRECTIONAL-DRIFT` | Both directions disagree with ground truth in correlated ways. Missing sub-decision, operational halo, or decomposition gap. Highest-signal finding. | Triage per finding: possible-bug → `reconcile-EARS`, or `reconcile-tests` where the design docs settle it; latent-refactor-hazard → `reconcile-EARS`; pure-doc → `reconcile-EARS`. |
| `INCONSISTENT-BLIND` | Within-direction variance too high to classify. EARS is under-specified. | `reconcile-EARS` (refine, re-audit) |
| `UNANNOTATABLE` | EARS is a negative requirement with no `@spec` sink in production code. Out-of-scope for this technique. | Signpost: pair with unwanted-behavior EARS + test, or defer to a sibling absence-audit experiment. |

### Split-result rule at small N

At N=3, a 2-vs-1 within-direction split on the classification-relevant dimension triggers a re-run of the affected direction at N=5. Majority wins. If the 5-run outcome still splits, or the split shape changes between runs, the result is `INCONSISTENT-BLIND` — no classification forced.

## Invocation modes

**Dual-mode**, per parent LLD §"Component Variant":

- **Command mode**: `/differential-audit` (no args) opens the scoping conversation. `/differential-audit <EARS-ID> [<EARS-ID>...]` skips the conversation and audits the listed EARS with defaults.
- **Ambient mode**: the skill triggers at `linked-intent-dev`'s Phase 6 boundary (code complete) with a single batched prompt listing every EARS the change touched. User responds `all`, `none`, a comma-separated subset, or `skip-arrow` (suppresses for this arrow for the rest of the session).

Both modes require arrow-maintenance (§Dependency). Both honor the same config surface.

### Project configuration

Per-project overrides live in `CLAUDE.md`:

```
## LID Experimental
bidirectional-differential:
  ambient: false           # disable the Phase 6 hook
  default-runs: 5          # override N=3
```

## Scoping conversation

The scoping conversation is the first user-facing moment. The audit itself runs without further input once scope is fixed. The conversation has four jobs:

1. **Interpret the user's description**. Users typically describe audit targets in feature-level terms ("audit the login flow", "check the billing pipeline") rather than arrow or LLD names. The skill reads the arrow overlay's segment descriptions, proposes candidate arrows, and confirms alignment with the user before proceeding.
2. **Present the EARS inventory for each confirmed arrow**. Show IDs, status markers, and first-sentence snippets so the user can pick targets explicitly.
3. **Capture the user's explicit EARS selection and runs-per-direction** (default N=3).
4. **Confirm the final plan with a cost estimate** before spawning any `claude -p` sessions.

The conversation does **not** attempt to auto-select, rank, or recommend a subset of EARS to audit. The skill has no reliable heuristic for which EARS yield high-signal audits in an arbitrary project, and a false recommendation is worse than no recommendation. Picking targets is the user's judgment call; the conversation surfaces the inventory and the cost so the user can make the call well.

## Dependency: arrow-maintenance

The skill checks for `docs/arrows/index.yaml` + per-arrow overlay files on invocation. If absent, it aborts with:

> *Bidirectional differential audits attach to the arrow-maintenance overlay. Run /update-lid and then /arrow-maintenance first to establish the arrow surface this skill extends.*

Audit records live in a reserved sibling subtree at `docs/arrows/_experiments/bidirectional-differential/`. They do not mutate existing per-arrow overlay files. This keeps arrow-maintenance's audit loop hands-off the experiment's artifacts. The layout inside the subtree is the parent LLD's (`docs/intent/lid-experimental/lid-experimental-design.md` § Overlay Artifacts).

`docs/arrows/index.yaml` is not extended today. The key `arrows.<segment>.experiments` is reserved for future metadata tracking.

## Audit protocol

1. **Scoping conversation** (unless called with explicit EARS IDs).
2. **Arrow-maintenance precondition**. Abort if the overlay is absent. A Lite project never has one (`maintenance` creates none there), so the message says the audit doesn't run in Lite instead of sending the person to set an overlay up.
3. **For each scoped EARS**:
   1. **Resolve inputs**. EARS text resolved by grepping the ID across the project's `*-specs.md` files; real code from `@spec`-annotated regions; existing tests (optional context). If no `@spec` annotation points at the EARS, surface as a coverage gap and skip.
   2. **Strip leaky identifiers** from the code (see §Stripping rules).
   3. **Spawn N A-direction sessions** via `claude -p`. Each gets only the EARS text + a one-line codebase description. Task: produce naive implementation.
   4. **Spawn N B-direction sessions** in parallel. Each gets only the stripped code + a one-line EARS-syntax reminder. Task: produce reconstructed EARS.
   5. **Compare and classify** (§Classification codes). Within-direction variance first; between-direction alignment second. Apply split-result rule at 2-vs-1.
   6. **Write per-EARS audit record** to `docs/arrows/_experiments/bidirectional-differential/<segment-name>/<EARS-ID>.md`.
4. **Surface summary** to the user: per-arrow classification counts, top-priority drift findings, recommended actions.

### Stripping rules

The goal is a B-direction session that cannot cheat by reading the EARS out of identifiers or comments.

- **Annotations and ID mentions**. Remove `@spec` annotations and any textual occurrence of the EARS ID.
- **Vocabulary-echoing identifiers**. Rename variables, functions, and fields whose name restates the EARS text. Example: an EARS saying "cap unincorporated entries at N" with code using `unincorporatedEntriesCap` → rename to `maxItems`. Semantics preserved, surface-level spec hints removed.
- **Comments paraphrasing the EARS**. Strip or genericize. Comments explaining *implementation choices* stay; comments restating *requirement intent* go.
- **Test names and describe/it strings**. Genericize if they echo EARS phrasing, or exclude test files from the B-direction input.
- **File and directory names**. Flag but leave alone unless they textually embed the EARS ID. Renaming paths changes too much surrounding context.

**Stripping-failure spot-check**: if B-direction reconstruction produces an EARS that textually matches the real EARS at > ~70% word overlap, treat as suspect and manually verify the B-direction input had no leaked vocabulary. A false `BD-COHERENT` from leaked identifiers is the skill's most dangerous failure mode.

## Output shape

Audit records live at:

```
docs/arrows/_experiments/bidirectional-differential/<segment-name>/<EARS-ID>.md
```

Record structure:

```markdown
# Differential audit — <EARS-ID>

**Audit run**: <ISO timestamp>
**Git SHA at audit**: <commit>
**Runs per direction**: <N> (or <N> → <M> when the split-result rule re-ran a direction)
**Model**: <model ID, where recorded>
**Classification**: <code>
**Default Action**: <reconcile-EARS | reconcile-tests | advisory | acknowledged-coherent | per finding>
**Stripping spot-check**: <pass | suspected-leak (overlap X%)>

## EARS (verbatim)
<paste>

## Code locations
<file:line anchors of each @spec-annotated region; stripping applied to B-direction input>

## A-direction — EARS → code (N runs)
<convergent behavior; divergent choices; sub-decisions invented; diff against the real code>

## B-direction — code → EARS (N runs)
<reconstructed EARS; elevated invariants; cluster-splits if applicable; diff against the real EARS>

## Drift findings
- <finding>: surfaced by A / B / both; severity: possible-bug / latent-refactor-hazard / pure-documentation; open, or settled by <EARS-ID> and <LLD section>; Action: <action>
- ...

## Recommended reconciliations
### <finding> — open
1. Validate intent with the user
2. Check LLD coherence
3. Update EARS
4. Update tests
5. Adjust code (or: no change needed)

### <finding> — settled by <EARS-ID> and <LLD section>
1. Update tests
2. Fix code

(For an advisory or acknowledged-coherent result: leave as-is, with a one-line justification.)

## Notes
<optional>
```

The record's Default Action comes from the classification table. A `BIDIRECTIONAL-DRIFT` record's findings are triaged one by one, so each finding names its own Action, and the Default Action reads `per finding` where those Actions differ; each finding is also marked open or settled, which decides the shape of its reconciliation (EXP-BIDIFF-014, EXP-BIDIFF-023). The shipped template, with field-by-field guidance, is the skill's `references/audit-report-template.md`.

New audits replace the file. Historical audits remain in git; before/after comparison uses `git diff` across audit commits.

## Integration with linked-intent-dev phases

The skill does not change the six phases. At **Phase 6 (code complete)** it offers a single batched ambient hook:

> *"This change touches 3 EARS: `KWP-UE-004`, `KWP-UE-005`, `KWP-SCORE-001`. Run a differential audit? Bidirectional round-trip against the code you just wrote — surfaces EARS under-specification or code-sourced constraints that the EARS doesn't state. Reply `all`, `none`, a comma-separated subset, or `skip-arrow`."*

Declining is free, and an open finding does not gate completion: its repair waits on the user's ruling. A settled finding joins the change in progress, which repairs it before completing and shows the repair at its Phase 6 stop, as the core workflow repairs any drift the design docs settle. The audit itself edits nothing.

Phase 6 is deliberately chosen over earlier phases. LID's ordering is EARS → Tests → Code. The audit's strongest claim — "code and EARS are mutually coherent" — requires both artifacts in final shape. Running pre-test or pre-code audits an incomplete arrow.

## Skill surface

```
plugins/lid-experimental/
  commands/
    differential-audit.md          ← /differential-audit command
  skills/bidirectional-differential/
    SKILL.md                       ← prose skill body
    references/
      audit-protocol.md            ← six-step protocol, stripping rules, split-result rule
      classification-codes.md      ← code decision rules + worked examples + Action mapping
      scoping-conversation.md      ← conversation script: interpreting descriptions, capturing scope
      audit-report-template.md     ← per-EARS audit-record template
    evals/
      evals.json                   ← fixture EARS+code pairs with expected classifications
```

No shared code or state with other experiments (parent LLD §"Plugin Structure" rule).

## Eval suite — 10 fixtures

Each fixture is a self-contained EARS + TypeScript code pair with an expected classification. The eval harness runs the skill end-to-end and asserts the classification matches the expected value in ≥4 of 5 eval runs (accepting LLM non-determinism). Fixtures prefixed `KWP-` model real specs from the Threadkeeper case-study codebase; others are synthetic.

**Classification fixtures (6):**

1. `BD-COHERENT` — bounded exhaustive matrix. EARS: scoring table with four explicit branches. Code: the literal matrix. Models KWP-SCORE-001.
2. `BIDIRECTIONAL-DRIFT` — missing sub-decision. EARS: "shall prefer X over Y." Code: `X || Y || ''` then `if (!text) continue;`. Both directions surface empty-string and both-missing sub-decisions. Models KWP-UE-004.
3. `BIDIRECTIONAL-DRIFT` — operational halo. EARS: four-conjunct filter predicate. Code: predicate plus unconfigured-store short-circuit, pagination loop, partial-results-on-error. B-direction elevates 3+ halo requirements. Models KWP-UE-001.
4. `A-ONLY-DRIFT` against `BD-COHERENT` — selection approach. Two EARS for "the five (or twenty) most recent entries", each pinning its output fully, whose code picks the entries in one pass with a running buffer. A-runs copy and sort the list instead: the same output. No design doc speaks to one EARS's approach, so it is `BD-COHERENT`; the other's LLD rules sorting out, so the same A-runs make it `A-ONLY-DRIFT` with `reconcile-EARS`.
5. `B-ONLY-DRIFT` — code has unstated invariant. EARS: "deduplicate a list of IDs." Code: dedupes *and* preserves first-occurrence order *and* is stable on empty input. A-runs produce various dedup implementations; B-runs uniformly elevate order-preservation.
6. `INCONSISTENT-BLIND` — intentionally vague EARS. "The system shall handle errors gracefully." A-runs diverge wildly on error types and strategies. Recommendation: refine the EARS before re-auditing.

**Edge-case fixtures (4):**

7. No `@spec` annotation. EARS exists; matching code exists; no link. Skill detects the coverage gap, skips cleanly, surfaces in summary.
8. Multiple `@spec` regions (distributed implementation). One EARS annotated on 3 files (API handler, domain service, DB write). Skill bundles all three regions into the B-direction input and does not split across them.
9. Cross-spec cluster (decomposition drift). EARS is one of 5 siblings (CTX-001..005). Code implements the full cluster. B-runs reconstruct 5+ EARS; classification is `BIDIRECTIONAL-DRIFT` with a decomposition-gap subcategory. Models KWP-CTX-001.
10. Negative requirement — structurally unannotatable. EARS: "shall NOT mutate the input collection." No production sink to annotate. Skill emits `UNANNOTATABLE` with a recommendation path (companion unwanted-behavior EARS + test, or defer to a sibling absence-audit experiment).

**Stress extras** (second eval iteration, not baseline):

- Recently-edited EARS vs. its `@spec` code (git-provenance adjacency).
- EARS whose code sink is in a test file but not in production (test-witness adjacency).
- Very large code region (>1000 lines) against a single EARS (B-direction prompt-size stress).
- EARS with identifiers that collide with common vocabulary (`error`, `continue`) — stripping-rule stress.

## EARS coverage

Feature prefix: `EXP-BIDIFF` (the `EXP` experimental namespace this plugin roots, plus this experiment's `BIDIFF` segment). EARS drafted at Phase 3 after LLD acceptance. Expected coverage shape:

- **Precondition / scoping** — arrow-maintenance dependency check; scoping-conversation contract (interpret descriptions, present EARS inventory, capture explicit scope, confirm before spawning).
- **Core behavior** — EARS/code resolution; stripping rules; context-free session spawning; parallel execution; comparison and classification.
- **Output** — classification codes; audit-record path and structure; user summary; git SHA capture; arrow-cascade reconciliation guidance.
- **Ambient** — Phase 6 batched hook; disable flag; config keys.
- **Unwanted behavior** — missing `@spec` handling; `INCONSISTENT-BLIND` variance threshold; missing-overlay abort; `UNANNOTATABLE` handling for negative requirements; stripping-failure spot-check.

Expected rough count: ~15–22 EARS.

## Lifecycle

Promotion, retirement, and community feedback are governed by the parent LLD (§"Lifecycle", §"Community Feedback"). Experiment-specific notes:

- **Primary promotion target**: `linked-intent-dev`. The audit's natural home is Phase 6 integration and the resumption-coherence pre-flight.
- **Secondary promotion target**: `arrow-maintenance`. If audit-report-maintenance code dominates the implementation, promoting there may be a better fit. Decide on real-usage data.
- **Value stories to watch for** (promotion signal): audit caught a real bug the user would have shipped; scoping conversation reliably produces a confirmed scope the user acts on; concrete cost/benefit sweet spot reported.
- **Structural-failure retirement trigger**: chronically low-signal classification (wrong too often), or irreducible non-determinism at N=5.

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| Name | `bidirectional-differential` | `ears-code-differential`, `blind-audit` | Names the mechanism clearly — two directions (EARS→code and code→EARS), a differential between them. |
| Variant | Dual-mode (command + ambient) | Pure-prose; command-only; ambient-only | Command mode supports exploratory and forensic use; ambient mode integrates with LID's phase cadence. Scoping conversation applies to both. |
| Arrow-maintenance dependency | Hard abort on missing overlay | Soft warn + bootstrap in-skill; independent overlay | Audit reports live under `docs/arrows/`; bootstrapping that surface in-skill duplicates arrow-maintenance's job and lets projects adopt the heavy layer before the light one. |
| Audit-record location | `docs/arrows/_experiments/bidirectional-differential/<segment>/<EARS-ID>.md` | Augment existing arrow overlay files; parallel `docs/audits/` tree; inside-skill DB | Reserved sibling subtree keeps arrow-maintenance hands-off, makes retirement `rm -rf`, makes promotion a single move, preserves segment locality. |
| Ambient trigger phase | Phase 6 (code complete) | Phase 3 (post-EARS draft); Phase 5 (tests first) | The audit's strongest claim requires both EARS and code in final shape. Earlier phases audit incomplete arrows. |
| Ambient prompt shape | One batched prompt per change | One prompt per touched EARS | Habituation: per-EARS prompting trains users to reflex-skip. Batched prompt respects attention budget. |
| Runs per direction (default) | N=3, split-rule re-run to N=5 | N=1; N=5 always; N=2 | Cost-vs-confidence: N=3 catches most non-determinism cheaply; the 2-vs-1 re-run rule handles borderline cases without paying N=5 every time. |
| Scope selection in conversation | User describes abstractly ("the login flow"); skill interprets to arrows and confirms; user picks EARS explicitly | Skill auto-selects by shape-based priors; skill asks for arrow names directly | Abstract descriptions are how users actually think about their code. The skill has no reliable project-agnostic heuristic for picking EARS targets, so auto-selection would at best match a specific project and at worst mislead; an explicit user selection via a well-built inventory prompt is more honest. |
| EARS drafted in this LLD | No; deferred to Phase 3 | Draft alongside the LLD | Front-running EARS inverts LID's phase workflow and pre-freezes decisions the Phase 4 edge audit is meant to shape. |
| Classification code set | 5 coherence codes + `UNANNOTATABLE` signpost | 3-code set (pass/fail/unclear); 8-code finer-grained set | 5 codes map cleanly to distinct reconciliation actions; finer grain would require more discrimination than the differential technique reliably produces. `UNANNOTATABLE` is a separate signpost because negative requirements are out-of-technique, not a classification outcome. |
| How A-runs are compared with the real code | By behavior; an implementation approach counts only where a design doc speaks to it | By approach as well, so another algorithm for the same behavior is `A-ONLY-DRIFT`; by behavior alone, ignoring design docs | An approach no design doc speaks to is not intent: counting it as drift makes every spec whose rebuilt code happened to use another algorithm a finding, which buries the findings that matter. Ignoring design docs would lose a real check: when an LLD says how the code must work (read once, never sort, the list is huge), A-runs that take another route show the EARS fails to carry that decision. |
| Tool dependency | `claude -p` only (Claude Code) | Tool-agnostic shell abstraction from day one | The shell abstraction is design overhead for unproven value. Port if the skill earns promotion. |
| Plugin packaging | Separate plugin `lid-experimental` | Bundled into `linked-intent-dev` | Opt-in installation is the parent LLD's contract for experimental skills. |

## Open Questions & Future Decisions

### Resolved

1. ✅ Name, dependency stance, variant, ambient phase, overlay path, eval-suite size — see Decisions & Alternatives.
2. ✅ Whether to draft EARS in this LLD — no, deferred to Phase 3.
3. ✅ Overlay integration shape — reserved sibling subtree, not augmentation of existing overlays.
4. ✅ Scope auto-selection — dropped. The user picks EARS explicitly via the inventory the scoping conversation presents.

### Deferred

1. **Stripping rules as project config.** Built-in list plus judgement today. Projects with domain-specific leaky vocabulary may need a `bidiff-stripping.yaml` override. Placeholder lives alongside arrow-maintenance overlay if needed.
3. **Cross-arrow classifications rollup.** A view that surfaces global coherence posture across all arrows. Out of scope for the experiment; add if adoption warrants.
4. **Caching layer.** Re-running without input changes repeats the cost. Hash-based result cache per (EARS-hash, code-hash, N) is an obvious optimization if users re-audit frequently.
5. **Sibling `blind-overlay-audit` experiment.** The B8 blind re-authoring technique (entire overlay reconstruction rather than per-EARS) is a related but distinct experiment; proposed after this one gains traction.
6. **Tool-agnostic subprocess abstraction.** Needed if the skill is ever ported to Cursor / Aider / Continue. Design deferred until promotion.

## Relies on

- The precondition looks for the overlay's index and arrow docs, and the scoping conversation reads the index and each arrow doc's description of its segment to map the user's words onto arrows (`arrow-maintenance` § Directory Contents, § `index.yaml` Schema, § Arrow Doc Format; SCALE-MAINT-002, SCALE-MAINT-011, SCALE-MAINT-027, SCALE-MAINT-045, SCALE-MAP-013, SCALE-MAP-016, SCALE-MAP-042). Unpinned: the reliance lives in skill prose, and the segment's only checks are model-graded evals, so no test holds it to the owner.
- The missing-overlay abort sends the user to `/arrow-maintenance`, whose command mode creates the overlay from a project's LID docs (`maintenance` § State dispatch (command mode); SCALE-MAINT-002). Unpinned, for the same reason.
- The same abort sends the user to `/update-lid` first, to put the project into a LID-ready state (`update-lid` § Intent, § State dispatch; LID-UPDATE-001–003). Unpinned, for the same reason.
- Each EARS's text comes from the spec file the core workflow keeps it in, beside its node's design doc, which triage reads as the EARS's LLD, and its code from the regions `@spec` annotations mark where the core workflow places them in code and tests (`core` § The six phases; LID-CORE-021, LID-CORE-022, LID-CORE-056). Unpinned, for the same reason.
- The ambient hook makes its batched offer when the core workflow's Phase 6 completes the code; an open finding adds nothing to what that completion waits on, while the change repairs settled findings before it completes, as it repairs any drift the design docs settle (`core` § The six phases, § Coherence verification, § Cascade discipline, *Cascade and inconsistent arrows*; LID-CORE-023, LID-CORE-025, LID-CORE-033, LID-CORE-129). Unpinned, for the same reason.
- Each finding is marked as settled by the design docs or left open by them, as the core workflow tells the two apart (nothing marked `[inferred]` settles one, so that the audit never changes working code to match a guess; LID-CORE-183), which decides whether its reconciliation starts with the user's validation or at the tests (`core` § Cascade discipline, *Cascade and inconsistent arrows*; LID-CORE-033, LID-CORE-140). Unpinned, for the same reason.
- In command mode, the repair of the settled findings is offered as one change through the core workflow, with the phase stops it has in the project (`core` § Workflow checkpoints, § The six phases; LID-CORE-005). Unpinned, for the same reason.
- Each blind reconstruction runs as a fresh one-shot session in Claude Code's print mode (Claude Code, by Anthropic: `claude -p`, in its CLI reference at code.claude.com/docs). Unpinned: no test double for Claude Code.
- The cost estimate the scoping conversation shows before spawning any session follows Anthropic's API prices for the model the sessions run on (Anthropic: its published API pricing). Unpinned: the estimate is skill prose, and no test reaches the published prices.

## References

- Parent LLD: `docs/intent/lid-experimental/lid-experimental-design.md` — including § Overlay Artifacts, the layout the audit records follow in the overlay's reserved subtree for experiments.
- LID LLD template: `plugins/linked-intent-dev/skills/linked-intent-dev/references/lld-templates.md`
- Research provenance: `docs/research/formal-verification-exploration.md` §11.4, §11.5, Appendix I; underlying experiments at `docs/research/experiments/{b1-differential-thr-det-021,b2-differential-llds-ears-primary,b8-blind-reauthoring,b9-bidirectional-differential-filter}/`
