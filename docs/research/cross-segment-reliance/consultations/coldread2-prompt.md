# Zero-context cold read: a draft pull request to the LID methodology repository

You are reviewing a draft pull request with **no other context**: no conversation, no issue text beyond what the PR quotes. LID (Linked-Intent Development) is an open-source methodology for keeping intent and code coherent in agent-written codebases; its HLD (`docs/high-level-design.md`) is the root of a design tree of docs. The PR's author is an agent; the reader you are standing in for is the repository's owner, who designed LID and will review this PR later without having seen the conversation that produced it.

The repository's own rule for docs: a doc reads as if authored fresh today, from current intent alone — no narration of how it changed, no meaning that needs the conversation that produced it, no rebuttals to questions only a past discussion raised. Rationale and considered alternatives a fresh author would write are fine. LID's tenet tests: a tenet is a one-line lean whose opposite is a choice a different project could reasonably make (otherwise it's a platitude), and it must not be a triggered action ("when X, do Y"), which belongs in a requirement instead.

Below: (1) the diff, (2) the full Tenets section after the change, (3) two related Glossary entries (unchanged), (4) the PR description.

This is a SECOND pass: the author has already revised once after a cold read. Report only issues that would still stop the owner from following this cold, or that are wrong — not style preferences. Each in 1–2 sentences with a concrete fix. If nothing blocks, say so. Look for:
- anything in the HLD text or the PR description the owner could not follow cold, or that leans on the unseen conversation;
- lines that fail the fresh-author test (narration, conversation-dependent meaning, rebuttals);
- whether the new tenet passes the tenet tests, and whether it conflicts with another tenet or the glossary;
- contradictions between the new Key Design Decision and the tenets or glossary;
- wording that is idiomatic, vague, or ambiguous (LID's own prose must be plain, literal English any English reader can parse);
- anything the PR description claims that the diff does not support.
Say plainly if something is fine. Under ~400 words.

## (1) Diff
```diff
diff --git a/docs/high-level-design.md b/docs/high-level-design.md
index 160376b1c8..e096c73f2b 100644
--- a/docs/high-level-design.md
+++ b/docs/high-level-design.md
@@ -110,14 +110,15 @@ ## Tenets
 The operating principles that tie the preceding approaches to day-to-day work:
 
 - **Intent leads; code is compiled output.** Specs are the source of truth. Code may be regenerated from specs; the reverse is not supported.
-- **Docs carry current intent, written to be read cold.** A doc reads as if authored fresh today, from current intent alone — the doc tree is what travels to the next session; nothing else does.
+- **Docs carry current intent, written to be read cold.** Each doc is written from current intent alone, as if authored fresh today, without narrating how that intent changed. A reader can understand it from the doc tree alone: it may refer to other docs in the tree, never to context outside it, because the tree is all that carries over to the next session.
 - **Specs are authoritative linkage; semantic legibility is cheap linkage; both compound.** Explicit linkage (EARS, `@spec`) anchors navigation; well-chosen names and types reduce how often navigation is needed.
 - **Speak the project's language.** LID expresses intent in the user's and the codebase's own domain vocabulary, not in LID's; its internal structural terms serve the methodology's own reasoning and are translated or glossed before they reach a doc the user reads or a prompt they answer.
 - **Name for any English reader.** LID's own surface vocabulary — skill and command names, concepts, and doc prose — uses plain, literal, function-descriptive English any English reader can parse regardless of cultural background, avoiding idiom, slang, memes, and in-group jargon. (This governs LID's *own* naming; a user project's domain vocabulary is governed by *Speak the project's language*.)
 - **Tests before code.** Tests preload intent into the context window so that code conforms to specification rather than implementation accidents.
 - **Verticalize intent.** Keep intent navigable along one axis — the design tree — never a second navigation structure (an index, tag system, or registry) parallel to it.
 - **Intent attaches at the lowest node that dominates it.** A decision lives at the lowest design node whose subtree contains everything it affects.
-- **Cascade within a segment; pause across.** Downstream propagation runs free inside one node's territory and deliberate across territories — real design docs are uneven, and boundaries are where incoherence spreads.
+- **One owner per decision; dependents declare what they rely on.** Each decision is made in exactly one design node; a node that relies on it points to that node rather than restating the decision.
+- **Cascade within a segment; pause across.** Downstream propagation runs free inside one node's territory and deliberate across territories — real design docs are uneven, and boundaries are where incoherence spreads. Which territories a change reaches is found by searching the tree, never assumed from where the change starts.
 - **Minimum surface, maximum discipline.** LID's commands and conventions stay thin; the methodology may be as thick as the project requires.
 - **LID runs on the agent, not a runtime.** Deterministic work is specified in prose for the agent to perform, not shipped as tooling the project must run; helpers may accelerate but are never required.
 - **The user is always right — with warning.** A user may override a phase requirement; the skill warns about the drift risk and honors the override.
@@ -333,6 +334,17 @@ ### Harness capabilities: used when present, never required
 
 The first behavior that depends on a capability is the introduction's offer to a person joining a project, which depends on per-person memory.
 
+### Intent that reaches across components
+
+Most intent belongs to one node. Some is relied on beyond it: a log format that alerting reads, a rule every background job must follow, a value one service computes that several screens display. LID keeps all of it in the one design tree by separating the node that **owns** a decision from the nodes that **rely on** it.
+
+- **Ownership is exclusive.** Each decision is made in exactly one node, placed by the placement rule. For placement, a node that relies on a decision is not one the decision *affects*; its reliance is what the placement rule calls a downstream obligation. So a log format stays with the logging node even though alerting reads it, and alerting records what it relies on. A decision rises to a shared parent only when its substance would force the siblings' own designs to change. A rule that must hold across many nodes is still owned once: by a node of its own when it carries design decisions of its own (a log format, a privacy policy), or otherwise by the lowest common ancestor of the nodes it governs.
+- **Reliance is declared on the dependent's side.** A node that relies on another node's decision says so in its own design doc and points to the owner; it does not restate the decision. A rule that binds a class of nodes is declared once, at their lowest common ancestor, with its scope stated ("every component that runs a background job") and, when another node owns the rule's content, a pointer to that owner. A new node learns the rules that bind it by reading its ancestors, which the workflow already has the agent do, and declares any reliance particular to itself. These pointers live inside the design docs, so the design tree stays the only navigation axis.
+- **Dependents are found by searching the tree.** An owner keeps no list of the nodes that rely on it. Whether a change reaches other segments is established by searching the tree for what relies on the changed decision, never assumed from where the change starts. A hand-kept list of dependents goes stale, and a stale list is worse than none because it reads as complete.
+- **Reliance between nodes is normal factoring.** One node relying on another's decision is often what a well-drawn boundary looks like. Repeated changes that each touch the same set of nodes are the signal that a boundary needs review. The agent's advice on where boundaries go carries most weight when the HLD is drafted and when a codebase is mapped, before spec IDs exist; moving a node afterwards rewrites its IDs and every annotation that cites them.
+
+LID does not keep intent that spans nodes in a separate tree: that would be a second navigation axis, against *Verticalize intent*, and a catalogue outside the tree is reached only by readers who already know it exists. Nor does it record reliance in the arrow-maintenance index (`docs/arrows/index.yaml`): the index would become a registry parallel to the tree, kept current only by hand. The index may cache what a search of the tree finds; it never holds reliance that the design docs do not.
+
 ## Glossary
 
 Core terms, with the meaning they carry across LID documents.
```

## (2) Tenets section after the change
## Tenets

The operating principles that tie the preceding approaches to day-to-day work:

- **Intent leads; code is compiled output.** Specs are the source of truth. Code may be regenerated from specs; the reverse is not supported.
- **Docs carry current intent, written to be read cold.** Each doc is written from current intent alone, as if authored fresh today, without narrating how that intent changed. A reader can understand it from the doc tree alone: it may refer to other docs in the tree, never to context outside it, because the tree is all that carries over to the next session.
- **Specs are authoritative linkage; semantic legibility is cheap linkage; both compound.** Explicit linkage (EARS, `@spec`) anchors navigation; well-chosen names and types reduce how often navigation is needed.
- **Speak the project's language.** LID expresses intent in the user's and the codebase's own domain vocabulary, not in LID's; its internal structural terms serve the methodology's own reasoning and are translated or glossed before they reach a doc the user reads or a prompt they answer.
- **Name for any English reader.** LID's own surface vocabulary — skill and command names, concepts, and doc prose — uses plain, literal, function-descriptive English any English reader can parse regardless of cultural background, avoiding idiom, slang, memes, and in-group jargon. (This governs LID's *own* naming; a user project's domain vocabulary is governed by *Speak the project's language*.)
- **Tests before code.** Tests preload intent into the context window so that code conforms to specification rather than implementation accidents.
- **Verticalize intent.** Keep intent navigable along one axis — the design tree — never a second navigation structure (an index, tag system, or registry) parallel to it.
- **Intent attaches at the lowest node that dominates it.** A decision lives at the lowest design node whose subtree contains everything it affects.
- **One owner per decision; dependents declare what they rely on.** Each decision is made in exactly one design node; a node that relies on it points to that node rather than restating the decision.
- **Cascade within a segment; pause across.** Downstream propagation runs free inside one node's territory and deliberate across territories — real design docs are uneven, and boundaries are where incoherence spreads. Which territories a change reaches is found by searching the tree, never assumed from where the change starts.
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
- **#135:** `LID-CORE-040` makes links run from the dependent to the owner. An agent changing the owner finds no pointer outward, concludes the change stays in its segment, and stops at the boundary as the cascade rule says. In the cost-eval runs, an agent following LID kept the dependent behaviour in 4 of 9 runs, while a bare agent with no LID kept it in 7 of 9 — LID did worse, because the bare agent searched the whole tree.
- **Same family:** #107 (a new segment changes what completed segments rely on, with no code change in them), #74 (modules built separately invent their own assumptions about each other), #80 (`blockedBy` is read in one doc as a list that shrinks as dependencies finish, and in another as a fixed dependency list).

The question behind this PR was whether LID needs a distinct kind of *crosscutting* intent: a separate tree, or obligations tracked in the arrow-maintenance index.

### What the research found

- **Surveys.** 15 of your own LID projects (anonymized in everything sent outside) and about 60 public repositories with LID artifacts, about 20 of them substantial.
- **What works.** Concerns that span components did well as ordinary nodes: a leaf that owns the rule (a style leaf, a data model, a privacy node), or a sub-HLD that holds the contracts between its children. These had almost no drift notes.
- **What fails.** A shared rule restated in each leaf or spread as sub-prefix labels (drift notes such as "four copies, identical by authorship rather than by construction"), and specs that cite a neighbour's internals.
- **Obligations tracked in the overlay already exist in the wild, with a poor record.** One project tracked a monitoring concern as an inventory in its arrow doc, listing the monitoring specs that other nodes were supposed to own: 9 of the 28 listed were implemented, and one alarm went silent when another component's redesign removed the metric it read, with nothing flagging the break. A public project runs similar overlay-only entries marked OK that nothing checks. Two cases are thin evidence, but neither shows the index doing better than the tree.
- **The clearest signal.** At least nine projects invented their own notation for "this node owns X, that node uses it", each different. The convention is missing, not a tree.
- **Outside review.** Claude Fable 5.2 and GPT-6.2 Astra were each consulted twice: first with the survey results alone, then with each other's replies. In the first round, before either saw the other's reply, both rejected a separate tree and rejected the index as the place reliance is recorded. Both proposed one owner per decision, reliance declared on the dependent's side, and a search across the tree before a change is judged local. Both supported consumer-registered expectations, modelled on Pact contract tests, as a later experiment rather than core.
- **Raw material** (survey prompts and both consultants' replies) is in a local folder on your machine [path removed]. It is not published here, because parts of it describe private projects.

## What changed (Phase 1: HLD only)

| Change | Where |
|---|---|
| The read-cold tenet now states both of its purposes: no narration of how intent changed, and a doc understandable from the doc tree alone (referring to other docs in the tree is fine; context outside it is not). | `docs/high-level-design.md` § Tenets |
| New tenet: **One owner per decision; dependents declare what they rely on.** *Each decision is made in exactly one design node; a node that relies on it points to that node rather than restating the decision.* | § Tenets, after *Intent attaches at the lowest node that dominates it* |
| The cascade tenet gains one sentence: *Which territories a change reaches is found by searching the tree, never assumed from where the change starts.* This is the HLD half of the #135 fix: "pause across" has been read as "stop at the edge"; it should mean "look across, then pause". | § Tenets, *Cascade within a segment; pause across* |
| New Key Design Decision: **Intent that reaches across components**. Ownership is exclusive, with reliance counted as a downstream obligation rather than something a decision affects, so it does not pull the decision upward. Reliance is declared on the dependent's side. A rule binding a class of nodes is declared once at their lowest common ancestor, with its scope stated. Dependents are found by searching the tree, never from a list kept by the owner. Reliance between nodes is normal factoring. It also records why there is no separate tree and why the arrow-maintenance index is not the record. | § Key Design Decisions, last entry |

## Decisions for you at this stop

1. **The new tenet:** its wording, and its rank. The core design orders tenets by priority (a higher tenet wins a conflict), so placing it right after *Intent attaches at the lowest node* ranks it above the cascade tenet and everything below. Is that the rank you want?
2. **The cascade tenet's added sentence.** It makes searching across the tree part of the tenet itself rather than only workflow guidance. The alternative is to leave the tenet as it was and put the search only in the core workflow in Phase 2.
3. **Decision doc or not.** The KDD records a choice a later reader may want to reopen: why not a separate tree, or the index? It can stay as the KDD entry (as drafted) or also get a full decision doc in `docs/decisions/` laying out the options and criteria. The entry is enough if you don't expect the choice to be reopened.
4. **Level of detail in the KDD.** It is meant to carry principles only; the workflow mechanics (which phase searches, what it searches for, how the pause reports it) go to the core design in Phase 2. Flag anything that reads as mechanics.

## Planned next phases (for orientation; not drafted)

- **Phase 2 — core design and templates** (`docs/intent/linked-intent-dev/core/`, `references/lld-templates.md`, `references/hld-template.md`):
  - a design-doc section, used only where it applies, for what a node decides that other nodes rely on (what it provides, not a list of who uses it) and what the node itself relies on;
  - scoped declarations at a parent node for rules that bind a class of its descendants;
  - the two questions every change asks: *does anything outside rely on what I'm changing?* and *what outside governs what I'm building?*;
  - the search before concluding a change is local;
  - when to give structural advice;
  - `LID-CORE-030` and `LID-CORE-040` revised to match.
- **Cascades into other segments** (each pauses): folding the seven `## Cascade` sections into the new section; possibly a `lid-coach` lens for restated rules and undeclared reliance.
- **Out of scope for this PR:**
  - Pact-style expectations (a later `lid-experimental` PR);
  - making arrow-maintenance mandatory;
  - `blockedBy` semantics (#80);
  - a capability flag for this kind of judgment. Capability flags are LID's eval-backed record of judgments some models are known to miss, which the agent routes to the human (HLD Glossary). The blind scenarios below are raw material for its evals.

## Blind scenarios

Three subagents were asked to design evaluation scenarios in which an agent following LID's method faithfully still gets a cross-component change wrong. None was told the word "crosscutting", the research, or any planned fix. One had an open brief, one a list of failures observed in real projects, and one built sequences of changes over time, including a non-software project. Their scenarios are posted as a comment on this PR, with a short index.

## How it's been tested

- Phase 1 is prose. Before review, the diff and this description were given a zero-context cold read by Claude Fable 5.2 and GPT-6.2 Astra (the HLD sections and this text only, no conversation). Their findings, and what changed because of them, are in a comment on this PR.
- Packaging checks: see below.

## Packaging checks

PACKAGING_LINE

## Arrow touched

HLD only: § Tenets and § Key Design Decisions. No EARS change in this phase; no shipped plugin file changes yet, so no version raise.

## Notes for reviewers

- The new tenet and the KDD paragraph "Dependents are found from the change, not from a list" set up the Phase 2 change to the cascade rule. Today "pause across" reads as "stop at the edge"; the intent is "look across, then pause".
- Your local working copy [path removed] is untouched (its `site/package.json` change stays where it was). This PR's work lives in a separate jj workspace [path removed].

🤖 Generated with [Claude Code](https://claude.com/claude-code)
