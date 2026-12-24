---
name: linked-intent-dev
description: "Guide for linked-intent development (LID). Consult for ALL code changes. Walks changes through a mode-aware six-phase workflow (HLD → LLD → EARS → intent-narrowing edge audit → tests-first → code) with mandatory stops between each phase. Bugs walk the arrow like any other change — no short-circuit. Carries each change into everything that relies on it, and pauses before deciding something new for another arrow segment. Also consult when someone asks for the LID tour, or asks how LID or one part of it works."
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

## LID-on-LID exception

Inside LID's own repository (when editing LID itself), `@spec` annotation direction inverts — `SKILL.md` bodies cannot host `@spec` without bending runtime behavior. Spec files carry the artifact pointer in their header; SKILL.md stays clean. This applies only inside the LID repo. See `docs/intent/project-structure/project-structure-design.md § Spec-file headers` for the schema.

## Reference files

- `references/ears-syntax.md` — EARS syntax, spec ID format, scope disambiguation.
- `references/lld-templates.md` — LLD structure template.
- `references/hld-template.md` — HLD standard sections template.
- `references/decision-doc-template.md` — decision-doc structure, the earns-its-place heuristic, and the fit-verdict format.
- `references/relies-on.md` — decisions other nodes rely on: declaring, pinning, and finding reliance, carrying a change into what relies on it, rules that bind many nodes, and advice on boundaries.
- `references/one-file-form.md` — a very small project's whole design in one file.
- `references/capability-flags.md` — kinds of judgment some models are known to miss, and at which configurations; read when checking whether to bring the user in.
- `references/tour-offer.md` — the newcomer tour's offer: who sees it, the card, how to read answers, and the memory record.
