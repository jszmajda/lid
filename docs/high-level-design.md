# High-Level Design: Linked-Intent Development

## Problem

Modern AI coding agents rarely write bugs anymore. What they write are *intent gaps* — places where the agent assumed one meaning and the human held another. With frontier models, the binding constraint on building complex systems is no longer code generation; it's creating, clarifying, and maintaining intent as a system grows and changes.

Terms used throughout — *arrow*, *drift*, *coherence*, *cascade*, *intent component* — are defined in the Glossary section near the end of this document.

Traditional intent-maintenance tools don't close the gap:

- **Tribal knowledge** requires a human longevity that teams rarely have and doesn't transfer between people.
- **Documentation** rots faster than it can be maintained; invaluable in 0-1, stale by year two.
- **End-to-end tests** are slow, which creates pressure to add mocks that silently lie.
- **Behavior-Driven Development (BDD)** frameworks are readable but separate spec from step definitions, forcing agents to load more files and still leaving drift detection to a human spotter.
- **Canaries** work well but are expensive and only cover production flows.
- **Modularization** reduces local complexity while worsening whole-system understanding — implicit contracts across subsystems multiply.

Agentic coding magnifies all of this. Each session brings a new capable programmer who doesn't share the previous session's context. `CLAUDE.md` and agent memory systems narrow the gap but don't close it. There remains a persistent mismatch between what's in the human's head and what's in the agent's context window.

LID reframes the problem: **code is no longer the artifact of attention. Intent is.** The agent is an english compiler; specifications are source; code is compiled output. What gets built can match what was meant only while the *arrow of intent* — vision through design through requirements through tests through code — holds the whole of what was meant, and stays coherent from top to bottom.

## What LID Is For

LID's job is to make sure that what gets built is what you meant, including what you hadn't thought to say, and that it stays true and coherent as the system grows.

The design is the source. Agents build everything else from it, so LID:

- **draws out what you mean,** asking about what matters before building on it;
- **finds the patterns** in what you want, and offers them back as tenets that can settle choices nobody has met yet;
- **builds it correctly,** checking that what's built does what the design says, with nothing missing and nothing extra;
- **keeps questioning the design,** and when something new disagrees with it, finds out which is right.

The same design is your window into the system: what it's for, how it fits together, and why. The more of your intent it holds, the more an agent can decide alone and still get right.

### Why it takes a process

Every decision on a project rests on some understanding of what the project is meant to be. That understanding is its intent, and on most projects it has never been in one place. The people who were there remember why something is the way it is. The business knows its own odd cases. Third parties, such as customers, suppliers, and regulators, each hold a part, and so do past mistakes. A team builds well when enough of this reaches whoever is deciding, and mostly it does, because people work together for years and know whom to ask.

A coding agent has none of that. It starts each session with no memory of the project. It can look up what a third party has published, but not what was agreed with them, or how this business has chosen to work around it. It still makes decisions all day, and it makes them the way a capable stranger would. The results look reasonable, so it's easy to assume that good sense will supply the rest.

The codebase can't supply it. Code says what a system does. It can't say what the system is for, whom it serves, what was ruled out and why, or what would count as failure even with every test passing.

A person doesn't hand it all over either. Some of it seems too obvious to mention, or is something everyone here has always known. Some of it only a colleague knows. Some of it they haven't noticed they care about, and some they only work out when they see the wrong thing built. Bringing it out takes a process.

LID is that process. The work comes down to three jobs:

- **Capture intent.** Draw out what the person means, including what they haven't thought to say, and write it where any later session will find it.
- **Maintain it.** Keep it true as the project, and the person's own understanding of it, change. What's written down is the best account so far, so when new intent disagrees with it, find out which is right.
- **Realize it.** See that what's built is an accurate and complete realization of that intent: nothing they didn't mean, and nothing they meant left out.

Capture comes first, because the other two inherit whatever it misses. An arrow can agree with itself from top to bottom and still describe the wrong system, and every check of one level against the next will pass. Coherence is necessary, and checks can show where it fails, though a check that finds nothing doesn't prove that it holds. Whether capture is complete can't be checked at all: intent that nobody has expressed leaves nothing to check against. So LID never claims that it is. It keeps drawing intent out, a little at a time, wherever an answer is likely to show something new.

All of this matters more when several agents work at once. Each one decides from the context it was given, and their decisions have to fit together. Wherever those decisions meet, the agents need the same intent to decide from.

## LID as a Structure for Intent

The clearest way to describe what LID *is*, rather than what it *does*, is that it is **a structure for the English you give your coding agent** — a layered way of writing intent at different levels of detail, from broad direction at the top down to the granular claims tests can verify. Agentic coding tools — Claude Code, Cursor, Windsurf, GitHub Copilot, Aider, Continue, Codex, JetBrains Junie, Zed, and their descendants — accept English as input and produce working software as output. They compile English into code. Unstructured English is too ambiguous to compile faithfully: the compiler guesses, the guesses drift, and the drift compounds across sessions. LID gives that English a shape the compiler can parse unambiguously. The shape also shows what hasn't been said yet: a goal with nothing beneath it, or a component with rules and no reason for them, is a question nobody has answered. The artifacts look like documentation; their load-bearing job is to be source material an agent can compile without guessing. The design docs have a second job, as the person's window into the system they have, because they say what it's for, how its parts fit together, and why. Everything below them, from the specs down, is there to help an agent carry the design out faithfully and keep it whole as the project grows. That source material is written in the project's own language — the domain words the user and the codebase already use — which LID structures rather than replaces; LID's own structural vocabulary is scaffolding for that structure, not a vocabulary the user must adopt.

Other spec-driven-development systems exist, and they are also structuring choices for the same kind of input. Read this way, LID is not in the "SDD methodology" category competing for the same slot; it is one particular structure with its own design trade-offs. LID's choices optimize for four things: *intent drawn out before anything is built on it* (the agent asks, so the person doesn't have to think of everything), *minimum surface* (few conventions for the user to learn), *continuous coherence across the whole project over time* (not just the next change), and *aggressive cascade downstream when intent changes*. Other structures make different choices — specialized agents, multi-step orchestration, enforcement layers, and so on. The question a project should ask is not "should I use LID?" but "how should the input to my English compiler be organized?" LID is one principled answer; others are others.

A practical consequence: **changes to LID are structure-design work, not tool-design work**. Adding a command adds a named slot in the structure. Changing a convention is changing how a slot is used. The minimum-system discipline named in Goal 2 is therefore not an aesthetic preference — it is the load-bearing design constraint that holds LID apart from structures that reach for orchestration or enforcement. Where others add machinery, LID leaves the work to the compiler (the agent) and to the project's own tooling.

The sections that follow describe LID's specific mechanisms — drawing out intent, narrowing the latent space, linkage, semantic legibility, tests-first. Read them as the shape of this particular structure, not as a generic methodology. Every mechanism is there because it gets more of the person's intent into the English, or because it makes that English more compilable by an agent that has not been in this project before.

## Approach: Drawing Out Intent

People recognize what they want far more easily than they can list it. Asked for their goals, they give the ones they already had in mind. Shown a case, they find out what they think: "Suppose overdue returns fall by half, but some families stop borrowing. Is the late fee a success?" So LID draws intent out with concrete cases, competing options, and consequences, rather than with a questionnaire.

The same is true of what the agent has understood. A design can read well and rest on a misreading that neither side notices. So LID has the agent work an example through, from the project and from start to finish, and show what would happen. The person can see at once whether that's what they meant.

Intent goes missing in two ways, and they need different treatment.

**Nobody has said it.** No document is wrong and no choice looks open, so nothing announces the gap. The agent can still see where one is likely:

- a design that says how something works, but not whom it's for or what a good result would be;
- an outcome the docs name that nothing beneath it would bring about;
- a correction whose reason would apply elsewhere too;
- something built exactly to its specs that the person then rejects.

There, the agent asks about a concrete case, and the answer goes into the design at the level it belongs to. If the person doesn't know, the agent asks who would, and the gap stays marked until someone has answered.

**The agent decided it.** Every change leaves the agent choices nobody has settled, and most of them are its own to make. A choice is an interpretation of the person's intent when **they would care which way it went, and could reasonably have wanted the other way**. A variable name fails the first half of that test. A choice with only one reasonable answer fails the second, though an answer that merely seems plain to the agent doesn't. Whether a cap on late fees applies to each tool or to each member passes both. Caring isn't the same as noticing: when a loan saved with no due date is stored as due on 1 January 1970, nothing on the screen may show it, and the person would still want to know. Where the agent is unsure of either half, the choice is the person's. So is one where a wrong guess would be hard to undo, whether or not they'd mind which way it goes. Edge detection, described in the next section, is where many of these come to light.

A choice that passes belongs to the person, so the agent asks when it comes up, at whatever point in the work that is. If they leave it to the agent, or the agent only recognizes it afterwards, its record says that it is **unconfirmed**: the agent's reading, and not yet the person's intent. Some choices matter to the rest of the system rather than to the person: the format of a log, the order of a list, whether components pass each other times in UTC. Another component has to match them, and so does another agent working on it. The agent makes these and writes them in the design of the component that owns them. They aren't marked as unconfirmed, because they don't interpret what anyone meant. Left unwritten, each one gets decided again somewhere else, and differently.

The rest are simply made, with nothing recorded, because a record full of trivial choices hides the ones that matter.

**Captured intent is what lets an agent work fast.** Agents are trained to decide for themselves and deliver finished work, and they're good at it. But a decision can be sensible and still not be what the person wanted, and the agent that made it seldom feels any doubt. So LID doesn't rely on doubt. For each thing the person would care about, the agent looks for what settles it: the person's own words, the design, or a tenet. What is settled gets built without asking about it again, however large it is. Where the project has review stops, they still apply. What isn't goes to the person before anything is built on it. That is why the thinking comes first. Purpose and tenets settle choices nobody has met yet, so the more they hold, the further an agent can go alone and still end up where the person meant.

**What matters is learned project by project.** No rule written in advance can say what a particular project's people care about, and they can't always say either until they see what a choice would lead to. So the agent shows them that, and what they answer, with the reason, goes into the design, where it settles the same kind of choice next time. The learning is uneven on purpose. One correction is enough to make the agent ask more, and only the person's own words make it ask less.

**What several requests share is intent too.** People ask for one thing at a time, and seldom say that two of them come from the same reason, often because they haven't noticed it themselves. An agent that reads each request alone follows all of them and misses what they have in common, so the next choice gets decided without it. Before it designs a change, the agent looks for a reason that parts of the design already share, or that this request shares with one of them, and offers it back as a tenet. It offers the tenet with the case where following it would be hardest, because agreeing to a principle is easy until it costs something. Two things about the same subject don't make a pattern. Two things done for the same reason may.

A design doc is **thin** when it holds less than the person means. Its length doesn't show that, and neither does a lack of open questions. The signs are the ones above: likely gaps, and choices still unconfirmed.

**What's written can also be wrong.** A doc holds what somebody understood when they wrote it. Agents lean hard towards trusting it, all the more because the specs, tests, and code built from it agree with it. So when a person asks for something that contradicts the docs, and it isn't plain that they know it and mean the change, or its recorded reason still seems to hold, the conflict is news about the intent. The agent doesn't just make the edit, and it doesn't hold the person to the old text. It shows both sides, with the reason the old one was written, and asks which is true. There are four usual answers:

- **They've changed their mind,** so the docs change.
- **The old text was never right,** so whatever else was built on it needs another look.
- **Both are right,** because the docs miss a distinction between two cases. Working out what it is leaves the design clearer than either version was.
- **The old text stands,** so the change is fitted to it.

Two limits keep this from turning into an interrogation. The agent asks when something in the work raises a question, not to fill in a form. And silence confirms nothing: a person who passes over a question has neither agreed nor declined, and the gap stays visible.

## Approach: Narrowing the Latent Space

Frontier agents produce a vast range of plausible systems from any given prompt. Prompts never exhaustively specify intent — most of what the user wants remains latent, carried in their head and never written down. Without constraint, the agent samples from its distribution of plausible outputs; what it picks is usually close to the user's intent, but rarely exact, and the delta is the intent gap.

So LID uses the intent it has captured to narrow the agent's output distribution to the specific system the user actually had in mind. Specs narrow it. Tests narrow it. Linkage between them narrows it further. Every mechanism described in the sections below — explicit linkage, semantic legibility, tests-first — is, underneath, a technique for *edge detection*: a way for the agent to notice "I'm about to build something outside the user's intent" before it commits to doing so.

Specs, tests, and linkage narrow the decisions already in view. The gap that hurts most, though, is the decision *not yet in view* — the choice the agent will face in some future session that no spec anticipated. **Tenets** narrow that space ahead of time: a tenet is a one-line tie-breaker stating which way to lean when a decision has two defensible answers and no spec covers it. The discriminating test is the defensible opposite — a real tenet's reverse is a choice a different project could reasonably make; a statement whose opposite is absurd is a platitude that narrows nothing. A second test guards the other edge: a tenet is a *lean across a class* of decisions no spec anticipates, not a triggered rule. A candidate that reads as *when X, do Y* — a definite action behind a trigger — is a spec in a tenet's clothes and belongs in EARS, not the tenet list, even when its opposite is defensible. A tenet says which way to **lean**; a spec says what to **do**; a Key Design Decision records what was already **chosen**. Tenets sit in the HLD, where project-wide preference belongs. Many come to light while it is being written, and a lean heard in any later phase can become one too. They are edge detection for the decisions the arrow has not reached yet. They aren't ranked. Each is true of the system in its own right, and two of them can pull one choice in different ways. A choice like that is worth a person's judgment, and a fixed order would settle it without any, so the agent brings it to the person, with the case where the two part. A tenet narrows nothing unless changes are held to it, so every change is checked against the tenets when it is designed and again when it is built, and each conflict is worked through to a decision: the change follows the tenet, it is recorded as an exception, or the tenet itself changes.

Narrowing is two kinds of work, and they are verified differently.

- **Specifying** turns latent intent into a written spec. Its check: does the spec capture what the human actually meant?
- **Inspecting the cascade** checks the downstream rungs — tests, code — against the spec. Its check: does the work realize what the spec captured?

Each kind of work admits more than one instrument. A spec can be written as a draft the human reviews, or elicited — the agent asks concept-by-concept questions and drafts from the answers. A cascade can be inspected by the human reading the output; by a zero-context reader that never saw the conversation, so it cannot inherit the builder's blind spots; or by a delegated inspector that reviews it in the human's place. Inspection may also be relocated downstream — an **out-of-band review** — into the project's existing review process: a pull-request review gathered after the change lands. Context-independence is a spectrum — an agent sampling readings inside its own context is weakest, a fresh subagent given only the artifact stronger, an equivalently capable model from a different provider stronger still; use the most independent reader available.

The instruments may vary. The requirement does not: **every phase is inspected.** Skipping inspection produces false assurance — the arrow looks rigorous while nothing checks whether the agent found the human's real intent or only a plausible guess.

Two rules protect this:

- **Ambiguity always goes to the human.** When a spec admits more than one reading, only the human knows which was meant; that question cannot be delegated to any instrument. (Where a spec says nothing at all, *Approach: Drawing Out Intent* says whose choice it is.)
- **A delegated inspector is not trusted blindly.** Its pass means "no counterexample found," not proof, and what it finds is checked before the human rules on it, as below.

**What an agent reports and what the human sees are two different things.** This holds whenever one agent has another check something: an inspection, a search for gaps, a reading of the whole design. The agent that did the checking reports everything it found, briefly and with no limit, because an agent's attention is cheap, and nobody can see that something was quietly left out. The human's attention is the scarce part. So the agent working with them checks those findings against the source first, and sorts them. It shows what needs the human's attention, says what it left out and how much it hasn't checked, and offers to go through the rest. It puts nothing before them that it hasn't checked, and it has checked everything that touches the change.

How *deeply* the human personally inspects is their choice. The default leans strongly toward inspection, and choosing less is a warned override, honored like any other (see `docs/decisions/inspection-instrument-selection.md`). Who inspects is open — anyone the human authorizes.

Lite mode (see *Adoption modes*) asks for less review. The work keeps its order, from design to specs to tests to code, but doesn't stop for review at each phase. Choosing Lite, once told what comes with it, is how the human authorizes this, and they can ask for the stops at any time. What Lite gives up is the human's review, not capture. The agent still draws intent out, and ambiguity still goes to the human. Tests and fresh readers can stand in for the human when inspecting the cascade, and so can the agent's own checks where the harness has no fresh reader. None of them can stand in when the question is what the human meant. In Lite only the human's answers check that, so the agent's questions matter most. It asks what the project is for and which way it leans before it drafts anything. After that it stops for whatever nothing yet settles, and each change reports on the choices they left to it. A reading the agent didn't notice it was choosing can still slip by, where a person reading the specs might have caught it. That is the price of leaving out the stops, and the person is told so when they choose. Someone in a Full or Scoped project can ask to work without the stops too, and then all of this holds there as well. One thing no mode gives up is approval for moving, overwriting, or deleting data, given at the time or in advance.

Framed this way, LID's documents do two jobs at once. They hold intent the code can't, and they constrain what the agent builds. They look like documentation, but docs that only recorded what was built would do neither. The mechanisms in the sections below should be read with that frame in mind.

## Approach: Linkage-based Intent Tracking

Linkage is a narrowing mechanism: it gives the agent explicit paths to user intent, so the intent it is supposed to fit can be located cheaply and re-checked whenever an implementation decision approaches an edge.

Intent expressed in English documents does not naturally flow to its representation in code — certainly not in any project large enough to span more than one context window. Agents cannot hold the whole system in view at once, and English prose does not expose navigation points an agent can follow to find the code behind an intent, or the intent behind a piece of code.

LID's core mechanism is **explicit linkage**. The arrow of intent is walkable in both directions because each level of the arrow carries identifiers that point to the adjacent level:

- **Easy Approach to Requirements Syntax (EARS) specs** are single-line statements with globally unique IDs. An ID is the **root-to-leaf path** plus an optional within-leaf type/area segment and a number: `FEATURE-NNN` or `FEATURE-TYPE-NNN` in a flat project, the path extending one segment at a time as the tree deepens (`PEVAL-RUN-014`, `PEVAL-PERF-LOAD-003`). The leaf path is the cascade boundary; the optional trailing type/area segment groups specs *within* a leaf and is not a boundary. Because the path *is* the position, a single `grep` gathers all intent under any node (`grep PEVAL-PERF` returns the whole performance subtree), an agent finds the spec for an observed behavior in one search, and it finds every implementation of a spec by grepping the ID across code and tests. Resolving an ID to its owning design doc is one lookup against the leaf's `prefix:` frontmatter (or `index.yaml` where the overlay is present). (See `docs/decisions/namespace-structure.md`.)
- **`@spec` annotations** in code and tests point upstream from implementation to specification. A function tagged `// @spec IMPORT-002` is a navigable pointer: the agent loads one spec line, not the whole spec document.
- **A search for a spec's ID** goes the other way, from the specification to the code and tests that cite it. (A skill file in LID's own repository can't carry a tag, so there the spec file's header names the files it drives; see *Linkage without prompt pollution*.)

Linkage pays off twice.

The first payoff is **navigation** — token-efficient traversal. An agent investigating a bug does not need to load the HLD, every LLD, and every spec to orient itself. The spec ID names the path: from a single `@spec PEVAL-PERF-LOAD-003` a prefix-grep gathers the segment's specs and code by construction, and one `prefix:`/`index.yaml` lookup resolves the ID to its owning leaf LLD; from there it walks leaf LLD → any sub-HLDs above it → the HLD, stripping a path segment to climb. In projects too large for a single context window, linkage is the only reliable way for an agent to locate intent quickly and act on it correctly — without it, the arrow of intent is a nice diagram but not something an agent can actually follow.

The second payoff is **attestation** — the same identifiers that make the arrow walkable make its coherence *checkable*. Because tests and code cite the specs they serve, anyone can set what the design asks for beside what claims to meet it — the user, a reviewer, an audit pass, or a fresh agent with no project context: one grep on a spec ID returns the requirement, the tests that cite it, and the code that cites it. That shows where a requirement has nothing behind it, and where to look. It doesn't show that the code keeps the requirement: a citation is a claim, and it takes a test that would fail if the code were wrong, or somebody reading the two side by side, to check one. Requirements-engineering practice calls this property a traceability matrix and maintains it by hand at great cost in safety-critical industries; linkage gives it to a LID project as a by-product of the ID convention. Attestation is also what LID's own coherence instruments consume — arrow audits, structural coherence checks, and differential round-trips all operate on the linkage, not on prose.

The two payoffs age differently as agent capability grows. Navigation's value is bounded by how much context an agent can hold, and loosens as context windows grow. Attestation's value grows with agent capability: as agents write a larger share of the code, human review shifts from reading every line to verifying that what landed traces to what was meant — and attestation makes that verification cheap, by showing where to look.

EARS syntax and `@spec` annotations are the specific implementations of this linkage principle. Projects large enough to need the `arrow-maintenance` overlay add a further layer — `docs/arrows/index.yaml` — which is a linkage manifest for the design tree. All three mechanisms serve the same pair of goals: an arrow walkable in tokens rather than hours, and a grep that shows where a claim can be checked.

## Approach: Semantic Legibility as Cheap Linkage

Semantic legibility is a second narrowing mechanism — passive, carried by the code's own surface. Every name that echoes a spec is a reminder to the agent of the intent it is operating under, without requiring any spec file to be loaded.

Code is the last artifact in the arrow, but it is not outside the arrow. Agents navigate code semantically — via identifier names, type signatures, module boundaries, and file organization — before they navigate by explicit linkage. A descriptive function name, a type that encodes an invariant, or a module layout that mirrors an LLD is itself a linkage mechanism — cheaper than `@spec` because the code's own surface carries the intent.

Concretely: when an agent reads a function called `reconcile_overlapping_arrows` whose signature mentions `Scope` and returns `Result<ReconciledArrow, OverlapConflict>`, it has already traversed most of the arrow without loading a single spec. Names echo LLDs; types echo EARS invariants; module boundaries echo arrow boundaries. The agent only needs to consult the linkage when semantic navigation runs out — which is often, but much less often than if the code gave up no information on its own.

LID does not prescribe naming conventions, type system choices, or module layouts. These are language-specific and project-specific, and the moment LID dictates them it stops being a minimum system and starts being a style guide in competition with every language community's own conventions. What LID *does* claim is that agents follow the arrow more cheaply when the code's surface aligns with its intent, and that ignoring this cost is expensive over a project's lifetime. Code whose names and types disagree with the specs silently burns tokens on every future session — the kind of rot that does not show up in tests but does show up in the wall-clock time every change takes.

The principle: **specs are the authoritative linkage; semantic legibility is the cheap linkage; both compound.** Teams that care about either get the other nearly for free when they write code after specs and tests rather than before.

## Approach: Tests-first as Intent Preloading

Tests-first is the sharpest narrowing mechanism: the test is a hard, executable constraint compiled from the spec before the agent has committed to any interpretation of what the spec means.

Tests come before code in the arrow — not because verification is nice-to-have, but because writing tests first preloads the *use* of the target system into the context window before its implementation exists. Three effects follow:

1. **Code conforms more directly to intent.** The test is the first consumer of the API; its shape enforces interface discipline before implementation details have time to distort the design.
2. **Tests read as intent documents.** They describe behavior from the outside, which matches how EARS specs are stated. Tests written after code tend to reflect what the code happens to do, not what the spec wanted — the two drift apart silently.
3. **Systems built test-first are more testable by construction.** This compounds over the life of a project — testability tomorrow is paid for by test-first today.

In LID this is not a style preference. Tests sit between EARS and Code in the arrow because they are the mechanism by which intent transfers from specification into executable form. Skip tests-first and the arrow has a gap where agents silently fill in their own interpretation of what the spec wanted, producing code that passes their interpretation instead of the human's.

**When the artifact is prose, dogfooding substitutes for tests.** Tests-first applies to behavioral artifacts — things that run, produce state changes, and can be asserted against. Pure-prose artifacts (like the `linked-intent-dev` skill itself, whose "code" is instructions to an english compiler) have no runtime to assert against. For these, continuous dogfooding takes the place of the test layer, with scenario evals for the moments that do produce something to check (*The arrow for LID itself*): the artifact is exercised every time the system operates on itself, and divergence between intent and effect shows up as the dogfooding failure signals defined in Goal 4.

LID does not supply a test framework — that belongs to the user's project tooling. What LID supplies is the *discipline*: the `linked-intent-dev` skill requires tests to be written before the code that satisfies them (for behavioral artifacts), and the cascade order (EARS → Tests → Code) makes skipping tests visible as a broken arrow.

## Tenets

The operating principles that tie the preceding approaches to day-to-day work. Some are leans, in the sense above, and some are standing rules. Like any project's tenets, they aren't ranked, and where one gives way to another, it says so.

- **Draw intent out; don't fill it in.** When something the person would care about is missing, ask about it or leave the gap showing, rather than writing the likely answer as though it were theirs.
- **Go fast on what's settled; ask about what isn't.** For anything the person would care about, point to what settles it: their own words, the design, or a tenet. If something does, build it without asking again. If nothing does, and it could reasonably go another way, ask before building on it, however plain the answer seems.
- **A conflict is a question, not an edit.** When new intent disagrees with what's written, and it isn't plain that the person means to change it, or the reason it was written still seems to hold, find out which is true rather than letting either one win by default.
- **Intent leads; code is compiled output.** The design is the source, and specs carry it to the code. Code may be regenerated from them. What is read back out of code is only a guess at the intent until the person confirms it.
- **Repair what differs from intent, whichever change finds it.** Specs, tests, and code realize the intent the design docs hold and can be remade from it; where one differs from intent the design docs cover, the change that finds it repairs it, even a change that set out to do something else. Where the design docs don't settle which side is right, the human does.
- **Docs carry current intent, written to be read cold.** Each doc is written from current intent alone, as if authored fresh today, without narrating how that intent changed. A reader can understand it from the doc tree alone: it may refer to other docs in the tree, and nothing in it depends on a conversation or other context the tree does not record, because the tree is all that carries over to the next session.
- **Specs are authoritative linkage; semantic legibility is cheap linkage; both compound.** Explicit linkage (EARS, `@spec`) anchors navigation; well-chosen names and types reduce how often navigation is needed.
- **Speak the project's language.** LID expresses intent in the user's and the codebase's own domain vocabulary, not in LID's; its internal structural terms serve the methodology's own reasoning and are translated or glossed before they reach a doc the user reads or a prompt they answer.
- **Name for any English reader.** LID's own surface vocabulary — skill and command names, concepts, and doc prose — uses plain, literal, function-descriptive English any English reader can parse regardless of cultural background, avoiding idiom, slang, memes, and in-group jargon. (This governs LID's *own* naming; a user project's domain vocabulary is governed by *Speak the project's language*.)
- **Tests before code.** Tests preload intent into the context window so that code conforms to specification rather than implementation accidents.
- **Verticalize intent.** Keep intent navigable along one axis — the design tree — never a second navigation structure (an index, tag system, or registry) parallel to it. An index derived from the tree, as the `arrow-maintenance` overlay's is, is a map of that one axis.
- **Intent attaches at the lowest node that dominates it.** A decision lives at the lowest design node whose subtree contains everything it affects.
- **One owner per decision; dependents declare what they rely on.** Each decision is made in exactly one design node. A node that relies on it, or an ancestor declaring the reliance for a class of nodes, points to that node rather than restating the decision.
- **Cascade follows reliance; pause before deciding for another node.** Propagation runs free inside a node's territory and into every node that relies on what changed; a new decision pushed into another node's territory is deliberate, because real design docs are uneven and boundaries are where incoherence spreads.
- **Minimum surface, maximum discipline.** LID's commands and conventions stay thin; the methodology may be as thick as the project requires.
- **LID runs on the agent, not a runtime.** Deterministic work is specified in prose for the agent to perform, not shipped as tooling the project must run; helpers may accelerate but are never required.
- **The user is always right — with warning.** A user may override a phase requirement; the skill warns about the drift risk and honors the override.
- **Ask before building something that doesn't fit the rest of the system.** A system can have any logic the person wants, even a ridiculous one, as long as its parts make sense together, so something odd that fits needs no question. When something would work against the other parts, or against what the whole is for, asking costs less than building it. The person can still have it, by saying that they want that particular thing. A general "all fine" isn't enough.
- **Every phase is inspected — by the human, or an inspector the human has authorized.** Alignment with intent is verified, never assumed; what varies is the instrument, not whether inspection happens.
- **Design for the pair, not the model.** Where a judgment depends on the model's capability, bring it to the human rather than rewording LID to coax the model through it.
- **Lean toward the human's attention.** When it is unclear whether a judgment needs the human, bring it to them: asking a user to look twice costs less than letting them trust a check the model has not earned.
- **Friendly over exacting when introducing LID.** When introducing LID, the agent talks like a colleague showing someone how they work, and natural conversation wins over exact rules.
- **Introduce LID fast.** When introducing LID to a newcomer, fewer turns and fewer tokens win over fitting the explanation to their own project.

## Goals

1. **Capture a project's intent, keep it true, and see it fully realized.** The arrow holds what the person means, including what they hadn't thought to say until LID asked. Coherence is the part of this that can be checked: when one level of intent changes, downstream levels cascade, and drift is detectable and repairable rather than silently accumulated.
2. **Stay a minimum system.** LID is a blueprint-and-workbench, not a factory. Every new command or skill is challenged; absorbing behavior into existing surface is the default over adding new surface.
3. **Meet teams where they are.** Three adoption modes — Full, Lite, and Scoped — let very small projects, solo users, scoped subsystems, full teams, and brownfield projects use LID at proportional cost. No boiling-ocean commitment required.
4. **Dogfood itself — falsifiably.** LID describes LID using LID, and this repository is the canonical mature-project example. Two concrete failure signals test the claim **as applied to this repository** (not to every user's LID project — user projects use LID, they do not falsify it): the **process signal** — every non-trivial change to `plugins/` must trace through an LLD or spec update, so an edit to a `SKILL.md` without a corresponding upstream change is a dogfooding violation — and the **coherence signal** — every behavioral skill has a navigable chain of LLD → EARS → evals, audited periodically by the `arrow-maintenance` overlay. Both signals are live here because this repo installs the overlay; projects that adopt LID without the overlay are not inside LID's dogfooding claim. Either signal going red means dogfooding has failed and the system needs repair.
5. **Make LID legible to people who learn it by reading, from first contact to deeper understanding.** LID is quick to adopt, and most people learn it by using it with their agent. Others would rather read: a person deciding whether to try LID, and a person who has used it for months and wants to understand why it works the way it does. The gap between "heard of LID" and "running LID" is itself an intent gap at project scale, and a person who first meets LID inside their coding agent — setting it up in a project, or starting work in a project that already runs it — meets a smaller version of the same gap. LID's reading surface — the README, the marketing site, examples, published research on what LID costs and what it buys, positioning content, and the short introduction LID offers inside the agent (see *Introducing LID inside the agent* under Key Design Decisions) — is load-bearing intent, not distribution overhead; the `onboarding` subtree of the design tree owns it. It cascades from this HLD like any other segment: claims that appear on it trace to specific HLD and LLD sections and must stay coherent with the system they describe. A site that oversells, that names capabilities LID does not have, or that drifts from the current LLDs fails this goal as cleanly as a broken test.

## Target Users

LID is for developers using agentic coding systems — Claude Code, Cursor, Windsurf, GitHub Copilot, Aider, Continue, Codex, JetBrains Junie, Zed, and their descendants — who have noticed that English is a surprisingly imprecise programming language. A prompt that feels complete in your head emerges as something close to, but not exactly, what you meant. Most of the delta is latent intent — constraints you assumed were obvious and never wrote down. The agent fills those in plausibly, sometimes correctly, often close-but-wrong, and the gap compounds: one session's close-but-wrong becomes the next session's starting assumption.

LID treats the agent as an *english compiler* (see Glossary) and adds the minimum scaffolding for that compilation to stay faithful to what the person means, including what the prompt left out. The target user has already noticed the compounding problem and is looking for tooling that is opinionated enough to help and small enough not to get in the way. LID does not depend on any specific agent, harness, or IDE; the plugins described here ship for the plugin-capable hosts — Claude Code (richest integration) and Cursor — and rule-file adapters for tools without a plugin system are documented in `docs/setup.md`. The methodology applies anywhere a developer is compiling English into running software.

### Adoption modes

LID recognizes three adoption postures, which we call **modes**. A project is in exactly one mode at a time; `/update-lid` makes the moves between them that LID supports (see *Modes: detection and transitions*).

| Mode | Who it's for | Arrow rigor |
|---|---|---|
| **Full LID** (default) | A whole project, worked on by one person or many, whose intent needs room: ideas that shape several components, and components with a design of their own to explain | HLD and LLDs are anchors of truth. Code that disagrees with what they settle is a bug; cascade is aggressive. |
| **Lite LID** | A whole project whose intent is still simple enough to hold in one file | The same arrow, kept in `docs/design.md`. Cascade runs as in Full, without a pause between components. Phases run without review stops. |
| **Scoped LID** | A bounded scope inside a larger non-LID project — a single feature, a package, a subsystem, or a service | Anchors of truth within scope; outside scope is untouched. Cascade halts at scope boundaries. Coverage scales with scope: narrow scopes have narrower sets of LLDs and HLDs that declare unspecified sections explicitly; full subsystems have the standard full arrow within their boundary. |

Every phase of the arrow is present in every mode — dropping any phase breaks linkage. The HLD is required as the universal floor. LLDs are required per intent component within scope; there can be many or few, but each intent component has one. In Lite, both are parts of the one file. EARS specifications are required everywhere: EARS is the grep anchor that makes the arrow walkable in tokens, and removing it collapses the linkage the system depends on. Tests are required per TDD discipline. What varies between modes is *coverage*, not *phase set*: in Full LID, every intent component has its own design, and the HLD covers the standard sections (problem, approach, users, goals/non-goals, tenets, system design, key decisions, success metrics, FAQ, references); in Lite LID, the file opens with the project's purpose and tenets, and has one section per component; in Scoped LID, only components within scope receive LLDs. In any mode, a section nobody has worked through yet is marked "not yet specified" and never filled with placeholder prose, for as long as that stays true. A gap that shows can be asked about. One filled with plausible text looks like intent. Slippage inside upstream docs is expected in newly-scoped projects, and cascade is restrained across scope boundaries so agents do not propagate incoherence from the unspecified region into the specified one.

LID files live in the project itself, not in per-user directories. Developers who want their LID artifacts private rather than shared with teammates add them to `.gitignore`. LID deliberately does not provide a "personal" mode routed through `~/.claude/` or similar — mixing LID into user-level directories risks conflicts with other tools and loses per-project scoping, and the gitignore path gets the same result with none of the complexity.

Brownfield adoption cuts across modes — a brownfield project can start in any of the three. In Lite there is no mapping: `/update-lid` sets the project up, and each component's section is read out of its code when a change first touches it. For Full and Scoped, the `arrow-maintenance` plugin maps existing code into the tail of the arrow and works backward to fill in the LLDs and HLD that were never written. Code shows what a system does, not what anyone meant by it, so whatever is read out of the code starts out unconfirmed (except a decision whose intent a comment or a commit message states plainly), and the mapping asks the person what the project is for.

## Architecture

LID is three layers.

### 1. Methodology

The arrow of intent:

```
HLD → LLDs → EARS → Tests → Code
```

Intent flows in one direction. Changes originate upstream and cascade down. Docs reflect *current* intent, not the history of how intent evolved — mutation, not accumulation.

**The design layer is a tree, not a single rung.** Most projects need only one HLD above a flat set of LLDs — the shape above, read literally. Large ones need depth: a subsystem whose intent is too deep for one LLD becomes an intermediate design doc that is HLD-shaped for its own subtree (a *sub-HLD*) and parents the LLDs beneath it. "HLD" and "LLD" are therefore roles relative to a node's position, not fixed types — the root is the HLD, the leaves own EARS, and any node between groups its children. Depth-2 is simply the shallow case; a flat project carries none of the tree's machinery, and nesting is a triggered exception taken only when a component outgrows one doc. (See `docs/decisions/recursive-intent-tree.md`.)

**In Lite mode the whole tree is one file.** A project whose intent is simple needs a place for it, but a folder for each component is more structure than it can use. So each component's node is a section of `docs/design.md`, holding that component's design, EARS, and decisions, under an opening that gives the project's purpose and tenets. When the project's intent outgrows that, every section moves into a folder of its own with no spec ID or `@spec` annotation changed, so the one file leads straight into the full tree (see *Modes: detection and transitions*, and `docs/decisions/spec-file-placement.md`).

**Where intent attaches.** A decision or piece of intent lives at the lowest design node whose subtree contains everything it affects. If making it is itself a design choice for *sibling* nodes, it belongs to their shared parent; if a sibling merely relies on it (reading, displaying, or conforming to it), it stays put and the sibling declares that reliance in its own design doc. This one rule places intent at every level of the tree.

**Cascade.** Within a single arrow segment (one leaf LLD and its downstream specs, tests, and code), cascade runs freely. It also runs into every segment that relies on a decision the change alters: each dependent adjusts to stay true to what it relies on, as part of the same change, and the human is asked only where how a dependent should adjust is unclear. Other crossings, where a change would push a new decision into another segment's own intent, pause for the human before propagating, because real LLDs are uneven and aggressive cross-boundary cascade in an under-specified project propagates incoherence. In Lite there is no pause at the boundary itself, and the agent stops only for what nothing settles. A change at any non-leaf node fans out across its descendant segments and visits each in turn: a segment that only has to stay true to the changed decision adjusts as a dependent does, and the agent pauses at a segment for which the change is a new stance, to confirm the segment can absorb it. A change at the root HLD fans out across the whole tree.

**Reviewing the design as a whole.** An agent reads a project for the change it's making, so it finds the problems near that change. It misses the ones further off: another section of the same doc that now says otherwise, or a component nobody thought the change would touch. So when a design doc changes, the whole doc is reviewed before anything is built on it, against itself and against every design doc beneath it in the tree. For the HLD, that's the whole design. For a sub-HLD, it's everything under it. For a leaf, it's the doc itself. A fresh reader does this where the harness can provide one, without being told what changed. What the review finds is handled like any other inconsistency, whether or not the change caused it. In Lite mode the design is one file, so the review is one read of it.

### 2. Plugins

Three first-party plugins, distributed from this repository and run by plugin-capable hosts (Claude Code — the richest integration, with auto-invoking skills and phase gates — and Cursor). Two are core, installed together by default; one is opt-in:

- **`linked-intent-dev`** — three skills under one plugin. The pure-prose **`linked-intent-dev`** workflow skill (auto-triggered on code-changing prompts in Full and Lite modes, and within the declared scope in Scoped; also invokable as `/linked-intent-dev` to start a fresh project — give it a description of what you want to build and the workflow handles bootstrap as part of Phase 1) walks every change through HLD → LLD → EARS → Tests → Code, with a stop at every phase boundary, except in Lite and wherever else the person has said they don't want them. **`/update-lid`** is an idempotent command for reconciling an already-configured project — drift, mode transitions, convention updates — and is also reachable as a sub-step from the workflow skill (Phase 1) and from `/map-codebase` when bootstrap is needed. **`/lid-coach`** is an advisory principle-review command that reads the project's current LID artifacts and produces a prioritized report of recommendations for getting more out of the methodology — it changes none of the project's design, specs, tests, or code. Mandatory.
- **`arrow-maintenance`** — navigation overlay (`docs/arrows/index.yaml`) plus two commands: `/arrow-maintenance` (audit-and-update pass; bootstraps the overlay on existing LID projects) and `/map-codebase` (brownfield bootstrap from raw code). Installed by default, **optional at runtime** — projects that do not need the overlay carry none of its overhead.
- **`lid-experimental`** — houses novel capabilities under evaluation for promotion into core: new intent-coherence mechanisms today, other behaviors over time. **Opt-in** — not installed by default; users who want LID's minimum surface ignore it. Each experiment walks the standard arrow, rooted in the plugin's LLD. Successful experiments are promoted into `linked-intent-dev` or `arrow-maintenance`; unsuccessful ones are retired. See *Experimental features as a separate plugin* under Key Design Decisions.

All three plugins are mode-aware. A skill reads the project's mode from its instruction file and branches its behavior accordingly. Modes are therefore both a communication framing *and* a configuration axis — but the configuration lives inside skill logic, not as flags the user has to pass.

### 3. Distribution

The plugins are authored once and delivered through each host's native mechanism. A plugin's content — its skills (`skills/<name>/SKILL.md`), commands, and reference files — sits in a layout that plugin-capable hosts read directly; the only per-host artifact is a thin **manifest** that registers the directory as a plugin, plus a repo-root catalog listing all of them. Distribution is therefore **one shared content source plus one thin manifest per host**, never a forked copy of the skill text. Adding a host later adds its manifest format and leaves the shared content untouched. A host that loads skills but has no plugin system, such as opencode, is pointed at the same directories and needs no manifest (`project-structure` owns how).

**First-class plugin hosts.** Two today, each reading the same `plugins/` content through its own manifest:

- **Claude Code** — the richest integration (auto-invoking skills, phase gates). Reads `.claude-plugin/plugin.json` per plugin and a repo-root `.claude-plugin/marketplace.json` cataloguing all three:

  ```
  /plugin marketplace add jszmajda/lid
  /plugin install linked-intent-dev@jszmajda-lid
  /plugin install arrow-maintenance@jszmajda-lid
  /plugin install lid-experimental@jszmajda-lid   # opt-in
  ```

- **Cursor** — reads `.cursor-plugin/plugin.json` per plugin and a repo-root `.cursor-plugin/marketplace.json`. Cursor discovers the same `SKILL.md` skills and `commands/` natively; once published to Cursor's marketplace the plugins install from the marketplace panel or via `/add-plugin`.

Using each host's marketplace is a technical detail of that host, not a statement that LID accepts third-party plugin submissions — every plugin is first-party. Two core plugins (`linked-intent-dev` and `arrow-maintenance`) install together by default; `lid-experimental` is opt-in for novel capabilities under evaluation.

**Rule-file adapters (hosts without a plugin system).** Tools that read project instructions but have no plugin/skill system — Windsurf, GitHub Copilot, Aider, Continue, JetBrains Junie, Zed, Codex CLI, and any tool that reads `AGENTS.md` at the project root — use LID through the project's instruction file plus a committed **workflow doc**, vendored when such a harness needs it. The instruction file carries a compact core (the `## LID` block, navigation, the arrow mandate, the inspection invariant) — always-loaded instruction tokens are scarce on these hosts — Codex, for one, enforces a hard cap (32 KiB by default) with silent truncation, so the core stays small. The full workflow ships as a generated artifact (`docs/lid/workflow.md`), assembled from the core skill source at release and re-synced by `/update-lid`. It is vendored on demand, not at bootstrap: the instruction file tells a harness without the `linked-intent-dev` skill to read the doc, and, when the doc is absent, to offer to add it, with a decline recorded in the `## LID` block so the offer is made once. A vendored doc pins its project to the release that wrote it until a re-sync, while plugin hosts pick up each release as it ships, so the doc goes only where a harness needs it. Because prose pointers are best-effort on most of these harnesses, the instruction-file core carries the invariants a session must not lose when a pointer is ignored. Per-tool loading notes — for example Aider's committed `.aider.conf.yml` `read:` entry, which makes loading deterministic in Aider's own idiom — live in `docs/setup.md`, alongside short adapter snippets for tools that need them. The brownfield `/map-codebase` flow ships for Claude Code today — its multi-phase sweep orchestrates enough reading and subagent coordination that porting it to another host is a separate step; once a project is bootstrapped by any means, the resulting artifacts work identically under any tool. (Rationale: `docs/decisions/workflow-distribution.md`; evidence: `docs/research/harness-instruction-idioms.md`.)

This repository is simultaneously the distribution mechanism *and* the canonical mature-project reference — the `docs/` tree here is LID applied to LID.

**Versioning.** LID's three plugins share one semver version, set in each `plugin.json`; it is also the "LID conventions" version. The CHANGELOG — canonical in the core plugin — is the release record. A project records the version its docs conform to as `- Version:` in its `## LID` block, and `/update-lid` version-walks a project forward when that recorded major.minor lags the installed one.

**What warrants a version change.** Plugin hosts deliver an update only when the version changes, so every merge that changes a plugin's shipped files changes the version. The size of the bump says what a downstream project must do: **major** marks radically new or breaking behavior; **minor**, a structural or convention change a project adopts through the release's migration steps; **patch**, a change that asks nothing of a project — a fix, a new host, a new experiment, reworded guidance. Because the version-walk keys on major.minor, a patch reaches every user who updates without setting off a walk.

**Third-party ecosystem.** Because the core stays minimal (Goal 2), capability LID deliberately does not build — editor integrations, language servers, CLIs, CI coherence checkers — is built by independent third-party projects. LID encourages this ecosystem and makes it discoverable while hosting and running none of it: discovery is by an open convention rather than a registry LID operates. This is distinct from the first-party marketplace above — surfacing the ecosystem is not accepting submissions into it — and from `lid-experimental` (first-party capability under evaluation). The `extensions` segment owns the convention and the curated pointer; `marketing-site` surfaces the ecosystem as a trust signal that the methodology is in real use. (Detail lives in those segments, not here.)

## Key Design Decisions

### The arrow for LID itself

LID-on-LID has a three-variant arrow depending on what kind of skill is being specified:

- **Pure-prose skills** shape how the agent approaches work without executing a definite procedure. The `linked-intent-dev` skill itself is canonical: it guides agent behavior during code changes, but has no start, end, or checkable output as a whole. Arrow: `HLD → LLD → EARS → SKILL.md + references/`. Verification is continuous dogfooding, plus scenario evals for the moments that do produce a checkable output, such as an offer made or withheld at a phase stop, or a question the agent should have asked.
- **Behavioral skills** are those a user deliberately invokes (explicitly via a slash command, or implicitly when a user request matches the skill's trigger description) to execute a procedure that ends in a result that can be checked. `/update-lid` and `/map-codebase` qualify because they create files, edit the project's agent-instructions file, or generate arrow docs, and `/lid-coach` because it ends in a report. Arrow: `HLD → LLD → EARS → evals + SKILL.md + references/`. EARS specs anchor the assertions evals check.
- **Dual-mode skills** have two invocation modes with different user-intent postures:
  - *Ambient mode* — auto-triggered when a detection signal matches project state. Posture is **catch and recommend**: the agent notices relevant work, surfaces findings, and edits only as the surrounding conversation authorizes. A change under way authorizes repairing what it comes across (*Repair what differs from intent, whichever change finds it*). File writes are allowed but happen opportunistically.
  - *Command mode* — the skill is explicitly invoked as a slash command. Posture is **directed action**: the user has asked for the pass, so the skill proceeds assertively through audit and update.

  The `arrow-maintenance` skill is canonical: ambient guidance when `docs/arrows/` is present, directed audit-and-update when invoked as `/arrow-maintenance`. Arrow for the command-mode assertions: `HLD → LLD → EARS → evals + SKILL.md + references/`. EARS cover command-mode behavior; ambient-mode behavior is verified by dogfooding.

The pragmatic test: does running the skill end in a result that can be checked? If it always does, it's behavioral. If it does only when somebody invokes it as a command, it's dual-mode. If it guides work whose results belong to something else, it's pure-prose. Each LLD declares which variant applies to its skill, so downstream work is unambiguous.

**Content artifacts.** Non-skill artifacts in this repository — the marketing site, examples, and similar content produced for an outside audience — follow the behavioral-skill arrow shape: `HLD → LLD → EARS → content + assets`. EARS is retained because linkage matters independent of artifact kind; spec IDs give content the same `grep`-addressable anchors that skills have, let site claims trace back to specific HLD and LLD sections, and make drift between content and current intent detectable through the same cascade mechanics as code drift. Verification substitutes content-appropriate mechanisms (build-time link and structural checks, dogfooding content review against the HLD) for test-harness evals, but the arrow is structurally identical and the content-artifact case is not a separate variant. The home page's cascade recording is made by a repository tool rather than recorded by hand, so it can be made again the same way whenever the skills change; the tool is maintainer tooling that ships in no plugin, and its detail lives in the `cascade-recording` segment.

### Code and tests for LID

**Code = skill prompts, reference files, templates, plugin manifests.** A `SKILL.md` collapses spec and implementation into a single artifact — intent expressed as instructions to the english compiler. There is no separate translation step between "what the skill should do" and "the text the model reads," so a skill's specs are checked against its text by reading the two side by side, and by what the skill does when it runs.

**Tests = three layers:**

1. **Dogfooding** (continuous). LID-on-LID is the integration test. Every change to a LID skill is tested implicitly by the next LID operation performed in this repository. If LID cannot specify LID, LID is broken.
2. **Behavioral evals** (per-skill gate). `skill-creator`'s eval harness runs scenario-based tests on behavioral skills: with-skill vs. baseline runs, graded assertions, HTML review, and description-optimization for trigger accuracy. Evals run whenever an LLD change mutates a skill they cover, and a passing eval suite is the gate for merging the change. A model's answers vary from run to run, so a scenario passes when enough of its runs do. How many is enough is its pass limit, which is set before the runs it judges and never lowered to let a change through.

   **Alternate-model runs** (optional evidence). The same eval suites — same fixtures, same assertions, graded the same way — can also run on models from other providers, through a repository runner that drives a non-Claude coding agent against any model OpenRouter serves. These runs widen the set of models a suite's results speak for: an eval says something only about the models it ran on. They are evidence, never part of the merge gate: a contributor may run them, and none is required to. The runner is a helper for LID's own maintainers, never something a LID user's project needs (*LID runs on the agent, not a runtime*). Detail lives in the `alt-model-evals` segment.

3. **Packaging checks** (merge gate). Users install from `main`, so before any merge to `main` a recorded run confirms each plugin is well-formed and loads whole on a host. Detail lives in the `packaging-checks` segment.

### Linkage without prompt pollution (LID-on-LID only)

In LID-on-LID, the `@spec` annotation direction inverts. A SKILL.md body is prompt; the model reads it as instruction, so embedding spec IDs in its prose would bend behavior at runtime. For LID's own skills, the upstream spec owns the pointer to its downstream artifact rather than the other way around — the authoritative end holds the linkage, and the artifact stays clean.

The spec-file header that holds this pointer, and the rule that a skill file carries no `@spec`, are among the repository conventions below.

This inversion is specific to prompt artifacts. In normal user projects where code is the artifact, the convention is standard: `@spec` annotations live in the code, and spec files do not carry downstream artifact pointers.

### Repository conventions every node follows

Three conventions bind every node of this repository's design tree, through the files the node has:

- Each node's EARS spec file and skill files follow the spec-file header convention (`project-structure` § Spec-file headers).
- Each node that ships a skill or a command follows the rules for those files, size limits included (`project-structure` § Skill and command files).
- Each node whose skill has an eval suite keeps that suite in the eval-suite conventions (`project-structure` § Eval suites).

`project-structure` owns what each convention says.

### Minimum-system discipline — the why

LID is minimum by design, not by omission. The reasoning is pragmatic division of labor: agentic coding tools — models, harnesses, IDEs, memory systems — are evolving rapidly and continue to absorb capabilities that once required explicit tooling. LID does not compete with that evolution. It concentrates on the part of the problem that does *not* move quickly: getting what a person means into the design, and keeping it true as the system grows.

**Minimum system applies to LID's own surface — the commands, skills, plugins, and conventions users have to learn.** It does not apply to the user's methodology. The arrow of intent is as thick as the project requires; LID simply provides the thinnest tooling layer that can support it. Planning guidance is one example: agent harnesses now generate implementation plans natively, so LID does not mandate a `docs/planning/` artifact. What LID contributes is the *discipline* (draw intent out, use linkage, write tests first, cascade on change), baked into the `linked-intent-dev` skill rather than carried in a separate phase document.

Every capability LID does not have is a capability delegated to the fast-moving layer. Validation tools, cascade enforcement, diagram rendering, code generation, test running — these belong to the agent, the user's IDE, the user's own tooling, or increasingly a third-party extension ecosystem (see *Distribution*). LID's job is the intent: drawing it out, keeping it true, and seeing that what's built realizes it. The agent does the building and the checking, with the project's own tools.

This is why surface growth is aggressively resisted. A new command or skill is not just cognitive load for the user; it is LID reaching into territory the fast-moving layer will handle better next quarter. When a proposal arrives, the first question is: *can the existing surface absorb this, or is the agent about to absorb it anyway?* Only if both answers are no does a new surface get considered — and a surface whose worth is still unproven is tried out first in the `lid-experimental` plugin (see *Experimental features as a separate plugin* below), where it earns its way into core.

### Cursor as a first-class plugin host

Cursor is a first-class plugin host alongside Claude Code, not a rule-file adapter. Its native plugin marketplace reads the same `SKILL.md` format (`name`/`description` frontmatter), the same `skills/<name>/` and `commands/` layout, and the same Agent-Skills discovery LID already uses — so LID's plugins install and auto-invoke there from one shared source, differing only by a `.cursor-plugin/plugin.json` manifest beside the `.claude-plugin/` one. The cost LID accepts is a second manifest set and a marketplace-review relationship — the same cost already accepted for Claude Code, not a new class of cost.

LID adds **no host-detection machinery** — no `--host` flag, no runtime host sniffing, no mirroring between `CLAUDE.md` and `AGENTS.md`. The project's instruction file is `AGENTS.md` (the cross-tool convention; under Claude Code `CLAUDE.md` is a symlink alias), and Cursor reads `AGENTS.md` natively, so the same skills read mode, version, and workflow from whatever file the host presents without branching on host identity. A detection layer would be surface LID does not need — the kind minimum-system discipline rejects.

### Modes: detection and transitions

**Detection.** Each LID project declares its mode in its agent-instructions file under a `## LID` metadata block:

```markdown
## LID
- Mode: Full
- Version: 1.2.0
```

The skill reads the `- Mode:` bullet for the project's mode (`Full`, `Lite`, or `Scoped`) and the `- Version:` bullet for the `linked-intent-dev` conventions version the docs conform to (see *Versioning* under Architecture). The instruction file is the right location because it is already the bootstrap entry point — the host reads it unconditionally on entering a project, so detection costs zero extra file loads. That file is `AGENTS.md` (the cross-tool convention) or `CLAUDE.md` under Claude Code; in this repository `CLAUDE.md` is a symlink to `AGENTS.md`, so the two are one file. Mode is a project-global property, not a per-document one, so the instruction file is the appropriate scope rather than frontmatter on individual docs. Nothing else says what mode a project is in; a skill never infers it from which design files exist. (Where no mode is recorded and there is a marked `docs/design.md` but no HLD, a skill asks whether the project is Lite, and a review reads that file and says so.) **If the block or its `- Mode:` bullet is missing, the skill defaults to Full LID** — the more rigorous mode, erring on the side of more specification rather than less — and warns, so the person can put the right mode back.

**Transitions.** The user decides every change of mode, and drives any reconciliation it needs:

- **Lite → Full** is a real step in a project's life, taken when the project's understanding of its own intent has grown past what one file can explain. An idea shapes several components and has no home of its own; the project turns out to serve people who want different things; a component's reasons need more explaining than its rules. Size isn't the signal. Sixty simple rules may sit well in Lite for good, and six consequential ones may need Full. The agent offers the move when it can say, in the project's own terms, what the fuller design would hold.

  The move itself is mechanical and happens all at once: every section becomes a folder, `docs/design.md` becomes `docs/high-level-design.md`, and the phases stop for review from then on, unless the person asks them not to. Deepening the design is the part that takes the person's time, and it can wait. Sections nobody has worked through are marked "not yet specified", and LID draws them out as later work reaches them. Someone who isn't ready to move stays in Lite and keeps whatever the conversation brought out.
- **Promotion (Scoped → Full)** migrates arrow artifacts from scope-local locations into the standard Full LID positions (the `docs/intent/` design tree and `docs/high-level-design.md`). Where multiple scoped arrows overlap — e.g., two subsystems each holding a partial HLD — the user works with the agent to reconcile the overlaps into a single coherent intent. There is no automatic merge; overlapping intents are an upstream problem the user must resolve.
- **Demotion (Full → Scoped)** is supported but unusual — typically it signals the team stepping back from LID. Arrows remain in place; the mode marker changes and cascade rigor relaxes.

- **Into Lite,** from either of the others, has no path yet. A project chooses Lite when LID is set up in it.

`/update-lid` drives these transitions. A manual edit works when it also moves the files the new mode needs; the command does both.

**Lite is in core from the start.** The experimental plugin is for trying out what is still unproven. What Lite has to show is that an agent working without review stops still brings the person the choices that are theirs. The core skill's capture scenarios (`project-structure` § Eval suites) test it on the models the suite names, and the suite's record says how each did. They are short, prepared cases, so they show whether an agent asks, not how a project fares over many changes. An opt-in plugin would also be the wrong home for a mode, because every skill reads it: core skills that didn't know about Lite would look for the design in the wrong place.

### Suggesting upkeep

Three of LID's passes look at a whole project: the coach's review, the arrow-maintenance audit, and `/update-lid`. Between them they find what no single change shows, missing intent included. People forget to run them, and a signal shown only to someone who asks never reaches the person who forgot. So the core workflow, which runs on every change, is where LID brings them up.

- **At most one suggestion of upkeep per change, at its end.** It never holds up the work, and passing over it costs nothing.
- **What the change itself showed comes first**, such as a likely gap in the design, or intent that has outgrown Lite. A pass that is overdue waits until there is nothing of that kind to raise, though not forever: after long enough it gets one line of its own after whatever the change raised, because the projects with the most gaps are the ones that need a whole-project review.
- **Overdue means time since the pass last ran**, and it is only looked at when there is a change to finish. A project nobody is working on hears nothing.
- **The project records when each pass last ran and when LID last suggested one**, in its `## LID` block. Both are facts about the project, so they are shared with everyone on it, and they don't say who ran a pass or passed one over.
- **The person sets the rhythm.** Nothing runs by itself or blocks anything, and a person who doesn't want the suggestions can turn them off.

### Arrow-maintenance stays a separate plugin

Arrow-maintenance is installed alongside `linked-intent-dev` by default but remains a distinct plugin. Small projects carry zero runtime overhead from it. The core skill references arrow-maintenance without depending on it — a belt-and-suspenders relationship, where arrow-maintenance catches drift the core cascade should have caught, and becomes load-bearing only in projects whose code exceeds one context window.

### Experimental features as a separate plugin

Novel capabilities — new intent-coherence mechanisms today, other behaviors over time — are housed in a third plugin, `lid-experimental`, installed opt-in alongside the core plugins. The separation is load-bearing. Minimum-system discipline (Goal 2, and the *why* above) keeps LID's core surface thin and resists speculative additions, but real progress requires somewhere to try ideas under realistic conditions. The experimental plugin is the sanctioned route. Users who want to try a candidate capability install the plugin; users who want LID's minimum surface ignore it; either choice is fine and neither imposes runtime cost on the other.

Each experiment walks the standard arrow, rooted in the experimental plugin's LLD, with EARS specs, tests or evals, and the same cascade discipline as core. Experimental status is a marker on the surface, not a relaxation of the underlying coherence requirement — experiments earn their keep by being legibly designed, not by being exempt from design.

Two outcomes are explicit at adoption time:

- **Promotion** into `linked-intent-dev` or `arrow-maintenance` when an experiment accumulates community adoption and concrete real-world value stories that make baking it into core a clear win. Promotion migrates the experiment's LLD and specs into the receiving plugin; the experimental version is removed in the same change.
- **Retirement** when an experiment fails to find adoption, or when the fast-moving tooling layer LID delegates to (per the minimum-system reasoning) absorbs the capability LID was probing. Retirement removes the artifact rather than marking it deprecated — mutation, not accumulation.

The repository publishes each experiment as it lands and actively seeks community feedback to inform the promotion-or-retirement decision. The feedback channel and cadence are aspirational at this stage and will firm up as experiments are used, but the commitment to evaluating experiments in the open — rather than in private — is structural.

### Introducing LID inside the agent

A person often meets LID inside their coding agent before anything has told them what it is. Setup asks LID-specific questions, such as which mode to run in, and the workflow then pauses for review between phases. Someone who joins a project their team already runs on LID never sees setup at all; the workflow engages on their first change. So LID offers a short introduction at the moment of first contact: what LID is, how the workflow runs and why it pauses, what the person gets for it, and which tools LID offers. After the introduction, the person can go further into short topics on LID's other capabilities, each pointing to where its detail lives.

- **When it is offered: before the first LID-specific choice or pause the person meets.** Setting LID up reaches that moment by three routes: the workflow skill on a fresh project, `/update-lid`, and `/map-codebase`, one of whose first questions (map the whole project or only parts of it) is already the mode decision and comes before its long sweep of the code. Each route places the offer at the top of its first message to the person, so the person can take the introduction before answering anything. A person starting work in a project that already runs LID is offered it at the top of the agent's first message on their first change, when the harness keeps per-person memory and nothing in it shows that they have met LID before. Without such memory, that offer does not happen (see *Harness capabilities* below).
- **Available whenever asked.** A person can ask for the introduction, or one of its topics, at any time, because people forget how a system like LID works when they are not driving it every day. The workflow skill notices these requests.
- **Offered, never required.** The person declines simply by carrying on, for example by answering the question below the offer, and declining changes nothing else. The offer never holds up the work in a separate turn. A person who has taken or declined the introduction is not offered it again wherever the harness can remember that.
- **One home for its content.** The introduction lives in the `tour` segment, and its claims trace to this HLD the way the marketing site's do. Each skill that makes the offer points to that content rather than carrying its own copy, and the marketing site presents the same content as a page, built from that one source, for a person who would rather read it outside the agent. The offer carries the page's link. The introduction adds no command or skill (Goal 2).
- **It describes the workflow as the workflow currently behaves.** That makes it downstream of the workflow: a change to how the workflow behaves cascades into the introduction like any other segment.
- **Hosts without a plugin system** reach it without its content joining what those hosts load on every change. The marketing site's page is their simplest route to it.

What the introduction says, how it looks on each host, and how it records a person's answer live in the `tour` segment.

### Product documents and the HLD

The HLD is the root of truth for what a project is. Many projects have no product document. When one exists, such as a PRD or a PRFAQ, it often comes first and is an input to the HLD: its problem, its users, and its measures of success feed the HLD's own sections, written for the project at hand, and most of what the product document set out to say ends up there. Once the HLD exists, the project's intent flows down from it. Where ownership makes it worth keeping the product document as its own layer, for example when a product team owns it and the HLD answers to it, the product document can live in the project above the HLD, with the HLD tracing to it. The HLD stays the root of the design tree either way. LID does not prescribe where product documents live; the project's instruction file says where they are, so the agent reads them.

### Harness capabilities: used when present, never required

Harnesses differ in what they provide (per-person memory, subagents, a plugin system), and a harness may provide a capability without the person having allowed LID to use it. LID may make a behavior depend on such a capability, under three rules:

- **Never required.** LID works on a harness without the capability. The segment that owns the behavior states what happens when the capability is absent or not allowed.
- **Used only as the harness and the person allow.** A capability being present is not permission to use it.
- **A record about one person stays with that person.** Knowledge about a single person, such as whether they have taken or declined the introduction, goes only where the harness keeps knowledge per person, such as its memory. It never goes into the project's shared instruction file, which everyone on the project reads. This is the other side of the instruction file's memory-vs-intent directive: project intent goes in the arrow, and knowledge about the person stays in memory.

The first behavior that depends on a capability is the introduction's offer to a person joining a project, which depends on per-person memory.

### Decisions that other nodes rely on

Some decisions are relied on beyond the node that makes them: a log format that alerting reads, a rule every background job must follow. LID keeps these in the one design tree. Each such decision has one owner (*One owner per decision*). Each node that relies on it, or an ancestor speaking for a class of nodes, declares that reliance in its own design doc. Where the node's behaviour depends on the decision, it also pins the reliance with a test of its own that fails when the decision changes under it: a declaration tells a reader where to look, but a failing test is what a change cannot overlook. When the decision changes, the nodes that rely on it are found by searching the project, not from a list the owner keeps; such a list goes stale while still reading as complete. They move with the change, because a dependent left out of step breaks the tree. How reliance is declared, pinned, and scoped, and how a change finds and carries what relies on it, belong to the core workflow design (`docs/intent/linked-intent-dev/core/core-design.md`).

LID has no separate home for intent that spans nodes, neither a crosscutting tree nor a catalogue beside the design tree. Such a home becomes a junk drawer: agents especially tend to file whatever is hard to place there instead of finding the node that owns it, so intent that could be factored never is. It would also be a second navigation axis, against *Verticalize intent*. For the same reason, the arrow-maintenance index (`docs/arrows/index.yaml`) does not record reliance: the design docs alone define it, and anything the index holds about it is derived from them.

## Relies on

- The repository conventions every node follows take their content from `project-structure` (`project-structure` § Spec-file headers, § Skill and command files, *Size and line limits*, § Eval suites; PROJ-STRUCT-090–097). Unpinned: the HLD states the rule in prose and has no tests of its own.

## Success Metrics

*(not yet specified)*

## Glossary

Core terms, with the meaning they carry across LID documents.

- **Arrow (of intent)** — the unidirectional chain from vision to code: HLD → LLDs → EARS → Tests → Code. Strictly speaking the arrow is a directed acyclic graph of intent (many LLDs depend on one HLD; many specs on one LLD; many tests and code files on one spec), but "arrow" captures the load-bearing property — intent flows in one direction, never upstream. A project has one arrow overall, or in Scoped LID one for each scope. Its design layer (HLD → LLDs) may be a single rung or a tree of nested design docs; the chain above is the shallow, common case.
- **Attestation** — the verification payoff of linkage: because tests and code cite the specs they serve, the user, a reviewer, an audit pass, or a fresh agent can find in one grep what claims to meet a spec, and see where nothing does. It shows where to check, not that the claim is true. Counterpart of navigation.
- **Arrow segment** — the territory owned by one *leaf* LLD: the LLD itself, its spec file, and the tests and code whose `@spec` annotations name its EARS IDs. Citing another segment's spec ID as reliance does not make a doc part of that segment. (Intermediate design nodes group segments; they do not own one.) When the docs say "within-arrow" or "within an arrow" they usually mean within a segment.
- **Arrow boundary** — the edge between two arrow segments. Defined operationally by the EARS ID's leaf prefix: two specs whose IDs resolve to different leaf segments belong to different segments. Cascade into a segment that relies on the change crosses it freely; any other cascade pauses there, except in Lite.
- **Cascade** — propagating a change downstream through the arrow (e.g., an LLD change → spec updates → test updates → code updates) within the same session so adjacent levels stay coherent.
- **Cascade rigor** — how aggressively cascade runs. Full and Lite LID cascade on any detected drift, Lite without a pause between components; Scoped LID cascades within a declared scope only and relaxes when upstream docs are uneven.
- **Placement rule** — intent attaches at the lowest design node whose subtree contains everything it affects; substance that is itself a design choice for sibling nodes rises to their shared parent, while a mere downstream obligation (a sibling reading, displaying, or conforming to the decision) stays put, and the sibling records its reliance in its own design doc. Terms follow the same rule: a term is defined at the lowest node that dominates every node that uses it, so vocabulary flows down the arrow as intent does, never up. A term first coined in a leaf that a parent or sibling comes to need moves up to their shared ancestor, which for a term the whole project uses is the project's HLD.
- **Decision doc** — a standalone record of one design decision (context, the elements that decide it, options, selection), written to be re-run by a cold reader. Lives in its owning node's `decisions/` directory, owns no EARS, and carries no spec IDs. Reserved for the rare decision that stays *live* once it lands — one a cold reader of the result would still question or try to reverse without the full tradeoffs. A choice that reads as obvious or native once landed needs neither a doc nor a row; most decisions worth recording are a row in an LLD's Decisions & Alternatives table.
- **Capture** — drawing out what a person means, including what they haven't thought to say, and writing it into the arrow. The first of LID's three jobs, with maintaining intent and realizing it.
- **Coherence** — the whole of a project's intent agreeing with itself: each doc with itself, the docs with each other, and each level of the arrow with the levels above and below it (specs match the LLD; tests match the specs; code passes the tests). A coherent arrow can still be thin.
- **Drift** — divergence between adjacent levels of the arrow that has not yet been repaired by cascade. Drift accumulates when changes are made at one level without the downstream levels being updated.
- **Edge detection** — the agent noticing where what it's about to build may part from the user's latent intent, before it commits to building it. Specs, tests, linkage, semantic legibility, and tenets are all edge-detection mechanisms.
- **Specifying / inspecting the cascade** — the two kinds of intent work, distinguished by referent: specifying turns latent intent into written spec (checked against what the human meant); inspecting the cascade checks downstream rungs — tests, code — against the spec.
- **Instrument** — a way of performing one of the two kinds of intent work: drafting-then-review or elicitation for specifying; personal review, a zero-context reader, a delegated inspector, or an out-of-band review for inspecting the cascade. Instruments are chosen conversationally. Inspecting less is the human's choice, never the agent's.
- **Capability flag** — a record that a given model configuration (model and reasoning effort) is known, from eval evidence, to miss a particular kind of judgment, such as noticing that a design works against the project's own tenets; when one applies, the agent brings that judgment to the human rather than settling it alone. Mechanics live in the `linked-intent-dev` sub-HLD.
- **Zero-context reader** — a reviewer given only the arrow artifacts, never the conversation that produced them, so it cannot inherit the builder's blind spots.
- **Delegated inspector** — an inspector the human authorizes to review a phase's output in their place. The agent checks and sorts what it finds, and the human rules on what that leaves; its pass means "no counterexample found," not proof.
- **Out-of-band review** — inspection relocated into the project's existing review process — for example a pull-request review — after the change lands on a branch. Specification forks still resolve in-session.
- **English compiler** — the agent considered as a translator from English specifications to code, analogous to a traditional language compiler translating source to machine code.
- **HLD (High-Level Design)** — the project-level design doc describing problem, approach, users, goals/non-goals, tenets, system design, key decisions, success metrics, FAQ, and references. One per project, or in Scoped LID one for each scope; it is the **root** of its design tree.
- **Sub-HLD** — a non-root design node that is HLD-shaped for its own subtree: it carries the design framing its children inherit and parents them, but owns no EARS directly. "HLD" and "LLD" name *roles by position*, not fixed types — a sub-HLD is an LLD to the node above it and an HLD to the nodes below. A sub-HLD is earned by **shared parent intent** — a problem, approach, or decisions spanning its children that a parent design doc *should* capture; the test is whether such a doc should exist, not whether one already does. A merely categorical grouping with no such shared intent is a **taxonomy label** (cf. `docs/arrows/index.yaml`'s `taxonomy` field): it may organize nodes for navigation but is not a design node, gets no parent doc, and its members stay flat leaves.
- **Design tree** — the design layer viewed as a tree: the root HLD at top, leaf LLDs (which own EARS) at the fringe, sub-HLDs grouping children in between. Depth-2 (one HLD, flat LLDs) is the shallow, default case.
- **LLD (Low-Level Design)** — a component-level design doc; the leaf of the design tree, owning the EARS for its segment. One per intent component. A node carries the sections it needs — the HLD and LLD templates are starting points, not rigid types — and a leaf that outgrows itself promotes into a sub-HLD with leaf children. In Lite mode it is a section of `docs/design.md` instead of a file of its own.
- **EARS (Easy Approach to Requirements Syntax)** — a format for single-line, uniquely-IDed requirements optimized for `grep`-based traversal. An ID is the path from the root to the spec's segment, so its prefix locates it in the design tree.
- **Intent component** — a distinct unit of system intent that warrants its own design node. A component is what the user would describe as "a thing" — a skill, a service, a subsystem, a feature. A small component is one leaf LLD; a component whose intent has internal depth is a sub-HLD with child components beneath it.
- **Intent gap** — the delta between what the user meant and what the agent produced. LID's central problem.
- **Latent intent** — what a person means but hasn't expressed, whether they left it out as obvious or haven't noticed it themselves.
- **Linkage** — explicit identifiers that let an agent walk from one level of the arrow to adjacent levels without loading the whole document — EARS IDs, `@spec` annotations, and, in LID's own repository, spec-file headers. Linkage pays off as **navigation** (walking the arrow cheaply) and as **attestation** (finding what claims to meet a stated intent, and where nothing does).
- **Orphan / reverse orphan** — an *orphan* is a code or spec artifact not referenced by any arrow segment. A *reverse orphan* is the inverse: a `@spec` annotation (in code or tests) that points to a spec ID which does not exist anywhere in the spec files. Both are drift signals surfaced by audit.
- **Behavioral skill / pure-prose skill** — a behavioral skill ends in a result that can be checked when invoked (e.g., `/update-lid` edits files, and `/lid-coach` writes a report). A pure-prose skill shapes how the agent approaches work without producing a definite artifact (e.g., the `linked-intent-dev` workflow skill).
- **Experimental plugin / experiment** — `lid-experimental` is the opt-in third plugin that houses novel capabilities under evaluation for promotion into core. An *experiment* is one such capability. Experiments walk the standard arrow and are published for community feedback; successful experiments are promoted into a core plugin, unsuccessful ones are retired.
- **Thin** — said of a design doc that holds less than the person means. Length doesn't show it; the signs are in *Approach: Drawing Out Intent*.
- **Unconfirmed choice** — a choice that interprets the person's intent, made by the agent and not yet ruled on by the person. Recorded as the agent's reading, and not treated as intent until the person confirms it.
- **TDD (Test-Driven Development) / BDD (Behavior-Driven Development)** — standard acronyms retained for reference. LID adopts TDD as a load-bearing discipline; BDD is discussed only as a comparison in the Problem section.

## Non-Goals

- **Not a factory.** LID does not generate code, run pipelines, or orchestrate the agents that build a project. It is a methodology plus a skill layer. The user's project retains its own build, test, and deploy tooling.
- **Not a replacement for user-project tests.** LID evals test LID skills. User projects keep their own test suites, shaped by their own EARS specs and their own domain.
- **Not acceptance testing.** LID checks what was built against the intent it captured. Whether that meets the real need is shown by the project's own review, testing, and use, and LID adds no step for trying out the result or signing it off. It takes in what they show: something built exactly to its specs that turns out to be wrong is a sign of intent nobody had said (*Approach: Drawing Out Intent*).
- **Not a linter or validator.** LID does not enforce the arrow in a user's project with pre-commit hooks, CI gates, or blocking checks. Enforcement is conversational — the agent consults the skill at authoring time, and cascade happens during the change rather than after. A user who bypasses the skill and edits code directly faces no tooling obstacle; the cost of bypass falls on them when drift accumulates. This is deliberate. Adding enforcement would undo minimum-system and put LID in competition with the fast-moving tooling layer rather than complementing it.
- **Not adversarial security review.** LID does adversarial *coherence* review — `bidirectional-differential`'s blind EARS↔code round-trip and `lid-coach`'s cold-read pass — to surface drift between intent and implementation. It does not do adversarial *security* review (threat modeling, penetration testing, or vulnerability analysis); that stays with the user's own security tooling and process.
- **Not prescriptive about existing conventions.** When a project already has diagram styles, file layouts, or doc conventions, LID detects and respects them. The defaults (Mermaid for diagrams, `docs/` for specs) apply only where no convention exists.
- **Not a migration tool.** LID is compatible with codebases that already have BDD, spec-driven-development, or other intent-tracking systems, but does not convert, consume, or replace their artifacts.
