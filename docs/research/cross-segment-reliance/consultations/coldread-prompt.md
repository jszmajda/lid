# Zero-context cold read: a draft pull request to the LID methodology repository

You are reviewing a draft pull request with **no other context**: no conversation, no issue text beyond what the PR quotes. LID (Linked-Intent Development) is an open-source methodology for keeping intent and code coherent in agent-written codebases; its HLD (`docs/high-level-design.md`) is the root of a design tree of docs. The PR's author is an agent; the reader you are standing in for is the repository's owner, who designed LID and will review this PR later without having seen the conversation that produced it.

The repository's own rule for docs: a doc reads as if authored fresh today, from current intent alone — no narration of how it changed, no meaning that needs the conversation that produced it, no rebuttals to questions only a past discussion raised. Rationale and considered alternatives a fresh author would write are fine. LID's tenet tests: a tenet is a one-line lean whose opposite is a choice a different project could reasonably make (otherwise it's a platitude), and it must not be a triggered action ("when X, do Y"), which belongs in a requirement instead.

Below: (1) the diff, (2) the full Tenets section after the change, (3) two related Glossary entries (unchanged), (4) the PR description.

Report findings ranked by importance, each in 1–3 sentences with a concrete suggested fix. Look for:
- anything in the HLD text or the PR description the owner could not follow cold, or that leans on the unseen conversation;
- lines that fail the fresh-author test (narration, conversation-dependent meaning, rebuttals);
- whether the new tenet passes the tenet tests, and whether it conflicts with another tenet or the glossary;
- contradictions between the new Key Design Decision and the tenets or glossary;
- wording that is idiomatic, vague, or ambiguous (LID's own prose must be plain, literal English any English reader can parse);
- anything the PR description claims that the diff does not support.
Say plainly if something is fine. Under ~800 words.

## (1) Diff
```diff
diff --git a/docs/high-level-design.md b/docs/high-level-design.md
index 160376b1c8..be831307c9 100644
--- a/docs/high-level-design.md
+++ b/docs/high-level-design.md
@@ -110,13 +110,14 @@ ## Tenets
 The operating principles that tie the preceding approaches to day-to-day work:
 
 - **Intent leads; code is compiled output.** Specs are the source of truth. Code may be regenerated from specs; the reverse is not supported.
-- **Docs carry current intent, written to be read cold.** A doc reads as if authored fresh today, from current intent alone — the doc tree is what travels to the next session; nothing else does.
+- **Docs carry current intent, written to be read cold.** A doc reads as if authored fresh today, from current intent alone, with no account of how the intent changed. It makes sense to a reader who holds only the doc tree: it may lean on other docs in the tree, never on context the tree does not hold. The doc tree is what travels to the next session; nothing else does.
 - **Specs are authoritative linkage; semantic legibility is cheap linkage; both compound.** Explicit linkage (EARS, `@spec`) anchors navigation; well-chosen names and types reduce how often navigation is needed.
 - **Speak the project's language.** LID expresses intent in the user's and the codebase's own domain vocabulary, not in LID's; its internal structural terms serve the methodology's own reasoning and are translated or glossed before they reach a doc the user reads or a prompt they answer.
 - **Name for any English reader.** LID's own surface vocabulary — skill and command names, concepts, and doc prose — uses plain, literal, function-descriptive English any English reader can parse regardless of cultural background, avoiding idiom, slang, memes, and in-group jargon. (This governs LID's *own* naming; a user project's domain vocabulary is governed by *Speak the project's language*.)
 - **Tests before code.** Tests preload intent into the context window so that code conforms to specification rather than implementation accidents.
 - **Verticalize intent.** Keep intent navigable along one axis — the design tree — never a second navigation structure (an index, tag system, or registry) parallel to it.
 - **Intent attaches at the lowest node that dominates it.** A decision lives at the lowest design node whose subtree contains everything it affects.
+- **One owner per decision; dependents declare what they rely on.** Each decision is made in exactly one design node. A node that depends on it points to the owner rather than restating the decision, and a dependency between nodes is not, by itself, a reason to restructure the tree.
 - **Cascade within a segment; pause across.** Downstream propagation runs free inside one node's territory and deliberate across territories — real design docs are uneven, and boundaries are where incoherence spreads.
 - **Minimum surface, maximum discipline.** LID's commands and conventions stay thin; the methodology may be as thick as the project requires.
 - **LID runs on the agent, not a runtime.** Deterministic work is specified in prose for the agent to perform, not shipped as tooling the project must run; helpers may accelerate but are never required.
@@ -333,6 +334,17 @@ ### Harness capabilities: used when present, never required
 
 The first behavior that depends on a capability is the introduction's offer to a person joining a project, which depends on per-person memory.
 
+### Intent that reaches across components
+
+Most intent belongs to one component. Some reaches further: a log format that alerting reads, a rule every background job must follow, a value one service computes that several screens display. LID keeps all of it in the one design tree by separating who **owns** a decision from who **relies on** it.
+
+- **Ownership is exclusive.** Each decision is made in exactly one node, placed by the placement rule. A rule that must hold across many components is still owned once: by a node of its own when it carries design decisions of its own (a log format, a privacy policy), or by the parent of the components it governs when it is a constraint with nothing further to design.
+- **Reliance is declared on the dependent's side.** A node that relies on another node's decision says so in its own design doc and points to the owner; it does not restate the decision. A rule that binds every child of a node is declared once, in that node, with a pointer to the rule's owner. A new component therefore finds every rule that binds it by reading its ancestors, which it already does.
+- **Dependents are found from the change, not from a list.** An owner keeps no list of the nodes that rely on it. When a change alters what an owner decides, the agent looks across the tree for anything that relies on it, and does so before it concludes the change stays inside its segment; the pause at the boundary then shows the human what was found and where the agent looked. A hand-kept list of dependents goes stale, and a stale list is worse than none, because it reads as complete.
+- **Reach is not a defect.** One component relying on another's decision is often what good factoring looks like. What signals a poorly drawn boundary is a run of changes that each touch the same set of components. Advice on where boundaries go matters most when the HLD is drafted and when a codebase is mapped, before IDs exist; moving a node afterwards rewrites its IDs and every annotation that cites them.
+
+Two alternatives were set aside. A separate tree for intent that spans components would be a second navigation axis, against *Verticalize intent*, and would attract whatever is hard to place; catalogues kept outside the tree tend to collect few links from the intent that depends on them. Recording reliance in the arrow-maintenance index would make the overlay a registry parallel to the tree, held current only by hand. The overlay may cache what a search of the tree finds; it never holds reliance that the tree does not.
+
 ## Glossary
 
 Core terms, with the meaning they carry across LID documents.
```

## (2) Tenets section after the change
## Tenets

The operating principles that tie the preceding approaches to day-to-day work:

- **Intent leads; code is compiled output.** Specs are the source of truth. Code may be regenerated from specs; the reverse is not supported.
- **Docs carry current intent, written to be read cold.** A doc reads as if authored fresh today, from current intent alone, with no account of how the intent changed. It makes sense to a reader who holds only the doc tree: it may lean on other docs in the tree, never on context the tree does not hold. The doc tree is what travels to the next session; nothing else does.
- **Specs are authoritative linkage; semantic legibility is cheap linkage; both compound.** Explicit linkage (EARS, `@spec`) anchors navigation; well-chosen names and types reduce how often navigation is needed.
- **Speak the project's language.** LID expresses intent in the user's and the codebase's own domain vocabulary, not in LID's; its internal structural terms serve the methodology's own reasoning and are translated or glossed before they reach a doc the user reads or a prompt they answer.
- **Name for any English reader.** LID's own surface vocabulary — skill and command names, concepts, and doc prose — uses plain, literal, function-descriptive English any English reader can parse regardless of cultural background, avoiding idiom, slang, memes, and in-group jargon. (This governs LID's *own* naming; a user project's domain vocabulary is governed by *Speak the project's language*.)
- **Tests before code.** Tests preload intent into the context window so that code conforms to specification rather than implementation accidents.
- **Verticalize intent.** Keep intent navigable along one axis — the design tree — never a second navigation structure (an index, tag system, or registry) parallel to it.
- **Intent attaches at the lowest node that dominates it.** A decision lives at the lowest design node whose subtree contains everything it affects.
- **One owner per decision; dependents declare what they rely on.** Each decision is made in exactly one design node. A node that depends on it points to the owner rather than restating the decision, and a dependency between nodes is not, by itself, a reason to restructure the tree.
- **Cascade within a segment; pause across.** Downstream propagation runs free inside one node's territory and deliberate across territories — real design docs are uneven, and boundaries are where incoherence spreads.
- **Minimum surface, maximum discipline.** LID's commands and conventions stay thin; the methodology may be as thick as the project requires.
- **LID runs on the agent, not a runtime.** Deterministic work is specified in prose for the agent to perform, not shipped as tooling the project must run; helpers may accelerate but are never required.
- **The user is always right — with warning.** A user may override a phase requirement; the skill warns about the drift risk and honors the override.
- **Every phase is inspected — by the human, or an inspector the human has authorized.** Alignment with intent is verified, never assumed; what varies is the instrument, not whether inspection happens.
- **Design for the pair, not the model.** Where a judgment depends on the model's capability, bring it to the human rather than rewording LID to coax the model through it.
- **Lean toward the human's attention.** When it is unclear whether a judgment needs the human, bring it to them: asking a user to look twice costs less than letting them trust a check the model has not earned.
- **Friendly over exacting when introducing LID.** When introducing LID, the agent talks like a colleague showing someone how they work, and natural conversation wins over exact rules.
- **Introduce LID fast.** When introducing LID to a newcomer, fewer turns and fewer tokens win over fitting the explanation to their own project.


## (3) Glossary entries (unchanged)
- **Arrow segment** — the territory owned by one *leaf* LLD: the LLD itself and the specs, tests, and code that cite its EARS IDs. (Intermediate design nodes group segments; they do not own one.) When the docs say "within-arrow" or "within an arrow" they usually mean within a segment.
- **Arrow boundary** — the edge between two arrow segments. Defined operationally by the EARS ID's leaf prefix: two specs whose IDs resolve to different leaf segments belong to different segments. Cascade pauses at a boundary.
- **Cascade** — propagating a change downstream through the arrow (e.g., an LLD change → spec updates → test updates → code updates) within the same session so adjacent levels stay coherent.
- **Placement rule** — intent attaches at the lowest design node whose subtree contains everything it affects; substance that would force a sibling node to change rises to their shared parent, while a mere downstream obligation stays put and cascades a note to the sibling. Terms follow the same rule: a term is defined at the lowest node that dominates every node that uses it, so vocabulary flows down the arrow as intent does, never up. A term first coined in a leaf that a parent or sibling comes to need moves up to their shared ancestor, which for a term the whole project uses is the project's HLD.

## (4) PR description
> **Draft — paused at Phase 1 (HLD) for your review.** Nothing past the HLD is drafted. Each later phase lands here as its own commit and pauses for review the same way.

## Why

Two issues share one root cause: LID has no settled way to record or find intent that reaches from one component into another.

- **#81:** `LID-CORE-030` tells agents to "note the sibling obligation as a cascade", but no design-doc section is its home. Seven docs in this repository invented a `## Cascade` section; the others record such obligations inconsistently or not at all.
- **#135:** `LID-CORE-040` makes links run from the dependent to the owner. An agent changing the owner finds no pointer outward, concludes the change stays in its segment, and stops at the boundary as the cascade rule says. In the cost-eval runs, LID kept the dependent behaviour in 4 of 9 forks and a bare agent in 7 of 9.
- **Same family:** #107 (a new segment changes what completed segments rely on, with no code change in them), #74 (modules built separately invent their own assumptions about each other), #80 (`blockedBy` has two readings).

The question behind this PR was whether LID needs a distinct kind of *crosscutting* intent: a separate tree, or obligations tracked in the arrow-maintenance index.

### What the research found

- **Surveys.** 15 of your own LID projects (anonymized in everything sent outside) and about 60 public repositories with LID artifacts, about 20 of them substantial.
- **What works.** Concerns that span components did well as ordinary nodes: a leaf that owns the rule (a style leaf, a data model, a privacy node), or a sub-HLD that holds the contracts between its children. These had almost no drift notes.
- **What fails.** A shared rule restated in each leaf or spread as sub-prefix labels (drift notes such as "four copies, identical by authorship rather than by construction"), and specs that cite a neighbour's internals.
- **Obligations tracked in the overlay already exist in the wild, with a poor record.** One project's inventory had 9 of 28 specs implemented, and one alarm went silent when another component's redesign removed the metric it read.
- **The clearest signal.** At least nine projects invented their own notation for "this node owns X, that node uses it", each different. The convention is missing, not a tree.
- **Outside review.** Claude Fable 5.2 and GPT-6.2 Astra were each consulted twice, with the survey results and each other's replies. Independently, both rejected a separate tree and rejected the index as the place reliance is recorded. Both proposed one owner per decision, reliance declared on the dependent's side, and a search across the tree before a change is judged local. Both supported consumer-registered expectations, modelled on Pact contract tests, as a later experiment rather than core.
- **Raw material** (survey prompts and both consultants' replies) is in a local folder on your machine [path removed]. It is not published here, because parts of it describe private projects.

## What changed (Phase 1: HLD only)

| Change | Where |
|---|---|
| The read-cold tenet now states both of its purposes: no account of how intent changed, and sufficient context for a reader who holds only the doc tree (leaning on other docs in the tree is fine). | `docs/high-level-design.md` § Tenets |
| New tenet: **One owner per decision; dependents declare what they rely on.** | § Tenets, after *Intent attaches at the lowest node that dominates it* |
| New Key Design Decision: **Intent that reaches across components** — ownership is exclusive; reliance is declared on the dependent's side; rules binding every child are declared once at the parent; dependents are found by searching from the change, not from a list; reach is not a defect. It records the two alternatives set aside. | § Key Design Decisions, last entry |

## Decisions for you at this stop

1. **The new tenet:** its wording, and its place in the priority order, which is set by its position in the list.
2. **Decision doc or not.** The Key Design Decision records a choice a later reader may want to reopen: why not a separate tree, or the index? It can stay as the KDD entry (as drafted) or also get a full decision doc in `docs/decisions/` laying out the options and criteria. Either is fine; the entry is enough if you don't expect the choice to be reopened.
3. **Anything in the KDD you'd move down to core.** The workflow mechanics (which phase searches, what it searches for, how the pause reports it) are meant for the core LLD in Phase 2; the KDD keeps only the principles.

## Planned next phases (for orientation; not drafted)

- **Phase 2 — core design and templates** (`docs/intent/linked-intent-dev/core/`, `references/lld-templates.md`, `references/hld-template.md`):
  - a conditional design-doc section for what a node provides to others and what it relies on;
  - "every child must…" declarations at parent nodes;
  - the two questions every change asks: *does anything outside rely on what I'm changing?* and *what outside governs what I'm building?*;
  - the search before concluding a change is local;
  - when to give structural advice;
  - `LID-CORE-030` and `LID-CORE-040` revised to match.
- **Cascades into other segments** (each pauses): folding the seven `## Cascade` sections into the new section; possibly a `lid-coach` lens for restated rules and undeclared reliance.
- **Out of scope for this PR:**
  - Pact-style expectations (a later `lid-experimental` PR);
  - making arrow-maintenance mandatory;
  - `blockedBy` semantics (#80);
  - the capability flag and its evals. The blind scenarios below are raw material for those.

## Blind scenarios

Three subagents were asked to design evaluation scenarios in which an agent following LID's method faithfully still gets a cross-component change wrong. None was told the word "crosscutting", the research, or any planned fix. One had an open brief, one a list of failures observed in real projects, and one built sequences of changes over time, including a non-software project. Their scenarios are posted as a comment below, with a short index.

## How it's been tested

- Phase 1 is prose. Before review, the diff and this description were given a zero-context cold read by Claude Fable 5.2 and GPT-6.2 Astra (the HLD sections and this text only, no conversation). Their findings, and what changed because of them, are in a comment below.
- Packaging checks: see below.

## Packaging checks

PACKAGING_LINE

## Arrow touched

HLD only: § Tenets and § Key Design Decisions. No EARS change in this phase; no shipped plugin file changes yet, so no version raise.

## Notes for reviewers

- The new tenet and the KDD paragraph "Dependents are found from the change, not from a list" set up the Phase 2 change to the cascade rule. Today "pause across" reads as "stop at the edge"; the intent is "look across, then pause".
- Your local working copy [path removed] is untouched (its `site/package.json` change stays where it was). This PR's work lives in a separate jj workspace [path removed].

🤖 Generated with [Claude Code](https://claude.com/claude-code)
