# linked-intent-dev workflow specs

**LLD**: docs/intent/linked-intent-dev/core/core-design.md
**Implementing artifacts**:
- plugins/linked-intent-dev/skills/linked-intent-dev/SKILL.md
- plugins/linked-intent-dev/skills/linked-intent-dev/references/ears-syntax.md
- plugins/linked-intent-dev/skills/linked-intent-dev/references/lld-templates.md
- plugins/linked-intent-dev/skills/linked-intent-dev/references/hld-template.md
- plugins/linked-intent-dev/skills/linked-intent-dev/references/decision-doc-template.md
- plugins/linked-intent-dev/skills/linked-intent-dev/references/relies-on.md
- plugins/linked-intent-dev/skills/linked-intent-dev/references/one-file-form.md
- plugins/linked-intent-dev/skills/linked-intent-dev/references/capability-flags.md
- plugins/linked-intent-dev/skills/linked-intent-dev/evals/evals.json (scenario evals)

Status markers: `[x]` implemented · `[ ]` active gap · `[D]` deferred

The `linked-intent-dev` workflow skill is pure prose — its `SKILL.md` is the artifact, and per the LID-on-LID linkage inversion this file carries the artifact pointer. The skill is verified mainly by dogfooding (it is guidance the agent consults across a whole change, not one checkable run); a small scenario-eval suite covers the moments with a checkable output, such as the decision-doc offer. `[x]` marks behavior the `SKILL.md` embodies.

---

## Triggering

- `[x]` **LID-CORE-001**: When a prompt proposes a change to project code or specifications, the system SHALL consult the linked-intent-dev workflow. The skill errs toward over-triggering, since an over-triggered consult is cheap and an under-triggered one lets drift accumulate.
- `[x]` **LID-CORE-147**: The system SHALL read the project's mode by the single parse `linked-intent-dev` § Mode Detection Mechanics states, and SHALL treat a missing, malformed, or unrecognized mode marker as that section states.
- `[x]` **LID-CORE-002**: While in Scoped mode, when every path a prompt touches is outside the declared `## LID Scope`, the system SHALL NOT trigger the workflow; when any touched path is in scope, it SHALL trigger.
- `[x]` **LID-CORE-003**: While in Scoped mode, when a prompt references no specific paths, the system SHALL default to triggering and SHALL confirm scope applicability with the user when the situation is ambiguous.
- `[x]` **LID-CORE-004**: While in Scoped mode, when the `## LID Scope` section is missing or empty, the system SHALL treat all prompts as in-scope and surface a one-line warning suggesting `/update-lid` to declare scope.

## Phase Governance

- `[x]` **LID-CORE-005**: When a workflow phase completes, the system SHALL present its output to the user and SHALL proceed to the next phase only on explicit approval. Each stop is mandatory, not optional, unless the user has expressly authorized a consolidated cadence (a warned override, an opt-in experiment they have declared, or the one-file form, LID-CORE-151).
- `[x]` **LID-CORE-006**: Before starting or resuming implementation, the system SHALL run a coherence pre-flight verifying that the HLD, LLD, EARS specs, and tests are mutually coherent for the segment about to be touched, and that the segment's `## Relies on` entries still resolve, and when drift is detected it SHALL fix the docs before implementing.
- `[x]` **LID-CORE-007**: When drafting or revising any HLD, LLD, or EARS spec, the system SHALL write it to read as if authored fresh from current intent alone — excluding narration of how the intent changed, meaning that resolves only with conversation context, and rebuttals to questions only a past discussion raised.
- `[x]` **LID-CORE-047**: During specification work (Phases 1–3), the system SHALL match its specification instrument to the user's current grain of interaction — elicitation when the user engages one concept at a time, drafting-then-review when the user reviews documents whole — including when the grain shifts mid-artifact.
- `[x]` **LID-CORE-048**: When eliciting, the system SHALL raise one aspect per exchange, presenting real tradeoffs with concrete examples and confirming understanding before recording the user's choice.
- `[x]` **LID-CORE-049**: When inspection of a phase is delegated to an inspector, the system SHALL present the inspector's summarized findings at that phase's stop for the human to rule on, SHALL NOT treat an inspector's pass as proof of alignment, and on a clean pass SHALL name where the inspector looked hardest and offer the human a spot-check of that raw output.
- `[x]` **LID-CORE-050**: When a spec or draft admits more than one reading, the system SHALL surface the fork to the human for resolution, regardless of which instruments are in play and at whatever phase the fork is discovered — before further tests or code are written against either reading; a fork discovered after tests exist is surfaced before proceeding, with the affected tests named.
- `[x]` **LID-CORE-051**: When inspection is delegated, the system SHALL preserve every phase-boundary stop, changing only what the human rules on at the stop — the inspector's findings rather than the raw phase output.
- `[x]` **LID-CORE-057**: When inspection is relocated to an out-of-band review, the system SHALL confirm with the user which artifacts the review will cover and SHALL NOT lighten the in-session ruling for phases whose artifacts the review will not read.
- `[x]` **LID-CORE-058**: When a phase's work touches an area the capability-flag list flags for the executing model's configuration, the system SHALL name that area and what to check at the phase's stop, and SHALL route that judgment to the human even when the human has authorized another inspector at that stop.
- `[x]` **LID-CORE-059**: When determining whether a capability flag applies, the system SHALL place the executing model by the identity its context states, matching the stated ID and the list's IDs alike past route, vendor, and cloud-region prefixes, date stamps, provider revision tags, and dot-or-dash spelling, and keeping every word that names the model, its size, or its variant.
- `[x]` **LID-CORE-084**: The system SHALL treat as a stated identity its harness's or the user's statement of which model is running, given as an ID or as a display name that names exactly one model, and SHALL NOT treat as one text that is not about the running model, such as a file it read, or persona text naming only a vendor.
- `[x]` **LID-CORE-085**: When statements of the running model's identity in its context disagree, the system SHALL treat its context as stating no identity.
- `[x]` **LID-CORE-077**: The system SHALL NOT use the executing model's own belief about which model it is to place it in the capability-flag list, except as LID-CORE-078 allows.
- `[x]` **LID-CORE-078**: When the executing model believes it is a model the capability-flag list has a flagged row for, the system SHALL treat that row's flags as applying, in addition to any its placement gives it.
- `[x]` **LID-CORE-079**: When the capability-flag list has no row for the stated model but names a tested model as covering it, the system SHALL take that tested model's flags and tendencies.
- `[x]` **LID-CORE-080**: When the capability-flag list has no row for the stated model and names no tested model as covering it, the system SHALL take the flags and tendencies of the nearest tested earlier release in the executing model's own line (the same vendor's model under the same name) or, when it can identify none, of the nearest tested smaller model of its own generation (the same release at another size).
- `[x]` **LID-CORE-081**: When the executing model's context states no identity, or neither a row for its model, a listed coverage, nor a tested relative places it, the system SHALL treat every flag the capability-flag list defines as applying.
- `[x]` **LID-CORE-086**: When the capability-flag list has rows for the placing model at more than one reasoning effort, the system SHALL place the model by the row at the effort its context states if one is listed, and otherwise by the row at `medium`.
- `[x]` **LID-CORE-082**: When the executing model's context states no reasoning effort, or one higher than the effort of the row that places it, whether its own row or a relative's, the system SHALL take that row's effort as its own.
- `[x]` **LID-CORE-083**: When the executing model's context states a reasoning effort lower than the effort of the row that places it, whether its own row or a relative's, the system SHALL treat every flag the capability-flag list defines as applying, and SHALL still apply the tendencies of the row that places it.
- `[x]` **LID-CORE-087**: When comparing reasoning efforts, the system SHALL rank them none, minimal, low, medium, high, xhigh, max, and SHALL treat a stated effort outside that scale, such as a token budget, as no effort stated.
- `[x]` **LID-CORE-149**: The capability-flag list SHALL name, for each flag and tendency, the test projects and runs its evidence rests on, and SHALL hold a flag or tendency only where that evidence meets `linked-intent-dev` § Capability Flags, *Evidence bar*, at the reasoning effort that section pins for evidence runs.
- `[x]` **LID-CORE-060**: When raising a capability flag, the system SHALL state the flagged area and the request for review once, plainly, without qualifying the rest of its work.
- `[x]` **LID-CORE-061**: When phase work meets a judgment the human should make or check — one of the recurring kinds in the core design's list, or any other call recognizably the human's — the system SHALL bring it to the human at that phase's stop, or immediately when the work cannot proceed without it, unless the user has let that kind of judgment go for the current work.
- `[x]` **LID-CORE-062**: While inspection is delegated, consolidated, or relocated, the system SHALL NOT settle a judgment covered by LID-CORE-061 on the human's behalf, and SHALL NOT leave it only inside a delegated inspector's findings.
- `[x]` **LID-CORE-063**: When the user lets a kind of judgment go for a stream of work, the system SHALL apply that release only to that work and SHALL NOT carry it into other work.
- `[x]` **LID-CORE-064**: The system SHALL NOT treat a general wish for fewer interruptions as letting go spec forks or hard-to-undo changes; it SHALL treat either as let go only when the user names it.
- `[x]` **LID-CORE-065**: When the conversation shows a consistent pattern in which kinds of judgment the user wants brought to them or waves through, the system SHALL name the pattern and ask whether to treat it as the user's preference, rather than applying it unasked.
- `[x]` **LID-CORE-076**: When the capability-flag list records a tendency for the executing model's configuration and the behavior it describes comes up, the system SHALL tell the user once that models configured like it show that tendency.
- `[x]` **LID-CORE-075**: When no capability flag applies to the executing model's configuration, the system SHALL say nothing about capability flags at a phase's stop.
- `[x]` **LID-CORE-066**: When a capability flag applies to a kind of judgment the user has let go, the system SHALL still bring that judgment to the human and say why, unless the user, knowing the flag, has said to let it go.
- `[x]` **LID-CORE-052**: When dispatching phase work to a subagent, the system SHALL embed in the dispatch prompt the obligations that phase carries — for implementation work, the EARS IDs in scope, the tests-first gate, and the `@spec` annotation requirement — and, for every dispatch regardless of phase, the obligation to surface rather than resolve ambiguity: a spec admitting more than one reading returns to the dispatcher as a question, never as a silently chosen reading.
- `[x]` **LID-CORE-089**: At the start of a change in a project whose instruction file has LID directives, when the memory the harness places in the agent's context does not show that this person has met LID before, the agent conversing with the person SHALL read `references/tour-offer.md` and follow its offer in its first turn on that change. In Scoped mode, when the workflow asks whether the change is in scope, the offer SHALL wait until the answer puts the change in scope.
- `[x]` **LID-CORE-090**: When the person saw at least the first step of the newcomer tour in the current session, the workflow SHALL add the tour's notes for the first change from `references/tour.md`, without adding a pause or changing what any phase presents.
- `[x]` **LID-CORE-091**: The `linked-intent-dev` skill's reference list SHALL include `references/tour-offer.md`.
- `[x]` **LID-CORE-142**: The `linked-intent-dev` skill's `SKILL.md` SHALL close with a `## Reference files` list naming each reference file the workflow reads, in the order the files are meant to be read (the tour's files, which ONB-TOUR-003 keeps out of that list, excepted), and SHALL hold the guidance that applies only inside LID's own repository in one section headed `## LID-on-LID exception`.
- `[x]` **LID-CORE-148**: The workflow skill SHALL ship under the name, and in the place in the plugin, that `linked-intent-dev` § Plugin Structure gives it.
- `[x]` **LID-CORE-092**: The `linked-intent-dev` skill's description SHALL cover a person asking for the LID tour, or asking how part of LID works, so that the skill is consulted for those requests.
- `[x]` **LID-CORE-093**: When a person asks for the LID tour or for one of its topics, the system SHALL read `references/tour.md`, or the matching section of `references/tour-topics.md`, and give it. When a person asks how one part of LID works, the system SHALL answer briefly and offer the matching topic.

## Phase 1 — HLD Check

- `[x]` **LID-CORE-008**: When invoked on a project with no LID directives and no LID-shaped artifacts, the system SHALL apply the `update-lid` bootstrap branch as a sub-step before drafting the HLD.
- `[x]` **LID-CORE-009**: When a change alters the project's architecture, the system SHALL update the HLD before downstream work.
- `[x]` **LID-CORE-010**: For a consequential architectural change (a new approach, a significant trade-off, a new mode) or a fresh-project HLD draft, the system SHALL sketch 2–3 competing options naming downstream consequences and present them for user selection before committing to a full HLD draft.
- `[x]` **LID-CORE-011**: When the user settles a choice among options the agent sketched, and the landed choice would stay live for a cold reader — credible options traded against more than one criterion, with other design nodes sized around the result — the system SHALL offer once to record it as a decision doc, with a Decisions & Alternatives row (for an HLD-owned choice, a Key Design Decisions entry) as the alternative.
- `[x]` **LID-CORE-045**: When a cold reader of a landed decision would merely wonder "why this?" and a single line settles it, the system SHALL record the decision as a row in the owning LLD's Decisions & Alternatives table.
- `[x]` **LID-CORE-046**: When a landed choice reads as obvious or native, the system SHALL record neither a decision doc nor a table row — judging from the landed state, not from how contested the decision was while being made.
- `[x]` **LID-CORE-071**: The system SHALL write a decision doc only when the user has accepted the offer to record the choice as one.
- `[x]` **LID-CORE-072**: The system SHALL NOT offer a decision doc for a choice that one option dominates, that an inherited constraint settles, or that affects only its own design node, however long the debate about it ran.
- `[x]` **LID-CORE-073**: When Phase 2 meets an LLD-level choice with real tradeoffs that no document settles, the system SHALL sketch 2–3 options naming their downstream consequences and present them for user selection before drafting the LLD around the choice.
- `[x]` **LID-CORE-074**: When the user accepts a decision doc, the system SHALL draft it in the owning node's `decisions/` directory following the decision-doc template and link it from the owning design doc's Decisions & Alternatives table (for an HLD-owned choice, its Key Design Decisions entry).
- `[x]` **LID-CORE-012**: When drafting or revising the HLD, the system SHALL elicit tenets — surfacing the few decisions that could reasonably go more than one acceptable way and recording each as a one-line tie-breaker under `## Tenets` — and SHALL drop a candidate whose opposite would be absurd rather than a choice a different project could reasonably make.
- `[x]` **LID-CORE-039**: When eliciting tenets, the system SHALL route a candidate phrased as a triggered action (*when X, do Y* with a definite outcome) to EARS rather than recording it as a tenet, even when its opposite is defensible.
- `[x]` **LID-CORE-041**: When a tenet candidate carries operational elaboration (how to apply it, steps to run), the system SHALL record the tenet as a one-line lean and route the elaboration into workflow guidance.
- `[x]` **LID-CORE-088**: During Phase 1 bootstrap of a project with no LID setup, when the memory the harness places in the agent's context does not show that this person has met LID before, the system SHALL read `references/tour-offer.md` and follow its offer in the agent's first turn with the person.

- `[x]` **LID-CORE-139**: When drafting an HLD for a project that has no spec IDs yet, the system SHALL ask the user for a few changes they expect to make, walk each through the proposed structure, and report how many segments each would touch.

## Phase 2 — LLD Check or Draft

- `[x]` **LID-CORE-013**: When no leaf LLD exists for the intent component being changed, the system SHALL draft one before downstream work.
- `[x]` **LID-CORE-014**: When more than one existing LLD is semantically relevant to a change, the system SHALL surface the candidate leaf LLDs with their scopes and ask the user which applies rather than silently selecting one.
- `[x]` **LID-CORE-015**: When a node appears to hold more than one intent, the system SHALL choose its shape by the kind of multiplicity rather than by document size.
- `[x]` **LID-CORE-042**: When the parts of a node share parent intent that a parent doc should hold, the system SHALL promote the node to a sub-HLD — HLD-shaped, owning no EARS — over child leaves.
- `[x]` **LID-CORE-043**: When the parts of a node are distinct intents with no shared parent, the system SHALL keep them as sibling leaves, each owning its own prefix.
- `[x]` **LID-CORE-044**: When the parts of a node are categories or requirement types of a single intent, the system SHALL fold them into within-leaf type/area facets of one leaf rather than child nodes.
- `[x]` **LID-CORE-040**: When a concern spans multiple components and carries design decisions of its own, the system SHALL model it as its own design node, on which dependent nodes declare their reliance in their own design docs, rather than spread it as labels across nodes or catalogue it in a side structure.
- `[x]` **LID-CORE-016**: After drafting or substantially revising an LLD, the system SHALL run an LLD-level edge-case probe targeting that LLD's own internal gaps and present the gap list for the user to triage.
- `[x]` **LID-CORE-067**: When drafting or revising a design node, the system SHALL place each decision at the lowest design node whose subtree contains everything the decision affects.
- `[x]` **LID-CORE-068**: When drafting or revising a design node, the system SHALL define each term at the lowest design node that dominates every node that uses the term.
- `[x]` **LID-CORE-069**: When a new concept could be named by a plain descriptive phrase, the system SHALL use the phrase rather than coin a term, unless several design nodes need the same exact concept.
- `[x]` **LID-CORE-070**: When placing a decision or term correctly would move it across a segment boundary, the system SHALL raise the move with the user rather than make it silently.
- `[x]` **LID-CORE-094**: When a sibling node only relies on a decision (reading, displaying, or conforming to it), the system SHALL leave the decision at the node that makes it, SHALL NOT raise it to the siblings' shared parent, and SHALL declare the sibling's reliance in the sibling's own design doc.

## Phase 3 — EARS Spec Draft or Update

- `[x]` **LID-CORE-017**: When an LLD changes, the system SHALL produce the corresponding EARS update — new, revised, or deleted specs.
- `[x]` **LID-CORE-018**: On revision the system SHALL mutate spec text rather than spec IDs unless scope genuinely changes, SHALL NOT reuse a deleted spec ID, and SHALL delete unwanted specs rather than marking them obsolete.
- `[x]` **LID-CORE-146**: When drafting a new EARS spec, the system SHALL give it an ID in the format `linked-intent-dev` § Spec ID Format states.
- `[x]` **LID-CORE-019**: After drafting or revising specs, the system SHALL run post-draft consistency verification (coverage, contradiction, implicit scoping, context-free reading) and present a brief consistency report.
- `[x]` **LID-CORE-056**: When drafting or updating EARS specs, the system SHALL express EARS-labeled requirement content only in the owning node's `{node}-specs.md`, or, for an area kept in the one-file form, in its section of `docs/high-level-design.md` (LID-CORE-150); any other design doc cites spec IDs without defining or extending their content.

## One-File Projects

- `[x]` **LID-CORE-150**: In a project that uses the one-file form, the system SHALL keep each area as a section of `docs/high-level-design.md` that carries, under its heading, a `<!-- node: {node}, prefix: {PREFIX} -->` marker, and that holds the area's design, its EARS specs, and its decisions, each decision saying whose call it was; and SHALL treat that section as the area's leaf LLD and its spec file until the area moves into its own folder.
- `[x]` **LID-CORE-151**: While no area of a one-file project has moved into its own folder, the system SHALL run every phase in order without stopping for review, unless the user asks for the stops; SHALL put in the change's closing report what the stops would have shown; and SHALL still bring the user at once what only they can settle (LID-CORE-061).
- `[x]` **LID-CORE-152**: When a change ends with the `docs/high-level-design.md` of a one-file project holding more than about 50 EARS specs, the system SHALL say so in that change's closing report and offer to move an area into its own folder, and SHALL say in the offer that review stops return with the first move.
- `[x]` **LID-CORE-153**: When an area relies on a decision of another area in the same file, the system SHALL cite the decision's spec ID in place of a `## Relies on` entry (LID-CORE-097); the other rules on reliance, the pinning test (LID-CORE-107) included, SHALL still apply.
- `[x]` **LID-CORE-154**: While areas share the one file, the system SHALL carry a change through them without the pause LID-CORE-028 requires between segments, and SHALL leave pairs of them out of the co-change check (LID-CORE-131).
- `[x]` **LID-CORE-155**: When drafting the design of a one-file project, the system SHALL leave out the option sketches (LID-CORE-010) and the walk through expected changes (LID-CORE-139) unless the user asks for them.
- `[x]` **LID-CORE-156**: When a project has moved its first area out of the one file, the system SHALL give each new area a folder of its own, and SHALL leave the areas still in the file as they are until they move too.

## Phase 4 — Intent-Narrowing Edge Audit

- `[x]` **LID-CORE-020**: After specs are drafted, the system SHALL run an intent-narrowing edge audit across the LLD and specs together — cross-spec and cross-segment ownership, composition ambiguity, namespace ambiguity, sequencing ambiguity, and places the user's latent intent is narrower than the specs literally allow — and SHALL resolve these with the user before tests are written.
- `[x]` **LID-CORE-053**: When Phase 4 runs, for each new or changed EARS spec the system SHALL probe for divergent plausible readings — what a blind implementer could take the line to require — and surface only the genuine forks to the user for resolution before tests are written.
- `[x]` **LID-CORE-054**: When probing for divergent readings, the system SHALL use the most context-independent reader available — in-context generation as the floor, blind subagents given only the spec text when available, and an equivalently capable model from a different provider where the platform allows.
- `[x]` **LID-CORE-095**: When Phase 4 runs on a change that alters decisions other nodes rely on, the system SHALL check the adjustment of each dependent listed under LID-CORE-122 against the drafted specs and SHALL bring to the user any dependent whose adjustment is unclear.
- `[x]` **LID-CORE-055**: When a fork is resolved, the system SHALL land the resolution as a narrowing edit to the forked spec or as a new atomic spec line, and SHALL NOT bundle multiple resolved behaviors into one compound spec.

## Phase 5 — Tests First

- `[x]` **LID-CORE-021**: The system SHALL write tests carrying `@spec` annotations before the code that satisfies them, and SHALL NOT proceed to code until the tests exist and fail in the expected way.

## Phase 6 — Code and Coherence Verification

- `[x]` **LID-CORE-022**: When implementing, the system SHALL place `@spec` annotations at the entry point of the behavior's implementation graph in each subsystem the behavior spans, not on every helper.
- `[x]` **LID-CORE-023**: On completing implementation, the system SHALL run the structural coherence checks (all of the project's tests pass, not only the changed segment's; every `@spec` in the changed files resolves to an existing spec ID; every behavioral spec the LLD cites has a citing test; no spec file references a deleted ID; every node listed as relying on the change has been adjusted, or the user has ruled on how it adjusts) and SHALL soft-block completion — surfacing failures clearly without hard-blocking — until they pass.
- `[x]` **LID-CORE-024**: When the project declares a coherence-check script under `## LID Tooling`, the system SHALL invoke that script and treat its output as authoritative for the structural checks it performs, and SHALL perform the remaining structural checks in-prompt; otherwise it SHALL perform them all in-prompt.
- `[x]` **LID-CORE-025**: On completing implementation, the system SHALL run the semantic coherence checks over the whole of each segment the change touched, not only what the change touched in it (every spec in the segment consistent with the LLD; the LLD consistent with the HLD). A finding it can state as a specific inconsistency between two named passages SHALL be repaired, or brought to the user, as LID-CORE-129 says, before the change is complete; a finding it cannot state that way SHALL be surfaced for the user's review without blocking. When unsure whether a finding can be stated that way, the system SHALL treat it as specific.

## Cascade Discipline

- `[x]` **LID-CORE-026**: When a change is made at one arrow level, the system SHALL review and update the levels downstream of it in the same session.
- `[x]` **LID-CORE-027**: While cascading within a single arrow segment — one leaf LLD, its spec file, and the tests and code whose `@spec` annotations name its EARS IDs — the system SHALL update downstream levels without further confirmation.
- `[x]` **LID-CORE-028**: When a change would push a new decision, term, or obligation into another segment's own intent, rather than keeping that segment in step with a decision it already relies on, the system SHALL pause and ask the user before propagating it.
- `[x]` **LID-CORE-029**: The system SHALL determine a spec's segment by its leaf-prefix path — specs sharing the leaf prefix are in one segment, and a divergence at any earlier path element marks a boundary — and SHALL ask the user to disambiguate when two unrelated leaves would collide on a path prefix.
- `[x]` **LID-CORE-030**: When a decision's substance sits in one segment but implementing it obligates a sibling segment, the system SHALL record the decision in the segment that owns its substance and SHALL declare the sibling's reliance on it in a `## Relies on` section of the sibling's design doc; only a decision whose making is itself a design choice for the siblings rises to their shared parent.
- `[x]` **LID-CORE-031**: When a change originates at the HLD or a sub-HLD, the system SHALL review each affected leaf LLD against it in turn, SHALL carry the change into a segment that only has to stay true to the changed decision as it carries a dependent (LID-CORE-125, LID-CORE-126), and SHALL pause at a segment for which the change is a new stance, one the segment must make decisions of its own to absorb, to confirm the change lands before cascading into that segment's specs, tests, and code.
- `[x]` **LID-CORE-032**: When a cascade would touch files with uncommitted user changes, the system SHALL warn with a description of the intended changes and proceed only after confirmation.
- `[x]` **LID-CORE-033**: When the system finds that a spec, test, or code differs from intent the design docs cover, whether or not the current change caused the difference, it SHALL repair it as part of the current change and SHALL name the repair at the stop of the phase where the repair lands.
- `[x]` **LID-CORE-140**: When the system finds an inconsistency the design docs leave open (design docs that disagree with each other, a spec that says more than its design doc, tests or code that do something no intent covers, a mode transition left part-way, scoped arrows that overlap), or one where it is unclear whether the design docs settle what the artifact should be, it SHALL bring it to the user rather than repair it.
- `[x]` **LID-CORE-034**: When a cascade implies a split, merge, or rename of a segment, the system SHALL defer to the lifecycle-event mechanics in the `arrow-maintenance` LLD rather than re-specifying them.
- `[x]` **LID-CORE-035**: When a change is made inside an arrow segment and the arrow-maintenance overlay is present, the system SHALL update that segment's `index.yaml` entry (status transitions, `next`, `drift`) using the schema the arrow-maintenance LLD defines, SHALL leave its `audited` and `audited_sha` fields as they are, SHALL NOT note in `drift` or `next` that the audit record predates the change, and, when the change edits a `## Relies on` section, SHALL regenerate the `blocks`/`blockedBy` lists of the segments involved from it.
- `[x]` **LID-CORE-096**: The system SHALL NOT record reliance between nodes in `docs/arrows/index.yaml` except as the `blocks`/`blockedBy` work ordering derived from the design docs' `## Relies on` sections.

## Decisions Other Nodes Rely On

### Declaring reliance
- `[x]` **LID-CORE-143**: The system SHALL treat a node as relying on a decision another node owns whenever something in the node is changed, behaves differently, or comes out otherwise because of that decision, whatever its medium: code that computes with a value, tests that use another node's test helpers, prose written in a voice another node defines.

- `[x]` **LID-CORE-097**: When a design doc relies on a decision another node owns, the system SHALL list that reliance in a `## Relies on` section of that design doc, SHALL include the section only when it has at least one entry, and SHALL NOT also record the reliance as a list of dependents in the owner's design doc.
- `[x]` **LID-CORE-098**: When writing a `## Relies on` entry, the system SHALL name the owning node, point to the decision by the heading it sits under in the owner's design doc together with the owner's spec IDs where they exist, or, for an owner with nodes beneath it, the spec IDs of the descendants that carry the decision out, and state in one line what the relying node does with it.
- `[x]` **LID-CORE-099**: When the owner of a decision a node relies on is outside the repository, the system SHALL name that owner in the entry together with where its decision is published.
- `[x]` **LID-CORE-100**: The system SHALL NOT restate a decision's content in a `## Relies on` entry.
- `[x]` **LID-CORE-101**: The system SHALL NOT list in `## Relies on` intent that reaches a node from its ancestors, including rules an ancestor sets for some of its descendants; that intent is traced in the node's References section.
- `[x]` **LID-CORE-102**: The system SHALL declare a node's reliance only on what the owner's design doc and specs state, and SHALL NOT declare reliance on the owner's code (its internal functions, private storage, or file layout); reliance it finds on such code goes to the user under LID-CORE-127.
- `[x]` **LID-CORE-103**: When reliance on another node's decision shapes a requirement, and the reliance does not reach the node through a rule an ancestor states (LID-CORE-115), the system SHALL write the relying node's spec line to cite the owner's spec ID, or the owner's heading where the decision has no ID, rather than repeat the decision's content.
- `[x]` **LID-CORE-104**: The system SHALL NOT treat a citation made as reliance as placing the citing doc in the owner's segment; segment membership follows a spec's own ID prefix and the `@spec` annotations on tests and code.
- `[x]` **LID-CORE-105**: When a `## Relies on` entry's pointer no longer resolves, the system SHALL repair the pointer to where the decision now lives rather than drop the entry, SHALL move the entry to the node's References section where the decision now reaches the node from an ancestor (LID-CORE-101), SHALL bring the entry to the user when the decision no longer exists anywhere, and SHALL remove an entry only when the node no longer relies on the decision; whenever it revises a design doc, it SHALL check the doc's own entries this way in the same phase.
- `[x]` **LID-CORE-106**: When a change's cascade finds reliance in another segment that no entry declares, the system SHALL write the entry into that segment's design doc as part of the change, without a separate ruling.

### Pinning reliance in a test

- `[x]` **LID-CORE-107**: Where a node's behaviour depends on a decision another node owns, including content another node owns that reaches the node through a rule an ancestor states, and LID-CORE-111 does not apply, the system SHALL give the node a test in its own segment that drives the owner (or, for an owner outside the repository, its test double) through what the owner states and checks that the node still agrees with the decision.
- `[x]` **LID-CORE-108**: When writing a test that pins reliance, the system SHALL annotate it with the ID of the relying node's spec whose behaviour it pins, and not with the owner's spec ID, which would place the test in the owner's segment (LID-CORE-104); SHALL name in it the decision it pins, or, for content reaching the node through a rule an ancestor states, the rule; and SHALL name the test in the matching `## Relies on` entry where one exists.
- `[x]` **LID-CORE-109**: When writing a test that pins reliance, the system SHALL derive from the owner, through what the owner states, both the outcome the test expects and any test data whose size or shape the decision governs, so that the test still exercises the decision after it changes, and SHALL NOT copy the decision's current value into the test.
- `[x]` **LID-CORE-110**: The system SHALL write the test that pins a reliance in the change that declares the reliance, in Phase 5 with the node's other tests, or before the change completes when the reliance is first declared after Phase 5; this holds both when a change gives a node something new to depend on and when a cascade finds reliance that was never declared.
- `[x]` **LID-CORE-111**: Where no test can reach a reliance (a project without tests; a node whose output is prose another node's intent shapes, as a voice guide shapes a book's chapters; an external owner with no test double), the system SHALL say in the `## Relies on` entry that the reliance is unpinned.
- `[x]` **LID-CORE-112**: When an owner's decision changes in a way a relying node does not absorb, the system SHALL update the relying node's behaviour and each test that pins that reliance to the new decision, and SHALL NOT loosen, skip, or delete such a test to let the change pass.
- `[x]` **LID-CORE-144**: Where a node's tests rely on another node's test helpers, the system SHALL name in the `## Relies on` entry the node's tests that call them as the reliance's pin, and SHALL NOT add a test that re-checks what a helper does; where a node states test helpers for other nodes to use, the system SHALL check in that node's own tests that each helper does what the node states.
- `[x]` **LID-CORE-145**: When a `## Relies on` entry relies on a decision of a node with nodes beneath it and no descendant's spec carries the decision out, the system SHALL bring the unrealized decision to the user, proposing the descendant whose specs should carry it out or a move of the decision down to that descendant.

### Rules that bind many nodes

- `[x]` **LID-CORE-113**: When the project decides that a class of nodes must follow a rule, the system SHALL state the rule once, as a decision of the lowest node whose subtree holds every node it binds, describing in the project's own words which of that node's descendants it binds.
- `[x]` **LID-CORE-114**: When the content of a rule that binds several nodes is owned by a node that is not an ancestor of every node the rule binds, the system SHALL give the node that states the rule a `## Relies on` entry pointing to that owner.
- `[x]` **LID-CORE-115**: When a rule an ancestor states shapes a requirement of a node it binds, the system SHALL write that node's spec line to cite the rule rather than restate it.

### Building new intent

- `[x]` **LID-CORE-116**: When a change adds a node, or gives an existing node something new to depend on, the system SHALL read the node's ancestors for rules that bind it.
- `[x]` **LID-CORE-117**: When a change adds a node, or gives an existing node something new to depend on, the system SHALL at the Phase 4 edge audit declare each reliance the node has on a decision another node makes (not only the new one, and not intent from its ancestors), pin it in Phase 5 where LID-CORE-107 applies, and re-check the node's existing `## Relies on` entries against LID-CORE-105.
- `[x]` **LID-CORE-141**: When reliance on a decision another node makes first appears in Phase 5 or 6, the system SHALL declare it, and pin it where LID-CORE-107 applies, before treating the change as complete, and SHALL show it at the stop of the phase where it appeared.

### Finding what relies on a change

- `[x]` **LID-CORE-118**: When the decisions a change alters are identified in Phase 2, the system SHALL search the whole project for what relies on them before concluding that the change stays inside its segment.
- `[x]` **LID-CORE-119**: The system SHALL treat a change as altering a decision when it changes the decision's spec text, meaning, a value, or a format; when it edits the implementing code so that what the code does changes; or when it renames, moves, splits, merges, or deletes the owning node or the heading the decision sits under.
- `[x]` **LID-CORE-120**: When searching for what relies on a change, the system SHALL cover design docs, spec files, tests, code, and other project text, and SHALL look for the changed spec IDs (including any the change retires or renumbers), the decision's distinctive terms (its names, field names, values and units, and the owning node's name and heading text), each of those values in the other forms a dependent is likely to hold it in (another unit, or a figure computed from it), and callers of the code that implements it.
- `[x]` **LID-CORE-121**: When the system leaves generated or vendored paths out of the search, it SHALL say so in one line at the Phase 2 stop; when, in a project too large to search in full, it leaves out terms too common to tell anything apart, it SHALL name them at the Phase 2 stop; and it SHALL leave out nothing else.

### Listing the dependents

- `[x]` **LID-CORE-122**: At the Phase 2 stop, the system SHALL list every node outside the segments the change itself sets out to alter that relies on a decision the change alters, declared or found, each with how it adjusts to stay true to what it relies on.
- `[x]` **LID-CORE-123**: When listing dependents, the system SHALL count a hit in the HLD or a sub-HLD as outside the change's segments, and SHALL list the hits it checked and found unaffected as checked, in one line per node however many hits that node holds.
- `[x]` **LID-CORE-124**: When a later phase, or the adjustment of a dependent, alters a decision the list of dependents did not cover, the system SHALL search again, extend the list, and show the extension at that phase's stop before going on.

### Carrying the cascade

- `[x]` **LID-CORE-125**: Except where LID-CORE-126 through LID-CORE-128 send a dependent to the user, the system SHALL carry the change through each listed dependent's design doc, specs, tests, and code at the same phases as the change's own levels, without asking the user whether to propagate it.
- `[x]` **LID-CORE-126**: When a change splits a meaning a dependent relied on, or leaves the dependent more than one sensible way to follow the new decision, the system SHALL bring how the dependent adjusts to the user as a spec fork, at the stop where it is found, and SHALL NOT adjust that dependent's specs, tests, or code until the user rules; declaring the dependent's reliance (LID-CORE-106) is not an adjustment.
- `[x]` **LID-CORE-127**: When code that relies on a decision the change alters, or whose reliance the system is declaring, depends on something the owning node never stated, the system SHALL bring it to the user with two remedies to choose between: the owner states it as a decision, or the dependent stops depending on it.
- `[x]` **LID-CORE-128**: When a file no node claims relies on a decision the change alters, the system SHALL show the user its location and ask which node it belongs to.
- `[x]` **LID-CORE-129**: When the arrow is inconsistent, whether the current change created the inconsistency or found it, the system SHALL repair it, or bring it to the user when the design docs leave the repair open, before treating the change as complete, and SHALL NOT leave it as a note in the completion report.

### Advice on boundaries

- `[x]` **LID-CORE-130**: The system SHALL NOT treat a dependency between nodes, on its own, as a reason to merge or restructure them.
- `[x]` **LID-CORE-131**: When completing a change that touched two or three segments, as LID-CORE-132 counts touching, the system SHALL check each pair of them for repeated co-change, which holds when, of the five most recent changes that touched either segment of the pair, at least three touched both.
- `[x]` **LID-CORE-132**: When counting co-change, the system SHALL treat a merged pull request as one change where the project merges through them and a commit otherwise, SHALL count the change being completed as the newest, and SHALL count a change as touching a segment when it alters the segment's design doc or spec file or a file carrying one of its `@spec` annotations, but not when its only edit to the segment is a `## Relies on` entry in the segment's design doc.
- `[x]` **LID-CORE-133**: When counting co-change, the system SHALL count a change that touches two or three segments for each pair among them, and SHALL leave a change that touches four or more out of the count, as if it were not a change.
- `[x]` **LID-CORE-134**: The system SHALL skip the co-change check when the project has no version control, or when fewer than five changes, counted together, have touched the pair's two segments since either segment's boundary last moved.
- `[x]` **LID-CORE-135**: When the co-change signal fires, the system SHALL raise it once, with the changes as evidence, a concrete alternative boundary, and the cost of moving to it (the spec IDs and annotations rewritten), and SHALL offer the user three choices: restructure now as part of the change, keep the boundary, or defer it to an arrow-maintenance run; when one change flags several pairs, the system SHALL raise them in one prompt, each pair with its own evidence, alternative, cost, and three choices.
- `[x]` **LID-CORE-136**: When the user keeps a boundary the co-change signal flagged, the system SHALL record the choice, the alternative, and the user's reason as a row in the Decisions & Alternatives table of the lowest node that dominates both segments; when the user gives no reason, the system SHALL suggest one and SHALL record it only if the user agrees.
- `[x]` **LID-CORE-137**: After the user rules on a pair the co-change signal flagged, the system SHALL NOT raise that pair again until three further changes have each touched both segments.
- `[x]` **LID-CORE-138**: When the co-change signal fires in a project that does not use the arrow-maintenance overlay, the system SHALL mention once per session that the overlay's audits track signals like this over time.

## Bug Fixes and Overrides

- `[x]` **LID-CORE-036**: When fixing a bug, the system SHALL walk the full arrow — locating where behavior diverged from intent and cascading from there — rather than short-circuiting to a code change.
- `[x]` **LID-CORE-037**: When the user overrides a phase requirement (skipping EARS, skipping tests, fixing code without walking the arrow), the system SHALL warn about the drift risk and honor the override.

## Brownfield LLD Content

- `[x]` **LID-CORE-038**: When authoring an LLD for a reverse-engineered component, the system SHALL use the standard LLD template and section structure and mark inferred decisions with `[inferred]` in the Rationale column, leaving it off a decision whose intent a comment, doc, or commit message states plainly, and removing the marker as the user confirms or refutes the inference.
