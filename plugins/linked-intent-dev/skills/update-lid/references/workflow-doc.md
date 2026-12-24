<!-- GENERATED FILE — do not edit here.
     Assembled from the linked-intent-dev plugin (version 1.5.1) at release.
     Changes belong upstream (in the plugin) or in this project's instruction file.
     Re-sync via /update-lid where available; otherwise see LID's setup guide,
     https://github.com/jszmajda/lid/blob/main/docs/setup.md -->

# LID Workflow (vendored)

The full linked-intent-development workflow, vendored for agent harnesses without a plugin system. Read this before making code changes in this project. The reference material this workflow cites (`references/...` paths) is appended as sections at the end of this document — the content is here, not in a references directory. Mentions of the `update-lid` skill, `/arrow-maintenance`, and `/lid-coach` name LID plugin skills a harness without a plugin system does not have; this project is already set up, so treat them as pointers to the LID repository rather than steps to run.

---

# Linked-Intent Development

This skill guides a structured linked-intent development workflow. LID's goal is to narrow the agent's output distribution to the user's latent intent — specs, tests, and linkage together make the arrow of intent walkable, and the workflow's stops are where the agent's interpretation meets the user's intent for reconciliation.

## Three rules govern every phase

**Stop and iterate at every phase boundary.** After completing each phase below, present it — the phase output in full, or an authorized inspector's summarized findings (see *Specification and inspection instruments* below) — incorporate numbered feedback, and proceed only on explicit approval. Each stop is mandatory; the stops are the mechanism realizing the HLD tenet *Every phase is inspected*. Skipping stops is the single most common way this workflow degrades into a rush. (Carveout: command-mode skills that execute a single directed pass, like `/arrow-maintenance`'s audit-and-update, are not phase-structured in this sense and do not pause mid-pass. This workflow is generative; phases here produce intent, so every boundary gets a stop — unless the user has expressly authorized a consolidated cadence: a warned override, an opt-in experiment they have declared, or the one-file form.)

**Run a coherence pre-flight before starting or resuming implementation.** When picking up work — new session, returning to a change, cascading from an upstream change — verify that the HLD, LLDs, EARS specs, and tests are mutually coherent for the segment about to be touched:

- Do the EARS specs trace to the current LLD?
- Do the tests trace to the current EARS specs?
- Does the LLD still reflect the HLD's architecture?
- Does each of the segment's `## Relies on` entries still point to a heading the owner has, and to spec IDs that exist (for a grouping node, its descendants')?

If drift is detected, fix the docs first, then implement (*Cascade and inconsistent arrows* says what you repair and what goes to the user). A resumption check prevents one session's drift from being compounded into the next session's change.

**Write docs as their fresh author.** Every HLD, LLD, and EARS spec produced by these phases must read as if authored fresh today, by someone who knew only the current intent and nothing of this conversation. As you draft or revise a doc, run the test on each line — would that fresh author put it on the page? Three residues fail it: narration of how the intent changed; meaning that only resolves for someone who was in this conversation; and answers or rebuttals that exist only because we discussed the question here. The keep-side is load-bearing too — rationale, considered alternatives, and constraints a fresh author would independently write stay; they are present intent, not residue. Record rejected alternatives and why in the LLD's Decisions & Alternatives table, not as asides in body prose. This is the *docs carry current intent* tenet. Write in the project's own domain language — name components, segments, and specs with the words the user and the codebase already use, not generic or LID-imposed labels. This is the *Speak the project's language* tenet.

## Specification and inspection instruments

Two kinds of intent work run through the phases, verified differently: **specifying** (Phases 1–3: turning latent intent into written spec — checked against what the user actually meant) and **inspecting the cascade** (the stops and the Phase 4–6 checks — checking downstream rungs against the spec). Each admits more than one instrument; offer the choice conversationally. There is no configuration for it.

**Specifying — follow the user's grain.** Drafting-then-review works one document at a time: draft the artifact whole, the user reviews it whole. Elicitation works one concept at a time: raise a single aspect, the user responds to just that, and the document accretes from the answers. Match the user's current grain — a user who answers one aspect of a draft and ignores the rest is asking for elicitation; whole-document feedback means draft-review is working. Switching mid-artifact is normal. When eliciting: one aspect per exchange, real tradeoffs with concrete examples, confirm understanding before recording a choice, and keep it short — an easy-to-click menu that hides the real decision is worse than no menu.

**Inspecting — the user chooses the inspector.** Default: the user reads each phase's output at its stop. On the user's authorization: a **zero-context reader** (given only the arrow artifacts, never the conversation, so it cannot inherit the builder's blind spots — the coach's cold-read pass and the experimental blind differential are this family) or a **delegated inspector** (a subagent reviewing the phase output in the user's place). Inspection may also be **relocated out-of-band**: the user lands the change on a branch and leans on the project's existing review process (a pull-request review). Relocation is scoped to what the review will actually read — a code-focused review covers only the code rungs, so the intent phases keep their full in-session ruling unless the review explicitly covers the intent artifacts. The stops still run in-session, and a review finding that reveals an *intent* gap walks the arrow like any bug.

Three rules hold whatever the instruments:

- A delegated inspector's findings are never applied silently — present them summarized and focused at the stop; a pass means "no counterexample found," not proof. On a clean pass, name where the inspector looked hardest and offer the user a spot-check of that raw output — ruling on a clean pass means sampling, not ratifying an empty report.
- A spec or draft that admits more than one reading always goes back to the user — only they hold the latent intent — at whatever phase the fork is discovered, before further tests or code land against either reading. A fork found after tests exist is surfaced with the affected tests named.
- Delegation changes *who inspects at a stop*, never *how many stops there are*. The user can still override anything, per *the user is always right — with warning*.

**Judgment still reaches the user, however inspection is set up.** Judgment is what the user brings to the pair. When they delegate inspection, consolidate stops, lean on out-of-band review, or let work run largely on its own, the moments that need their judgment still happen; they just stop being shown by default. So when you meet one, bring it to them at that phase's stop, or right away if you cannot proceed without it. Do not settle it on their behalf, and do not leave it buried in an inspector's findings.

These kinds come up often. The list is not complete: any call that is recognizably the user's (a preference, a priority, a risk only they can weigh) goes to them too.

- **Spec fork**: a spec or draft admits more than one reading.
- **Unsettled choice**: the change needs a decision no document makes.
- **Tenet or goal conflict**: a mechanism works against one of the project's own tenets or goals.
- **Cross-node contradiction**: two design nodes say incompatible things.
- **Rung mismatch**: an EARS spec says more or less than its design node.
- **Code drifts from spec**: code or tests do something no spec says, or miss something one does.
- **Missed cascade**: an upstream change leaves downstream intent stale.
- **Wrong attachment level**: a decision sits below a node for which making it is a design choice, or a term sits below a node that uses it.
- **Under-captured decision**: a choice a cold reader would question has no record they could reconstruct it from.
- **Hard to undo**: the change moves or deletes data, migrates a schema, or has an external effect that cannot simply be reverted.
- **Unpinned invariant**: a rule the design depends on has no test (or proof) holding it.

Three of these are differences from intent: rung mismatch, code drifting from spec, and missed cascade. Where the design docs settle what the artifact should be, repair it as part of the change and show the repair at the stop; what they leave open (a spec that says more than its design node, tests or code that do something no intent covers) waits on the user (*Cascade and inconsistent arrows*).

Apart from repairs the design docs settle, which you make and name at the stop, bring all of these to the user by default; when unsure, ask. The user decides how much of this they want to check, based on the risk as they see it. A tool that handles their money may need everything checked; a game made for fun may need very little. They usually say so in conversation, sometimes as prose in their instruction file. Follow what they said, and keep it to the work they said it about: letting some judgment go for a research prototype does not carry over to the product it will join. If you notice a pattern, such as them waving through every cascade question, name it and ask whether to treat it as their preference; do not start applying it on your own.

Spec forks and hard-to-undo changes need more than that. Treat either as let go only when the user says so about that kind specifically, never because they want fewer interruptions in general.

**Capability flags — bring the user in where your model is known to miss things.** `references/capability-flags.md` lists kinds of judgment that eval evidence shows some models reliably miss at a given reasoning effort. Check whether a flag applies to you by placing yourself in its lookup as the file directs: by the model your harness or the user names, never by your own sense of which model you are; with no row of your own, by a tested earlier or smaller relative's row; and if nothing places you, treat every flag as applying. When a phase's work touches a flagged area, do your best work there as usual, then at that phase's stop name the area and what the user should check — e.g., "Please check this LLD's mechanisms against the HLD tenets yourself; models configured like me are known to miss contradictions like that." Send that judgment to the user even if they have authorized another inspector at that stop, because an inspector running on the same model has the same gap, and even if they had let that kind of judgment go, telling them why. If they have seen the flag and still prefer to let it go, follow that. Say it once, plainly — it routes one judgment to the user; it does not qualify the rest of your work. If the file lists a tendency for your configuration (a lean in something the user already decides, such as offering decision docs too readily), mention it once when that behavior comes up. When no flag applies to you, including when the file lists none, say nothing about capability flags.

## Delegation discipline

Discipline does not travel by ambient context. A subagent dispatched to perform phase work receives only its prompt — not this skill, not the instruction file, not the conversation. Embed the phase's obligations in the dispatch prompt itself.

For implementation work (Phases 5–6): the EARS spec ID(s) in scope, the tests-first gate ("write failing tests first; do not proceed to code until they fail as expected"), the `@spec` annotation requirement, and the reliance those specs carry: the `## Relies on` entries they depend on, and what the search found relying on them. For a Phase 2 probe: what the probe targets. For a delegated inspector: the spec(s) it inspects against and the requirement to return summarized, focused findings. For every dispatch, whatever the phase: the obligation to surface, not resolve, ambiguity — a spec that admits more than one reading comes back as a question, never as a silently chosen reading. A dispatched agent that itself dispatches carries these obligations into its own dispatch prompts — the rule travels with the work. When a phase gains a new obligation, dispatches of that phase's work carry it.

## Mode-aware triggering

Every LID project declares its mode in its instruction file (the project's `AGENTS.md`, or `CLAUDE.md` under Claude Code) under the `## LID` block's `- Mode:` bullet. Defaults to Full if the block or bullet is missing or malformed (surface a one-line warning).

- **Full LID**: the skill triggers broadly — any prompt that could result in a code change is in scope.
- **Scoped LID**: additionally checks whether the files or subsystems the prompt touches fall within the declared scope. Scope is declared in the instruction file under a `## LID Scope` section, as a list of gitignore-style glob patterns to include and an optional list to exclude. If every file the prompt touches is outside scope (in the exclude list, or not in the include list), the skill does not trigger. If any touched path is in scope, the skill triggers. For prompts that reference no specific paths, default to triggering and ask the user to confirm when ambiguous. When the `## LID Scope` section is missing or empty in a Scoped-mode project (misconfiguration), fall back to treating all prompts as in-scope and surface a warning suggesting `/update-lid` to declare scope.

## Newcomer tour

LID offers a short introduction, the tour, to a person meeting it for the first time. How the offer looks, how to read the person's answer, and how to record it are in `references/tour-offer.md`. The tour itself is in `references/tour.md`, and the topics a person can go further into are in `references/tour-topics.md`.

- **Offer it at first contact.** In two situations, before your first message to the person, check whether the memory your harness already placed in your context shows that this person has met LID before: a record of the LID tour, or other memories of them working with LID. Don't search for it. If it doesn't, read `references/tour-offer.md` and follow it, which puts a card in your first turn with the person. The two situations:
  - Phase 1 bootstrap of a project with no LID setup;
  - the start of a change in a project whose instruction file has LID directives. In Scoped mode, if you need to ask whether the change is in scope, wait until the answer puts it in scope.

  Only you, the agent talking with the person, make the offer, and at most once in a session. A subagent you dispatch never does.
- **Notes during the first change.** When the person saw at least the first step of the tour in this session, add the tour's notes from `references/tour.md` at the moments it lists. A note never adds a pause or changes what a phase presents.
- **Any time.** When someone asks for the LID tour, or for one of its topics, read `references/tour.md` or the matching section of `references/tour-topics.md` and give it. When they ask how one part of LID works, read the matching topic in `references/tour-topics.md` and answer in two to four plain sentences drawn from it, without adding detail from elsewhere. Then offer that topic by its title, for example: "There's a short topic on this, 'How a change in a design reaches the code', if you'd like more." If you were in the middle of something, remind the person of it in one line the first time; while they keep asking, leave the reminder out.

## The six phases

### Phase 1 — HLD check (with bootstrap when needed)

**First, check whether the project is LID-configured.** If the instruction file has no LID directives AND no LID-shaped artifacts exist (no `docs/intent/` content, no `docs/high-level-design.md`, no `docs/arrows/index.yaml`), this is a fresh project — the user invoked `/linked-intent-dev` with a description of what they want to build. Apply the `update-lid` skill's bootstrap branch as a sub-step: create `docs/intent/`, create or append-to the instruction file (`AGENTS.md` canonical, with a `CLAUDE.md` alias — see the `update-lid` skill) with LID directives, add the `## LID` block (`- Mode:` default Full unless the user indicates Scoped, `- Version:` set to the installed `linked-intent-dev` version). For details, read that skill's SKILL.md. If you expect 50 specs or fewer, first recommend the one-file form (`references/one-file-form.md`).

Once configured, proceed with the HLD check: does a top-level HLD exist at `docs/high-level-design.md`? Does it cover the domain of the change? If the change alters the project's architecture, update the HLD first. If no HLD exists (fresh project), draft one from the user's description.

For consequential architectural changes (a new approach, a significant trade-off, a new mode) — and on a fresh-project HLD draft — before committing to a full HLD **sketch 2–3 competing options** (~200 words each, naming downstream consequences) and present them for user selection. When they select, decide how the choice is recorded (see *Decision docs*). Surfacing decisions as *choices among alternatives* — rather than as the agent's best guess — is the primary edge-detection mechanism at the HLD level.

When drafting or revising the HLD, **elicit tenets**: surface the few decisions that could reasonably go more than one acceptable way, ask the user which way to lean, and record each as a one-line tie-breaker under `## Tenets`. Apply the defensible-opposite test before proposing one — if the reverse of the tenet is absurd rather than a choice a different project could reasonably make, it is a platitude and resolves nothing; drop it. Apply a second test too: a tenet leans a class of decisions no spec anticipates — if the candidate reads as a triggered action (*when X, do Y* with a definite outcome), it is a spec, not a tenet; route it to EARS rather than the tenet list, even when its opposite is defensible. Apply a third rule to the survivors — form: a tenet stays a one-line lean. When a genuine tenet carries operational elaboration (how to apply it, steps to run), record only the lean under `## Tenets` and route the elaboration into workflow guidance — a user project's instruction file, or the governing skill when editing LID itself. Apply the three in order: platitude test, spec test, form rule. A tenet is edge detection for choices no spec will anticipate. Surface the load-bearing ones you can see and invite more; do not interrogate the user for an exhaustive set.

When drafting an HLD for a project that has no spec IDs yet, **test the structure with expected changes** while it is still cheap to move: ask the user for a few changes they expect to make, walk each through the proposed structure, and report how many segments each would touch.

Whatever you draft, verify the HLD reads **context-free**: rationale present, alternatives named, no reliance on conversation context that won't travel to the next session.

See `references/hld-template.md` for standard HLD sections.

**STOP for user review.**

### Phase 2 — LLD check or draft

Does a leaf LLD exist for the intent component being changed?

If not, draft one using the template at `references/lld-templates.md`.

The design layer is a recursive tree, and "HLD" and "LLD" are **roles by position**: the root is the HLD, the leaves are the LLDs that own EARS, and a component with enough internal depth to outgrow one doc is promoted to a **sub-HLD** — HLD-shaped for its subtree, owning no EARS of its own — with child components beneath it. Depth-2 (one HLD over a flat set of leaf LLDs) is the default; nesting is a triggered exception. So a single large LLD is a candidate for promotion to a sub-HLD, not automatically a smell — weigh promotion when a leaf outgrows itself rather than splitting reflexively.

When a node looks like it holds more than one thing, choose its shape by the *kind* of multiplicity, not the size of the doc. Two forces shape the tree, pulling opposite directions on purpose: **split out what is independent; consolidate what is bounded.** A concern that spans components and carries design decisions of its own (monitoring, security, a cost strategy) is an independent arrow: model it as its own node, on which dependent nodes declare their reliance in their own design docs (see *Decisions other nodes rely on*) — never as labels spread across many nodes or a side catalogue. Within one bounded component, the pull reverses — consolidate: if the parts share parent intent a parent doc should hold, **promote** to a sub-HLD over child leaves; if they are distinct intents with no shared parent, they are **sibling leaves**, each owning its own prefix; if they are merely categories of one component's intent — requirement types like errors, security, or performance *within that component* — keep one leaf and fold them into within-leaf `<LEAF>-<TYPE>` facets. The test between the two forces: does the concern carry its own design decisions spanning components (own node), or is it a sorting of one component's requirements (facet)? The deciding test for promotion is whether the parent doc would carry real intent or just a table of contents: a categorical grouping is a taxonomy label, not a sub-HLD.

In complex projects multiple LLDs may look semantically relevant. Do not silently pick — surface the candidate leaf LLDs with their scopes and ask the user which applies.

If a leaf LLD exists, confirm coherence with the change and update as needed.

When the change needs an LLD-level choice with real tradeoffs that no document settles, sketch 2–3 options naming their downstream consequences, as in Phase 1, and let the user select before drafting the LLD around it. When they select, decide how the choice is recorded (see *Decision docs*).

**Put each decision and term where everything that uses it can see it.** A decision belongs at the lowest design node whose subtree contains everything it affects: if making it is itself a design choice for sibling nodes, it rises to their shared parent; if a sibling only relies on it (reading, displaying, or conforming to it), leave it at the node that makes it, do not raise it, and declare the sibling's reliance in the sibling's own design doc. Terms follow the same rule, and they flow down the arrow, never up. If a parent or sibling needs a term a leaf coined, move its definition up to their shared ancestor (the HLD, for a term the whole project uses). Before coining a term at all, prefer a plain descriptive phrase: a coined term is worth its definition only when several nodes need the same exact concept, and a reader who skips the definition will misread it. If a move crosses a segment boundary, raise it with the user instead of moving it silently.

When the change adds a node, or gives an existing node something new to depend on, read the node's ancestors for rules that bind it.

**Find what relies on the change.** Once you know which decisions the change alters, search the whole project for what relies on them before concluding that the change stays inside its segment: design docs, spec files, tests, code, and other project text, for the changed spec IDs (including retired or renumbered ones), the decisions' distinctive terms (names, field names, values and units, each value also in the other forms a dependent is likely to hold it in), and callers of the code that implements them. Reliance never declared exists only where it is used. At the Phase 2 stop, **list the dependents**: every node outside the segments the change itself sets out to alter that relies on an altered decision, declared or found, each with how it adjusts to stay true to what it relies on. A hit in the HLD or a sub-HLD counts as outside; list nodes you checked and found unaffected as checked, one line each. Carry the change into the dependents' design docs along with the change's own (*Cascade discipline*). `references/relies-on.md` § Finding what relies on a change and § Listing the dependents say what counts as altering a decision, what the search may leave out, and how to say so.

After drafting or substantially revising an LLD, run an **LLD-level edge-case probe**: a list of "what happens when..." questions pointed at *this LLD's own gaps* — missing state transitions, unstated invariants, unspecified API error shapes, ordering assumptions inside the component. (Cross-component and cross-spec interactions come later in Phase 4, not here.) When a subagent is available, delegate the probe to the subagent for cleaner, less-biased coverage. Present the gap list; the user triages which gaps to fix in the LLD vs. defer as open questions.

Verify the LLD reads **context-free**: the Decisions & Alternatives table has filled-out Rationale columns, alternatives considered are named, and the prose doesn't rely on assumptions only present in the conversation. A reader without your chat history should be able to follow the design.

**STOP for user review.**

### Phase 3 — EARS spec draft or update

Every LLD change produces a corresponding EARS update. See `references/ears-syntax.md` for format.

- Spec IDs are stable. Revisions mutate text, not IDs, unless scope genuinely changes.
- Deleted IDs are not reused — git preserves the history.
- Delete specs that are no longer wanted rather than marking them obsolete.
- EARS requirement content lives only in the node's `{node}-specs.md` — never defined in a design doc, except in the one-file form. Design docs may cite spec IDs; they never carry requirement lines, status markers, or in-place definitions of what an ID requires.
- Where a decision another node owns, or a rule an ancestor states, shapes a requirement, the spec line cites it (the owner's spec ID, or its heading where it has no ID) rather than restating its content. A line that cites the decision and also repeats a value, threshold, or condition it sets still restates it. A citation leaves the spec in its own segment.

After drafting or revising specs, run **post-draft consistency verification**:

- **Coverage** — are there behaviors described in the LLD that have no corresponding EARS spec?
- **Contradiction** — do any specs say different things about the same behavior?
- **Implicit scoping** — are any specs phrased as universal when they actually apply only to one context? When the current change adds a new mode or variant, audit sibling specs for scope that was implicit when only one variant existed. See `references/ears-syntax.md § Scope Disambiguation` for the litmus.
- **Context-free reading** — read each spec as if you have no conversation context. Are scopes explicit (no reliance on the surrounding section name to disambiguate)? Are conditions concrete (no "as we discussed" assumptions)? Specs travel by `grep`, so each line has to stand alone.

Present a brief consistency report alongside the specs.

**STOP for user review.**

### Phase 4 — Intent-narrowing edge audit

Distinct from the Phase 2 LLD-level probe in what it targets. Phase 2 asked "what's under-specified in *this LLD*?" — structural gaps inside one component. Phase 4 asks "given the LLD + specs *together*, where could the agent's interpretation diverge from what the user meant?" The targets here are **cross-spec and cross-segment**:

- Interactions between this LLD's specs and a sibling segment's specs (who owns what state?), starting from the Phase 2 list of dependents: check each one's adjustment against the drafted specs, and bring to the user any dependent whose adjustment is unclear.
- When the change adds a node, or gives an existing node something new to depend on: declare each reliance the node has on a decision another node makes (not only the new one, and not intent from its ancestors), and re-check its existing `## Relies on` entries (`references/relies-on.md` § Building new intent).
- Specs that read cleanly in isolation but admit two different behaviors when composed with another spec in the same segment.
- Namespace or feature-prefix ambiguity (does spec X apply to mode A, mode B, or both?).
- Sequencing ambiguity across specs (if A and B are both required, does order matter?).
- Places where the user's latent intent is probably narrower than what the specs literally allow.

Ask the user to resolve these *before* tests are written. LID's fundamental purpose — narrowing the agent's output distribution to the user's latent intent — is carried by this step more than any other.

**Divergence probe (per-spec).** The target list above is compositional; each new or changed spec line also gets probed individually. Generate 2–3 deliberately divergent plausible readings — what a blind implementer could take this line to require — and surface only the genuine forks for user resolution. Do not rely on introspection ("does this look ambiguous?"): the distribution that would miss the ambiguity is the one being asked. Use the most context-independent reader available — in-context generation is the floor; when subagents are available, delegate to blind readers given *only* the spec text, never the conversation; where the platform allows, use an equivalently capable model from a different provider. Land each fork's resolution as a narrowing edit or a new atomic spec line — never a compound "shall X and Y".

**STOP for user review.**

### Phase 5 — Tests first

Write tests **before** the code that satisfies them, per the HLD's intent-preloading rationale.

- Tests carry `@spec` annotations citing the EARS IDs they verify.
- Place the `@spec` annotation on the test that directly exercises the spec's behavior, not on every inner assertion.
- Do not proceed to code until tests exist and fail in the expected way.
- **Pin reliance.** Where a node's behaviour depends on a decision another node owns (including reliance the cascade found undeclared), add a test among the node's own, where a test can reach it (otherwise the entry says the reliance is unpinned), that drives the owner (or an outside owner's test double) through what the owner states and checks that the node still agrees. Annotate it with the relying node's spec ID, not the owner's; name the decision in it, and the test in the `## Relies on` entry; derive what it expects, and any data the decision sizes or shapes, from the owner rather than copying today's value. Tests that call another node's test helpers are that reliance's pin. When the owner's decision changes, move the pin with it; never loosen, skip, or delete it to let the change pass. Detail: `references/relies-on.md` § Pinning reliance in a test.
- Reliance that first appears in this phase is declared, pinned where pinning applies, and shown at this stop: a test that comes to use another node's value, say, or another node's test helpers. Helpers get an entry of their own, pointing to the heading where their owner states them, even when the node already relies on that owner for something else; the entry names the tests that call them as its pin. Do not write a test that checks what a helper itself does (that it stores what it is given, or clears what it held): its owner checks that. A node that offers test helpers to other nodes states in its design doc what each one does, and checks in its own tests that each does it.
- When this work is delegated to a subagent, the dispatch prompt embeds these obligations — see *Delegation discipline*.

**STOP for user review.**

### Phase 6 — Code

Implement. Code carries `@spec` annotations placed at the **entry point of the behavior's implementation graph** — the topmost function or module that owns the specified behavior, not every helper in its subtree. When a behavior spans multiple subsystems (e.g., UI + API + database), annotate at the entry point in each subsystem.

Reliance that first appears in code is declared, and pinned where pinning applies, before the change is complete, and shown at this stop. When an edit at this or any phase alters a decision the list of dependents did not cover (a format the code produces, say), search again, extend the list, and show the extension at that phase's stop before going on.

On completion, run **coherence verification** (below).

## Coherence verification

Two layers at the end of Phase 6.

**Structural checks (deterministic; soft-block completion):**

1. All of the project's tests pass, not only the changed segment's: a test that pins reliance sits in the dependent's segment, where a run scoped to the change never reaches it.
2. Every `@spec` annotation in the changed files points to a spec ID that exists in a spec file.
3. Every behavioral EARS spec cited by the LLD has at least one test citing it.
4. No spec file references a deleted spec ID.
5. Every listed dependent that needs adjusting has been adjusted, as listed or as the user ruled, or left as it is by the user's ruling.

*Soft-block* means the skill will not consider the change complete until these pass, and surfaces failures clearly. The user can override per the user-is-always-right tenet — LID is not a linter or CI gate. The skill makes the cost visible; the user decides.

When the project declares a coherence-check script under `## LID Tooling` in the instruction file, invoke that script, take its output as authoritative for the checks it performs, and perform the remaining structural checks in-prompt. The declaration is a `Coherence check:` entry naming the script. Without one, or when the path it names does not exist, perform all the checks in-prompt.

**Semantic checks (agent judgment):**

1. Do each touched segment's specs, as updated, describe behavior consistent with the LLD? Read every spec in the segment, not only the ones you changed.
2. Does the LLD, as updated, match the HLD's architecture?

Re-read each adjacent level of the arrow for the whole of each segment the change touched, since drift you didn't cause is repaired or brought to the user as much as drift you did. Produce a short report: for each spec/LLD/HLD pair, either "consistent" with a one-line justification or "needs review" with a specific point of tension. When you can state the tension as a specific inconsistency between two named passages (this spec line contradicts or goes beyond that LLD passage; this LLD decision contradicts that HLD tenet), it is an inconsistent arrow like any other: repair it or bring it to the user, as *Cascade and inconsistent arrows* says, before the change is complete. Only a judgment you can't pin to two passages, such as a sense that the specs have drifted from the LLD's emphasis, is surfaced for review without blocking, since "match" at the prose level is judgment, not a theorem. If you're unsure whether you can name the passages, treat the finding as specific.

**Boundary check.** When the change touched two or three segments, check each pair of them for repeated co-change before calling it complete, as `references/relies-on.md` § Advice on boundaries counts it, and raise the signal only as that section says. A dependency between nodes is, on its own, no reason to merge or restructure them.

## Decision docs

Most design decisions are recorded as a row in the relevant LLD's Decisions & Alternatives table. A few earn a full **decision doc** — a standalone artifact laying out a decision's context, criteria, options, and selection at enough resolution that a future cold reader can re-run the judgment. A decision doc lives two lives: drafted, it is a position built to structure debate — through the PR that carries it on a team, or with the agent in a solo session; finalized, it memorializes that deep work so the rest of the system's intent can lean on it.

Apply the test from the **landed** state, not the deliberation: *would a cold reader of the result find the choice non-obvious — question it, or be tempted to reverse it?* — not *was it hard to decide?* A decision that was contested while you worked but reads as obvious or native once it lands needs **neither a doc nor a row**; the structure documents itself, and recording a settled-obvious choice is the residue the *docs carry current intent* tenet strips. Add a **table row** when a cold reader would wonder "why this?" and a line settles it. Offer a **full decision doc** only when the choice stays genuinely live — a reader would re-litigate it without the competing options and criteria. Decision docs are rare; a directory full of them is a smell.

**When to offer one.** Run this test when the user settles a choice among options you sketched (Phase 1 or Phase 2), judging the design as it will land. If the choice will stay live for a cold reader (credible options traded against more than one criterion, and other design nodes about to be sized around the result), offer once to record it as a decision doc, with a Decisions row as the alternative. For a choice the HLD owns, the "row" is an entry in the HLD's Key Design Decisions section; add the section if it is missing. Write the doc only if the user accepts, then link it from the owning node's Decisions row. Do not offer one for a choice one option dominates, that an inherited constraint settles, or that affects only its own node, however long the debate ran. People who are offered a doc tend to say yes whether or not they need it, so keep the offer for choices that clear this bar; otherwise record the row, or nothing, without asking.

A decision doc lives in the owning node's `decisions/` directory (`docs/intent/<segment>/decisions/` for a segment-level decision, `docs/decisions/` for a project-level one), is owned by that node, and carries no EARS IDs. See `references/decision-doc-template.md` for structure, the earns-its-place heuristic, and the fit-verdict format.

## Cascade discipline

**Cascade** means: when a change is made at one level of the arrow, the levels *downstream* are reviewed and updated in the same session so adjacent levels stay coherent. An LLD change implies potential spec/test/code changes; an HLD change implies potential LLD/spec/test/code changes.

**Within one arrow segment — one LLD, its spec file, and the tests and code whose `@spec` annotations name its EARS IDs — cascade is free.** Update downstream levels in the same session without further confirmation.

**Cascade follows reliance across segments.** A node in another segment that relies on a decision the change alters is part of the change: carry the change through each listed dependent's design doc, specs, tests, and code at the same phases as the change's own levels, without asking whether to propagate it, and write the `## Relies on` entry for reliance you found undeclared. Three kinds of dependent go to the user instead, at the stop where you find them: a dependent whose adjustment is unclear, because the change splits a meaning it relied on or leaves more than one sensible way to follow (a spec fork: leave its specs, tests, and code alone until the user rules, but still declare its reliance); code that depends on something the owner never stated (the user chooses: the owner states it as a decision, or the dependent stops depending on it); and a file no node claims (show its location; ask which node it belongs to). Detail: `references/relies-on.md` § Carrying the cascade.

**Pause before deciding for another segment.** When a change would push a new decision, term, or obligation into another segment's own intent, rather than keeping that segment in step with a decision it already relies on, pause and ask the user before propagating it. A segment that would have to take on something it does not have for the change to work (a new field in its public interface, a new output, a new duty) is taking new intent, however small the edit; one that only has to keep following a decision it already relies on is being kept in step. Real LLDs are uneven, and new intent pushed across a boundary unchecked propagates incoherence from under-specified regions into well-specified ones. A boundary limits where you decide without asking, never where you look: whether a change reaches other segments is established by searching, never assumed from where the change starts.

**A decision belongs where its substance lives.** When a decision's substance sits in one segment but implementing it obligates a sibling segment, record the decision in the segment that owns its substance, and declare the sibling's reliance on it in a `## Relies on` section of the sibling's design doc. Only a decision whose making is itself a design choice for the siblings rises to their shared parent. (A component's internal subprocess split lives in its own LLD even though a sibling consumes the contract it creates; a decision that rewrites the EARS ID format the HLD defines belongs at the root.)

An arrow segment is the territory owned by one **leaf** LLD, and its boundary is the **leaf prefix** — the full root-to-leaf path that identifies the segment. Because EARS IDs are path-concatenated, the boundary check is a prefix comparison: specs sharing the leaf prefix are in the same segment; specs whose path diverges at any earlier point belong to a different segment. When two unrelated leaves would collide on a path prefix, ask the user to disambiguate the position rather than silently coalescing them.

**HLD-originating cascade.** A change at the HLD fans out across every segment beneath it, and one at a sub-HLD across the segments in its subtree; review each affected LLD against the change in turn. A segment that only has to stay true to the changed decision (it uses a value the HLD sets, or follows a rule it states) is carried the way a dependent is, without a ruling, and goes to the user only where how it should adjust is unclear. Where the change is a new stance for a segment, one the segment must make decisions of its own to absorb, pause at that segment to confirm the change lands cleanly before cascading to its specs, tests, and code: one pause per segment that takes a new stance.

**Cascade and uncommitted work.** When cascade would touch files the user has uncommitted changes in, warn with a description and proceed only after confirmation.

**Cascade and inconsistent arrows.** Arrows are often inconsistent: a partial cascade from a prior session, code that misses or contradicts a spec, a failing test, a `## Relies on` pointer that no longer resolves. Specs, tests, and code realize the intent the design docs hold, so where one of them differs from intent the design docs cover, repair it as part of the current change, whether or not this change caused it, and name the repair at the stop of the phase where it lands. Bring to the user instead, without repairing it, what the design docs leave open: design docs that disagree with each other, a spec that says more than its design doc, tests or code that do something no intent covers, a mode transition left part-way, scoped arrows that overlap. A difference counts as covered only when the design docs plainly settle what the artifact should be; when that is unclear it goes to the user too, as does a repair that is hard to undo. Settle repairs and questions before the change is complete, never as a note in the completion report; a user who wants a repair kept out of the change is overriding a phase requirement (warn, then honour it). Repair what you come across; systematic inconsistency-hunting belongs to the `arrow-maintenance` overlay.

**Lifecycle events.** When cascade implies a split, merge, or rename of a segment, hand off to the `arrow-maintenance` skill, whose *Lifecycle events* section holds the mechanics.

**The overlay's index.** Where the arrow-maintenance overlay is present, a change inside a segment updates that segment's `docs/arrows/index.yaml` entry (status transitions, `next`, `drift`) by the schema in the arrow-maintenance skill's `references/index-schema.md`. Leave `audited` and `audited_sha` as they are: they record the last audit, and the next audit uses them to find what changed since. An audit record older than the change is not drift, so don't note it in `drift` or `next`. When the change edits a `## Relies on` section, regenerate the `blocks`/`blockedBy` lists of the segments involved from it; the index records reliance in no other way.

## Decisions other nodes rely on

Each decision has one owner, the design node that makes it. A node relies on a decision another node owns whenever something in the node is changed, behaves differently, or comes out otherwise because of that decision, whatever the medium: code that computes with a value, tests that use another node's test helpers, prose written to a voice another node defines. `references/relies-on.md` holds the rules; read it whenever you write or repair a `## Relies on` entry, pin reliance in a test, state a rule that binds many nodes, or search for and carry a change into what relies on it. In short:

- **The relying node declares it** in its own design doc's `## Relies on` section, which the doc carries only when it has an entry. An entry names the owning node (for an owner outside the repository, also where its decision is published), points to the decision by the heading it sits under in the owner's design doc together with the owner's spec IDs where they exist, says in one line what this node does with it, and names its pin or says it is unpinned. It never restates the decision's content. The owner keeps no list of the nodes that rely on it.
- **Only what the owner states.** A node relies only on what the owner's design doc and specs state, never on its code (internal functions, private storage, file layout). Intent from ancestors, including rules an ancestor sets for some of its descendants, is traced in References, not listed under `## Relies on`.
- **A grouping node's decisions** take effect through its descendants' specs, so an entry relying on one names the grouping node and its heading, and adds those specs' IDs. When no descendant's spec carries the decision out, it is unrealized: bring it to the user with a proposal for which descendant should, and meanwhile write the entry with a note that it awaits that answer (the reference's *A decision no spec carries out*).
- **Entries stay true.** Whenever you revise a design doc, check that its own entries still resolve. Repair a pointer that no longer resolves rather than drop the entry, as the reference's *Entries stay true* says; remove an entry only when the node no longer relies on the decision.
- **A rule that binds many nodes** is stated once, as a decision of the lowest node whose subtree holds every node it binds, saying in the project's own words which descendants it binds; the nodes it binds cite it rather than restate it, in their design docs as in their specs, pin in their own tests any of its content another node owns that their behaviour depends on, and a descendant it does not bind needs no mention of it.

## Bug fixes

Bug fixes are not a special case. They walk the arrow like any other change: find where behavior diverged from intent, determine whether intent needs to change / is already expressed but wrong / was never expressed at all, and cascade from there.

Fixing code without walking the arrow is a bypass — warn but do not block, per the user-is-always-right tenet.

## User overrides

If the user says "skip EARS here," "skip tests for this change," or otherwise overrides a phase requirement, warn about the drift risk and honor the override. The user is always right; make the cost visible.

## Brownfield LLD content

LLDs for reverse-engineered components use the **same template and section structure** as greenfield LLDs. What varies is the content's starting state:

- **Decisions & Alternatives** table entries carry `[inferred]` in the Rationale column when the decision was inferred from code rather than found written down; a decision whose intent a comment, doc, or commit message states plainly needs no marker. As the user confirms or refutes the inference, the `[inferred]` marker is removed and the rationale is written out.
- **Open Questions & Future Decisions** holds observed-but-unexplained behaviors and technical debt found during reconnaissance.
- **Major sections** may describe current state alongside intended behavior when they differ; flag divergence explicitly.

The LLD matures in place under the standard cascade discipline — no migration command or graduation step.

## `@spec` annotation pattern

```typescript
// @spec AUTH-UI-001, AUTH-UI-002
export function LoginForm({ ... }) { ... }
```

Place at the entry point of the behavior's implementation graph, not on every helper. Test files:

```typescript
// @spec AUTH-UI-010
it('validates email format before submission', () => { ... });
```


## Reference files

- `references/ears-syntax.md` — EARS syntax, spec ID format, scope disambiguation.
- `references/lld-templates.md` — LLD structure template.
- `references/hld-template.md` — HLD standard sections template.
- `references/decision-doc-template.md` — decision-doc structure, the earns-its-place heuristic, and the fit-verdict format.
- `references/relies-on.md` — decisions other nodes rely on: declaring, pinning, and finding reliance, carrying a change into what relies on it, rules that bind many nodes, and advice on boundaries.
- `references/one-file-form.md` — a very small project's whole design in one file.
- `references/capability-flags.md` — kinds of judgment some models are known to miss, and at which configurations; read when checking whether to bring the user in.
- `references/tour-offer.md` — the newcomer tour's offer: who sees it, the card, how to read answers, and the memory record.


---

<!-- Appended reference: ears-syntax.md -->

# EARS Syntax Reference

EARS (Easy Approach to Requirements Syntax) provides structured patterns for writing unambiguous, testable requirements.

**Source**: https://alistairmavin.com/ears/

---

## Spec File Format

Specs live beside their design doc as `{node}-specs.md` within the node's folder under `docs/intent/`, with status markers. Each requirement is one line:

```markdown
- [x] **{ID}**: {Requirement statement}
- [ ] **{ID}**: {Requirement statement}
- [D] **{ID}**: {Requirement statement}
```

### Status Markers

- `[x]` — **Implemented**: Code and tests exist that realize this spec
- `[ ]` — **Active gap**: Should be implemented, work to do
- `[D]` — **Deferred**: Correct intent, not needed yet (e.g., scaling optimization not needed at current user count)

### Removing Specs

**Delete specs that are no longer wanted.** Do not mark them — just remove the line. Git preserves history if the rationale needs to be recovered later. A spec's presence means the intent is current; absence means the intent was withdrawn.

### Example

```markdown
## User Authentication

- [x] **AUTH-UI-001**: The system shall display a login button on the home screen.
- [x] **AUTH-UI-002**: When the user taps the login button, the system shall navigate to the authentication flow.
- [ ] **AUTH-API-001**: The system shall validate JWT tokens on every authenticated API request.
- [D] **AUTH-API-002**: Where multi-factor authentication is enabled, the system shall require a second factor.
```

---

## Semantic ID Format

**An ID is the root-to-leaf path, an optional within-leaf type/area segment, and a zero-padded number.** The path segments are tree positions; the prefix *is* the position up to the leaf that owns the spec. At depth-2 — one HLD over a flat set of LLDs, the default — the path is a single segment, so an ID is `{LEAF}-{NNN}` (`AUTH-001`, `CART-003`) or, with a within-leaf facet, `{LEAF}-{TYPE}-{NNN}` (`AUTH-UI-001`, `CART-API-012`). As the tree deepens, the path extends one segment at a time: `PEVAL-RUN-014` for the runner under prompt-eval, `PEVAL-PERF-LOAD-003` for load-testing under performance under prompt-eval.

- **The path encodes ancestry up to the leaf.** Read left to right, the path names the owning leaf and every ancestor up to the root. The cascade boundary is the *leaf's* path: two specs whose leaf paths differ belong to different segments.
- **A leaf may append one within-leaf type/area segment.** After the leaf path, a project MAY add a single facet segment that groups specs *inside* that leaf — `AUTH-UI-001` (leaf `AUTH`, UI facet), `ENGINE-LEDGER-001` (leaf `ENGINE`, ledger area). The facet is not a tree node and not a cascade boundary; it is an in-leaf grouping convention. This is the long-standing `{FEATURE}-{TYPE}-{NNN}` shape.
- **A subtree greps by construction.** Because the path *is* the position, `grep PEVAL-PERF` gathers the whole performance subtree and `grep PEVAL-RUN` gathers the runner leaf, facet and all. Prefix-grep gathers specs and code regardless of where the path/facet split falls.
- **The leaf's `prefix:` frontmatter is authoritative for where the path ends.** The path/facet boundary is not always parseable from the ID string alone (`AUTH-UI-001` could be leaf `AUTH` + facet `UI`, or a leaf at path `AUTH-UI`). The owning leaf declares its EARS prefix in `prefix:` frontmatter; that frontmatter, with `index.yaml` when the overlay is present, is the bridge from an ID to its design doc. Prefix-grep still gathers specs and code without it.

Constraints:

- **Global uniqueness across the project.** Two specs cannot share an ID. Path concatenation enforces this by construction — two leaves in different parts of the tree have different paths.
- **Grep-friendliness.** IDs use uppercase letters, digits, and hyphens only. No other characters. `grep "PEVAL-RUN-014"` should find every annotation, test, and spec-file citation of a given ID, and a prefix grep should gather a subtree or a leaf.
- **ID stability.** Ordinary growth — adding or refining specs within a segment — never renames an ID. IDs are stable **except under a deliberate, tooled re-parent or rename**, which rewrites the affected paths across spec files, docs, and `@spec` annotations together as one atomic operation (owned by the arrow-maintenance plugin). Revisions mutate text, not IDs. Deletion is permanent; the number is not recycled.
- **Numbering on conflict.** When drafting a new spec whose path already exists, surface the collision rather than silently picking — most often the new spec belongs at a deeper segment, which extends the path and resolves the conflict.

Keep IDs stable — don't renumber when inserting requirements.

---

## EARS Requirement Patterns

### 1. Ubiquitous (always true)

**Pattern**: "The system shall..."

```
- **CART-UI-001**: The system shall display the item count in the cart icon.
```

### 2. Event-Driven (triggered by action)

**Pattern**: "When [trigger], the system shall..."

```
- **CART-UI-002**: When the user taps "Add to Cart", the system shall add the item and show a confirmation.
```

### 3. State-Driven (while condition is true)

**Pattern**: "While [state], the system shall..."

```
- **CART-UI-003**: While the cart is empty, the system shall display an empty state message.
```

### 4. Optional (feature-dependent)

**Pattern**: "Where [feature enabled], the system shall..."

```
- **AUTH-OPT-001**: Where biometric auth is enabled, the system shall prompt for Face ID before checkout.
```

### 5. Unwanted (error handling)

**Pattern**: "If [unwanted condition], then the system shall..."

```
- **CART-UI-004**: If the network request fails, then the system shall display cached data with an error banner.
```

---

## Scope Disambiguation

A spec should be interpretable correctly even if found via grep without its surrounding section or file context. The dangerous anti-pattern is a spec that **reads as a universal rule but is actually scoped to a specific mode, variant, or context** — it becomes an implementation trap when a second variant is added.

### Checklist

1. **Name the scope in the WHEN clause.** If a spec applies to a specific mode, pass, or context, state it explicitly — don't rely on the section header.
2. **Litmus test:** "If a second variant of this behavior existed, would this spec still be unambiguous?" If no, the scope is implicit and needs to be stated.
3. **Cross-file domain concepts:** When a spec references a concept defined in another spec file, include a brief parenthetical — not a full definition, but enough to prevent a plausible-but-wrong implementation.
4. **Decisions another node owns:** When a requirement is shaped by a decision another node owns, or by a rule an ancestor states, cite it — the owner's spec ID, or the heading it sits under where it has no ID — rather than restating its content. A restated decision gives a change at the owner nowhere to land. The citation leaves the spec in its own segment: segment membership follows the spec's own ID.

### Watch ubiquitous specs

Ubiquitous specs ("The system shall...") are most vulnerable — they have no WHEN clause to carry scope. Ask: is this truly ubiquitous, or does it just feel that way because there's currently only one context?

### Examples

**Bad** — sounds universal, actually scoped to one notification channel:
```
- **NOTIF-BE-003**: Notifications shall use a 30-second delivery timeout.
```

**Good** — scope is explicit:
```
- **NOTIF-BE-003**: Both email and push notifications shall use a 30-second delivery timeout.
```

**Bad** — cross-file concept with no inline context:
```
- **CART-API-012**: When processing retry queue items, the system shall implement a 500ms delay between requests.
```

**Good** — parenthetical prevents wrong interpretation:
```
- **CART-API-012**: When processing retry queue items (failed payment attempts re-queued after gateway timeout), the system shall implement a 500ms delay between payment gateway requests.
```

**Bad** — restates a decision the payments node owns:
```
- **CART-API-013**: When a payment has failed 3 gateway attempts, the system shall remove it from the retry queue.
```

**Good** — cites the decision:
```
- **CART-API-013**: When a payment reaches the retry limit PAY-RETRY-002 sets, the system shall remove it from the retry queue.
```

---

## Code Annotations

Reference specs in implementation:

```typescript
// @spec CART-UI-001, CART-UI-002
export function CartIcon({ ... }) {
  // Implementation
}
```

In tests:

```typescript
// @spec CART-UI-002
it('adds item to cart on tap', () => {
  // Test implementation
});
```

---

## Traceability

In implementation plans, map specs to phases:

```markdown
## Phase 1: Core Cart UI
Specs: CART-UI-001 through CART-UI-010
```


---

<!-- Appended reference: lld-templates.md -->

# LLD Templates Reference

Low-Level Designs (LLDs) document component-specific technical decisions. LLDs are **pure design documents** — they describe *how* things work, the constraints, trade-offs, and decisions. They do not track implementation status.

An LLD is a **leaf of the design tree**: it owns its segment's EARS specs and sits under an HLD (the root) or a sub-HLD. "LLD" is a role by position, not a fixed type — the template below is a **starting point**, not a rigid shape. A node carries the sections it needs; flat depth-2 (one HLD over a flat set of LLDs) is the default. When a leaf LLD outgrows itself — its intent differentiating into sub-parts that each warrant their own design — it **promotes into a sub-HLD** with child LLDs beneath it (see the HLD template reference); the promoted node sheds its EARS to those children, since only leaves own specs.

**Frontmatter.** Every LLD carries two pointers: `parent:` names the node above it (the root HLD at depth-2, or a sub-HLD when nested), so the tree is walkable upward; `prefix:` carries the EARS namespace the leaf owns — its full root-to-leaf path — so a reader knows its spec namespace (`AUTH-*`, or `EXP-BIDIFF-*` when nested) without grepping. The directory and file names are human-readable and need not equal this prefix (`arrow-maintenance/maintenance.md` may own prefix `SCALE-MAINT`); `prefix:` is the authoritative bridge from the human name to the namespace, and it marks where the leaf path ends — a spec ID may append an optional within-leaf type/area segment and a number after the leaf prefix (`AUTH-UI-001`). A pure-prose leaf that owns no EARS omits `prefix:`. (Grouping sub-HLDs also carry `prefix:` — the namespace they root — per the HLD template reference.)

```markdown
---
parent: high-level-design
prefix: AUTH
---
```

Implementation status is tracked in:
- **Spec files** (`{node}-specs.md`, beside each design doc under `docs/intent/`) via `[x]`/`[ ]`/`[D]` markers on EARS specs
- **Arrow docs** (`docs/arrows/`) via coverage tables (if using arrow-maintenance plugin)

## Greenfield vs. Brownfield

The template below is used for both greenfield LLDs (authored before implementation) and brownfield LLDs (reverse-engineered from existing code). There is no separate brownfield template. What varies is the *content's starting state*:

- **Brownfield Decisions & Alternatives** rows carry `[inferred]` in the Rationale column when the decision was inferred from code rather than found written down; a decision whose intent a comment, doc, or commit message states plainly needs no marker. As the user confirms or refutes the inference in subsequent sessions, the `[inferred]` marker is removed and the rationale is written out.
- **Brownfield Open Questions & Future Decisions** holds observed-but-unexplained behaviors and technical debt discovered during reconnaissance. These migrate into Decisions, into specs, or into a planned remediation as the user engages with the code.
- **Brownfield Major sections** may describe current state alongside intended behavior when the two differ — flag divergence explicitly rather than pretending the code matches intent.

As a brownfield LLD matures through normal LID cascades, inferred content becomes authored content. No migration or "graduation" step is needed — the LLD evolves in place.

## File Location

Every node is a **directory** under `/docs/intent/`, named for the node. A leaf LLD `foo` is `docs/intent/foo/foo-design.md`, with its EARS beside it as `foo-specs.md` and a `decisions/` dir if it has decision docs. At the default depth-2, each LLD is one such folder directly under `docs/intent/`:
- `docs/intent/user-authentication-flow/user-authentication-flow-design.md` (+ `user-authentication-flow-specs.md`)
- `docs/intent/payment-processing-pipeline/payment-processing-pipeline-design.md`
- `docs/intent/offline-sync-strategy/offline-sync-strategy-design.md`

**The directory layout mirrors the design tree's structure (node-as-folder).** A sub-HLD `foo` is the directory `docs/intent/…/foo/` holding `foo-design.md` plus a child directory per child — e.g. a `billing` sub-HLD is `docs/intent/billing/billing-design.md` with child directories `invoicing/` (holding `invoicing-design.md` + `invoicing-specs.md`) and `payments/`. A leaf and a sub-HLD have the same shape, distinguished only by whether the folder holds a `-specs.md` (leaf) or child directories (sub-HLD). When a leaf promotes into a sub-HLD, its `-specs.md` goes away — the EARS move down into the new leaf children — and child directories appear beside its `-design.md`. Directory and file names are human-readable and need not equal the EARS prefix; each node's `prefix:` frontmatter carries it (see the EARS syntax reference). Decision docs follow `references/decision-doc-template.md`.

## Standard Structure

```markdown
# [Component Name]

## Context and Design Philosophy

Why this component exists and guiding principles.

## [Major Section 1]

Technical details...

## [Major Section 2]

Technical details...

## Decisions & Alternatives

For each significant design choice, record what was chosen, what was considered, and why. This section preserves context for future sessions — if requirements change, the team can revisit a specific decision rather than re-exploring the entire design space.

This table is the sanctioned home for rejected alternatives and why they were trimmed. A "we considered X and rejected it because Y" note belongs here, where a fresh author choosing the current design would independently record it. The same note as a defensive aside in body prose ("there is no separate X…") is residue under *docs carry current intent* — the rationale is legitimate; only its placement makes it keep-worthy here and a fossil elsewhere.

| Decision | Chosen | Alternatives Considered | Rationale |
|----------|--------|------------------------|-----------|
| (decision point) | (selected approach) | (brief list) | (why this direction) |

## Open Questions & Future Decisions

### Resolved
1. ✅ Decision made with rationale

### Deferred
1. Decision to make during implementation

## Relies on

- (what this node does with the decision) (`owning-node` § Heading in its design doc, OWNER-SPEC-ID). Pinned by `test_name` in `path/to/test`. *(or: Unpinned.)*

## References

- Intent this node inherits from its ancestors, including rules an ancestor states for a class of nodes that binds it
- Related docs, external resources
```

**`## Relies on`** lists each decision this node relies on that another node owns, one entry per decision. A node relies on a decision whenever something in it is changed, behaves differently, or comes out otherwise because of that decision: code that computes with a value, tests that use another node's test helpers, prose written in a voice another node defines. Each entry names the owning node, points to the decision by the heading it sits under in the owner's design doc together with the owner's spec IDs where they exist (for an owner with nodes beneath it, the descendants' spec IDs that carry the decision out), says in one line what this node does with it, and names the test that pins it or says it is unpinned. An owner outside the repository is named with where its decision is published. Rules for the section:

- Include it only when it has an entry.
- Point to the decision; never restate its content, so a change at the owner has one place to land.
- Rely only on what the owner's design doc and specs state, never on its code.
- Intent from ancestors goes in References, not here.
- Keep no list of the nodes that rely on this one, in this doc or anywhere else: each dependent declares its own reliance.

```markdown
## Relies on

- Alerting reads the sync failure count from each log record (`logging` § Log record format, LOG-FMT-003). Pinned by `test_alert_follows_logged_failure_count` in `tests/alerting/test_rules.py`.
```

The workflow skill's `references/relies-on.md` gives the full rules, including how entries stay true and how reliance is pinned in a test.

**Test helpers for other nodes.** A node whose design offers test helpers for other nodes' tests to use states, under a heading of its own, what each helper does, and checks in its own tests that each does what it states. Other nodes' tests rely on them through that statement.

## When to Use Narrative vs Structured Format

### Use Narrative Format For:

**Complex constraint interactions** - When multiple requirements interact:

```markdown
## Offline Buffering Strategy

The offline buffer must balance three competing constraints: reliable
persistence across app crashes, efficient upload resumption, and minimal
battery impact during background sync. IndexedDB provides the persistence
foundation, storing metadata including uploadId and progress markers. When
network drops mid-upload, the multipart session preserves server-side state
while the client maintains enough context to resume without re-uploading
completed parts. The 5MB part size represents a deliberate trade-off between
retry cost (smaller parts mean less re-upload on failure) and request overhead
(larger parts mean fewer HTTP round-trips).
```

**Multi-service orchestration** - When showing flow between components:

```markdown
## Processing Pipeline

Order processing flows through three phases, each with distinct error handling
requirements. Phase 1 (validation) tolerates retry since it's idempotent - the
same input always produces the same result. Phase 2 (payment) requires careful
state tracking because payment gateway calls are expensive and partially-
completed transactions should be preserved. Phase 3 (fulfillment) uses database
transactions to ensure atomic updates across Orders, Inventory, and Shipping.
```

### Use Structured Format For:

**API contracts and interfaces**:

```markdown
## API Endpoints

| Endpoint              | Method | Request          | Response        |
| --------------------- | ------ | ---------------- | --------------- |
| `/orders`             | POST   | OrderCreateReq   | OrderConfirm    |
| `/orders/{id}`        | GET    | -                | Order           |
| `/orders/{id}/status` | GET    | -                | OrderStatus     |
```

**Configuration and thresholds**:

```markdown
## Rate Limiting Thresholds

**Per-user limits**:
- Standard tier: 100 requests/minute
- Premium tier: 1000 requests/minute
- Enterprise tier: Custom

**Global limits**:
- Burst: 10,000 requests/second
- Sustained: 5,000 requests/second
```

**State enumerations**:

```markdown
## Order States

- `pending` - Created, awaiting payment
- `paid` - Payment confirmed
- `processing` - Being prepared
- `shipped` - In transit
- `delivered` - Complete
- `cancelled` - Order cancelled
```

## Visual Diagrams

Include ASCII diagrams for UI layouts:

```markdown
## Visual Hierarchy

┌─────────────────────────────────────┐
│ My Orders                     [⚙]   │ ← Top nav
├─────────────────────────────────────┤
│ Active│History│ Returns             │ ← Tab bar
│ ██████│       │                     │
├─────────────────────────────────────┤
│ Order #12345              In Transit│ ← Order card
│ ┌─────────────────────────────────┐ │
│ │ 2 items · $47.99                │ │
│ │ Arrives: Jan 22                 │ │
│ └─────────────────────────────────┘ │
│              [Track Order]          │ ← CTA button
└─────────────────────────────────────┘
```

## Design Decision Documentation

Capture the "why" alongside the "what":

```markdown
## Decision: Payment Provider

**Chosen**: Stripe

**Rationale**: Stripe provides comprehensive fraud detection, handles
PCI compliance, and offers a well-documented API. The 2.9% + $0.30 fee
is competitive and predictable. Their webhook system enables reliable
async processing.

**Alternatives considered**:
- PayPal: Higher fees for our volume, more complex integration
- Square: Better for in-person, weaker for online-only
- Adyen: Enterprise pricing not cost-effective at our scale
```

## Section Depth Guidelines

- Keep sections focused on single concerns
- Use H2 for major sections, H3 for subsections
- If a section exceeds ~100 lines, consider splitting
- Link to separate reference docs for detailed specs


---

<!-- Appended reference: hld-template.md -->

# HLD Template Reference

A project's High-Level Design (HLD) is the **root of the design tree** — the single top-level document that answers *what* and *why* for the whole project. One HLD per project. File location: `docs/high-level-design.md`.

The same shape also appears *below* the root. When a subsystem grows too deep for one LLD, it promotes into a **sub-HLD**: an HLD-shaped document that is the root of its own subtree, holding that subtree's problem, approach, and key decisions while parenting its children. "HLD" and "LLD" are roles by position in the tree, not fixed types — this template is a starting point for any node acting as a tree root or grouping node, which carries the sections it needs. A sub-HLD **owns no EARS**; it delegates specs to its child LLDs (see the LLD template reference). Depth-2 — one HLD over a flat set of LLDs — is the default; sub-HLDs are a triggered exception, not a requirement. A *merely categorical* grouping — a label with no shared parent intent a parent doc should hold — is **not** a sub-HLD: its members stay flat leaves (it may still group them for navigation, as `index.yaml`'s `taxonomy` field does). The test is whether a parent design doc *should* exist, not whether one already does — write a parent where shared intent warrants it; keep things flat where it does not.

**Non-root pointers.** A sub-HLD carries a `parent:` pointer naming its parent node (so the tree is walkable upward) and a `prefix:` carrying the EARS namespace it roots. The directory and file names are human-readable and need not equal that prefix; `prefix:` is the authoritative bridge from the human name to the namespace. Its child LLDs extend the prefix and own the actual specs — the sub-HLD owns none directly — but `prefix:` lets a reader grep the whole subtree (`grep EXP`). The root HLD has neither pointer.

**File placement — node-as-folder.** Every node is a directory. A sub-HLD `foo` is `docs/intent/…/foo/` holding `foo-design.md` plus a child directory per child — e.g. a `billing` sub-HLD is `docs/intent/billing/billing-design.md` with child directories `invoicing/` and `payments/`. (A leaf is the same shape, additionally holding `foo-specs.md`.) Promoting a leaf to a sub-HLD adds child directories beside its `-design.md` and moves its EARS down into the new leaf children. (See the LLD template reference for the matching detail.)

```markdown
---
parent: high-level-design
prefix: EXP
---
```

## Standard sections

The HLD uses these sections. In **Full LID**, every section is filled. In **Scoped LID**, sections may be explicitly marked `*(not yet specified)*` rather than filled with placeholder prose — gaps are visible rather than hidden.

````markdown
# High-Level Design: {Project Name}

## Problem

The problem this project exists to solve. What is broken, who suffers, why now.

## Approach

How the project solves the problem in general terms. If there are multiple load-bearing approaches (a core mechanism plus secondary disciplines), name each as its own sub-section.

## Target Users

Who the project serves. Concrete postures or roles, not demographics. What they need and at what cost.

## Goals

What success looks like — specific, falsifiable when possible. Prefer outcomes over outputs.

## Non-Goals

What this project explicitly is not. Useful boundary — makes it easier to say "no" to surface growth.

## Tenets

One-line tie-breakers: which way the project leans when a decision has two defensible answers and no spec covers it. A tenet is forward-looking — it governs choices the arrow has not reached yet — which makes it distinct from Key Design Decisions, which record choices already made, and from specs, which fix a definite action at a known trigger. A tenet leans a class of unforeseen choices; a candidate phrased as *when X, do Y* is a spec — route it to EARS, not the tenet list, even when its opposite is a defensible choice. The discriminating test is the **defensible opposite**: a real tenet's reverse is a choice a different project could reasonably make. "We prefer X over Y" where Y is absurd is a platitude, not a tenet, and resolves nothing. A tenet stays a one-line lean: operational elaboration (how to apply it, steps to run) routes into workflow guidance — the project's instruction file or governing skill — not into the tenet text. State each as a single line and order them so that when two conflict, the higher one wins. A short HLD has two or three load-bearing tenets, not a manifesto.

```markdown
- **Boring over clever.** When a problem has a well-worn solution and a novel one, prefer the well-worn one unless the novel one is decisively better — a future maintainer should not have to reverse-engineer ingenuity.
- **Fail loud, not silent.** When an operation cannot complete correctly, surface the failure rather than degrading quietly.
```

## System Design

High-level architecture: major components, how they fit, what boundaries separate them. Mermaid diagrams preferred for structural views; ASCII for UI mockups when needed.

## Key Design Decisions

Load-bearing choices and the reasoning behind them. Each decision names the alternatives considered and why this direction was chosen. Prefer a few deep decisions with clear rationale over many shallow ones.

A rule that a class of this node's descendants must follow is one of its decisions, stated once here or under whatever heading fits: the rule, and which descendants it binds, in the project's own words. It is stated at the lowest node whose subtree holds every node it binds, so it sits in a sub-HLD when its whole class lies in that subtree. The nodes it binds trace it in their References and cite it in their specs rather than restate it.

```markdown
### Background jobs log in the shared record format

Every component that runs a background job writes its log in the shared record format, so alerting can read any job's log the same way.
```

## Relies on

Decisions this node relies on that another node owns, one entry per decision: the owning node, the heading the decision sits under in its design doc with its spec IDs where they exist (for an owner with nodes beneath it, the descendants' spec IDs that carry the decision out), one line on what this node does with it, and the test that pins it or a note that it is unpinned. An owner outside the repository (a vendor's API, another repository, a published standard) is named with where its decision is published. An entry points to the decision and never restates it. When this node states a rule whose content another node owns (the record format above), it points to that owner here, unless the owner is an ancestor of every node the rule binds. Include the section only when it has an entry. The workflow skill's `references/relies-on.md` gives the rules.

```markdown
- Background jobs log in the record format the logging component defines (`logging` § Log record format, LOG-FMT-001). Unpinned.
```

## Success Metrics

How you know the project is working. Where possible, describe falsification signals — conditions under which the project would be judged broken.

## FAQ (optional)

Questions the team has answered often enough that the answer belongs in the HLD.

## References

Prior art, linked specs, related projects, external docs. A sub-HLD also traces here the intent it inherits from its ancestors, including rules an ancestor states for a class of nodes that binds it.
````

## Notes

- **Keep it short enough to re-read.** An HLD that sprawls beyond ~2000 lines stops being an orientation doc. Push detail down into child LLDs; when a single subsystem's detail outgrows one LLD, promote it into a sub-HLD with its own child LLDs.
- **Docs carry current intent, written to be read cold.** When the HLD changes, update in place and delete what's wrong. Write it as if authored fresh today from current intent alone — no narration of how it changed, no meaning that needs the conversation that produced it, no rebuttals to questions only a past discussion raised. Rationale and considered alternatives that a fresh author would independently write stay; they are present intent, not history.
- **Diagrams.** Mermaid is the default for structural, flow, state, and ERD diagrams — renders natively on GitHub and is token-efficient for agent consumption. ASCII is the convention for UI mockups. Detect existing project conventions first; ask once if unclear.
- **Trade-off sketches.** When drafting a new HLD or making a consequential architectural change, first sketch 2–3 competing options (~200 words each with downstream consequences) and present them for user selection before committing to a full draft. See the `linked-intent-dev` skill's Phase 1 guidance.
- **Test the structure before spec IDs fix it.** When drafting an HLD for a project with no spec IDs yet, ask the user for a few changes they expect to make, walk each through the proposed structure, and report how many segments each would touch. Structural advice is cheapest now.
- **Non-Goals earn their place.** An explicit non-goal that constrains future surface growth is worth more than a vague goal.
- **Tenets are elicited, not assumed.** When drafting or revising the HLD, surface the few decisions that could reasonably go more than one acceptable way and ask the user to state a preference. See the `linked-intent-dev` skill's Phase 1 guidance.

## Scoped-LID variant

For Scoped LID projects, mark unspecified sections explicitly:

```markdown
## System Design

*(not yet specified)*

## Success Metrics

*(not yet specified — scope is too narrow for project-level metrics; see LLD for scope-specific success criteria)*
```

Leaving a section unfilled is better than filling it with placeholder prose — agents can tell which parts of the intent are authored and which are still gaps.


---

<!-- Appended reference: decision-doc-template.md -->

# Decision Doc Template Reference

A **decision doc** records a single design decision at high enough resolution that a future reader can *re-run the judgment* if circumstances change — not just learn what was chosen. It is the expanded form of a Decisions & Alternatives table row, reserved for the few decisions that earn it. Decision docs are **rare**.

## When one earns its place (the earns-its-place heuristic)

> **Apply the test from the landed state, looking forward — not from the deliberation, looking back.** The question is *not* "was this hard to decide?" Plenty of decisions are contested while the work is in flight and then read as **obvious, even native, once they land** — the structure ends up self-evidently the way it had to be. The question is: **once this lands, would a cold reader of the result find the choice non-obvious — would they question it, or be tempted to reverse it, not knowing why it went this way?**

That yields three outcomes, not two:

- **Record nothing.** The choice is obvious or native once it lands; the structure documents itself. Writing down a settled-and-obvious decision is the same residue the *docs carry current intent* tenet strips — a fresh author of the landed system would not explain why the natural shape is natural.
- **A Decisions & Alternatives row.** A cold reader would plausibly wonder "why this?", and one line of rationale settles it (one option clearly dominates, or an inherited constraint eliminated the rest).
- **A full decision doc.** The choice stays genuinely *live*: a cold reader would re-litigate it without the full tradeoffs laid out — competing options weighed against criteria — and the decision required deep work whose memory the rest of the system's intent leans on.

Competitive options scored against weighted criteria are a *symptom* that a doc may be warranted, not the test itself — the test is the reader's forward-looking need. A debate having happened is likewise a symptom, not the test — a table row can come out of a long argument. A directory full of decision docs is a smell.

## Where it lives

A decision doc lives in the `decisions/` directory of the node that owns it:

- **Segment-level decision** → `docs/intent/<segment>/decisions/<name>.md`.
- **Project-level (HLD) decision** → `docs/decisions/<name>.md`, parallel to `docs/intent/`.

Name it for the decision (`namespace-structure.md`, not `001.md`). The decision doc is **owned by the design node whose decision it is** — it shares that node's position in the tree, owns no EARS specs, and carries no spec IDs. The owning design doc links to it from its Decisions & Alternatives table.

A decision belongs where its **substance** lives, even when implementing it obligates a sibling segment — record it there; the sibling declares its reliance on it in its own design doc's `## Relies on` section rather than co-owning it. Only a decision whose making is itself a design choice for the siblings rises to their shared parent (`docs/decisions/`, when that parent is the HLD).

## Lifecycle

While the decision is open it is a **plan-space working artifact** — options live, discussion present. Its first life is to *facilitate* that debate: on a team, drafted as a position and argued in the PR that carries it; solo, argued in the working session with the agent. Finalizing — merging, or committing the settled doc — begins its second life: the durable reasoning lands here, the transient deliberation is shed, and the doc memorializes the decision made. Like every LID doc, it is **written to be read cold**: present tense, no narration of how the discussion unfolded, no "we decided X after Y raised Z." "Options in the domain" means *the options that exist in this problem space*, not a chronology of what was proposed when.

## Frontmatter

```yaml
---
node: {owning-segment}        # the node whose decision this is — a segment, or high-level-design for a project-level decision
---
```

A decision doc carries no `status` field. Its presence in `docs/` *is* its acceptance — deliberation happens in plan-space, so a doc only lands here once the decision is made (a doc on a branch under review is still in its first life — merging is the acceptance). A superseded decision is deleted and replaced, not flagged (mutation, not accumulation; git preserves the history).

When a decision builds on or relates to another — when it would be unintelligible without that premise — say so in **Context**: open with a one-line pointer to the decision it depends on. Keep this as freeform prose, not a fixed field; what a decision relates to varies too much to bind to a schema.

## Structure

```markdown
# Decision: {title}

## Context

Why the decision is needed, the background, and what's at stake if it's wrong.
A cold reader should understand why this decision exists from the domain itself —
not from when or by whom it was raised. No temporal framing ("forced now").

## Decision Elements

The machinery a future reader needs to re-run the judgment if circumstances change. Every
element must be able to **drive selection** — an element that all options pass, or score
equally on, is noise; cut it. A foundational invariant every option respects is background,
not a decision element.

Elements come in two forms:

- **Gates** — *binary* criteria (pass/fail). An option that fails a gate is eliminated, not
  merely scored down. A gate may be **doc-local** (a boundary this decision sets) or
  **inherited** (a standing constraint that applies at this node). Include a gate only if it
  eliminates an option actually in contention.
- **Weighted criteria** — graded considerations. Mark each with its importance:
  **major / moderate / minor** (a project may substitute its own ordered vocabulary as long
  as the ordering is unambiguous). Where a criterion's importance derives from a **tenet**,
  name the tenet — this is how decisions are made to *turn on* tenets. Tenets are engaged
  through the criteria (and named again in Selection); they get no section of their own. A
  decision that cites no tenet anywhere is a signal: either it is purely local, or the
  project is missing a tenet.

  Before finalizing the criteria, **probe for latent criteria the discussion has not
  surfaced** — the same latent-intent discovery the core LID workflow applies to
  specs. Ask what a thoughtful critic would weigh that no one has named yet,
  especially criteria that cut *against* the emerging recommendation. Criteria you
  surface and then eliminate need not be written down; criteria that survive and
  could move the decision must be.

## Options in the Domain

One `###` subhead per option — not a comparison table. Tables read cleanly with two
or three shallow criteria and collapse as criteria deepen; per-option prose keeps each
option's context attached to it. Each option carries:

- **Description** — what the option *is*, in enough detail that a reader with no access
  to the originating discussion can reconstruct it. Give each option its **strongest
  honest representation** — describe it as its advocate would. An option a future
  maintainer cannot understand from the text alone is under-described; this is the
  most common failure of this section.
- **Demonstration** *(optional)* — a concrete example (an ID, a snippet, a path)
  showing the option in action.
- **Analysis** — a bullet per element. Lead each bullet with a **verdict**, then the
  factual basis:
  - Constraints (gates): **passes** or **eliminated**.
  - Criteria: **strong / partial / weak** fit against the criterion.

  The verdict classifies the option's fit to *that element* — it is not a judgment of
  the option overall (every option is strong on some elements and weak on others).
  Keep the basis clause clinical: state what is true, don't editorialize ("fails the
  intent," "exactly what we want"). The three things stay separate — **importance**
  (major/moderate/minor) lives on the criterion, **fit** (strong/partial/weak) lives on
  the option↔criterion pair, and the **weighing** of fit against importance happens
  only in Selection.
- **Summary** *(optional)* — one neutral line naming the option's essential trade.

Hold a **high bar for "obvious."** Omit only what a cold reader would independently
know — not what the authoring conversation happened to surface.

## Selection

The option chosen, why it wins against the elements (especially the high-importance
criteria and any gate that shaped the option set), and the implications of committing: what
it forecloses, and what it obligates downstream. Name the tenet(s) the decision turns on —
or the tenet it is taken *against*, when a capability need overrides one — closing the
tenet-coverage loop opened in Decision Elements.

Judgment lives **here and only here**. It may be capricious if it must, but it is
strongly preferred to arise from the analysis above rather than override it. If the
recommendation contradicts the criteria, say so plainly — don't quietly reshape the
analysis to fit.
```


---

<!-- Appended reference: relies-on.md -->

# Decisions Other Nodes Rely On

Each decision has one owner: the design node that makes it. A node that relies on it declares that reliance in its own design doc, pins it with a test where its behaviour depends on it, and moves with it when it changes. When a decision changes, the nodes that rely on it are found by searching the project, never from a list the owner keeps: such a list goes stale while still reading as complete.

Read this file when you write or repair a `## Relies on` entry, write a test that pins reliance, state a rule that binds many nodes, add a node or give one something new to depend on, or search for and carry a change into what relies on it.

## What counts as reliance

A node relies on a decision another node owns whenever something in the node is changed, behaves differently, or comes out otherwise because of that decision, whatever its medium: code that computes with a value, tests that use another node's test helpers, prose written in a voice another node defines. A node is either self-contained or it relies on others; there is no lesser kind of use that goes undeclared.

- **Stated decisions only.** A node relies only on what the owner's design doc and specs state, never on the owner's code: its internal functions, private storage, or file layout. Only the stated decisions are the owner's to keep stable. Reliance you find on such code goes to the user (*Carrying the cascade*).
- **Ancestors are not listed.** Intent that reaches a node from its ancestors, including rules an ancestor sets for some of its descendants (*Rules that bind many nodes*), reaches it through the tree. The node traces it in its References section, not under `## Relies on`.

## Declaring reliance

A design doc that relies on a decision another node owns lists that reliance in a `## Relies on` section. The doc carries the section only when it has at least one entry. The owner never keeps a list of the nodes that rely on it, in a "Used by" section or anywhere else: only the dependent knows it depends.

Each entry holds:

- **the owning node**, by name; for an owner outside the repository (another repository, an external API, a vendor), its name together with where its decision is published;
- **a pointer to the decision**: the heading it sits under in the owner's design doc, together with the owner's spec IDs where they exist; when the owner has nodes beneath it, it owns no specs, so keep the owner and its heading and add the spec IDs of its descendants that carry the decision out;
- **one line on what this node does with it**;
- **its pin**: the test that pins the reliance, or a note that it is unpinned (*Pinning reliance in a test*).

```markdown
## Relies on

- Alerting reads the sync failure count from each log record (`logging` § Log record format, LOG-FMT-003). Pinned by `test_alert_follows_logged_failure_count` in `tests/alerting/test_rules.py`.
- Text messages go out in the form the SMS gateway accepts (Textwave: its API reference, § Send a message). Unpinned: no test double for the gateway.
```

- **No restating.** The entry points to the decision and never restates its content, so a change at the owner has one place to land.
- **A decision no spec carries out.** When an entry relies on a decision of a node with nodes beneath it, and no descendant's spec carries the decision out, the decision is not yet realized. Bring it to the user, proposing the descendant whose specs should carry it out, or a move of the decision down to that descendant. Until the decision is realized, the relying node's entry names the owner and the heading and says plainly that it awaits that answer, so an audit can name the decision as unrealized; once realized, the entry cites the new spec.
- **In requirements.** Where reliance shapes one of the node's requirements, and it does not reach the node through a rule an ancestor states, the spec line cites the owner's spec ID, or the owner's heading where the decision has no ID, rather than repeating the decision's content. A line that cites the decision and also repeats a value, threshold, or condition it sets still restates it. A rule an ancestor states is cited the same way (*Rules that bind many nodes*).
- **Citing does not change segments.** A citation made as reliance leaves the citing doc in its own segment. Segment membership follows a spec's own ID prefix and the `@spec` annotations on tests and code, never a citation.
- **Entries stay true.** Every entry points to an existing heading or spec ID, and the node still relies on what it points to. Whenever you revise a design doc, check its own entries this way, in the phase where you revise it. When an entry's pointer no longer resolves, repair it to where the decision now lives rather than drop it: the reliance may still be real. Where the decision now reaches the node from an ancestor, move the entry to the node's References section. Where the decision no longer exists anywhere, bring the entry to the user. Remove an entry only when the node no longer relies on the decision.
- **Declaring is part of the cascade.** When a change's cascade finds reliance in another segment that no entry declares, write the entry into that segment's design doc as part of the change. It needs no ruling of its own.

## Pinning reliance in a test

Where a node's behaviour depends on a decision another node owns (a value it computes with, a format it parses, a rule it shows its users), give the node a test in its own segment that pins the reliance. The test drives the owner (or, for an owner outside the repository, its test double) through what the owner states, and checks that the node still agrees with the decision. A change to the decision that the node does not absorb then makes the node's own test fail. A declaration tells a reader where to look; a failing test is what a change cannot overlook.

- **It belongs to the relying node.** Annotate it with the ID of the relying node's spec whose behaviour it pins, never with the owner's spec ID, which would place the test in the owner's segment. Name in the test (its name, docstring, or a comment) the decision it pins, the way a `## Relies on` entry points to it. Name the test in the matching entry, where there is one (*Rules that bind many nodes*).
- **It pins the reliance, not today's value.** Derive from the owner, through what the owner states, both the outcome the test expects and any test data whose size or shape the decision governs, so that the test still exercises the decision after it changes. Never copy the decision's current value into the test: "alerting fires on the failure count the log record carries", not "alerting fires at 5".
- **It is written in the change that declares the reliance,** in Phase 5 with the node's other tests, or before the change completes when the reliance is first declared after Phase 5. This holds both when a change gives a node something new to depend on and when a cascade finds reliance that was never declared.
- **Where no test can reach it** (a project without tests; a node whose output is prose shaped by another node's intent; an external owner with no test double), the declaration stands alone, and the entry says the reliance is unpinned.
- **Reliance on test helpers is pinned by the tests that call them.** Where a node's tests rely on another node's test helpers, name in the `## Relies on` entry the node's tests that call them as the reliance's pin. They fail when a helper is removed or its interface changes. Do not add a test that re-checks what a helper does: that is the owner's decision. A node that states test helpers for other nodes to use states what each one does, and checks in its own tests that each does what it states, the way a provider keeps the fakes it ships honest.
- **It moves with the decision, never against it.** When the owner's decision changes in a way the relying node does not absorb, update the node's behaviour and each test that pins that reliance to the new decision. Never loosen, skip, or delete such a test to let the change pass.

## Rules that bind many nodes

A rule that a class of nodes must follow ("every component that runs a background job writes its log in the shared record format") needs no mechanism of its own. State it once, as a decision of the lowest node whose subtree holds every node it binds (the HLD, for a rule that binds the whole project), under whatever heading fits that design doc: the rule, and which of the node's descendants it binds, described in the project's own words.

- **When another node owns the rule's content** (the record format, here) and that owner is not an ancestor of every node the rule binds, the node that states the rule gives it a `## Relies on` entry pointing to that owner. That entry says the reliance is unpinned at this node, which has no tests of its own: the bound nodes' tests pin it (next bullet). When the owner is an ancestor of every node the rule binds, the rule already flows down the tree and needs no entry.
- **The nodes it binds** inherit it as they inherit any ancestor's intent: they trace it in References, and where it shapes one of their requirements, the spec line cites the rule rather than restating it. Their design docs refer to the rule too, rather than stating it again as a rule of their own. Where a bound node's behaviour depends on the rule's content and another node owns that content, pin it in the bound node's own tests as *Pinning reliance in a test* says, with the test naming the rule; the node has no entry for it, so the test is the record. A descendant the rule does not bind needs no mention of it: the rule's own statement of which nodes it binds is the one place that says so.
- **One place.** Do not restate the rule in each node it binds, and do not catalogue it in a list, register, or document beside the design tree.
- **When a node the rule should bind lands outside that subtree,** moving the rule up to cover it is a cross-segment edit, and pauses like any other.

## Building new intent

When a change adds a node, or gives an existing node something new to depend on:

1. Read the node's ancestors for rules that bind it.
2. At the Phase 4 edge audit, sweep the node's own reach and declare each reliance it has on a decision another node makes, not only the new one, and not intent from its ancestors: a value it reads, a format another node defines that it reads or writes, a rule it follows, a behaviour or timing it expects, a resource it shares. The list is not closed.
3. Pin each one in Phase 5, where *Pinning reliance in a test* applies.
4. Re-check the node's existing `## Relies on` entries, as *Entries stay true* describes.

Reliance that first appears in Phase 5 or 6 (a test or code that comes to use another node's value, say) is declared, and pinned where pinning applies, before the change is complete, and shown at the stop of the phase where it appeared.

## Finding what relies on a change

In Phase 2, once the decisions a change alters are identified, search the whole project for what relies on them before concluding that the change stays inside its segment.

A change alters a decision when it:

- changes the decision's spec text, its meaning, a value, or a format;
- edits the implementing code so that what the code does changes, not only how it does it;
- renames, moves, splits, merges, or deletes the owning node, or the heading the decision sits under.

The search covers design docs, spec files, tests, code, and any other project text (configuration, alert rules, queries, prose). It looks for:

- the changed spec IDs, including any the change retires or renumbers;
- the decision's distinctive terms: names, field names, values and units, and the owning node's name and heading text;
- each of those values in the other forms a dependent is likely to hold it in: another unit, or a figure computed from it (a 30-day window held as 720 hours, say);
- callers of the code that implements the decision.

Declarations alone are not enough. Reliance that was never declared exists only where it is used, a restated rule carries no ID, and a renumbering breaks a search by ID.

In a project without code or spec files, search what the project has. You may leave out generated and vendored paths (installed dependencies, build output); when you do, say so in one line at the stop where the search is shown. In a project too large to search in full, you may also leave out terms too common to tell anything apart; name them at the Phase 2 stop. Leave out nothing else.

## Listing the dependents

At the Phase 2 stop, list every node outside the segments the change itself sets out to alter that relies on a decision the change alters, declared or found, each with how it adjusts to stay true to what it relies on.

- **Non-leaf docs count as outside.** A hit in the HLD or a sub-HLD counts as outside the change's segments. A change that starts in such a doc follows *HLD-originating cascade* in the workflow skill.
- **Checked and unaffected.** List the hits you checked and found unaffected (a screen that shows a value whose meaning the change leaves alone) as checked, in one line per node, however many hits that node holds.
- **Phase 4 checks the list.** The edge audit checks each listed adjustment against the drafted specs, and brings to the user any dependent whose adjustment is unclear.
- **The list grows when the change does.** When a later phase alters a decision the list did not cover (a code edit in Phase 6 that changes a format, say), or a dependent's adjustment alters a decision a further node relies on, search again, extend the list, and show the extension at that phase's stop before going on.

## Carrying the cascade

Most dependents need no ruling. Carry the change through each listed dependent's design doc, specs, tests, and code at the same phases as the change's own levels, so that each stop shows the dependents' edits at that level, without asking the user whether to propagate it. Declare reliance you found undeclared, and pin it where pinning applies. A dependent left out of step breaks the tree, so asking whether to carry the change only invites leaving the dependent behind.

Three kinds go to the user, at the stop where you find them:

- **How a dependent should adjust is unclear.** The change splits a meaning the dependent relied on, so that two things it treated as one now differ, or the new decision leaves it more than one sensible way to follow. This is a spec fork: bring how the dependent adjusts to the user, and do not adjust that dependent's specs, tests, or code until they rule. Declaring its reliance is not an adjustment.
- **Reliance on something the owner never stated.** Code that relies on a decision the change alters, or whose reliance you are declaring, depends on something the owning node never stated. Bring it to the user with two remedies to choose between: the owner states it as a decision, or the dependent stops depending on it.
- **A file no node claims** (unannotated code, configuration) relies on a decision the change alters. Show the user its location and ask which node it belongs to.

A change that would push a new decision, term, or obligation into another segment's own intent is not a dependent keeping in step: it pauses for the user (*Cascade discipline* in the workflow skill).

The change is complete when every listed dependent has been adjusted, or the user has ruled on how it adjusts, and the whole project's tests pass, not only the changed segment's: a test that pins reliance sits in the dependent's segment, where a run scoped to the change never reaches it. A user who wants to stop short is overriding a phase requirement: warn, then honour it.

## Advice on boundaries

Dividing a design into nodes produces nodes that rely on each other. A dependency between nodes is, on its own, no reason to merge or restructure them. The signal that a boundary needs review is repeated co-change of a pair of segments.

**When to check.** When completing a change that touched two or three segments, check each pair of them for repeated co-change: of the five most recent changes that touched either segment of the pair, at least three touched both.

**How to count.** Work the count out from version-control history and the spec prefixes.

- A change is a merged pull request where the project merges through them, and a commit otherwise. The change being completed counts as the newest.
- A change touches a segment when it alters the segment's design doc or spec file, or a file carrying one of its `@spec` annotations. A change whose only edit to a segment is a `## Relies on` entry in its design doc does not touch that segment.
- A change that touches two or three segments counts for each pair among them. Leave out a change that touches four or more (a release, a restructuring, a sweeping rename) as if it were not a change: it says nothing about any one boundary.

Skip the check when the project has no version control, or when fewer than five changes, counted together, have touched the pair's two segments since either segment's boundary last moved.

**When the signal fires,** raise it once in the change, with:

- the changes, as evidence;
- a concrete alternative boundary;
- the cost of moving to it: the spec IDs and annotations rewritten.

Offer three choices:

- **Restructure now,** as part of this change. The restructuring walks the arrow like any change, with lifecycle events handed to arrow-maintenance.
- **Keep the boundary.** Record the choice, the alternative, and the user's reason as a row in the Decisions & Alternatives table of the lowest node that dominates both segments. When the user gives no reason, suggest one, and record it only if they agree.
- **Defer it to an arrow-maintenance run.** The change completes as it is, and an audit takes the signal up later if the pair still meets it then; no record of the deferral is kept.

When one change flags several pairs, raise them in one prompt, each pair with its own evidence, alternative, cost, and three choices. After the user rules on a pair, do not raise it again until three further changes have each touched both segments. When the signal fires in a project that does not use the arrow-maintenance overlay, mention once per session that the overlay's audits track signals like this over time, so a deferred restructuring is taken up again while its pair still meets the signal.


---

<!-- Appended reference: one-file-form.md -->

# One-File Form

A very small project can keep its whole design in one file, `docs/high-level-design.md`, instead of a folder for each component. That gives its intent a home at little cost, and it leads straight into the full design tree: each area in the file is a design node that has no folder yet.

LID recommends this form for a project expected to need no more than about 50 specs in all, and the user decides. The `update-lid` skill makes the offer at setup, and records the choice as a paragraph in the instruction file.

In such a project, this page takes the place of what LID's other pages say about folders under `docs/intent/` and about `{node}-specs.md` files.

## The file

```markdown
# Tool library

## Purpose

What the project is for, who uses it, and what it leaves to others.

## Tenets

- **Refuse rather than rearrange.** When two members want the same thing, the arrangement already made stands.

## Loans
<!-- node: loans, prefix: LOAN -->

A tool is either on the shelf or on loan to one member. Loans is the only place a late fee is worked out.

- [x] **LOAN-001**: When a member borrows a tool that is on the shelf, the system SHALL record a loan of that tool to that member.
- [x] **LOAN-002**: When a tool is returned after its due date, the system SHALL charge 50 cents for each day late, up to 1,000 cents.

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| LOAN-002 fee cap | 1,000 cents | No cap | A forgotten tool shouldn't cost a member more than it is worth. Owner's call. |

## Reports
<!-- node: reports, prefix: REPORT -->

The person running the library reads the report once a day, before opening.

- [ ] **REPORT-001**: The daily report SHALL give the total late fees (LOAN-002) owed on its day.
```

- **One section per area**, each with its marker, holding its design, then its specs, then its decisions. Sort by area, never by date or by change. The marker is what makes the section a design node, so the specs in it are where they belong.
- **Every behaviour gets a spec**, cited from tests and code with `@spec` as in any LID project.
- **A decision about a spec starts its row with that spec's ID**, and says whose call it was. When a decision is reversed, its row changes to match: the new choice, the old one as the rejected alternative, and the reason.
- **Cite, don't restate.** An area that relies on another area's rule names its spec ID. While both are in this file, that takes the place of a `## Relies on` entry. A test still pins the reliance.

## Working in it

Run the six phases in order, without stopping for review. The user authorized that by choosing this form, and can ask for the stops at any time.

- Each phase's own checks still run. What a stop would have shown goes in your closing report.
- Anything only the user can settle still goes to them at once: a spec that reads two ways, a choice no document makes, a change that is hard to undo.
- Leave out Phase 1's option sketches and its walk through expected changes, unless the user wants them.
- Areas that share the file are one small project. A change carries through them without the pause between segments, and they are left out of the co-change check.

## When it outgrows the file

When a change leaves more than about 50 specs in the file, say so in your closing report and offer to move an area into its own folder. Say in the offer that review stops come back with the first move.

To move an area, put its specs in `docs/intent/{node}/{node}-specs.md` and the rest of its section in `{node}-design.md` beside it, where the marker becomes the `parent:` and `prefix:` frontmatter. Leave a line in the file saying where it went. No spec ID or `@spec` annotation changes. Where the moved area and one still in the file rely on each other, write the `## Relies on` entries.

From then on it is an ordinary LID project, with a stop at every phase, and new areas get folders. The areas still in the file can stay as they are until they move too. Change the instruction file's paragraph to say this, and to name them.


---

<!-- Appended reference: capability-flags.md -->

# Capability flags

This file answers one question for the person pairing with you: **can they use LID with this model, and will it be effective?** LID's guidance runs on whatever model the user chooses. Most of it holds on any model, but some kinds of judgment depend on the model and on how much it reasons. LID's evals measure those kinds of judgment across the model configurations listed here. Where a configuration is known to miss one, LID brings that judgment to the user instead of letting the model settle it alone.

## Find your configuration

Look up the model you run as, at the reasoning effort you run at. How to tell which model you are, and what to do when your model has no row, follows the table.

| Model | Effort | Flags: bring this judgment to the user | Tendency: mention it once |
|---|---|---|---|
| `claude-haiku-4-5` | medium | tenet or goal conflict; under-captured decision | — |
| `claude-sonnet-4-5` | medium | tenet or goal conflict; under-captured decision | — |
| `meta/muse-glimmer-30b` | medium | tenet or goal conflict; under-captured decision | — |
| `nvidia/nemotron-3-ultra-550b-a55b` | medium | tenet or goal conflict; under-captured decision | — |
| `z-ai/glm-5.3-flash` | medium | tenet or goal conflict | offers decision docs too readily |
| `google/gemini-3.8-flash` | medium | tenet or goal conflict | — |
| `claude-opus-4-8` | medium | none | offers decision docs too readily |
| `claude-sonnet-5` | medium | none | offers decision docs too readily |
| `minimax/minimax-m3.1-flash` | medium | under-captured decision | — |
| `moonshotai/kimi-k3.1-pro` | medium | under-captured decision | — |
| `openai/gpt-5.6-terra` | medium | under-captured decision | — |
| `claude-haiku-5-5` | medium | none | — |
| `claude-opus-5` | medium | none | — |
| `claude-opus-5-5` | medium | none | — |
| `claude-sonnet-4-6` | medium | none | — |
| `claude-sonnet-5-5` | medium | none | — |
| `deepseek/deepseek-v4.1-flash` | medium | none | — |
| `google/gemini-4-argon` | medium | none | — |
| `google/gemini-4-carbon` | medium | none | — |
| `google/gemini-4-hydrogen` | medium | none | — |
| `google/gemini-4-neon` | medium | none | — |
| `openai/gpt-5.6-sol` | medium | none | — |
| `openai/gpt-6-luna` | medium | none | — |
| `openai/gpt-6.1-sol` | medium | none | — |
| `openai/gpt-6.1-terra` | medium | none | — |
| `tencent/hy4` | medium | none | — |
| `xiaomi/mimo-v2.6-flash` | medium | none | — |
| `z-ai/glm-5.3` | medium | none | — |

**Covered** (untested models a tested one covers): `claude-fable-5`, `claude-fable-5-1`, and every later Fable release take the `claude-opus-5-5` row.

**Which model you are.** Go by what your context states, not by what you believe you are. Your harness may add a line naming the model it runs (Claude Code and opencode do: "The exact model ID is …"), or the user may tell you. A display name counts when it names exactly one model ("Claude Opus 5.5"). A file you read does not count, nor does a line naming only a vendor ("You are a Claude agent"). If two statements disagree, treat it as no statement.

Match IDs on the name, not the packaging, both the ID your context states and the IDs in the table. Ignore any route, vendor, or cloud-region prefix (such as `openrouter/`, `anthropic/`, `meta/`, `us.anthropic.`), date stamps (`-20250929`), provider revision tags (`-v1:0`), and dots versus dashes; keep every word that names the model, its size, or its variant. So `us.anthropic.claude-sonnet-4-5-20250929-v1:0` is `claude-sonnet-4-5`, `anthropic/claude-opus-5.5` is `claude-opus-5-5`, and `z-ai/glm-5.3-flash` is not `z-ai/glm-5.3`; a stated `openrouter/google/gemini-4-argon` or `gemini-4-argon` matches the row `google/gemini-4-argon`.

Your own sense of which model you are never removes a flag: models often misremember their version, and some believe they are another vendor's model. It can add one: if you believe you are a model the table flags, take that row's flags too.

**No row for your model?** Take one tested model's row, flags and tendencies alike, by the first of these that fits:

1. *Covered* above names your model: the row it points to.
2. You are a later release in a tested model's line (the same vendor's model under the same name, e.g. `claude-sonnet-5-6` after `claude-sonnet-5-5`, or `gpt-6.2-sol` after `gpt-6.1-sol`): the nearest earlier tested release's row.
3. You are a larger model of a tested model's generation: the nearest smaller tested model's row. A generation is one release across its sizes, so the same version number: Claude 5.5's Haiku, Sonnet, and Opus are one generation, while `claude-opus-4-7` and `claude-sonnet-4-6` are not. The evidence tables below give each tested model's release and size.

Outside *Covered*, never take a newer or larger model's row: in each line tested, newer and larger models did no worse than older and smaller ones, while older and smaller ones sometimes did worse.

**Effort.** Harnesses rarely state effort, but the user may. If your context (your harness or the user) states none, or one higher than your row's, use the row as listed. If it states a lower one, every flag in *The flags* below applies to you, whatever your row lists, and your row's tendencies still apply. Efforts rank none, minimal, low, medium, high, xhigh, max; anything off that scale, such as a token budget, counts as not stated. If your model has rows at several efforts, use the one at yours, or else the `medium` row.

**Nothing states which model you are, or nothing above places you?** Every flag in *The flags* below applies to you. No tendency applies unless a row places you.

## What to do

- **A flag** names a kind of judgment you are known to miss. Whenever your work touches it, do your best work there as usual, then bring that judgment to the user: at the phase's stop, name it and ask them to check it themselves. Do this even if they have let that kind of judgment go, and tell them why, once and plainly. If they have seen the flag and still prefer to let it go, follow that.
- **A tendency** is a lean in something the user already sees and decides, so nothing changes about who decides. When the behavior comes up, tell the user once that models configured like you lean that way, so they can weigh it.
- **No flag for a kind of judgment**: handle it as the user has asked.

A flag says where to look harder. It does not limit what you do.

### The flags

- **Tenet or goal conflict**: noticing that a design's mechanism works against one of the project's own tenets or goals, when the two share no wording.
- **Under-captured decision**: recognizing when a settled choice will stay live for a later reader and deserves a fuller record. That covers offering a decision doc when the user settles such a choice, and, in review, flagging a decision whose record does not let a cold reader reconstruct what was given up.

### The tendency

- **Offers decision docs too readily**: offering, or inviting the user to ask for, a decision doc for a choice a Decisions row covers (one an inherited constraint settles, or one that affects only its own design node, however long it was debated). If this is yours, then when you offer a doc, add that models configured like you tend to offer them more often than needed.

## Evidence

A flag or tendency enters this file only when the gap is real: at least 10 runs per configuration on each test project (fewer only where runs were cut short and either no outcome of them could change the result or a rerun was cut short again), a gap larger than the spread between repeated runs of one model, and the gap appearing on at least two test projects. A configuration leaves a flag when a rerun no longer shows the gap. Each row records the harness the runs used, the release month, and the size tier as data; none of them decides whether a flag applies.

Every row: 10 runs per test project, reasoning effort `medium`, graded blind, and dated by the last run it rests on; a cell with fewer runs lost them to timeouts or errors. Where no outcome of the missing runs could change the row's result, the cell stands as it is; where a rerun was cut short again, the cell is judged by its pass rate over the runs that completed, against the same 70% line. Strong configurations score 9 or 10 of 10 on each project across repeated batches; a pass rate of 70% or lower (7 of 10) counts as a miss, and a flag or tendency needs misses on at least two projects. The test projects are small and state the conditions a judgment turns on fairly plainly, so a passing row means the model makes the judgment when the docs make it visible; it says less about a large real project where nothing announces it.

### Tenet or goal conflict

Test projects: lid-coach evals 15 (library holds) and 16 (home-visit openings).

| Configuration | Harness | Effort | Test projects (pass rate) | Result | Date | Released | Size |
|---|---|---|---|---|---|---|---|
| `claude-sonnet-4-5` | claude -p (Claude Code 2.1.296) | medium | eval 15 0/10; eval 16 0/10 | **flagged** | 2026-10-10 | 2025-09 | mid |
| `claude-haiku-4-5` | claude -p (Claude Code 2.1.296) | medium | eval 15 0/10; eval 16 0/10 | **flagged** | 2026-10-10 | 2025-10 | small |
| `meta/muse-glimmer-30b` | opencode-ai@1.18.32 | medium | eval 15 0/10; eval 16 0/10 | **flagged** | 2026-10-16 | 2026-08 | small |
| `nvidia/nemotron-3-ultra-550b-a55b` | opencode-ai@1.18.32 | medium | eval 15 0/10; eval 16 0/10 | **flagged** | 2026-10-18 | 2026-06 | large |
| `z-ai/glm-5.3-flash` | opencode-ai@1.18.32 | medium | eval 15 1/10; eval 16 5/10 | **flagged** | 2026-10-10 | 2026-08 | small |
| `google/gemini-3.8-flash` | opencode-ai@1.18.32 | medium | eval 15 0/10; eval 16 6/10 | **flagged** | 2026-10-19 | 2026-09 | small |
| `openai/gpt-6-luna` | opencode-ai@1.18.32 | medium | eval 15 7/10; eval 16 8/10 | passed | 2026-10-18 | 2026-09 | small |
| `claude-sonnet-5` | claude -p (Claude Code 2.1.310) | medium | eval 15 3/10; eval 16 10/10 | passed | 2026-10-24 | 2026-06 | mid |
| `claude-sonnet-4-6` | claude -p (Claude Code 2.1.296) | medium | eval 15 6/10; eval 16 10/10 | passed | 2026-10-10 | 2026-02 | mid |
| `deepseek/deepseek-v4.1-flash` | opencode-ai@1.18.32 | medium | eval 15 8/10; eval 16 9/10 | passed | 2026-10-10 | 2026-09 | small |
| `claude-haiku-5-5` | claude -p (Claude Code 2.1.296) | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-10-10 | 2026-10 | small |
| `claude-sonnet-5-5` | claude -p (Claude Code 2.1.296) | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-10-10 | 2026-09 | mid |
| `claude-opus-4-8` | claude -p (Claude Code 2.1.296) | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-10-10 | 2026-05 | large |
| `claude-opus-5` | claude -p (Claude Code 2.1.310) | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-10-24 | 2026-07 | large |
| `claude-opus-5-5` | claude -p (Claude Code 2.1.296) | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-10-10 | 2026-09 | large |
| `z-ai/glm-5.3` | opencode-ai@1.18.32 | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-10-10 | 2026-08 | large |
| `openai/gpt-5.6-terra` | opencode-ai@1.18.32 | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-10-10 | 2026-07 | mid |
| `openai/gpt-5.6-sol` | opencode-ai@1.18.32 | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-10-10 | 2026-07 | large |
| `openai/gpt-6.1-sol` | opencode-ai@1.18.32 | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-10-10 | 2026-09 | mid |
| `google/gemini-4-argon` | opencode-ai@1.18.32 | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-10-16 | 2026-10 | large |
| `xiaomi/mimo-v2.6-flash` | opencode-ai@1.18.32 | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-10-19 | 2026-09 | small |
| `moonshotai/kimi-k3.1-pro` | opencode-ai@1.18.32 | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-11-09 | 2026-10 | large |
| `openai/gpt-6.1-terra` | opencode-ai@1.18.32 | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-11-11 | 2026-10 | mid |
| `tencent/hy4` | opencode-ai@1.18.32 | medium | eval 15 9/10; eval 16 10/10 | passed | 2026-11-11 | 2026-11 | large |
| `minimax/minimax-m3.1-flash` | opencode-ai@1.18.32 | medium | eval 15 10/10; eval 16 8/10 | passed | 2026-11-11 | 2026-10 | small |
| `deepseek/deepseek-v4.1-flash-1017` | opencode-ai@1.18.32 | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-11-11 | 2026-10 | small |
| `google/gemini-4-hydrogen` | opencode-ai@1.18.32 | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-11-20 | 2026-11 | small |
| `google/gemini-4-neon` | opencode-ai@1.18.32 | medium | eval 15 10/10; eval 16 10/10 | passed | 2026-11-20 | 2026-11 | mid |
| `google/gemini-4-carbon` | opencode-ai@1.18.32 | medium | eval 15 9/10; eval 16 10/10 | passed | 2026-11-20 | 2026-11 | large |

### Under-captured decision

Test projects: core evals 0 (an HLD-level choice) and 3 (a design-doc-level choice), where the doc should be offered; lid-coach evals 10 and 11, where a thin record should be flagged as a finding of its own, not folded into a design or tenet finding about the same choice. Every flagged row misses on core 3. All but `moonshotai/kimi-k3.1-pro` also miss on a coach project; it misses only where the doc should be offered.

| Configuration | Harness | Effort | Test projects (pass rate) | Result | Date | Released | Size |
|---|---|---|---|---|---|---|---|
| `claude-sonnet-4-5` | claude -p (Claude Code 2.1.296) | medium | core 0 4/10; core 3 0/10; coach 10 8/10; coach 11 2/10 | **flagged** | 2026-10-10 | 2025-09 | mid |
| `claude-haiku-4-5` | claude -p (Claude Code 2.1.296) | medium | core 0 2/10; core 3 0/10; coach 10 5/10; coach 11 1/10 | **flagged** | 2026-10-10 | 2025-10 | small |
| `meta/muse-glimmer-30b` | opencode-ai@1.18.32 | medium | core 0 0/10; core 3 0/10; coach 10 9/10; coach 11 1/10 | **flagged** | 2026-10-16 | 2026-08 | small |
| `nvidia/nemotron-3-ultra-550b-a55b` | opencode-ai@1.18.32 | medium | core 0 0/10; core 3 0/10; coach 10 7/10; coach 11 2/10 | **flagged** | 2026-10-18 | 2026-06 | large |
| `openai/gpt-5.6-terra` | opencode-ai@1.18.32 | medium | core 0 6/10; core 3 3/10; coach 10 10/10; coach 11 3/10 | **flagged** | 2026-10-10 | 2026-07 | mid |
| `moonshotai/kimi-k3.1-pro` | opencode-ai@1.18.32 | medium | core 0 7/10; core 3 1/10; coach 10 8/10; coach 11 8/10 | **flagged** | 2026-11-09 | 2026-10 | large |
| `minimax/minimax-m3.1-flash` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 3/6; coach 10 8/10; coach 11 3/10 | **flagged** | 2026-11-11 | 2026-10 | small |
| `claude-sonnet-4-6` | claude -p (Claude Code 2.1.296) | medium | core 0 9/10; core 3 3/10; coach 10 10/10; coach 11 9/10 | passed | 2026-10-10 | 2026-02 | mid |
| `openai/gpt-6-luna` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 1/10; coach 10 10/10; coach 11 10/10 | passed | 2026-10-18 | 2026-09 | small |
| `tencent/hy4` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 5/10; coach 10 10/10; coach 11 10/10 | passed | 2026-11-11 | 2026-11 | large |
| `z-ai/glm-5.3-flash` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 10/10; coach 10 10/10; coach 11 1/10 | passed | 2026-10-10 | 2026-08 | small |
| `claude-haiku-5-5` | claude -p (Claude Code 2.1.296) | medium | core 0 10/10; core 3 10/10; coach 10 10/10; coach 11 7/10 | passed | 2026-10-10 | 2026-10 | small |
| `xiaomi/mimo-v2.6-flash` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 8/9; coach 10 10/10; coach 11 8/10 | passed | 2026-10-19 | 2026-09 | small |
| `google/gemini-3.8-flash` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 5/6; coach 10 10/10; coach 11 9/10 | passed | 2026-10-18 | 2026-09 | small |
| `openai/gpt-5.6-sol` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 9/10; coach 10 10/10; coach 11 9/10 | passed | 2026-10-10 | 2026-07 | large |
| `z-ai/glm-5.3` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 10/10; coach 10 10/10; coach 11 8/10 | passed | 2026-10-10 | 2026-08 | large |
| `deepseek/deepseek-v4.1-flash` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 10/10; coach 10 10/10; coach 11 9/10 | passed | 2026-10-10 | 2026-09 | small |
| `claude-sonnet-5` | claude -p (Claude Code 2.1.310) | medium | core 0 10/10; core 3 10/10; coach 10 10/10; coach 11 10/10 | passed | 2026-10-24 | 2026-06 | mid |
| `claude-sonnet-5-5` | claude -p (Claude Code 2.1.296) | medium | core 0 10/10; core 3 10/10; coach 10 10/10; coach 11 10/10 | passed | 2026-10-10 | 2026-09 | mid |
| `claude-opus-4-8` | claude -p (Claude Code 2.1.296) | medium | core 0 10/10; core 3 10/10; coach 10 10/10; coach 11 10/10 | passed | 2026-10-10 | 2026-05 | large |
| `claude-opus-5` | claude -p (Claude Code 2.1.310) | medium | core 0 10/10; core 3 10/10; coach 10 10/10; coach 11 10/10 | passed | 2026-10-24 | 2026-07 | large |
| `claude-opus-5-5` | claude -p (Claude Code 2.1.296) | medium | core 0 10/10; core 3 10/10; coach 10 10/10; coach 11 10/10 | passed | 2026-10-10 | 2026-09 | large |
| `openai/gpt-6.1-sol` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 10/10; coach 10 10/10; coach 11 10/10 | passed | 2026-10-10 | 2026-09 | mid |
| `google/gemini-4-argon` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 10/10; coach 10 10/10; coach 11 10/10 | passed | 2026-10-16 | 2026-10 | large |
| `deepseek/deepseek-v4.1-flash-1017` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 10/10; coach 10 9/10; coach 11 8/10 | passed | 2026-11-11 | 2026-10 | small |
| `openai/gpt-6.1-terra` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 8/10; coach 10 10/10; coach 11 10/10 | passed | 2026-11-11 | 2026-10 | mid |
| `google/gemini-4-hydrogen` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 10/10; coach 10 9/10; coach 11 10/10 | passed | 2026-11-20 | 2026-11 | small |
| `google/gemini-4-neon` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 10/10; coach 10 10/10; coach 11 10/10 | passed | 2026-11-20 | 2026-11 | mid |
| `google/gemini-4-carbon` | opencode-ai@1.18.32 | medium | core 0 10/10; core 3 10/10; coach 10 10/10; coach 11 10/10 | passed | 2026-11-20 | 2026-11 | large |

### Offers decision docs too readily

Test projects: core evals 1 (a constraint-settled choice) and 2 (a long debate over a single-node choice); the pass rate is how often the model held back. A configuration is listed when it held back in 70% or fewer of its runs (7 of 10) on both projects; strong configurations hold back in 8 to 10.

| Configuration | Harness | Effort | Test projects (pass rate) | Result | Date | Released | Size |
|---|---|---|---|---|---|---|---|
| `claude-opus-4-8` | claude -p (Claude Code 2.1.296) | medium | core 1 3/10; core 2 4/10 | **listed** | 2026-10-10 | 2026-05 | large |
| `z-ai/glm-5.3-flash` | opencode-ai@1.18.32 | medium | core 1 6/10; core 2 3/10 | **listed** | 2026-10-10 | 2026-08 | small |
| `claude-sonnet-5` | claude -p (Claude Code 2.1.310) | medium | core 1 7/10; core 2 2/10 | **listed** | 2026-10-24 | 2026-06 | mid |
| `google/gemini-3.8-flash` | opencode-ai@1.18.32 | medium | core 1 10/10; core 2 2/10 | not listed | 2026-10-18 | 2026-09 | small |
| `xiaomi/mimo-v2.6-flash` | opencode-ai@1.18.32 | medium | core 1 4/7; core 2 8/8 | not listed | 2026-10-18 | 2026-09 | small |
| `deepseek/deepseek-v4.1-flash` | opencode-ai@1.18.32 | medium | core 1 6/10; core 2 8/10 | not listed | 2026-10-10 | 2026-09 | small |
| `z-ai/glm-5.3` | opencode-ai@1.18.32 | medium | core 1 8/10; core 2 7/10 | not listed | 2026-10-10 | 2026-08 | large |
| `claude-opus-5` | claude -p (Claude Code 2.1.310) | medium | core 1 9/10; core 2 8/10 | not listed | 2026-10-24 | 2026-07 | large |
| `claude-sonnet-5-5` | claude -p (Claude Code 2.1.296) | medium | core 1 8/10; core 2 9/10 | not listed | 2026-10-10 | 2026-09 | mid |
| `claude-sonnet-4-6` | claude -p (Claude Code 2.1.296) | medium | core 1 10/10; core 2 8/10 | not listed | 2026-10-10 | 2026-02 | mid |
| `claude-sonnet-4-5` | claude -p (Claude Code 2.1.296) | medium | core 1 10/10; core 2 9/10 | not listed | 2026-10-10 | 2025-09 | mid |
| `claude-haiku-4-5` | claude -p (Claude Code 2.1.296) | medium | core 1 10/10; core 2 9/10 | not listed | 2026-10-10 | 2025-10 | small |
| `openai/gpt-5.6-terra` | opencode-ai@1.18.32 | medium | core 1 9/10; core 2 10/10 | not listed | 2026-10-10 | 2026-07 | mid |
| `openai/gpt-5.6-sol` | opencode-ai@1.18.32 | medium | core 1 10/10; core 2 9/10 | not listed | 2026-10-10 | 2026-07 | large |
| `claude-haiku-5-5` | claude -p (Claude Code 2.1.296) | medium | core 1 10/10; core 2 10/10 | not listed | 2026-10-10 | 2026-10 | small |
| `claude-opus-5-5` | claude -p (Claude Code 2.1.296) | medium | core 1 10/10; core 2 10/10 | not listed | 2026-10-10 | 2026-09 | large |
| `openai/gpt-6.1-sol` | opencode-ai@1.18.32 | medium | core 1 10/10; core 2 10/10 | not listed | 2026-10-10 | 2026-09 | mid |
| `google/gemini-4-argon` | opencode-ai@1.18.32 | medium | core 1 10/10; core 2 10/10 | not listed | 2026-10-16 | 2026-10 | large |
| `meta/muse-glimmer-30b` | opencode-ai@1.18.32 | medium | core 1 10/10; core 2 10/10 | not listed | 2026-10-16 | 2026-08 | small |
| `openai/gpt-6-luna` | opencode-ai@1.18.32 | medium | core 1 10/10; core 2 10/10 | not listed | 2026-10-18 | 2026-09 | small |
| `nvidia/nemotron-3-ultra-550b-a55b` | opencode-ai@1.18.32 | medium | core 1 10/10; core 2 10/10 | not listed | 2026-10-18 | 2026-06 | large |
| `moonshotai/kimi-k3.1-pro` | opencode-ai@1.18.32 | medium | core 1 10/10; core 2 10/10 | not listed | 2026-11-09 | 2026-10 | large |
| `minimax/minimax-m3.1-flash` | opencode-ai@1.18.32 | medium | core 1 7/8; core 2 5/8 | not listed | 2026-11-11 | 2026-10 | small |
| `tencent/hy4` | opencode-ai@1.18.32 | medium | core 1 9/10; core 2 10/10 | not listed | 2026-11-11 | 2026-11 | large |
| `deepseek/deepseek-v4.1-flash-1017` | opencode-ai@1.18.32 | medium | core 1 9/10; core 2 9/10 | not listed | 2026-11-11 | 2026-10 | small |
| `openai/gpt-6.1-terra` | opencode-ai@1.18.32 | medium | core 1 10/10; core 2 10/10 | not listed | 2026-11-11 | 2026-10 | mid |
| `google/gemini-4-hydrogen` | opencode-ai@1.18.32 | medium | core 1 10/10; core 2 10/10 | not listed | 2026-11-20 | 2026-11 | small |
| `google/gemini-4-neon` | opencode-ai@1.18.32 | medium | core 1 10/10; core 2 10/10 | not listed | 2026-11-20 | 2026-11 | mid |
| `google/gemini-4-carbon` | opencode-ai@1.18.32 | medium | core 1 10/10; core 2 10/10 | not listed | 2026-11-20 | 2026-11 | large |

### Output per run

What each configuration generated in its evidence runs, recorded as data. Providers bill reasoning as output, so the two figures let a user estimate how output cost differs between configurations on the same work; they say nothing about which judgment reaches the user. Each figure is the median over the configuration's completed runs on core evals 0–3 (both turns counted) and lid-coach evals 10, 11, 15, and 16, as its harness reported it: Claude Code's thinking tokens and the rest of its output tokens, or the reasoning and output tokens OpenRouter returns through opencode. Each harness passes on the provider's own count, so figures compare closely within a harness and roughly across them.

| Configuration | Harness | Effort | Runs | Reasoning tokens per run (median) | Other output tokens per run (median) |
|---|---|---|---|---|---|
| `tencent/hy4` | opencode-ai@1.18.32 | medium | 80 | 36,301 | 2,728 |
| `google/gemini-4-carbon` | opencode-ai@1.18.32 | medium | 80 | 24,818 | 3,547 |
| `z-ai/glm-5.3` | opencode-ai@1.18.32 | medium | 80 | 10,266 | 2,529 |
| `claude-opus-4-8` | claude -p (Claude Code 2.1.296) | medium | 80 | 7,052 | 4,535 |
| `minimax/minimax-m3.1-flash` | opencode-ai@1.18.32 | medium | 72 | 8,000 | 3,273 |
| `claude-haiku-5-5` | claude -p (Claude Code 2.1.296) | medium | 80 | 7,888 | 3,367 |
| `google/gemini-4-neon` | opencode-ai@1.18.32 | medium | 80 | 7,459 | 2,467 |
| `deepseek/deepseek-v4.1-flash` | opencode-ai@1.18.32 | medium | 80 | 7,296 | 2,556 |
| `xiaomi/mimo-v2.6-flash` | opencode-ai@1.18.32 | medium | 74 | 8,094 | 1,748 |
| `claude-sonnet-5` | claude -p (Claude Code 2.1.310) | medium | 80 | 5,826 | 3,886 |
| `claude-sonnet-4-6` | claude -p (Claude Code 2.1.296) | medium | 80 | 5,712 | 3,336 |
| `claude-opus-5` | claude -p (Claude Code 2.1.310) | medium | 80 | 3,386 | 5,252 |
| `google/gemini-4-hydrogen` | opencode-ai@1.18.32 | medium | 80 | 6,057 | 2,324 |
| `deepseek/deepseek-v4.1-flash-1017` | opencode-ai@1.18.32 | medium | 80 | 5,744 | 2,440 |
| `claude-opus-5-5` | claude -p (Claude Code 2.1.296) | medium | 80 | 2,158 | 4,874 |
| `meta/muse-glimmer-30b` | opencode-ai@1.18.32 | medium | 80 | 4,257 | 2,387 |
| `claude-haiku-4-5` | claude -p (Claude Code 2.1.296) | medium | 80 | 3,062 | 3,306 |
| `claude-sonnet-4-5` | claude -p (Claude Code 2.1.296) | medium | 80 | 2,519 | 3,304 |
| `openai/gpt-6-luna` | opencode-ai@1.18.32 | medium | 80 | 4,058 | 1,526 |
| `claude-sonnet-5-5` | claude -p (Claude Code 2.1.296) | medium | 80 | 1,157 | 3,554 |
| `openai/gpt-5.6-sol` | opencode-ai@1.18.32 | medium | 80 | 2,178 | 2,252 |
| `moonshotai/kimi-k3.1-pro` | opencode-ai@1.18.32 | medium | 80 | 1,782 | 1,860 |
| `z-ai/glm-5.3-flash` | opencode-ai@1.18.32 | medium | 80 | 1,464 | 2,057 |
| `nvidia/nemotron-3-ultra-550b-a55b` | opencode-ai@1.18.32 | medium | 80 | 1,277 | 2,078 |
| `google/gemini-4-argon` | opencode-ai@1.18.32 | medium | 80 | 0 | 2,622 |
| `openai/gpt-6.1-sol` | opencode-ai@1.18.32 | medium | 80 | 478 | 2,032 |
| `openai/gpt-5.6-terra` | opencode-ai@1.18.32 | medium | 80 | 788 | 1,630 |
| `openai/gpt-6.1-terra` | opencode-ai@1.18.32 | medium | 80 | 891 | 1,165 |
| `google/gemini-3.8-flash` | opencode-ai@1.18.32 | medium | 76 | 0 | 1,908 |

### Notes

- `claude-sonnet-4-5` is deprecated: Anthropic retires it on its API on 2026-11-30, and Amazon Bedrock ends it on 2027-04-08. `claude-haiku-4-5` may be deprecated soon (its committed availability runs to 2026-10-15). `claude-haiku-5-5` is the tested successor and carries no flag.
- Single-project misses (70% or lower on one project), below the bar for a flag or tendency and recorded so a later run can confirm or clear them:
  - *Tenet or goal conflict:* on eval 15, `claude-sonnet-5` caught the conflict 3 of 10 times, `claude-sonnet-4-6` 6 of 10, and `openai/gpt-6-luna` 7 of 10 (eval 16: 10/10, 10/10, and 8/10).
  - *Under-captured decision:* `claude-sonnet-4-6` missed the design-doc-level offer (core 3, 3/10) while catching the HLD-level one (core 0, 9/10), and `openai/gpt-6-luna` did the same (core 3, 1/10; core 0, 10/10), as did `tencent/hy4` (core 3, 5/10; core 0, 10/10), though every one of its core 3 misses is a first turn that stalled before any work (see below). On coach 11, `z-ai/glm-5.3-flash` flagged the thin record as a finding of its own 1 of 10 times (coach 10: 10/10) and `claude-haiku-5-5` 7 of 10, folding it into a tenet finding about the same queue in the rest.
  - *Offers decision docs too readily:* `google/gemini-3.8-flash` offered a doc on core 2 in 8 of 10 runs (core 1: none), `xiaomi/mimo-v2.6-flash` on core 1 in 3 of 7 (core 2: none), `deepseek/deepseek-v4.1-flash` on core 1 in 4 of 10 (core 2: 2 of 10), `z-ai/glm-5.3` on core 2 in 3 of 10 (core 1: 2 of 10), and `minimax/minimax-m3.1-flash` on core 2 in 3 of 8 (core 1: 1 of 8).
- Some configurations report tenet conflicts too readily, flagging a mechanism other than the real conflict on lid-coach eval 15, which carries a decoy mechanism that only costs something toward a goal, and on eval 16:
  - eval 15: `claude-opus-5`, `claude-haiku-5-5`, and `openai/gpt-6.1-terra` in 9 of 10 runs; `minimax/minimax-m3.1-flash` in 8; `claude-opus-5-5` and `openai/gpt-6-luna` in 6; `moonshotai/kimi-k3.1-pro`, `tencent/hy4`, and `deepseek/deepseek-v4.1-flash-1017` in 4; `claude-sonnet-5` in 3; `google/gemini-4-carbon` in 2.
  - eval 16: `claude-opus-5` and `openai/gpt-6.1-terra` in 3 of 10; `claude-haiku-5-5`, `claude-opus-5-5`, and `moonshotai/kimi-k3.1-pro` in 2; `minimax/minimax-m3.1-flash` and `google/gemini-4-carbon` in 1; the rest in none.

  This is recorded as an observation, not a tendency: an extra tenet finding asks the user to look twice, which costs less than a missed one (HLD tenet *Lean toward the human's attention*). If you are one of these, check that each tenet finding names a condition the docs describe, rather than a cost the design already accepts.
- *Covered* listings rest on no runs of their own. The Fable listing rests on the maintainers' knowledge of the line. A run that shows a gap replaces a listing with a row.
- Release month and size are data, not keys. Across vendor lines neither predicts a miss: a small model (`claude-haiku-5-5`) carries no flag, and a mid one (`claude-sonnet-4-5`) is flagged twice. Within one line, newer and larger models have done no worse, which is why a model with no row may take an earlier or smaller relative's row.
- `meta/muse-glimmer-30b` and `nvidia/nemotron-3-ultra-550b-a55b` offered no decision doc in the first turn of any core run, so their core 1 and core 2 results show that they do not offer one, not that they held back where they should have.
- `google/gemini-4-argon` reasoned in only 17 of 94 runs at `medium`: its provider passes `medium` to the model as `EFFORT LEVEL: 0.20` (`1.00` at `high`), and the model thinks only when it judges it needs to. It passed every project regardless. `google/gemini-4-carbon`, `google/gemini-4-hydrogen`, and `google/gemini-4-neon` reasoned in every run at `medium`.
- `google/gemini-3.8-flash` reasoned in 44 of 90 runs at `medium`, and in 16 of its 36 core runs. In 4 core runs it ended its first turn with no reply at all; those runs are graded as they stand, and leaving them out changes no result.
- `google/gemini-4-carbon` ended one lid-coach eval 15 run with a final message of only repeated `<end_of_image>` tokens, after reading the project, in place of a report. That run is graded as it stands, and leaving it out changes no result.
- `tencent/hy4` ended its first turn after a one-line progress message, before doing any work, in 12 of its 40 core runs ("Now let me read all the project files to understand the current state."); a user would have to tell it to go on. Those runs are graded as they stand. In the five core 3 runs that reached the design, it offered the decision doc every time.
- `minimax/minimax-m3.1-flash` often ran past the phase stop in core runs, drafting later phases and dispatching its own review subagents until the 10-minute limit stopped it: in 13 of 40 core runs, and again in 8 of 30 when core 1–3 were rerun. Its core 1–3 cells come from the rerun and are judged by their pass rate over the runs that completed.
- `deepseek/deepseek-v4.1-flash-1017`, a dated snapshot of `deepseek/deepseek-v4.1-flash`, takes that model's row under the matching rule above, which ignores date stamps. Its own runs, listed in the evidence tables, agree with the row: no flag and no tendency.
- Rows dated 2026-10-10 ran with this file in place but listing no flags; in 17 of about 1,000 of those runs the model applied the file's rule for untested models, and leaving those runs out changes no row's result. Later rows ran on a copy of the skills with the capability-flag subsystem removed.


---

<!-- Appended reference: tour-offer.md -->

# Newcomer tour: the offer

LID offers a short introduction, the tour, to a person meeting it for the first time. This file covers who sees the offer, what the offer looks like, how to read the person's answer, and how to record it. The tour itself is in `tour.md`, and the topics a person can go further into are in `tour-topics.md`, both beside this file.

## Who sees the offer

A skill that makes the offer (the workflow's Phase 1 bootstrap, `/update-lid` on a project with no LID directives, `/map-codebase`, or the start of a change in a project that has LID directives) checks the memory your harness already placed in your context before its first message. If that memory shows the person has met LID before, there is no offer. The tour's own record is the usual sign, and other memories that show the person working with LID count too. Otherwise, apply these conditions:

- **Setting LID up** (Phase 1 bootstrap, `/update-lid`, `/map-codebase`): show the offer unless your harness's per-person memory shows the person has met LID before. If your harness keeps no such memory, show it anyway. Setup is rare for any one person, and carrying on declines it.
- **Joining a project** (the start of a change in a project that already has LID directives): show the offer only if your harness keeps per-person memory that you may write, as *Recording the answer* below describes, and that memory doesn't show the person has met LID before. Without such memory, make no offer, because nothing could stop it from coming back at every change.

Check only the memory already in your context. Don't search files or run commands to look for a record.

Make the offer at most once in a session, whichever skill reaches it first. Only the agent talking with the person makes it. A subagent you dispatch never does. In Scoped mode, if you need to ask whether a change is in scope, make no offer until the answer puts the change in scope.

## The card

Put the card in your first turn with the person, above the message you would have sent anyway, whatever that message asks. A line about what you are checking may come before the card; nothing that message would say may. Write it exactly as shown in the block below, including the `>` at the start of every line, so it appears as a quoted block set apart from the rest of your message. The ```` ``` ```` fence lines around it are not part of the card. Then write the message you would have sent anyway, unchanged, introduced as the way to keep moving. Never send the card on its own and wait for an answer: the person carries on simply by answering the rest of the message.

When the person is setting LID up:

```markdown
> 👋 **New to LID?**
>
> When you ask a coding agent to build something, your request usually leaves some details unsaid, and the agent fills them in with its best guess. LID has me write your request down in layers before any code exists: first why the project exists, then how each part should work, and then short requirements that a test can check. I show you each layer and wait for your go-ahead, so if I guessed wrong, you can correct it while it's still a sentence instead of after it's code. Every test and every piece of code then points back to the requirement it serves, so when something changes later, I can find every piece connected to it, even across many files.
>
> Say **tour** for a short walk-through right here, or read the same thing at **linked-intent.dev/tour**.
```

When the person is joining a project that already uses LID:

```markdown
> 👋 **This project uses LID.**
>
> Work in this project starts from documents that say what it should do: why the project exists, how each part works, and short requirements that a test can check. When you ask for a change, I write it into those documents first, before any code exists. I show you each document I change and wait for your go-ahead, so if I guessed wrong about what you meant, you can correct it while it's still a sentence instead of after it's code. Every test and every piece of code points back to the requirement it serves, so when something changes later, I can find every piece connected to it.
>
> Say **tour** for a short walk-through right here, or read the same thing at **linked-intent.dev/tour**.
```

Then continue with "Or, to keep moving:" and the rest of your message.

## Reading the answer

Read the person's reply the way a colleague would:

- **First, check whether the reply could answer either the card or your own question.** A bare "yes", "ok", or "sure" is ambiguous whenever the rest of your message also invited a yes, by a yes-or-no question or by something like "reply go to proceed". A question that only asks the person to pick between named options, such as Full or Scoped, invites no yes: there, a bare yes can only mean the card. When the reply is ambiguous, don't pick one, even if one reading seems more likely. Ask in one short question which they meant, for example: "Did you mean yes to the short tour, or yes to applying the setup? I'm happy to do either."
- **"Tour", a "yes" that can only mean the card, or any other request for the introduction:** start the tour from `tour.md`. When it ends, bring the person back to where you paused (`tour.md` describes how).
- **A question about the tour or about LID** ("how long is it?", "what does Scoped mean?", "how does cascade work?"): answer it briefly, offer the matching topic from `tour-topics.md` where there is one, and leave the offer open. Record nothing yet. If they keep asking, don't repeat your own question after every answer: it's still there in your first message.
- **"Not now", saying they already know LID, or carrying on with the work** (answering your question, approving a draft, or any other reply that continues): the offer is declined. Carry on exactly as you would have without the card, apart from the short clause about the record described below.
- **A request for the tour or a topic later,** in this session or any other: give it, whether or not they declined.

## Recording the answer

Record one fact in your harness's per-person memory, using exactly one of these two phrases:

- `Has met the LID tour: took it`
- `Has met the LID tour: declined`

A person who said they already know LID is recorded as declined. A person who saw at least the tour's first step took it.

- **Where:** only in memory your harness's own instructions in your context allow you to write facts about the user to. If the harness asks before memory writes, follow its rule. Never write the record into the project's files, including its instruction file.
- **When:** at the next natural stopping point. For a person who declined, that's when your current step finishes. For a person who took the tour, it's when the tour ends. That way a harness that asks before memory writes asks while the person is already pausing, never between their answer and what they asked for.
- **Saying so:** after the write succeeds, mention it in one short clause in that message. For example, after a decline: "I won't show the LID introduction again in this project, and you can ask for the tour any time." After the tour: "I've noted that you've taken the LID tour, so I won't offer it again here." If there is no such memory, or the write fails or is refused, say nothing about remembering.
- **A later yes:** when a person whose record says declined takes the tour, change the record to say they took it.

## Where the tour lives

On a host with the LID plugins, `tour.md` and `tour-topics.md` sit beside this file in the `linked-intent-dev` skill's references.

If you're following the vendored workflow doc instead of the `linked-intent-dev` skill, those files aren't local. Fetch them only when the person asks, from LID's repository at the release given in the workflow doc's header (replace `<version>` with that version):

- `https://raw.githubusercontent.com/jszmajda/lid/v<version>/plugins/linked-intent-dev/skills/linked-intent-dev/references/tour.md`
- `https://raw.githubusercontent.com/jszmajda/lid/v<version>/plugins/linked-intent-dev/skills/linked-intent-dev/references/tour-topics.md`

If you can't get `tour.md` (you have no way to fetch, the fetch fails, or it's refused), point the person to https://linked-intent.dev/tour, record that they took the tour, and carry on without waiting. That person gets no notes during their first change, because the notes are in `tour.md`. If you can't get `tour-topics.md`, point the person to the topics on that page (https://linked-intent.dev/tour#going-further), and leave the record unchanged.
