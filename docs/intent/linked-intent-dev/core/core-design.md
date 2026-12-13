---
parent: linked-intent-dev
prefix: LID-CORE
---

# LLD: linked-intent-dev Workflow Skill

## Context

This leaf LLD covers the pure-prose `linked-intent-dev` workflow skill — the guidance that shapes how the agent approaches every code change in a LID project. Plugin-level concerns shared across the core plugin's three skills — mode detection mechanics, spec-ID format, the LID-on-LID linkage inversion, and eval-metadata conventions — live in the parent `LID` sub-HLD at `docs/intent/linked-intent-dev/linked-intent-dev-design.md`.

**A note on actors.** Throughout this document, "the skill" refers to the prose guidance contained in a `SKILL.md`. The skill does not act on its own — it is content the agent consults. When this LLD says "the skill surfaces X" or "the skill warns," the mechanism is: the agent, after consulting the skill, performs the surfacing or warning in the assistant turn it produces. The skill is the instruction; the agent is the actor.

## The `linked-intent-dev` Skill (pure-prose)

### Intent

Shape the agent's approach to every code change in a LID project so that intent flows HLD → LLD → EARS → Tests → Code, and so that drift is caught at the earliest level where it originates. This skill does not execute a procedure; it guides the agent's workflow through a sequence of checkpoints and reminds it of cascade discipline at arrow boundaries.

### Triggering

The skill declares itself relevant for all prompts that propose changes to project code or specifications. Triggering is *mode-aware*:

- **In Full LID**, the skill triggers broadly — any prompt that could result in a code change is in scope.
- **In Scoped LID**, the skill additionally checks whether the files or subsystems the prompt touches fall within the declared scope. If the prompt is entirely outside scope, the skill does not trigger. If any touched area is in scope, the skill triggers. For prompts that do not reference any specific file paths, the skill defaults to triggering (benefit of doubt) and asks the user to confirm scope applicability when the situation is ambiguous.

### Scope declaration format (Scoped mode)

A Scoped-LID project declares its scope in the instruction file immediately after the `## LID` block (which carries `- Mode: Scoped`), in a `## LID Scope` section:

```markdown
## LID
- Mode: Scoped
- Version: 1.2.0

## LID Scope

Paths in scope:
- `src/auth/**`
- `packages/billing/**`
- `apps/mobile/src/services/auth/**`

Paths explicitly excluded (even within in-scope roots):
- `src/auth/legacy/**`
- `**/*.test.ts`
```

Rules:

- Patterns follow gitignore-style glob semantics. A trailing `/**` matches any path under the directory; a leading `**/` matches at any depth.
- A file path is "in scope" when it matches at least one pattern in *Paths in scope* and matches no pattern in *Paths explicitly excluded*. Exclude wins when both match.
- The "Paths explicitly excluded" list is optional; when absent, only the include list governs.
- When the mode is Full, the `## LID Scope` section is **omitted entirely** from the instruction file. The skill treats a missing `## LID Scope` as "entire project is in scope."
- A Scoped-mode project with a missing or empty `## LID Scope` section is a misconfiguration: the skill defaults to triggering on all prompts and surfaces a one-line warning that scope has not been declared (same fallback as before the format was finalized). The user should run `/update-lid` to declare scope.

The skill errs toward over-triggering rather than under-triggering. An over-triggered consult costs a handful of tokens; an under-triggered one lets drift accumulate silently. To keep over-triggering cheap, the SKILL.md body contains only guidance universal to every consult — the mode-aware dispatch, the phase list, the cascade rule. Per-phase and per-mode expansions (EARS syntax, LLD template, HLD template, cascade edge cases) live under `references/` and are loaded only when the relevant phase is entered. This keeps the always-loaded surface small enough that the skill can trigger liberally without burdening the user's context window. Description optimization via `skill-creator`'s `run_loop.py` remains available for calibrating trigger accuracy over time.

### Skill layout

The `SKILL.md` closes with a `## Reference files` list naming each file under `references/`, in the order the files are meant to be read. Guidance that holds only inside LID's own repository sits in one section headed `## LID-on-LID exception`, so a copy of the workflow made for other projects can leave it out whole.

### Workflow checkpoints

Three rules govern every phase below.

**Stop and iterate at every phase boundary.** After completing each phase, the agent presents — the phase output in full, or an authorized inspector's summarized findings (see *Specification and inspection instruments*) — incorporates numbered feedback, and proceeds only on explicit approval. Each stop is mandatory, not optional — unless the user has expressly authorized a consolidated cadence (a warned override, or an opt-in experiment they have declared). Skipping stops is the single most common way this workflow degrades into a rush. This is the stop mechanism realizing the HLD tenet *Every phase is inspected*.

**Before starting (or resuming) implementation, run a coherence pre-flight.** Verify that the current state of HLD, LLDs, EARS specs, and tests are mutually coherent for the segment about to be touched — do EARS specs trace to the current LLD? Do tests trace to current EARS? Does the LLD still reflect the HLD's architecture? If drift is detected, fix the docs first and only then implement. A resumption check prevents one session's drift from being compounded into the next session's change.

**Write docs as their fresh author.** Every HLD, LLD, and EARS spec produced by these phases must read as if authored fresh today, by someone who knew only the current intent and nothing of the conversation that produced it. As docs are drafted or revised, the agent runs the fresh-author test on each line and watches for the three residues that fail it — narration of how the intent changed; meaning that only resolves for someone who was in the conversation; and rebuttals to questions only a past discussion raised. A doc may refer to other docs in the tree for what they own; what it must not need is context the tree does not record. The keep-side is load-bearing: rationale, considered alternatives, and constraints a fresh author would independently write stay, recorded in the LLD's Decisions & Alternatives table rather than as body-prose asides. This is the HLD's *docs carry current intent* tenet. Docs, component names, and segment names use the project's own domain vocabulary, not generic or LID-imposed labels (HLD tenet: *Speak the project's language*).

### Specification and inspection instruments

The HLD distinguishes two kinds of intent work, verified differently: **specifying** (turning latent intent into written spec — checked against what the human actually meant) and **inspecting the cascade** (checking downstream rungs against the spec). The phases below do both: Phases 1–3 mostly specify; the stops and the Phase 4–6 checks mostly inspect. Each kind of work admits more than one instrument, and the agent offers the choice conversationally — there is no configuration for it (see `docs/decisions/inspection-instrument-selection.md`).

**Specification instruments.** The two differ in the grain of interaction, and the user's preferred grain decides. **Drafting-then-review** works one document at a time: the agent drafts the artifact whole; the human reviews it whole. **Elicitation** works one concept at a time: the agent raises a single aspect, the human responds to just that, and the document accretes from the answers. Neither is better; users differ in which they grok faster, and the same user moves between grains as they work — eliciting where they want to iterate idea-by-idea, reviewing whole drafts where that's easier. Follow the user's grain: when a user responds to one aspect of a draft and ignores the rest, or asks to talk through a single concept, shift to elicitation; when they hand back whole-document feedback, draft-review is working. Switching modes mid-artifact is normal, not a failure of either. When eliciting: one aspect per exchange, real tradeoffs with concrete examples, confirm understanding before recording a choice, and keep it short — an easy-to-click menu that hides the real decision is worse than no menu.

**Inspection instruments.** The default: the human reads each phase's output at its stop. Alternatives the human may authorize: a **zero-context reader** — a reviewer given only the arrow artifacts, never the conversation, so it cannot inherit the builder's blind spots (the coach's cold-read pass and the experimental blind differential are this family) — or a **delegated inspector**, a subagent reviewing a phase's output in the human's place.

A third form is **out-of-band review**: the human lands the change on a branch and gathers inspection through the project's existing review process — a pull-request review by teammates, a review bot. This relocates inspection downstream rather than removing it: the phase stops still run in-session, but the human may rule quickly and lean on the review for depth — scoped to what the review will actually read. A code-focused review covers the code rungs; the intent phases (HLD, LLD, EARS) keep their full in-session ruling unless the review explicitly covers the intent artifacts. Two cautions hold. Specification questions cannot wait for the review — a fork in latent intent is resolved in-session, before tests are written against a guess. And a review finding that reveals an *intent* gap (not just a code slip) comes back through the arrow like any bug: find where intent diverged, cascade from there.

Two rules are invariants, not defaults:

- **A delegated inspector's findings are never applied silently.** It reports summarized, focused findings; the human rules on them at the stop. A pass means "no counterexample found," not proof — on a clean pass the report names where the inspector looked hardest, and the human is offered a spot-check of that raw output.
- **Specification questions always go to the human.** A spec admitting two readings is a fork in latent intent, and only the human holds the latent intent — no instrument can answer it. The obligation has no expiry: a fork discovered at any phase — including after tests exist — surfaces before work proceeds against either reading.

**What still reaches the human.** Judgment is what the human brings to the pair. It is how latent intent gets settled and how a plausible-but-wrong turn gets caught. As a user delegates inspection, consolidates stops, relocates review out-of-band, or lets work run largely on its own, the moments that needed their judgment do not go away; they just stop being shown to them by default. An agent that settles such a moment itself, or leaves it inside a delegated inspector's findings, removes the human from exactly the decision they were needed for. And models differ in which of these moments they notice at all. So the agent treats judgment the human should make or check as something to bring to them, at the phase's stop or immediately if the work cannot proceed without it, whatever instruments are in play.

Some kinds of judgment recur often enough to name. The list below is what has been classified so far; it is not exhaustive. A judgment call that fits none of them but is recognizably the human's, such as a preference, a priority, or a risk only they can weigh, still goes to them.

| Kind of judgment | What it is | Typically arises |
|---|---|---|
| **Spec fork** | A spec or draft admits more than one reading | Phases 3–4, or any later phase |
| **Unsettled choice** | The change needs a decision no document makes | Phase 2 |
| **Tenet or goal conflict** | A mechanism works against one of the project's own tenets or goals | Phase 2 |
| **Cross-node contradiction** | Two design nodes say incompatible things | Phase 2; cascade |
| **Rung mismatch** | An EARS spec says more or less than its design node | Phase 3 |
| **Code drifts from spec** | Code or tests do something no spec says, or miss something one does | Phases 5–6 |
| **Missed cascade** | An upstream change leaves downstream intent stale | Any change |
| **Wrong attachment level** | A decision or term sits at a node that does not dominate every node it affects or that uses it | Phase 2 |
| **Under-captured decision** | A choice a cold reader would question has no record they could reconstruct it from | Phase 2 |
| **Hard to undo** | The change moves or deletes data, migrates a schema, or has an external effect that cannot simply be reverted | Phases 2 and 6 |
| **Unpinned invariant** | A rule the design depends on has no test (or proof) holding it | Phase 5 |

Three of these kinds are differences from intent: rung mismatch, code drifting from spec, and missed cascade. Where the design docs settle what the artifact should be (a spec that says less than its design node, code that misses or contradicts a spec, downstream intent an upstream change left stale), the agent repairs it as part of the change and shows the repair at the stop for the human to check. What the design docs leave open (a spec that says more than its design node, tests or code that do something no intent covers) waits on the human's decision. *Cascade and inconsistent arrows* gives the rule.

By default, judgment reaches the human, and the default errs toward asking. How much checking a project needs depends on the risk of getting it wrong, as the user sees it: a household-finance tool can break real finances, so its user may want every kind of judgment checked; a game played for fun carries little real risk, so its user may let most of them go. That call is the user's (*the user is always right, with warning*), usually made in conversation. LID writes no configuration for it by default; a user who wants a standing preference can state one as prose in their instruction file. The agent can help the call along: when a conversation shows a pattern, such as the user waving through every cascade question or wanting every data change brought to them, the agent may observe it and suggest that preference; the user's words settle it.

Letting judgment go does not have to cover the whole project. It can belong to one stream of work: a research prototype of a new feature may run with more let go than the high-risk product it will eventually join. The agent keeps what the user let go to the work they let it go for, and does not carry it into other work.

Two kinds ask more of that choice. Letting **spec forks** go means the agent picks a reading the human never chose, and letting **hard-to-undo** changes go means a wrong guess has no cheap recovery. The agent does not infer either from a general wish to be interrupted less. The user opts into them deliberately, knowing what they give up.

A capability flag records a kind of judgment that a given model configuration is known to miss (see the sub-HLD's *Capability Flags*). A flag means the agent's own judgment there is less reliable than usual. So when one applies to the executing model, the agent defaults to bringing that judgment to the human rather than settling it itself, even where the user has let that kind go, and says why. The conversation can change that too: a user who has seen the flag and still prefers to let it go can say so.

**Delegation changes *who inspects at a stop*, never *how many stops there are*.** Every phase boundary still stops; what changes is whether the human rules on raw output or on an inspector's findings. The human can still override anything — skip a stop, skip inspection — per *the user is always right, with warning*: warn about the drift risk, honor the choice.

**Capability flags reach the human.** When a phase's work touches an area the capability-flag list (`references/capability-flags.md`; see the sub-HLD's *Capability Flags*) flags for the executing model's configuration, the stop presentation names that area and what to check — e.g., "check this LLD's mechanisms against the HLD tenets; models configured like me are flagged for missing such contradictions." The flagged judgment goes to the human even when they have authorized another inspector at that stop, since an inspector running on the same model inherits the same gap. When the list records a tendency for the executing configuration (a lean in a behavior the user already decides, such as offering decision docs too readily), the agent mentions it once when the behavior comes up, so the user can weigh it. Where no flag applies, including when the list holds no flags at all, the stop says nothing about capability flags: a note that nothing is flagged tells the user nothing they need.

### Recording a settled choice

When the user settles a choice among options the agent sketched (Phase 1 or Phase 2), the agent decides how the choice will be recorded, judging the design as it will land rather than how hard the choice was:

- **Nothing**, when the choice reads as native once landed.
- **A Decisions & Alternatives row**, when a cold reader would wonder "why this?" and a line settles it. For a choice the HLD owns, the row is an entry in the HLD's Key Design Decisions section.
- **A decision doc**, when the choice will stay live for a cold reader: credible options traded against more than one criterion, with other design nodes about to be sized around the result.

A decision doc is offered, never written by default. The agent offers it once, with the row as the alternative, and writes it only if the user accepts, in the owning node's `decisions/` directory, linked from that node's Decisions row (the HLD's Key Design Decisions entry, for a project-level choice). It does not offer a doc for a choice one option dominates, that an inherited constraint settles, or that affects only its own node, however long the debate ran. Users who are offered a doc tend to accept it whether or not it is needed, so the offer is reserved for choices that clear the bar; for everything else the agent records the row (or nothing) without asking. This is where a doc's first life happens: drafted in the session, it structures the debate the user and agent are having. The coach, which sees only landed artifacts, can name the option for an under-captured decision but cannot supply that first life.

### Newcomer tour offer

The workflow is one of the routes that offer LID's newcomer tour (HLD § Key Design Decisions, *Introducing LID inside the agent*). The `tour` segment owns what the offer looks like, how answers are handled, and the tour itself. This skill owns when its offer appears:

- **Phase 1 bootstrap.** On a project with no LID setup, the offer appears at the top of the agent's first message to the person, which usually asks the mode question.
- **The start of a change in a project that already has LID directives.** The offer appears at the top of the agent's first message on that change, under the condition the `tour` segment sets for a person joining a project (the harness keeps per-person memory that the agent may use, and it holds no record of the person meeting the tour). In Scoped mode, when the workflow has to ask whether the change is in scope, the offer waits until the answer puts the change in scope.
- **Any time the person asks.** The skill's description covers a person asking for the LID tour, or asking how part of LID works, so the skill is consulted for those requests. It reads `references/tour.md` or the matching section of `references/tour-topics.md`, and answers a question about one part of LID briefly, offering the matching topic. That clause in the description is the only part of the tour that is always loaded.

Before its first message, the agent checks whether the memory the harness already places in its context shows that this person has met LID before. When it does not, the agent reads `references/tour-offer.md` and follows it, and that file decides whether the offer appears. When the person saw at least the first step of the tour in this session, the workflow adds the tour's notes at the moments `tour.md` lists, without adding a pause or changing what any phase presents. A subagent the agent dispatches never shows the offer. `tour-offer.md` is in this skill's reference list, so hosts without a plugin system receive it inside the vendored workflow doc.

### Delegation discipline

Discipline does not travel by ambient context. A subagent dispatched to perform phase work receives only its prompt — it does not inherit this skill, the instruction file, or the conversation that surrounds the dispatch. Any dispatch of phase work therefore embeds, **in the dispatch prompt itself**, the obligations that phase carries.

The named primary instance is implementation work: a dispatch of Phase 5–6 work embeds the EARS spec ID(s) in scope, the tests-first gate (write failing tests first; do not proceed to code until they fail as expected), the `@spec` annotation requirement, and the reliance those specs carry: the `## Relies on` entries they depend on, and what the search found relying on them. Without that reliance, a helper implementing one side of a dependency invents its own assumptions about the other. The same rule covers every delegated instrument: the Phase 2 edge-case probe's prompt embeds what the probe targets; a delegated inspector's dispatch embeds the spec(s) it inspects against and the summarized-findings requirement whose inbound side is LID-CORE-049.

Two riders apply to every dispatch, whatever the phase: ambiguity is surfaced, not resolved — a spec admitting more than one reading returns to the dispatcher as a question, never as a silently chosen reading — and a dispatched agent that itself dispatches carries these obligations into its own dispatch prompts. The rule is dynamic, not a fixed checklist: when a phase gains a new obligation, dispatches of that phase's work carry it.

### The six phases

When the skill triggers, it guides the agent through six phases:

1. **HLD check** — first, check whether the project is LID-configured: does the instruction file have LID directives? Does `docs/` exist with the standard subdirectories? If the project is unconfigured (no LID artifacts at all — typically a fresh project where the user invoked `/linked-intent-dev` with a project description), apply the `update-lid` skill's bootstrap branch as a sub-step before drafting the HLD: create `docs/intent/`, append LID directives to (or create) the instruction file, prompt for mode (default Full). After bootstrap, proceed with the HLD check: does a top-level HLD exist at `docs/high-level-design.md`? If not, draft it. Does it cover the domain of the change? If the change alters the project's architecture, the HLD is updated first. For consequential architectural changes (new approach, significant trade-off, new mode), the agent first **sketches 2–3 competing options** (~200 words each, naming downstream consequences) and presents them for user selection before committing to a full HLD draft. Surfacing decisions as *choices among alternatives* — rather than as the agent's best guess — is the primary edge-detection mechanism at the HLD level. When the user selects, the agent decides how the choice is recorded (see *Recording a settled choice*): a choice that stays *live* once it lands — a cold reader of the result would still question or try to reverse it without the full tradeoffs — earns an offer of a **decision doc** (Context / Decision Elements / Options / Selection) in the node's `decisions/` directory, a sanctioned artifact that owns no EARS, written only if the user accepts. The test looks forward from the landed state, not back at how hard the call was: a choice that reads as obvious or native once it lands needs neither a doc nor a row, and most decisions worth recording stay a row in the LLD's Decisions & Alternatives table. The template is at `plugins/linked-intent-dev/skills/linked-intent-dev/references/decision-doc-template.md`. When drafting or revising the HLD, the agent also **elicits tenets**: it probes for decisions that could reasonably go more than one acceptable way, asks the user which way to lean, and records each as a one-line tie-breaker in the HLD's `## Tenets` section, ordered by priority so the higher one wins a conflict. The discriminating test the agent applies is the **defensible opposite** — a candidate qualifies as a tenet only if its reverse is a choice a different project could reasonably make; if the opposite is absurd it is a platitude and is dropped. A second test guards the other edge: a tenet leans a class of decisions no spec anticipates, so a candidate phrased as a triggered action (*when X, do Y*) is a spec, not a tenet, and is routed to EARS even when its opposite is defensible. A third rule governs form: a tenet stays a one-line lean — when a candidate needs operational elaboration (how to apply it, steps to run), the elaboration routes to workflow guidance (the skill, the instruction file), and the tenet keeps only the lean. A tenet is edge detection for choices no spec will anticipate; the HLD phase is where project-wide preference belongs, so elicitation happens here rather than being deferred to the point where the agent is already mid-decision. Tenets are not exhaustive — the agent surfaces the few load-bearing ones it can see and invites more, rather than interrogating the user for a complete set.
2. **LLD check or draft** — does a leaf LLD exist for the intent component being changed? If not, draft one before downstream work. The design layer is a recursive tree, and "HLD" and "LLD" are roles by position: the root is the HLD, leaves are the LLDs that own EARS, and a component with enough internal depth to outgrow one doc is promoted to a sub-HLD (HLD-shaped for its subtree, owning no EARS) with child components beneath it. Depth-2 — one HLD over a flat set of leaf LLDs — is the default; nesting is a triggered exception taken only when a component outgrows one doc, so a single large LLD is a candidate for promotion to a sub-HLD rather than automatically a smell. When a node looks like it holds more than one thing, the agent chooses its shape by the *kind* of multiplicity, not by document size. Two forces shape the tree, pulling opposite directions on purpose: **split out what is independent; consolidate what is bounded.** A concern that spans components and carries design decisions of its own (monitoring, security, cost strategies) is an independent arrow — model it as its own node, which dependent nodes declare their reliance on in their own design docs (see *Decisions other nodes rely on*), never as labels spread across many nodes or a side catalogue (HLD tenets: *Verticalize intent*; *One owner per decision*). The design docs are the record of that reliance; where the arrow-maintenance overlay is present, anything its index holds about the dependency is derived from them, by rules the overlay's design owns. Within one bounded component, the pull reverses: parts that share parent intent a parent doc should hold are a **sub-HLD over child leaves**; distinct intents with no shared parent are **sibling leaves**, each owning its prefix; and mere categories of one component's intent — requirement types like errors, security, or performance *within that component* — are **within-leaf `<LEAF>-<TYPE>` facets**, not child nodes. The test between the two forces: does the concern carry its own design decisions spanning components (own node), or is it a sorting of one component's requirements (facet)? The deciding test for promotion stays: would the parent doc carry real intent, or only a table of contents? In complex projects multiple LLDs may look semantically relevant; the skill helps the user select the correct one by surfacing candidates and their scopes rather than silently picking. If an LLD exists, confirm coherence with the change and update as needed. For an LLD-level choice with real tradeoffs that no document settles (an *unsettled choice*), the agent sketches 2–3 options naming downstream consequences, as in Phase 1, and the user selects before the LLD is drafted around it. **Where a decision or term lives.** A decision attaches at the lowest design node whose subtree contains everything it affects (HLD tenet *Intent attaches at the lowest node that dominates it*): substance that is itself a design choice for the siblings rises to their shared parent, while a mere downstream obligation (a sibling reading, displaying, or conforming to the decision) stays put, and the sibling declares its reliance in its own design doc. Terms follow the same rule. A term is defined at the lowest node that dominates every node that uses it, so vocabulary flows down the arrow and never up; a term coined in a leaf that a parent or sibling comes to need moves up to their shared ancestor, which for a term the whole project uses is the HLD. Before coining a term at all, the agent prefers a plain descriptive phrase: a coined term pays for its definition lookup only when several nodes need the same exact concept, and a reader who skips the lookup misreads it. When drafting would place a decision or a term below the nodes it reaches, the agent moves it up, or raises it with the user when the move crosses a segment boundary. After drafting or substantially revising an LLD, the agent runs an **LLD-level edge-case probe** — a list of "what happens when..." questions pointed at *this LLD's own gaps*: missing state transitions, unstated invariants, unspecified API error shapes, ordering assumptions inside the component. Cross-component interactions and cross-spec ambiguities are the target of Phase 4, not here. When a subagent is available the probe is delegated to it for cleaner, less-biased coverage. The user triages the gap list and decides which gaps to fix in the LLD vs. defer as open questions.
3. **EARS spec draft or update** — every LLD change produces a corresponding EARS update (new specs, revised specs, or deleted specs). Spec IDs are stable; revisions mutate text, not IDs, unless scope genuinely changes. Deleted IDs are not reused — per *docs carry current intent*, and git preserves the history. EARS requirement content is expressed only in the owning node's `{node}-specs.md` — never defined in a design doc. A design doc may cite spec IDs for navigation, but a requirement line, a status marker, or an in-place definition of what an ID requires inside a `-design.md` collapses the design and spec layers and inverts the arrow: the design layer ends up owning requirements, and statuses sit where audits don't look. After drafting or revising specs, the agent runs **post-draft consistency verification**:
   - **Coverage** — are there behaviors described in the LLD that have no corresponding EARS spec?
   - **Contradiction** — do any specs say different things about the same behavior?
   - **Implicit scoping** — are any specs phrased as universal when they actually apply only to one context? When the current change adds a new mode or variant, audit sibling specs for scope that was implicit when only one variant existed (see `ears-syntax.md § Scope Disambiguation` for the full litmus).
   The agent presents a brief consistency report alongside the specs; the user resolves issues before approval.
4. **Intent-narrowing edge audit** — distinct from the LLD-level probe in Phase 2 in what it targets. Phase 2 looked inside one LLD for its own gaps; Phase 4 looks across LLD + specs together for cross-spec and cross-segment divergence:
   - Interactions between this LLD's specs and a sibling segment's specs (who owns what state?), starting from the list of nodes that rely on the change (see *Decisions other nodes rely on*): each one's adjustment is checked against the drafted specs, and any whose adjustment is unclear goes to the user.
   - Specs that read cleanly in isolation but admit two different behaviors when composed with another spec in the same segment.
   - Namespace or feature-prefix ambiguity (does spec X apply to mode A, mode B, or both?).
   - Sequencing ambiguity across specs (if A and B are both required, does order matter?).
   - Places where the user's latent intent is probably narrower than what the specs literally allow.

   The skill surfaces these and asks the user to resolve them before tests are written. LID's fundamental purpose — narrowing the agent's output distribution to the user's latent intent — is carried by this step more than any other.

   Phase 4 runs two mechanisms. The **compositional audit** (the target list above) targets cross-spec and cross-segment divergence. The **divergence probe** targets each new or changed spec line individually: generate 2–3 deliberately divergent plausible readings — what a blind implementer could take this line to require — and surface only the *genuine* forks to the user for resolution before tests are written. Introspection ("does this look ambiguous to me?") is performed by the same distribution that would silently pick one reading; sampling divergent readings is what makes the unpinned sub-decision visible. Use the most context-independent reader available: in-context generation is the floor; when subagents are available, delegate to blind readers given *only* the spec text — never the conversation (same precedent as the Phase 2 probe's delegation); where the platform allows, an equivalently capable model from a different provider is stronger still. A fork's resolution lands as a **narrowing edit to the forked line or a new atomic spec line — never** a compound "shall X and Y" bundle.
5. **Tests-first** — tests are written *before* the code that satisfies them, per the HLD's intent-preloading rationale. Tests carry `@spec` annotations citing the EARS IDs they verify. The skill does not proceed to code until tests exist and fail in the expected way.
6. **Code** — implementation follows. Code carries `@spec` annotations placed at the *entry point of the behavior's implementation graph* — the topmost function or module that owns the specified behavior, not every helper in its subtree. When a behavior spans multiple subsystems (e.g., UI + API + database), annotate at the entry point in each subsystem. Tests follow the same rule: annotate the test that directly exercises the spec, not every assertion. On completion, the skill runs **coherence verification** (see below).

### Coherence verification

Phase 6 ends with a two-layer coherence pass.

**Structural checks (deterministic; soft-block completion):**

1. All tests pass: the whole project's, not only the changed segment's.
2. Every `@spec` annotation in the changed files points to a spec ID that exists in a spec file.
3. Every behavioral EARS spec cited by the LLD has at least one test citing it.
4. No spec file references a deleted spec ID (either in headers or in cross-references).
5. Every node listed as relying on the change has been adjusted, or the user has ruled on how it adjusts.

*Soft-block* means the skill will not consider the change "complete" until these pass, and surfaces the failure clearly. The user can override per the user-is-always-right tenet — this is not a CI gate or a linter, consistent with the HLD's "not a linter or validator" non-goal. The skill makes the cost visible; the user decides. When the project declares a coherence script under `## LID Tooling` in the instruction file, these structural checks may be delegated to that script (see `docs/intent/arrow-maintenance/arrow-maintenance-design.md § Reference tooling`); without a declaration, they are performed in-prompt.

**Semantic checks (agent judgment; surfaced, do not block):**

1. Do the updated specs describe behavior consistent with the LLD?
2. Does the updated LLD match the HLD's architecture?

The agent re-reads each adjacent level of the arrow for the changed segment and produces a short narrative report: for each spec/LLD/HLD pair, either "consistent" with a one-line justification or "needs review" with a specific point of tension. Semantic findings are surfaced for user review but do not block the change, because "match" at the prose level is judgment, not a theorem.

If the user overrides a phase ("skip EARS here", "skip tests for this change"), the skill warns about the drift risk and honors the override. The user is always right; the skill's job is to make the cost visible, not to block.

### Cascade discipline

**Cascade** is this: when a change is made at one level of the arrow (HLD, LLD, EARS, tests, or code), the levels *downstream* of that change are reviewed and updated in the same session so the arrow stays coherent. A spec change implies potential test and code changes; an LLD change implies potential spec/test/code changes; an HLD change implies potential LLD/spec/test/code changes. Cascade is the mechanism by which intent changes propagate to implementation without manual follow-up, and its absence is what lets drift accumulate silently.

The skill enforces cascade at arrow boundaries. *Within* one segment — one LLD, its spec file, and the tests and code whose `@spec` annotations name its EARS IDs — cascade is free: the agent updates downstream levels in the same session without further confirmation. **Cascade follows reliance across segments too.** A node in another segment that relies on a decision the change alters is part of the change: it adjusts to stay true to what it relies on, through its own docs, specs, tests, and code, without a ruling from the human (see *Decisions other nodes rely on*). **Other crossings pause.** A change that would push a new decision, term, or obligation into another segment's own intent, changing what that segment is for rather than keeping it in step, is flagged, and the agent asks before propagating it, because real LLDs are uneven and that kind of cross-boundary cascade propagates incoherence from under-specified regions into well-specified ones. A boundary limits where the agent decides without asking, never where it looks: whether a change reaches other segments is established by searching for what relies on it, never assumed from where the change starts.

An arrow segment is the territory owned by one *leaf* LLD. Boundaries are defined by the leaf prefix — the full root-to-leaf path identifying that segment: specs sharing the leaf prefix are in the same segment; specs whose path diverges at any earlier point belong to a different segment. This makes the boundary check a prefix comparison rather than a structural analysis. When two leaves would naturally collide on a path prefix (two unrelated segments both named, say, `USER`), the skill asks the user to disambiguate the position rather than silently coalescing them.

**Cascade and uncommitted work.** When cascade would touch files the user has uncommitted changes in, the skill warns with a description of the intended changes and proceeds only after confirmation. It does not silently edit over pending work.

**Cascade and inconsistent arrows.** Arrows are often inconsistent: a partial cascade from a prior session, code that misses or contradicts a spec, a failing test, a `## Relies on` entry whose pointer no longer resolves. Specs, tests, and code realize the intent the design docs hold, so wherever one of them differs from intent the design docs cover, the agent repairs it as part of the current change, whether or not this change caused the difference, and shows the repair at the stop of the phase where it lands, as it shows a dependent's edits. What the design docs leave open goes to the human instead: design docs that disagree with each other, a spec that says more than its design doc, tests or code that do something no intent covers, a mode transition left part-way, or scoped arrows that overlap. A difference counts as covered only when the design docs plainly settle what the artifact should be; when that is unclear, it goes to the human too. A repair that is hard to undo also goes to the human, as any such change does. Repairs and questions alike are settled before the change is called complete; neither is left as a note in the completion report. A user who wants a repair kept out of the change is overriding a phase requirement: warned, then honoured. The agent repairs what it comes across along the way; systematic inconsistency-hunting lives in the `arrow-maintenance` overlay.

**HLD-originating cascade.** A change that starts at the HLD fans out across every segment beneath it, and one that starts at a sub-HLD across the segments in its subtree; the segment rule cannot apply uniformly, so the skill reviews each affected LLD against the change in turn. A segment that only has to stay true to the changed decision (it uses a value the HLD sets, or follows a rule the HLD states) adjusts the way a dependent does, through its docs, specs, tests, and code, without a ruling, and goes to the human only where how it should adjust is unclear. Where the change is a new stance for a segment, one the segment must make decisions of its own to absorb, the skill pauses at that segment to confirm the change lands cleanly before cascading to its specs, tests, and code. The user sees one pause per segment that takes a new stance, not one grand pause at the start.

**Lifecycle events.** When a cascade implies a split, merge, or rename of a segment (for example, an HLD change that dissolves a segment's boundary with another), the skill defers to the mechanics described in the `arrow-maintenance` LLD's Lifecycle Events section rather than re-specifying them here. Lifecycle events are first-class there; this skill recognizes them and hands off.

### Decisions other nodes rely on

The HLD's *Decisions that other nodes rely on* sets the principle: each decision has one owner; nodes that rely on it declare that reliance and, where their behaviour depends on it, pin it in a test; the nodes that rely on a decision are found by searching when it changes, and move with it. This section is how the workflow carries it out.

**Declaring reliance.** A design doc that relies on a decision another node owns lists it in a `## Relies on` section. The doc carries the section only when it has something to list.

- **What counts as reliance.** A node relies on a decision another node owns whenever something in it is changed, behaves differently, or comes out otherwise because of that decision, whatever the medium: code that computes with a value, tests that use another node's test helpers, prose written in a voice another node defines. A node is either self-contained or it relies on others; there is no lesser kind of use that goes undeclared.

- **What an entry holds.** The owning node, a pointer to the decision, and one line on what this node does with it. The pointer is the decision's heading in the owner's design doc, plus the owner's spec IDs where they exist. Example: "Alerting reads the sync failure count (`logging` § Log record format, LOG-FMT-003)."
- **External owners.** An owner outside the repository (another repository, an external API, a vendor) is named with where its decision is published.
- **No restating.** The entry points to the decision and never restates its content, so a change at the owner has one place to land.
- **Ancestors are not listed.** Intent flowing down from a node's ancestors, including rules an ancestor sets for some of its descendants (below), reaches the node through the tree and is traced in its References section.
- **Stated decisions only.** A node relies only on what the owner's design doc and specs state, never on the owner's code (its internal functions, private storage, or file layout). Only the stated decisions are the owner's to keep stable.
- **In requirements.** Where reliance shapes a requirement, the spec line cites the owner's spec ID, or the owner's heading where there is no ID, rather than repeating the value.
- **Citing does not change segments.** A citation made as reliance leaves the citing doc in its own segment. Segment membership follows a spec's own prefix and the `@spec` annotations on tests and code, never a citation.
- **Entries stay true.** Every entry points to an existing heading or spec ID, and the node still relies on it. An entry whose pointer no longer resolves is repaired, not dropped: the reliance may still be real. An entry is removed only when the node no longer relies on the decision.
- **Declaring is part of the cascade.** Writing an entry into another segment's design doc, for reliance a change found, is part of that change's cascade and needs no ruling of its own.

**Pinning reliance in a test.** Where a node's behaviour depends on a decision another node owns (a value it computes with, a format it parses, a rule it shows its users), the node also carries a test, among its own, that pins the reliance. The test drives the owner through what the owner states and checks that this node still agrees with it, so a change to the decision that the dependent does not absorb makes the dependent's test fail.

- **It belongs to the dependent.** Its `@spec` annotation names the dependent's spec, so it stays in the dependent's segment. It names the decision it pins the way a `## Relies on` entry does, and the entry names the test.
- **It pins the reliance, not today's value.** "Alerting fires on the failure count the log record carries", not "alerting fires at 5": the test holds across changes the dependent absorbs and fails on the ones it does not.
- **It is written in the change that declares the reliance,** in Phase 5 with the node's other tests, or before the change completes for reliance first declared after Phase 5. That covers both a change that gives a node something new to depend on (*Building new intent*) and a cascade that finds reliance never declared.
- **Where no test can reach it** (a project without tests; a node whose output is prose another node's intent shapes, as a voice guide shapes a book's chapters; an external owner with no test double), the declaration stands alone and the entry says the reliance is unpinned.
- **Reliance on another node's test helpers is pinned by the tests that call them.** They fail when a helper is removed or its interface changes, and the `## Relies on` entry names them. No further test in the dependent re-checks what a helper does: that is the owner's decision, so the owner states what each helper does and its own tests check it, the way a provider keeps the fakes it ships honest.
- **It moves with the decision, never against it.** When the owner's decision changes, the cascade updates the test to the new decision along with the behaviour it pins. It is not loosened, skipped, or deleted to let the change pass.

**Rules that bind many nodes.** A rule that several nodes must follow ("every component that runs a background job writes its log in the shared record format") needs no mechanism of its own. It is an ordinary decision of the lowest node whose subtree holds every node it binds, as the project defines that set (the HLD, for a rule that binds the whole project). That node writes it as one statement in its design doc, under whatever heading fits the doc: the rule, which of its descendants it binds in the project's own words, and, when another node owns the rule's content (the record format, here), a `## Relies on` entry pointing to that owner. When the owner of the content is itself an ancestor of every node the rule binds, the rule already flows down the tree and the entry is unnecessary. The nodes it binds inherit it as they inherit any ancestor's intent, and their specs cite it where it shapes a requirement. When a node the rule should bind lands outside that subtree, moving the rule up to cover it is a cross-segment edit and pauses like any other.

**Building new intent.** When a change adds a node, or gives an existing node something new to depend on:

- the agent reads the node's ancestors for rules that bind it;
- at the Phase 4 edge audit, it sweeps the node's own reach and declares each reliance it finds on something another node decides. Examples include a value it reads, a format it produces for others, a rule it follows, a behaviour or timing it expects, or a resource it shares; the list is not closed. The tests that pin them are written in Phase 5, where *Pinning reliance in a test* applies;
- it re-checks the node's existing `## Relies on` entries as *Entries stay true* describes;
- reliance that first appears in Phase 5 or 6 (a test or code that comes to use another node's value, say) is declared, and pinned where pinning applies, before the change completes, and shown at the stop of the phase where it appeared.

**Finding what relies on a change.** In Phase 2, once the decisions a change alters are identified, the agent searches before concluding that the change stays inside its segment.

A change alters a decision when it:
- changes its spec text, its meaning, a value, or a format;
- edits the implementing code in a way that changes what the code does, not only how it does it;
- renames, moves, splits, merges, or deletes the owning node, or the heading the decision sits under.

The search covers design docs, spec files, tests, code, and any other project text (configuration, alert rules, queries). It looks for:
- the changed spec IDs, including any the change retires or renumbers;
- the decision's distinctive terms: names, field names, values, units, and the owning node's name and heading text;
- callers of the code that implements it.

In a project without code or spec files, the search covers what the project has. In any project the agent may leave out generated and vendored paths (installed dependencies, build output), and says so in one line. In a large project it may also leave out terms too common to tell anything apart, and says which. It leaves out nothing else.

**Listing the dependents.** At the Phase 2 stop, once the altered decisions are identified, the agent lists every node outside the segments the change itself sets out to alter that relies on them, declared or found, each with how it adjusts to stay true to what it relies on. The Phase 4 edge audit checks each listed adjustment against the drafted specs. If a later phase alters a decision the list did not cover (a code edit in Phase 6 that changes a format, say), or a dependent's adjustment changes something a further node relies on, the agent searches again, extends the list, and shows the extension at that phase's stop before going on.

A hit in a doc that belongs to no segment (the HLD or a sub-HLD) counts as outside the change's segment; a change that starts in such a doc follows *HLD-originating cascade*. Hits that are checked and unaffected (a screen that shows a value whose meaning the change leaves alone) are listed as checked, in one line per node however many hits it holds.

**Carrying the cascade.** Most dependents need no ruling: the agent carries the change through each one, phase by phase alongside the change's own levels, so each stop shows the dependents' edits at that level, and declares and pins reliance it found undeclared. Three kinds go to the human, at the stop where they are found:

- **How a dependent should adjust is unclear.** The change splits a meaning the dependent relied on, so that two things it treated as one now differ, or the new decision leaves it more than one sensible way to follow. This is a spec fork and goes to the human like any other.
- **Reliance on the owner's internals.** Code that depends on something the owner never stated. The remedies are for the owner to state it as a decision, or for the dependent to stop depending on it; the human chooses.
- **A file no node claims** (unannotated code, configuration) is shown with its location, and the human says which node it belongs to.

The change is complete when every listed dependent has been adjusted, or the human has ruled on how it adjusts, and the whole project's tests pass, not only the changed segment's: a test that pins reliance sits in the dependent's segment, where a run scoped to the change never reaches it. A dependent left out of step breaks the tree, so a human who wants to stop short is overriding a phase requirement, handled as any phase override: warned, then honoured.

**Advice on boundaries.** Dividing a design into nodes produces nodes that rely on each other, and a dependency alone is no reason to merge or restructure them. The signal that a boundary needs review is repeated co-change of a pair of segments: at least three of the last five changes touching either segment touched both.

- **A change** is one logical change: a merged pull request where the project merges through them, otherwise a commit. The change being completed counts as the newest.
- **A change touches a segment** when it alters the segment's design doc or spec file, or a file carrying one of its `@spec` annotations. Edits that only declare reliance do not count.
- **A change touching two or three segments** counts for each pair among them. A change touching four or more (a release, a restructuring, a sweeping rename) is left out: it says nothing about any one boundary.

The agent works out the count from version-control history and the spec prefixes, whenever a change it is completing crossed a segment boundary. It skips the check when:
- the project has no version control;
- fewer than five changes have touched either segment of the pair since either segment's boundary last moved.

When the signal fires, the agent raises it once, with:
- the changes as evidence;
- a concrete alternative boundary;
- the cost of moving there: spec IDs and annotations rewritten.

When one change flags several pairs, they are raised together in one prompt, each pair with its own evidence, alternative, cost, and choice. For each pair the human chooses one of three:
- **Restructure now,** as part of this change. The restructuring walks the arrow like any change, with lifecycle events handed to arrow-maintenance.
- **Keep the boundary.** The choice, the alternative, and why are recorded as a row in the Decisions & Alternatives table of the lowest node that dominates both segments. When the human gives no reason, the agent suggests one, and records it only if the human agrees.
- **Defer it to a maintenance run.** The change completes as it is. An arrow-maintenance audit, which looks for this signal across the whole history and recommends improvements to the arrow's structure, takes it up later.

The agent does not raise the same pair again in a change until three further changes have touched both. When the project does not use the arrow-maintenance overlay, the agent mentions once per session that its audits track signals like this over time, so a deferred restructuring is not forgotten.

Structural advice is cheapest before spec IDs exist. When drafting a fresh HLD, the agent asks the human for a few changes they expect to make, walks each through the proposed structure, and reports how many segments each would touch.

### Bug fixes

Bug fixes are not a special case. They walk the arrow like any other change: find where the behavior diverged from intent, determine whether intent needs to change, is already expressed but wrong, or was never expressed at all, and cascade from there. Fixing code without walking the arrow is a bypass — the skill warns but does not block, per the user-is-always-right tenet.

### Brownfield LLD content

LLDs for reverse-engineered components start with incomplete or inferred content. They use the **same template and same section structure** as greenfield LLDs — there is no separate brownfield LLD format. What varies is the content's starting state:

- **Decisions & Alternatives** table entries carry `[inferred]` in the Rationale column when a decision was observed in code rather than authored by the user. As the user confirms or refutes the inference in subsequent sessions, the `[inferred]` marker is removed and the rationale is written out, or the decision is revised.
- **Open Questions & Future Decisions** holds observed-but-unexplained behaviors and technical debt discovered during reconnaissance. These migrate out (into Decisions, into specs, or into a planned remediation) as the user engages with the code.
- **Major sections** may describe current state alongside intended behavior when the two differ; flag the divergence explicitly rather than pretending the code matches intent.

As a brownfield LLD matures through normal LID cascades — each change triggers the skill's phased workflow — inferred content becomes authored content. No migration command is needed and no "graduation" step is triggered; the LLD simply evolves in place under the standard cascade discipline. This matches the HLD-level convention for Scoped LID (HLD sections may be marked "not yet specified" and filled in over time).

## Phase-Requirement Policy

The skill enforces this phase set per mode. This table is the reference the `linked-intent-dev` skill uses when prompting for missing phases:

| Phase | Full LID | Scoped LID |
|---|---|---|
| HLD | Required, all standard HLD sections filled | Required, sections may be marked "not yet specified" |
| LLD per leaf intent component (a component with internal depth becomes a sub-HLD with child components rather than one LLD) | Required for all components | Required for components in scope only |
| EARS spec file per behavioral component | Required | Required (linkage is not optional) |
| Tests before code | Required | Required (TDD is not optional) |
| `@spec` annotations on code and tests | Required | Required (linkage is not optional) |

## `index.yaml` Updates during Changes

When a change is made inside an arrow segment (phases 2–6 above), this skill updates the segment's entry in `docs/arrows/index.yaml` (if the overlay is present) — status transitions, `next`, `drift`, `audited_sha` on completion, and, when the change edits a `## Relies on` section, the `blocks`/`blockedBy` lists derived from it. The schema is defined authoritatively in `docs/intent/arrow-maintenance/arrow-maintenance-design.md`; this skill writes to fields already specified there. When the two disagree, the arrow-maintenance LLD is the authority. The design docs' `## Relies on` sections are the record of reliance between nodes. The index's `blocks`/`blockedBy` work ordering is derived from them, as the arrow-maintenance design defines, and the skill writes nothing else about reliance into `index.yaml`.

Authority between artifacts: `index.yaml` holds the source of truth for per-segment status and timestamps. The per-segment arrow doc's References and Spec Coverage sections are *derived views* — they are regenerated from source scans (grep for `@spec`, file existence checks, eval-citation checks) during audit, not hand-maintained in ways that can diverge from source.

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| When a decision doc is offered | At a settled choice forecast to stay live (credible options traded against more than one criterion, other nodes about to size themselves around it); offered once with the row as the alternative; written only on the user's acceptance | Write a doc whenever a decision would stay non-obvious, without asking; state the intended record (none, row, doc) at every settled choice; offer a doc at every options sketch | Users offered a doc tend to accept it whether or not it is needed, so a broad offer makes docs common. Reserving the offer for choices that clear the bar keeps docs rare while leaving the call with the user; writing without asking takes the call away from them (*judgment still reaches the human*). |
| What reaches the human under delegation | Judgment defaults to the human. A named, non-exhaustive list gives the recurring kinds. The user lets kinds go in their own words (for the project or for one stream of work) by the risk they perceive, with the agent free to suggest a preference it observes. Spec forks and hard-to-undo changes need a deliberate opt-in. A capability flag brings a flagged kind back to the human unless the user, knowing the flag, prefers otherwise | A configured stakes level (low / medium / high) with a fixed routing table; a closed checklist; a coined umbrella term for the kinds; hard "never delegate" rules; no list, relying on per-phase stops alone | Per-phase stops already show the human everything, so this matters exactly when inspection is let go. Risk is the user's perception, not the project\'s shape, and a tier table would be arbitrary; the user's own words say it better and add no LID configuration (*Minimum surface*). A closed checklist would teach the agent that anything off-list is its own to decide, when judgment itself is what the human contributes (*Design for the pair*). An umbrella term would compress the idea at the cost of a glossary lookup, and a reader who skipped the lookup would misread it; each kind's own descriptive name says what it is. Hard "never" rules would override *the user is always right*; a deliberate opt-in keeps the user in charge while making the costly choices conscious. |
| Arrow boundary definition | Leaf prefix — the full root-to-leaf path of the owning leaf LLD's segment | LLD file identity; directory membership; manual tagging | Prefix comparison is cheap and already present in the path-concatenated ID. The leaf prefix delimits exactly one leaf LLD's territory even in a nested tree. LLD file identity couples boundaries to file organization; manual tagging is surface growth. |
| Project-tenet capture | Dedicated `## Tenets` HLD section, elicited in Phase 1 | Fold tenets into Key Design Decisions as an entry type; guidance-only note with no fixed heading | A tenet governs a *future, unanticipated* choice; a Key Design Decision records a *past* one — conflating them forfeits the forward-looking edge-detection value that is the whole point of a tenet. A fixed, greppable heading makes tenets an arrow anchor; a guidance-only note is weaker for navigation. Elicitation rides on the existing HLD phase, so no new surface is added. |
| Bug-fix workflow | Walk the arrow like any other change | Short-circuit to coherence check; dedicated bug-fix path | Bugs are intent gaps — either the spec was wrong or never existed. Treating them as a special case lets the agent "fix" code while the upstream intent stays unexpressed, which is exactly the rot LID is designed to prevent. |
| Phase override by user | Allowed, with warning | Blocked; allowed silently | The user is always right; the skill's job is to make the cost visible. Blocking would compete with the agent's authority to judge local context. Silent allow forfeits the drift signal. |
| Where reliance between nodes is recorded | A `## Relies on` section in the dependent's design doc, carried only when it has entries; a rule that binds many nodes stated once, as an ordinary decision of the lowest node holding them all, which they inherit through the tree | A list of dependents kept by the owner; hand-kept dependency edges in the arrow-maintenance index; a separate tree or catalogue for intent that spans nodes; a section required in every design doc; each project's own section (`## Cascade`, `## Interfaces`, …) | Only the dependent knows it depends. A list on the owner's side is a second hand-kept copy that goes stale while still reading as complete. The index and a separate tree are second navigation axes (*Verticalize intent*), and a separate home becomes a junk drawer for intent that is hard to place. A required section adds surface to every doc for the minority that need it (*Minimum surface*). Per-project sections diverge, so an agent cascading from one doc cannot know where to look in another. |
| How the nodes that rely on a change are found | A search of the whole project (design docs, specs, tests, code, other text) for the changed and retired spec IDs, the decision's distinctive terms, and callers of its code, run before concluding the change is local | Search by spec ID only; read only the design docs; trust declared reliance alone | A restated rule carries no ID, and a renumbering breaks a search by ID, so terms are needed. Reliance never declared exists only where it is used: code, configuration, queries, or prose. Trusting declarations alone protects only what was declared, which is exactly the failure the search exists to catch. |
| Cascade into nodes that rely on a change | Part of the change, across segments too: each dependent adjusts without a ruling, and the human is asked only where how it adjusts is unclear, at the Phase 2 stop or the Phase 4 audit. Other crossings pause | Pause at every boundary and ask whether to propagate; pause and ask how each dependent adjusts | A dependent left out of step breaks the tree, so "whether" has one acceptable answer, and asking it invites leaving the dependent behind. In evals on a two-crate project, agents under the pause named an affected dependent and left it, as a note in the completion report or deferred to an owner with no view of it. Told that reliance cascades, they named the dependent at an early stop far more often (14 of 20 runs against 5 of 20). Outcomes moved less (6 of 20 against 3 of 20), because most remaining misses were a meaning the change split, which is a question for the human. |
| How reliance is pinned | A test in the dependent that drives the owner's stated decision and checks that the dependent still agrees, written in Phase 5 of the change that declares the reliance; the whole project's tests run before a change completes | Declarations alone (`## Relies on`, spec citations); an `@reliance` tag on the dependent's code; expectations the dependent registers with the owner, as in consumer-driven contract testing | Declarations reached agents but rarely changed what they did. In evals on a two-crate project, where the dependent relied on an assumption no spec line stated, agents kept its behaviour in 5 of 30 runs with the reliance declared in the design doc, on the code, or both, and in 5 of 5 with a test pinning it. The code tag reached the agent in every run and improved neither the outcome nor the cost of finding the dependent. Expectations registered with the owner put the same check in a second place to keep in step. |
| How reliance on test helpers is pinned | The dependent's tests that call the helpers, named in the entry; the owner states what each helper does and tests it | A pin test in each dependent that re-checks the helpers' behaviour; the entry left unpinned | Re-checking puts the owner's check into every dependent, double-testing what the provider already owns. The calls already fail when a helper's interface changes, and a change in what a helper does is caught where that behaviour is stated. An unpinned entry would say no test reaches a reliance that the dependent's own tests exercise. |
| How a dependent's spec refers to a decision it relies on | It cites the owner's spec ID, or heading, rather than restating the rule | Restate the rule in the dependent's own words | A restated rule gives a change at the owner nowhere to land. In the same evals, where the dependent's spec line restated another node's rule, declaring the reliance took agents from keeping the dependent's behaviour in 13 of 28 runs to 27 of 30; the citation alone, 9 of 10. |
| How the dependents are reported | One list at the Phase 2 stop, each dependent with its adjustment, checked again at the Phase 4 audit | Sorting every hit into four groups and reporting the sort twice; reporting where the agent searched | In the same evals the fuller procedure was rarely followed and did no better than an instruction to look past the boundary and say where it looked (7 of 15 runs against 11 of 15). Saying where it looked did not predict whether the agent kept the dependency (4 of 11 runs that said, 8 of 21 that did not), and agents told to say it often did not. Only what a large project leaves out of the search is reported, because that is a choice the human may want to reverse. |
| Differences from intent found along the way | Repaired as part of the change that finds them, wherever the design docs settle what the artifact should be, whether or not that change caused them; what the design docs leave open goes to the human | Surface them and leave the repair to the human; take a baseline when the change starts and hold the change only to what it creates or makes worse | Specs, tests, and code realize the design docs' intent, so a difference the docs settle has one right answer and nothing for the human to decide. Left in place, it misleads the next change that reads it. A baseline keeps each change narrow, but leaves every difference it finds waiting for a change of its own. |
| What a node may rely on | What the owner's design doc and specs state | Anything observable about the owner, including its code | Only the stated decisions are the owner's to keep stable. Reliance on internal functions, private storage, or file layout breaks silently when the owner changes them (the Law of Demeter, applied to design nodes). |
| Signal that a boundary needs review | Repeated co-change of a pair of segments, counted from history: at least three of the last five changes touching either segment touched both. Raised once with evidence, an alternative, and its cost; raised again only after three further changes touch both | The rate at which one segment's specs cite another's; any dependency at all; the agent's judgment with no threshold; raising it at every boundary crossing | A dependency alone says nothing about a boundary; repeated co-change is what a poorly drawn boundary costs. A count the agent can take from history gives every model the same trigger and lets the human check it. Raising it once and recording the choice keeps structural advice from turning into churn. The numbers are a starting point, to revisit with use. |

## Open Questions & Future Decisions

### Deferred to implementation

1. ~~**Scope declaration format**~~ — *Resolved*. Declared in `## LID Scope` section of the instruction file with bulleted include/exclude globs; section omitted when mode is Full. See the Scope declaration format section above. Original candidates (dedicated `docs/scope.yaml`, inferred from `docs/intent/`) were rejected because the instruction file is already read unconditionally and the section-in-a-file form matches the `## LID` block precedent.
2. **HLD template file format** — referenced by the `update-lid` skill for bootstraps in either mode. The standard section list (problem / approach / users / goals-and-non-goals / tenets / system design / key decisions / success metrics / FAQ / references) is the intended baseline; exact headings and commentary prose to be drafted during implementation.
3. **Description-optimization cadence** — when is `run_loop.py` run against the `linked-intent-dev` skill's description to keep trigger accuracy calibrated. Candidates: every skill-body change; periodic; on-demand only.
4. ~~**Checking that reliance still holds**~~ — *Resolved*: the dependent pins the reliance in a test of its own (*Pinning reliance in a test*). Expectations registered with the owner, modelled on consumer-driven contract testing, were the candidate; the dependent's own test makes the same check in one place.
5. **Co-change thresholds** — "three of the last five" and "three further changes" are starting values. Replaying four LID projects' history, counting every change made the signal unusable (up to 285 pairs flagged in one project); leaving out changes that touch four or more segments brought it to between zero and three pairs per project. Whether those flags were right has not been judged. Revisit once projects report how often the signal fires and how often the human acts on it.
6. **Dependents outside the repository** — a search of the project cannot find them. Whether an owner whose decisions other repositories rely on should say so on its own side, as a published contract with a compatibility policy, is open; tests that pin such reliance live in those other repositories, out of the owner's reach.

## Relies on

- Shows the tour offer as the tour states it, and adds the tour's notes during a person's first change (`tour` § Offering the tour, § Notes during the first change; ONB-TOUR-001). Unpinned.

## References

- `docs/intent/linked-intent-dev/linked-intent-dev-design.md` — parent `LID` sub-HLD; plugin-level concerns (mode detection, spec ID format, the LID-on-LID linkage inversion, eval metadata schema) live there.
- `docs/high-level-design.md` — the HLD this LLD traces from; its Key Design Decision *Decisions that other nodes rely on* is the principle *Decisions other nodes rely on* carries out.
- `docs/intent/linked-intent-dev/update-lid/update-lid-design.md` — sibling leaf LLD covering the `update-lid` skill.
- `docs/intent/linked-intent-dev/lid-coach/lid-coach-design.md` — sibling leaf LLD covering the `lid-coach` skill.
- `plugins/linked-intent-dev/skills/linked-intent-dev/references/ears-syntax.md` — EARS syntax reference.
- `plugins/linked-intent-dev/skills/linked-intent-dev/references/lld-templates.md` — LLD structure template.
