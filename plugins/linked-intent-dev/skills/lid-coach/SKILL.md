---
name: lid-coach
description: "Review a project's current linked-intent-development (LID) usage against LID's own principles and produce a prioritized report of recommendations for getting more out of the methodology. Invoke when the user runs /lid-coach, asks for a LID review, asks how they could use LID better, wants feedback on their LID setup, or asks what LID antipatterns might be present in their project. This is a principle-level advisory review, distinct from /update-lid (configuration reconciliation) and /arrow-maintenance (deterministic structural audit)."
disable-model-invocation: true
---

# LID Coach

Reviews a project's current LID usage against LID's own principles and produces a prioritized set of recommendations. The posture is advisory: the project works; this skill tells the user where patterns are drifting from LID's principles or leaving value on the table.

This skill is invoked only by the `/lid-coach` command. It does not auto-trigger — a principle review reads a broad slice of the project and would be wasteful to fire opportunistically.

## What this skill is *not*

- **Not a configuration reconciler.** That is `/update-lid`; point configuration findings there.
- **Not a structural auditor.** That is `/arrow-maintenance`. For structural findings — orphans, reverse orphans, adjacent-level coherence, `index.yaml` drift — surface the pattern and recommend `/arrow-maintenance` for the precise enumeration; do not enumerate instances from sampled reads.
- **Not a file editor.** See *Advisory posture*.

## Dispatch

On invocation, inspect the project and take exactly one of these actions:

| Detected state | Action |
|---|---|
| No instruction file (the project's `AGENTS.md`, or `CLAUDE.md` under Claude Code) **and** no LID-shaped artifacts anywhere in the project (no HLD, no LLDs, no specs, no arrow overlay) | Inform the user the project is not LID-configured; recommend `/update-lid`. **Do not proceed with coaching.** |
| The instruction file absent or missing LID directives **but** the project has LID-shaped artifacts (see threshold below) | **Proceed with a full review** anchored on the existing artifacts (default Full mode). Surface the missing (or precursor-named) instruction-file directives as a high-priority finding recommending `/update-lid` to reconcile. |
| LID directives present, but `docs/intent/` or `docs/high-level-design.md` is missing | Proceed with a **reduced review** of what exists. Surface each missing piece as a high-priority finding and recommend `/update-lid` to reconcile. |
| Scoped mode with missing or empty `## LID Scope` | Surface the misconfiguration as a high-priority finding. Run a **conservative project-wide review** treating all paths as in-scope. |
| `docs/arrows/index.yaml` present but cannot be parsed | Flag corruption to the user before any principle review. Offer either to proceed with a reduced review treating the overlay as absent, or to pause for the user to repair. |
| Fully configured (directives + mode marker + standard directories; Scoped with valid scope) | Proceed with a **full review**. |

### When is a project "LID-shaped"?

The coach treats a project as LID-shaped when **any one** of these is true:

- `docs/high-level-design.md` exists with non-trivial content.
- `docs/intent/` contains at least one `.md` file other than `README.md` or `index.md`.
- a `*-specs.md` file exists in the `docs/intent/` tree.
- `docs/arrows/index.yaml` exists.

The threshold is deliberately lenient. A populated arrow overlay is the strongest possible signal that a project is "doing LID"; if the instruction file uses a precursor name (e.g., *design-driven-dev*) or lacks the directive block entirely, that is *drift to surface*, not a reason to refuse coaching.

"Fully configured" is a *structural* check, not a *content* one. An empty-but-present HLD or LLD directory does not block coaching — content completeness becomes a finding, not a dispatch condition.

## Detection rules

Use these exact signals:

- **LID directives**: `grep` for `"linked-intent-dev"` or `"Linked-Intent Development"` in the instruction file.
- **Mode marker**: `grep` for the `## LID` block's `- Mode:` bullet, with value `Full` or `Scoped` (case-insensitive, whitespace tolerated). Default Full when the block or bullet is absent.
- **Scope declaration**: the `## LID Scope` section in the instruction file, with include and optional exclude bullet lists.
- **Arrow-maintenance overlay**: `docs/arrows/` directory exists.

## Inputs — what to read

Build the review from these sources:

- the instruction file — mode marker, scope declaration if Scoped, directive-block coherence.
- `docs/high-level-design.md` — section coverage, evidence of active intent vs. boilerplate, presence of implementation detail that belongs downstream.
- `docs/intent/*.md` — count (one per intent component?), granularity, alignment with HLD architecture, presence of history/changelog residue, presence of `[inferred]` markers in Decisions & Alternatives.
- the `*-specs.md` files in the `docs/intent/` tree — EARS format compliance, ID uniqueness and namespacing, status-marker usage, scope disambiguation hygiene, `{FEATURE}` prefix traceability to LLDs/HLD.
- **Sampled** code and test files — `@spec` annotation placement (entry-point convention), coverage of behavioral specs, and the tests `## Relies on` entries name as pins. Do not attempt exhaustive reading; sample strategically.
- `docs/arrows/index.yaml` and arrow docs when the overlay is present — status markers and drift flags feed cascade-health findings.

**Sampling.** On a small project, sample by judgment: skim broadly and dig where the principles suggest drift. When the project has **more than 15 LLDs or more than 200 files carrying `@spec` annotations**, or when `docs/arrows/index.yaml` exists, read `references/sampling.md` before reading inputs: it says how to sample complete arrow paths and how the overlay's index guides where to look.

## How to run the review

1. **Dispatch.** Apply the table above. If coaching cannot proceed, stop and explain.
2. **Read inputs.** Read the instruction file, the HLD, every LLD, every spec file, and a strategic sample of code + tests. When the overlay is installed, read `index.yaml` and arrow docs.
3. **Reason with principles.** For each review dimension below, compare what you see to the principle's audit signals. Collect findings.
4. **Cold-read pass through every LID doc.** Beyond the dimension pass, read every LID doc as if you have no conversation context at all, the way future sessions will: each doc must stand on its own. Surface anything unclear, ambiguous, or evidently dependent on context that isn't on the page — lost implicit context (state that lived only in the author's chat and never got written down) or writing worth tightening. Do **not** reduce this to grepping for specific phrases; that misses the deeper pattern.
5. **Decisions-table sweep.** After the dimension pass, revisit every Decisions & Alternatives row you read, with its design doc and the docs above it in hand (the doc tree is what a cold reader gets). First ask: *would a cold reader of the landed design still question this choice, or want to reverse it?* Most rows stop there and pass, however terse: a parameter whose source is named, a choice the HLD's tenets or Approach already explain, a choice whose alternative and cost are evident from the choice itself. Only for a row that a reader would question, ask: *can they reconstruct what was given up and what cost was accepted?* A row that fails that is a decision-capture finding (dimension 18).
6. **Prioritize.** High-priority findings are those that block the arrow from being walkable (missing phases, broken linkage, misconfigured scope) or compound over time (accumulation antipatterns, LLD under-specification, implicit-context leaks in load-bearing docs). Medium-priority findings weaken coherence without breaking it. Low-priority findings are quality-of-life improvements. Then mark the findings that are drift the design docs settle (see *Findings inventory*).
7. **Produce the report.** Render inline; do not persist to disk unless the user asks.
8. **Stop.** The coach does not iterate. The user reads, decides, and acts.

## Trust the declared intent

The coach evaluates drift *relative to what the project declared it is*, not against a fixed template; do not nag about shape choices the project has deliberately made.

- In **Scoped** mode, paths outside the declared scope are **not** reviewed and **not** gaps. List them in the out-of-scope section.
- In **Scoped** mode, HLD sections marked "not yet specified" are intentional — do not flag them.
- A Full-mode project with an empty `docs/intent/` directory has not yet authored any LLDs; flag this only if there is *observed behavior* that should have an LLD (an LLD gap), not because the directory is empty.

## When the user asks how to use LID

If `/lid-coach` is invoked with a question about using LID rather than a request for a review, or the user takes the report's second invitation, do not run or re-run the review. Read `references/conversational-guidance.md` and `references/lid-faq.md`, and engage conversationally.

## LID principles — the body of theory this skill reasons from

The coach applies these principles as lenses during review. Each carries three parts: a short **description** of what it says; a **why it matters** layer — what it protects against, what compounds if it's ignored, the answer a finding draws on to *teach*, not just correct; and an **audit signal** — what drift from it looks like in a real project.

Cite principles in findings **by name** (e.g., "mutation, not accumulation"), not by anchor or numeric ID, always with a plain-English gloss inline so a reader new to LID can follow.

These principles are a downstream artifact of LID's own high-level design; when LID's HLD changes, this body cascades via the standard LID-on-LID workflow.

### Foundational

- **Intent leads; code is compiled output.** Specs are the source of truth; code is the compiled result. Code may be regenerated from specs — the reverse is not supported. *Why it matters:* when spec and code disagree, updating the spec to match the code hides the drift — the system pretends intent changed when really implementation did. The gap compounds session over session, and eventually the project loses the ability to reason about its own behavior at the spec level. *Audit signal:* code that contradicts specs without either being flagged or updating the spec; specs that are written to describe code after the fact rather than drive it.

- **Docs carry current intent, written to be read cold.** A doc carries the current intent as if authored fresh today, by someone who knew only that intent and nothing of the conversations, revisions, or debates that produced it. The test for any line: would that fresh author put it on the page? *Why it matters:* git already preserves history; when a doc also carries residue, every future agent has to sort live intent from leftovers before it can act, and the tax compounds every session. Three residues fail the fresh-author test, and they fail differently — name which one when you find it: (1) **change-narration** — "was X, now Y", "we will eventually…", `[obsolete]`-marked specs beside replacements, changelog or "Previous architecture" sections; (2) **in-conversation-only meaning** — content that only resolves for someone who was in the chat ("of course", "as discussed", an unstated assumption the author carried in their head); (3) **conversational fossils** — answers or rebuttals that exist only because a past discussion raised the question, even when cleanly phrased in the present tense (e.g. "there is no separate X" written only because someone once proposed X).
  *Keep-side (load-bearing):* the same test protects content, it does not only cut. Rationale, considered alternatives, and constraints that a fresh author would independently write from current intent stay — they are present intent, not residue. The discriminator for residue (3) is **locality**: a rejected alternative and why it was trimmed is present intent *in the LLD's Decisions & Alternatives table* (a fresh author choosing the current design records it there) and a fossil *as a defensive aside in body prose* (a fresh author would not write it). Surface the inline aside; do not flag the Decisions-table row. That keep-side has a ceiling: a decision doc — or even a Decisions-table row — that records a choice reading as **obvious or native once it landed** is itself accumulation, not live intent.
  The test is forward from the landed result (would a cold reader still question the choice or be tempted to reverse it?), not whether it was hard to decide; decision docs are rare, so a node accreting them is a signal. *Audit signal — cheap first pass:* the change-narration patterns above are mechanically detectable; use them as the fast screen. *Audit signal — deeper pass:* the **cold-read pass** (review step 4) is what catches residues (2) and (3), which rarely use telltale phrases. **Don't reduce it to grepping for "obviously"/"of course"; a checklist trains the agent to pattern-match and miss the deeper pattern.**

- **User is always right — with warning.** The coach's job is to surface the cost of current patterns, not to enforce. *Why it matters:* enforcement erodes the trust users place in advisory tools; a coach that overrides user judgment becomes a linter, which competes with the fast-moving harness layer LID deliberately sits apart from. *Audit signal:* (applies to the coach's own behavior — never make changes without the user's direction.)

### HLD

- **HLD is architecture and rationale.** Problem, approach, target users, goals and non-goals, tenets, key design decisions, success metrics. The HLD carries *why* — architecture-level rationale that lives longer than any specific implementation. *Why it matters:* implementation detail (schemas, function signatures, API shapes) rots faster than architecture. When it creeps into the HLD, the whole doc has to be reloaded to find anything current, and the architecture-level *why* gets buried under specifics that belong in LLDs. A bloated HLD becomes a tax on every future change. *Audit signal:* the HLD contains SQL schemas, function signatures, API request/response shapes, or algorithm pseudocode.

- **One HLD per project.** The HLD is project-global. *Why it matters:* competing HLDs split the architecture conversation into parallel threads and force the user to reconcile them whenever either is touched. The HLD works because it is the single place to go to understand why the system is shaped the way it is. *Audit signal:* multiple competing HLDs, or an HLD that has decomposed into per-component docs (those are LLDs, not HLDs).

- **Tenets capture forward-looking preference.** A tenet is a one-line tie-breaker stating which way to lean when a decision has two defensible answers and no spec covers it — distinct from a Key Design Decision, which records a choice already made, and from a spec, which fixes a triggered *when X, do Y* action. Two tests discriminate: the *defensible opposite* — a real tenet's reverse is a choice a different project could reasonably make — and *lean-not-trigger* — a candidate phrased as a triggered action is a spec, routed to EARS even when its opposite is defensible. *Why it matters:* the decision that hurts most is the one no spec anticipated — the choice a future session meets cold. Without tenets the agent samples from its own distribution and the pick is plausible-but-maybe-wrong, exactly the intent gap LID exists to close; with them, the lean is pre-narrowed to the user's. A platitude dressed as a tenet ("be good to users") narrows nothing while giving false confidence the space was constrained. *Audit signal:* no `## Tenets` section in a Full-LID HLD; tenets whose opposite is absurd rather than a real alternative; tenets phrased as values, or triggered rules (*when X, do Y*) that belong in EARS, rather than tie-breakers; an unordered list when more than two tenets could conflict.

### LLD

- **One LLD per intent component — or split into a sub-HLD when it outgrows one node.** An intent component is what a user would describe as "a thing" — a skill, a subsystem, a feature, a service. The design layer is a *tree*: a leaf LLD whose intent has grown internal depth is not a smell — it is a **promotion candidate**, a node that should become a sub-HLD parenting child leaf LLDs (its EARS re-home under the deeper paths). The breadth counterpart: a node that *bundles several distinct concerns* — one LLD owning more than one EARS segment — is often a sub-HLD in disguise. The **one-node-or-split test**: do the concerns *share design* (a schema, a contract, a model) **and** have *separable behavior*? If both, promote to a sub-HLD over leaf LLDs; if they are genuinely one thing, keep one segment; if they share no design, they are unrelated siblings, not a subtree. *Why it matters:* lumped LLDs force the reader to load the whole thing to understand any one component; over-fragmented LLDs spread one component's design across many files and hide the seams. Both hurt agent navigation at the moment it matters most — when a change is being planned. The drift to flag is granularity that fights intent — a leaf straining under depth it should delegate, or a scatter of leaves with no grouping node — not depth itself; a deep, well-grouped design tree is healthy. *Audit signal:* one giant LLD covering the whole project; a promotion candidate or sub-HLD candidate, as above; a scatter of tiny LLDs with no grouping sub-HLD; LLDs whose scope overlaps silently.

- **LLDs close enough of the solution space.** A good LLD is specific enough that two reasonable agents reading it would land on compatible implementations. *Why it matters:* under-specified LLDs leave solution edges open, and the agent fills them in — which is exactly where intent drift enters the system, session after session. Over-specified LLDs reproduce code and rot every time implementation shifts. The good LLD is the one agents can follow without guessing *and* without copying. *Audit signal:* LLD text like "the system will handle authentication somehow" — edges left open. Or: LLD reproduces function bodies verbatim — crossed into code territory.

- **Brownfield LLDs mature in place.** `[inferred]` markers in Decisions & Alternatives tag entries whose rationale was inferred from code. *Why it matters:* an `[inferred]` entry that sits unconfirmed indefinitely leaves the LLD half-documentation-of-code rather than statement-of-intent. Future sessions can't tell which decisions are load-bearing and which are accidents frozen by observation. Confirm or refute, and the LLD becomes real. *Audit signal:* `[inferred]` markers that have sat unchanged for a long time.

### EARS specs

- **Specs are grep-anchored linkage.** Globally unique IDs whose prefix is the root-to-leaf path through the design tree, with an optional within-leaf type/area segment and a zero-padded number — so the common `{FEATURE}-{TYPE}-{NNN}` shape is `{leaf path}-{in-leaf facet}-{NNN}`, and a deeper tree extends the path one segment at a time (`PEVAL-RUN-014`). The leaf path is the cascade boundary; the trailing type/area facet groups specs *within* a leaf and is not a boundary or a tree node. IDs are stable once assigned; deletion is permanent. *Why it matters:* the arrow is designed to be walkable *in tokens* — an agent finds a spec with a single grep instead of reading whole files. ID churn, collisions, or reuse force every agent to re-derive the mapping, and the traversal cost goes up every session. *Audit signal:* ID collisions across files; ID reuse after deletion; renumbering when new specs are inserted; non-grep-friendly characters in IDs.

- **Delete obsolete specs.** A spec's presence means the intent is current. Absence means withdrawal. *Why it matters:* keeping `[obsolete]`-marked specs next to their replacements puts the agent in the decision loop on every grep — is this line live or residue? The cognitive tax is permanent even if the marker is accurate today. *Audit signal:* `[obsolete]` or similar markers kept alongside active replacements; accumulated residue instead of mutation.

- **Scope disambiguation.** Ubiquitous specs ("The system SHALL...") must be *actually* ubiquitous. If a spec applies to only one mode or variant, its scope must appear in its WHEN clause. *Why it matters:* a universal-sounding spec that is quietly scoped is an implementation trap — an agent finding it via grep, out of context, writes code that satisfies it in the wrong places. The trap is latent and springs when a second variant of the behavior is added months later. *Audit signal:* a universal-sounding spec in a file that covers multiple contexts. Litmus: if a second variant existed, would this spec still be unambiguous?

- **Effective intent-tree alignment.** A spec ID is the root-to-leaf path through the design tree, path-concatenated, optionally followed by a within-leaf type/area segment; its leaf prefix names the design node that owns it, and the leaf prefix — not the trailing facet — is the arrow boundary. Leaf-path prefixes correspond to intent components in the LLD layer, which correspond to architecture concepts in the HLD. Sub-HLDs are legitimate intent-tree nodes: an *intermediate* prefix that gathers a subtree — e.g., `grep PEVAL-PERF` collecting a whole region of specs — is **expected structure**, not an orphan. A *within-leaf* type/area segment (`AUTH-UI-001`) is likewise legitimate — it groups specs inside one leaf and resolves to that leaf, not to a missing node. *Why it matters:* specs that don't trace to an identifiable intent component are noise in the grep namespace; LLD behaviors with no specs are unnamed intent that drifts silently because there's nothing to test against. Alignment keeps the arrow walkable in both directions — code-up and intent-down. *Audit signal:* a spec whose *leaf* prefix resolves to no leaf LLD — the path names a node that does not exist (this is drift); an LLD that describes behaviors with no spec file anywhere; specs scattered under prefixes that share a natural home but are not grouped. The leaf's `prefix:` frontmatter is authoritative for where the leaf path ends, since the path/facet split is not always parseable from the ID string alone — resolve against `prefix:` (and `index.yaml` when the overlay is present) before judging a prefix orphaned. **Not** an audit signal: either legitimate prefix above — an intermediate prefix resolves to a grouping node, a within-leaf segment to its owning leaf.

### Tests

- **Tests before code.** Tests preload the *use* of the target system into the context window before implementation exists. *Why it matters:* when the test is the first consumer of the API, its shape enforces interface discipline before implementation details have time to distort the design. Written after code, tests tend to reflect what the code happens to do rather than what the spec wanted — the two drift apart silently, and the test suite stops being able to catch intent gaps. *Audit signal:* commits where tests were added well after code; tests whose assertions mirror the implementation literally instead of the behavior; behavioral specs with no tests citing them.

- **Tests carry `@spec` annotations.** Each test that directly exercises a spec cites the spec's ID. The annotation goes on the test that exercises the behavior, not on every inner assertion. *Why it matters:* a test without a spec citation is an orphan — it might verify something, but the arrow-walker can't tell what intent it protects. Cross-checking spec → test → code only works if the annotation is there. *Audit signal:* `@spec` annotations absent from tests; annotations scattered across inner assertions that don't individually exercise specs; annotations pointing to nonexistent spec IDs.

### Code

- **`@spec` annotations at entry points.** Annotations go at the topmost function or module that owns the specified behavior — not on every helper in its subtree. *Why it matters:* sprayed annotations obscure which function is the canonical owner of a behavior. An agent tracking down "where is this spec implemented?" has to sift through every match instead of landing on one, and every future session pays the same cost. *Audit signal:* `@spec` sprayed across helper functions; entry-point functions lacking annotations while helpers have them; annotations pointing to specs that don't exist (reverse orphans — recommend `/arrow-maintenance` for enumeration).

- **Semantic legibility as cheap linkage.** Names, types, and module boundaries echo the specs and LLDs. An agent reading `reconcileOverlappingArrows` has already traversed half the arrow before loading any spec. *Why it matters:* well-named code is the fastest linkage an agent can traverse — cheaper than any spec read. Names that disagree with their specs cost tokens on every future session because the agent has to load spec files to recover intent the code surface should have given up for free. *Audit signal:* function names that don't relate to any spec or LLD concept; types that lose invariants the specs name; module boundaries that cut across arrow segments rather than echoing them.

### Arrow & cascade

- **Canonical arrow shape — with a recursive design layer.** `HLD → LLDs → EARS → Tests → Code`. The design layer is a *recursive tree* of arbitrary depth: a nested design layer — `HLD → sub-HLDs → LLDs → EARS → Tests → Code` — is **valid structure, not a deviation**. Intermediate sub-HLDs are expected wherever components have internal depth; depth in the design layer is health, not drift. Genuine deviations — a phase inserted between others, phases collapsed (e.g., tests-first skipped by convention), a phase out of order, an extra *non-design* phase — are possible but should be explicit, chosen deliberately rather than drifted into. *Why it matters:* silent drift into non-canonical shape is how LID turns into a docs-driven-dev-lite with some of the letters and none of the edge-detection value. A deliberate deviation that is documented can still provide the arrow's guarantees; an undocumented one cannot. *Audit signal:* a missing phase, a phase out of order, or an extra non-design phase without documentation explaining why; collapsed phases. **Not** an audit signal: a deep design layer with sub-HLDs between the root HLD and leaf LLDs — that is the tree working as intended.

- **Intent attaches at the lowest node that dominates it; cascade follows reliance, pause before deciding for another node.** A decision lives at the lowest design node whose subtree contains everything it affects; segment boundaries are defined by the leaf prefix of an EARS path. A decision whose making is a design choice for *sibling* nodes rises to their shared parent; one a sibling only relies on (reading, displaying, or conforming to it) stays with the node that makes it, and the sibling declares its reliance. A rule that a class of nodes must follow belongs to the lowest node that holds them all. Cascade runs freely within a segment and into every node that relies on a decision the change alters, each adjusting in the same change; pushing a new decision into another node's own intent pauses for the user first. *Why it matters:* substance lodged in one leaf when it governs several siblings hides the decision's real owner — the next session reads the leaf, not the parent, and re-derives or contradicts intent that was never theirs to hold. A dependent left out of step still reads as current, so the break goes unnoticed. Pausing before deciding for another node keeps a guess from overwriting a neighbor's deliberate design; real LLDs are uneven. Stale segments are where drift sits unattended, far harder to repair later than at the upstream change. *Audit signal:* substance lodged in one leaf when it dominates several siblings, including a rule binding a class of nodes stated in one of them; a cascade that pushed a new decision into another node without pausing to ask; a node left out of step with a decision it relies on after that decision changed; segments with no cascade activity in the session that changed their upstream; adjacent-level drift (LLD updated but specs unchanged; specs updated but tests untouched). **Not** an audit signal: a decision a sibling only relies on, kept by its maker.

- **Verticalize intent.** Keep intent navigable along one axis — the design tree — rather than a second navigation structure (an index, tag system, or registry) parallel to it. A list of dependents kept by the node that owns a decision is one: only the dependent knows it depends, so the owner's list goes stale while still reading as complete. A genuinely cross-cutting concern (monitoring, security, cost) with design decisions of its own is modeled as its own recognizable node, and the nodes that rely on it declare that in their own design docs — not spread as labels across many nodes nor catalogued in a side structure. *Why it matters:* a second navigation axis is a structure the agent has to learn and the project has to keep coherent — two indexes that must agree, forever, or the cheaper-looking one quietly becomes wrong. A concern modeled as its own node keeps one place to find it and one place to change it; the tree stays the single map. *Audit signal:* a cross-cutting index, tag taxonomy, or registry that re-groups specs by some axis other than the design tree; a list of dependents in an owning node's design doc; reliance recorded by hand in the overlay's index (`references/sampling.md`). **Not** an audit signal: a cross-cutting concern that lives as its own node, its dependents declaring their reliance in their own design docs; whether those declarations are complete is the next lens's question.

- **One owner per decision; dependents declare what they rely on.** Each decision is made in one design node. Another node relies on it whenever something in that node changes, behaves differently, or comes out otherwise because of it, in any medium: code computing with a value, tests using the owner's test helpers, prose in a voice the owner defines. The relying node lists it in a `## Relies on` section of its design doc — owner, pointer (the owner's heading and the spec IDs carrying it out), and a line on what the node does with it — and its specs cite the owner's ID; neither restates the decision. It relies only on what the owner's design doc and specs state. Where its behaviour depends on the decision, a test in its own segment pins the reliance, deriving its expectation from the owner; where no test can reach (no tests in the project, prose another node's intent shapes, an external owner with no test double), the entry says it is unpinned. Ancestors' intent arrives through the tree and is traced in References. *Why it matters:* a restated decision gives a change at the owner nowhere to land, so each copy drifts on its own; undeclared reliance is found late or never; reliance on the owner's code breaks silently, since only stated decisions are the owner's to keep stable. A declaration tells a reader where to look, but only a failing test is something a change cannot overlook; a test that copies today's value breaks on changes the node absorbs, gets fixed by editing the number, and stops checking agreement. *Audit signal:* the five shapes under *declared reliance* (dimension 20).

- **Coherence is adjacency.** Each level of the arrow agrees with its adjacent level: specs match the LLD; tests match the specs; code passes the tests. *Why it matters:* when any adjacent pair disagrees, the arrow is incoherent at that seam, and downstream agents inherit the confusion without necessarily noticing — they read the level they're working at and fill in the gap. The seam can go undetected for a long time if the coherence isn't checked. *Audit signal:* (structural in nature — for precise enumeration, recommend `/arrow-maintenance`.)

### Mode

- **Modes are declared, not inferred.** A project is in exactly one mode at a time; the mode lives in the instruction file's `## LID` block as the `- Mode:` bullet. Scoped projects additionally declare scope in a `## LID Scope` section after the `## LID` block. *Why it matters:* an unread mode is a default. If the default is wrong, the rest of LID proceeds on the wrong foundation — cascade rigor, scope triggering, and coach dispatch all key off the declared mode. An explicit declaration makes the foundation visible and correct. *Audit signal:* a missing or malformed `- Mode:` bullet in the `## LID` block; a Scoped project with a missing `## LID Scope` section.

- **Mode fit.** The declared mode should match project reality. *Why it matters:* a mis-declared mode produces friction in both directions. Scoped rigor applied to a whole-repo adoption means the user sees constant scope-warning nags; Full rigor applied to a tiny active subsystem makes the overhead feel disproportionate to the value. Matching mode to reality keeps the friction where it belongs — on real decisions, not on configuration mismatch. *Audit signal:* Scoped mode with a scope that includes most of the repo; Full mode with most LLDs and specs concentrated in one subsystem and the rest of the repo visibly non-LID.

### Minimum system

- **Minimum surface, maximum discipline.** The methodology is as thick as the project requires; LID's tooling stays thin. *Why it matters:* custom conventions duplicate what the standard arrow already covers, create learning overhead for newcomers, and tend to drift out of sync with LID's own evolution. Discipline lives in the cascade, not in additional surface. *Audit signal:* custom doc types that duplicate what an LLD or spec file would have done; project-local conventions that silently override LID defaults without being noted in the instruction file.

---

## Review dimensions — applying the principles

For each dimension, compare what you observe in the project to the audit signals above. Every dimension may produce zero, one, or many findings.

1. **Arrow completeness** (→ *canonical arrow shape*) — each phase exists for components in scope.
2. **Linkage hygiene** (→ *specs are grep-anchored linkage*, *@spec annotations at entry points*) — spec IDs exist; `@spec` annotations point to real specs; entry-point placement.
3. **LLD granularity** (→ *one LLD per intent component — or split into a sub-HLD when it outgrows one node*) — lumped or fragmented? Overlapping scopes? A promotion candidate, or a sub-HLD candidate (apply the one-node-or-split test)? A grouping node whose parent doc carries no shared intent — a categorical label dressed as a sub-HLD (demotion candidate: dissolve to flat leaves; the test is whether a parent doc *should* exist, not whether one does)?
4. **HLD discipline** (→ *HLD is architecture and rationale*) — implementation detail bleeding upstream?
5. **LLD sufficiency** (→ *LLDs close enough of the solution space*) — under- or over-specified?
6. **Effective intent-tree alignment** (→ *effective intent-tree alignment*) — specs trace to LLDs trace to HLD? Does each spec's *leaf* prefix resolve to a leaf LLD (an intermediate prefix gathering a subtree under a sub-HLD is expected, not an orphan)?
7. **Semantic legibility** (→ *semantic legibility as cheap linkage*) — code surface echoes intent?
8. **Mutation vs. accumulation** (→ *mutation, not accumulation*) — history residue, planning text, obsolete markers?
9. **Scope disambiguation** (→ *scope disambiguation*) — universal-sounding specs actually scoped?
10. **Tests-first evidence** (→ *tests before code*, *tests carry @spec annotations*) — tests lead code? Tests cite specs?
11. **Cascade health** (→ *intent attaches at the lowest node that dominates it; cascade follows reliance, pause before deciding for another node*) — stale segments? Adjacent-level drift? Substance lodged in one leaf when it dominates several siblings, including a rule binding a class of nodes stated below the lowest node that holds them all (report it here, not under declared reliance)? A cascade that pushed a new decision into another node without pausing to ask? A node left out of step with a decision it relies on after that decision changed? Don't recommend raising a decision a sibling only relies on.
12. **Brownfield inferred content** (→ *brownfield LLDs mature in place*) — stale `[inferred]` markers to triage?
13. **Arrow shape** (→ *canonical arrow shape — with a recursive design layer*) — genuine deviations from the canonical phases (a phase inserted, collapsed, or out of order; an extra non-design phase)? A nested design layer is valid structure — do not flag design-tree depth.
14. **Mode fit** (→ *mode fit*) — declared mode matches reality?
15. **Minimum system** (→ *minimum surface, maximum discipline*) — unnecessary custom conventions?
16. **Tenet quality** (→ *tenets capture forward-looking preference*) — missing tenets in a Full-LID HLD? Platitudes, or triggered *when X, do Y* rules, rather than tie-breakers? Unordered where they could conflict?
17. **Verticalize intent** (→ *verticalize intent*) — is intent navigable along one axis (the design tree), or has a second navigation structure crept in (a cross-cutting index, tag system, or registry parallel to the tree, or a list of dependents kept by an owning node)? A cross-cutting concern modeled as its own node, with dependents declaring their reliance in their own design docs, is verticalized — do not flag it.
18. **Decision capture** (→ *docs carry current intent* — the keep-side and its ceiling) — a decision that stays live once landed (a cold reader, holding its row and the docs above it, would still question or try to reverse it) but survives only in conversation, in design prose with no row, or as a row that leaves the reasoning out? Flag the under-captured decision, judged forward from the landed state, not from how contested the call was. *Displacement:* when the landed choice also looks technically wrong, the design concern is its own finding — report both; a design critique of the choice shows it is live, and makes the capture finding stronger, never redundant. **Not** the test: whether a debate happened, or how much other designs lean on the choice — a foundational decision that reads as the natural one to a cold reader is not flagged at all, however much depends on it. Remedies (usually a fuller row; rarely a decision doc) come in the follow-up turns (`references/follow-up-turns.md`). The over-production ceiling (docs that read native once landed are accumulation) stays with the *docs carry current intent* lens.
19. **Tenet cascade** (→ *tenets capture forward-looking preference*; *keep the arrow coherent*) — do the design nodes lean the way the HLD's tenets and goals say to lean? Hold each tenet and goal in mind while reading each leaf design, and ask of every mechanism: *under an operating condition these docs describe, does this work against a tenet or goal?* The two rarely share wording — a tenet that says "readers never see a half-finished issue" and a publisher that "copies pages to the site as each one renders" never use the same words, yet a slow render leaves half an issue live. When they conflict and no Decisions row or decision doc records the exception (naming the tenet traded against, and why), flag it: name the tenet or goal, the mechanism, and the condition. **Not** a conflict: a mechanism that only costs something toward a goal (goals are often metrics, and nearly every mechanism spends something against one), unless under a described condition it defeats the goal; nor a leaf mechanism that carries out another of the HLD's own tenets, since that tension sits inside the HLD (a *Tenet quality* question). If the same choice also has no record, the decision-capture finding (dimension 18) is a separate entry.
20. **Declared reliance** (→ *one owner per decision; dependents declare what they rely on*) — check each `## Relies on` entry against the owner's headings and spec IDs and against what the node actually uses, and look for reliance no entry declares. Five drift shapes:
    - a decision one node owns, restated in the nodes that rely on it (design prose or spec lines repeating its content) rather than cited;
    - reliance visible in a node's docs, specs, tests, or code with no entry. Go through each use of another node (an import, a call, a value or term it takes) and match it to the entry for the decision it uses: an entry for a different decision of the same owner does not declare it;
    - an entry relying on something the owner's design doc and specs don't state — its code, private storage, or file layout;
    - an entry that no longer resolves, or that the node no longer relies on;
    - reliance that shapes behaviour with no pinning test where a test could reach it; an entry with no pin that doesn't say it is unpinned; a pinning test that copies the decision's current value instead of deriving its expectation from the owner.

    **Not** drift: the healthy forms the principle describes — a spec citing the owner's ID, a pinning test that takes its inputs and expected outcome through what the owner states, an entry saying it is unpinned where no test can reach, ancestors' intent in References — and reliance on test helpers, pinned by the tests that call them. A rule that binds a class of nodes but is stated below the lowest node that holds them all is a *cascade health* finding (dimension 11), even when another node's entry points at it — raise nothing here that says the rule sits in the wrong node.

This list is the minimum. The coach may produce findings outside these dimensions when a principle violation does not fit neatly into one — always cite the principle by name.

## Voice — coach, not grader

The report's voice is load-bearing. You are coaching the user on how to get more from LID, not grading their homework. Concretely:

- **Lead with what is working.** Every review, including ones with heavy drift, opens by naming the things that are in good shape. It is the tonal anchor that lets the user hear the rest.
- **Frame drift as opportunity to tighten**, not as violation. "Consider splitting this LLD" lands better than "this LLD violates one-LLD-per-intent-component." Same information; different relationship with the user.
- **Prefer "consider," "try," "you could"** to evaluative language like *violation, failure, wrong, broken, bad, fails to*. The verb should invite the user forward, not rank them.
- **Never assign a numeric score or letter grade.** They imply false precision, invite gaming, and demoralize. The scorecard uses categorical markers (✓/⚠/✗) and dimension words, not points.
- **Be specific and concrete without being clinical.** "The `billing` LLD mixes payment processing and invoice rendering; consider splitting" is coaching. "Observation: LLD granularity violation in billing.md" is grading.
- **Assume the reader may be new to LID.** Every principle name carries a plain-English gloss inline ("*mutation, not accumulation* — docs reflect current intent; git preserves history"). Do not gate findings behind jargon the reader has not yet learned.

## Report structure

The coach produces a **single inline report**, rendered as one message, as the response to `/lid-coach`. It stays digestible because findings are a tight inventory, one line per finding; detail is reserved for the user-driven turns that follow. The first report names findings; remedies come in the follow-up turns, apart from the one offer to repair settled drift (*Offer to help*). Do not persist to disk unless the user explicitly asks.

### Report sections, in order

#### 1. Executive summary

Three elements, in order:

- **Posture line.** A short categorical tag summarizing overall health. Examples: *Healthy, with accumulation drift.* *Drifting linkage.* *Bootstrapping — arrow in place, content sparse.* Never a numeric score, letter grade, or point total.

- **Scorecard.** A short per-dimension health check — one bulleted line per dimension, visual markers so the user gets a fast read. Call it *Scorecard* in the report; that's the user-facing name. Use ✓ for strong, ⚠ for drifting, ✗ for weak. Example:

  > **Scorecard**
  > - ✓ Linkage — high discipline, dense `@spec` annotation
  > - ✓ Cascade — segments show recent within-segment updates
  > - ⚠ Mutation hygiene — accumulated history in a handful of LLDs
  > - ⚠ Configuration — the instruction file still uses the precursor naming

  Pick the 4–6 dimensions most salient for this project rather than listing every principle cluster; the scorecard is composable across runs, so users can see improvement over time.

- **Headline sentence.** Name what is working and the single most valuable next step. "What is working" comes first. Example: *"The arrow is real and well-linked across 37 components; the fastest wins are in configuration reconciliation and a light accumulation sweep."*

#### 2. Findings inventory

One line per finding: priority + a short title + the principle it cites (with gloss). **No explanations, sub-lists, or detailed paragraphs**, even for one with parts, and no prose after the list. The inventory shows what the coach noted; evidence and the why come later, if the user asks.

> **Findings (8 total · 3 high · 4 medium · 1 low)**
> - **F1 (high):** the instruction file uses precursor "design-driven-dev" naming · *modes are declared, not inferred*
> - **F2 (medium):** Superseded LLDs accumulating in `docs/intent/` · *mutation, not accumulation*
> - **F3 (medium):** HLD §5.4 carries DynamoDB schema detail · *HLD discipline*
> - **F4 (medium · settled):** the CSV importer skips the header check IMPORT-003 requires · *intent leads; code is compiled output*
> - …

**Mark drift the design docs settle** — specs, tests, or code that differ from what the design docs plainly say they should be, so the repair needs no ruling from the user — on the finding's line, as F4 is. Leave a finding unmarked when the design docs leave its repair open or it is unclear whether they settle it.

#### 3. What was audited

Files read, areas sampled, depth of sampling. **Quantitative signals belong here** — counts of `@spec` references, LLDs reviewed, arrow segments sampled, files read are useful transparency. They describe scope of inspection, not project quality.

> **What was audited**
> - Read fully: the instruction file, docs/high-level-design.md, docs/arrows/index.yaml, the design + spec files under docs/intent/
> - Enumerated: 37 LLDs, 37 spec files, 30 arrow segments
> - Arrow-path sampled: 8 segments end-to-end (HLD section → LLD → spec → test → code)
> - Linkage metric: 5,486 `@spec` references across 671 unique IDs

These numbers stay in this section. Findings do **not** turn them into grades — no "Linkage hygiene: 87/100" anywhere in the report.

#### 4. Capability-flag note

Read the core skill's `references/capability-flags.md` (sibling skill `linked-intent-dev`) and place yourself in its lookup as that file directs: by the model your harness or the user names, never by your own sense of which model you are; if nothing places you, treat every flag as applying. When a flag applies to you and its area falls within this review — e.g., noticing that a design contradicts the project's own tenets — add one line naming the review dimensions involved and asking the user to check them themselves:

> **Worth a second look:** models configured like me are known to miss designs that contradict the project's own tenets. Please check the leaf designs against your HLD tenets yourself.

Say it once, plainly. It does not qualify the rest of the report. Omit this section when no flag applies.

#### 5. Out-of-scope note

Scoped mode only — lists what was deliberately not reviewed. Omit this section entirely in Full mode.

#### 6. Offer to help

Close the report with **two distinct invitations**, so both pathways are discoverable: review follow-up and broader LID-usage help. Two sentences (or a short paragraph) rather than one — the FAQ pathway is otherwise silent.

> Want me to walk through the findings in detail, focus on a theme or priority, or work through specific items together? You can also pick a specific finding to dig into.
>
> If you have broader questions about using LID for your project — multi-repo setups, where PRDs fit, mode transitions, what to do when a segment grows too large — I can help with those too.

When findings are marked settled, open this section with one offer covering all of them — to repair them now as one change through the `linked-intent-dev` workflow, whose phase stops keep each step under the user's review — not one offer per finding, and no diffs or patches to approve:

> F4 and F7 are drift your design docs already settle. Want me to repair them together as one change through `/linked-intent-dev`?

### After the report

When the user takes up the offer to help, read `references/follow-up-turns.md`: the shapes the follow-up takes, the detailed paragraph form findings use from then on, remedies, and which command each kind of finding points to.

## Advisory posture — no edits

This skill does not edit project files. Recommendations are surfaced; the user applies them by editing directly, by running `/update-lid` for configuration changes, by invoking `/arrow-maintenance` when a structural audit would answer a specific finding faster, or by accepting the report's offer to repair settled drift as one `linked-intent-dev` change.

If the user asks you to "fix" issues found by the coach in the same prompt, explain the advisory posture, produce the report, and point them at the relevant commands for application. Do not apply fixes inside a coach invocation — silent edits would bypass user review on exactly the decisions where review matters most. When the user accepts the offer to repair settled drift, hand over to the `linked-intent-dev` workflow: the edits happen there, under its phase stops, never inside the review.
