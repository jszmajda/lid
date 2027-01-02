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
- **In Lite mode** the whole design is one file, so a component cites the spec ID of the decision it relies on where it relies on it, and has no `## Relies on` section. Everything else on this page applies to that citation as it does to an entry: the test that pins the reliance names the decision, and where no test can reach it, "(unpinned)" follows the citation.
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

- **Non-leaf docs count as outside.** A hit in the HLD or a sub-HLD counts as outside the change's segments. A change that starts in such a doc goes through each leaf beneath it (*Cascade* in the workflow skill).
- **Checked and unaffected.** List the hits you checked and found unaffected (a screen that shows a value whose meaning the change leaves alone) as checked, in one line per node, however many hits that node holds.
- **Phase 4 checks the list.** The edge audit checks each listed adjustment against the drafted specs, and brings to the user any dependent whose adjustment is unclear.
- **The list grows when the change does.** When a later phase alters a decision the list did not cover (a code edit in Phase 6 that changes a format, say), or a dependent's adjustment alters a decision a further node relies on, search again, extend the list, and show the extension at that phase's stop before going on.

## Carrying the cascade

Most dependents need no ruling. Carry the change through each listed dependent's design doc, specs, tests, and code at the same phases as the change's own levels, so that each stop shows the dependents' edits at that level, without asking the user whether to propagate it. Declare reliance you found undeclared, and pin it where pinning applies. A dependent left out of step breaks the tree, so asking whether to carry the change only invites leaving the dependent behind.

Three kinds go to the user. Ask about the first as soon as you find it, and bring the other two at that phase's stop. Where there's no stop, the other two go with another question or in the closing report, since the change can be built without them.

- **How a dependent should adjust is unclear.** The change splits a meaning the dependent relied on, so that two things it treated as one now differ, or the new decision leaves it more than one sensible way to follow. This is a spec fork: bring how the dependent adjusts to the user, and do not adjust that dependent's specs, tests, or code until they rule. Declaring its reliance is not an adjustment.
- **Reliance on something the owner never stated.** Code that relies on a decision the change alters, or whose reliance you are declaring, depends on something the owning node never stated. Bring it to the user with two remedies to choose between: the owner states it as a decision, or the dependent stops depending on it.
- **A file no node claims** (unannotated code, configuration) relies on a decision the change alters. Show the user its location and ask which node it belongs to.

A change that would push a new decision, term, or obligation into another segment's own intent is not a dependent keeping in step: it pauses for the user before that segment's docs are touched, except in Lite mode (*Cascade* in the workflow skill).

The change is complete when every listed dependent has been adjusted, or the user has ruled on how it adjusts, and the whole project's tests pass, not only the changed segment's: a test that pins reliance sits in the dependent's segment, where a run scoped to the change never reaches it. A user who wants to stop short is overriding a phase requirement: warn, then honour it.

## Advice on boundaries

Dividing a design into nodes produces nodes that rely on each other. A dependency between nodes is, on its own, no reason to merge or restructure them. The signal that a boundary needs review is repeated co-change of a pair of segments.

**When to check.** Except in Lite mode, when completing a change that touched two or three segments, check each pair of them for repeated co-change: of the five most recent changes that touched either segment of the pair, at least three touched both.

**How to count.** Work the count out from version-control history and the spec prefixes.

- A change is a merged pull request where the project merges through them, and a commit otherwise. The change being completed counts as the newest.
- A change touches a segment when it alters the segment's design doc or spec file, or a file carrying one of its `@spec` annotations. A change whose only edit to a segment is a `## Relies on` entry in its design doc does not touch that segment.
- A change that touches two or three segments counts for each pair among them. Leave out a change that touches four or more (a release, a restructuring, a sweeping rename) as if it were not a change: it says nothing about any one boundary.

Skip the check when the project has no version control, or when fewer than five changes, counted together, have touched the pair's two segments since either segment's boundary last moved. A move from Lite to Full moves every boundary.

**When the signal fires,** raise it once in the change, with:

- the changes, as evidence;
- a concrete alternative boundary;
- the cost of moving to it: the spec IDs and annotations rewritten.

Offer three choices:

- **Restructure now,** as part of this change. The restructuring walks the arrow like any change, with lifecycle events handed to arrow-maintenance.
- **Keep the boundary.** Record the choice, the alternative, and the user's reason as a row in the Decisions & Alternatives table of the lowest node that dominates both segments. When the user gives no reason, suggest one, and record it only if they agree.
- **Defer it to an arrow-maintenance run.** The change completes as it is, and an audit takes the signal up later if the pair still meets it then; no record of the deferral is kept.

When one change flags several pairs, raise them in one prompt, each pair with its own evidence, alternative, cost, and three choices. After the user rules on a pair, do not raise it again until three further changes have each touched both segments. When the signal fires in a project that does not use the arrow-maintenance overlay, mention once per session that the overlay's audits track signals like this over time, so a deferred restructuring is taken up again while its pair still meets the signal.
