# Coach follow-up turns

Read after the coach's report, when the user answers one of its questions, rules on an `[inferred]` decision, or takes up the offer to help. The review's advisory posture still holds: edit nothing in the project.

## When the user answers a question about intent

Say back in a sentence what you understood. Then word the answer with them, in the project's own terms, and say where in the design it belongs: a purpose, a limit, or a promise in the prose of the component it concerns, or of the HLD when it is about the whole project; a lean across many choices in a tenet, which you word as one (a single line, whose opposite another project could reasonably choose) and say back, since their own words are seldom one yet, and which goes in once they agree to it; a definite behavior in a spec.

Once they've answered what they want to, offer once to carry the answers into the design as one change through the `linked-intent-dev` workflow, with any rulings on `[inferred]` decisions, and with whatever they change in the specs, tests, and code. An answer left in this chat is lost to the next session. If they don't know the answer, ask who would. If they pass over a question, leave it: silence confirms nothing, and the gap stays open.

## When the user rules on `[inferred]` decisions

Show each decision or spec they want to rule on with the other reasonable choice beside it, so that their answer settles it. When they have confirmed or refuted what they want to, offer once to carry their rulings out as one change through the `linked-intent-dev` workflow, which removes the markers, revises what they refuted, and writes the tests those specs owe. Don't remove a marker yourself. A request to confirm a whole component goes to that workflow too, which has its own steps for it.

## What the follow-up can be

- **Walk through findings,** all of them or a subset. Render detailed finding paragraphs (the form below) for what they asked for. **Don't re-render the inventory, audit content, or executive summary.**
- **Focus on a theme or priority.** Render only that subset.
- **Working session on a specific finding.** Discuss, refine, or plan a fix for that finding, without re-rendering the report.
- **Skip detail, jump to action.** Give concrete next steps for the highest-impact findings without restating each.

When the user picks no direction, walk through the findings in priority order.

## Detailed finding paragraph form

Each finding is **one paragraph**, not a sub-bullet form, in high → medium → low order by default. The paragraph weaves four elements together:

- The **observation**: concrete, naming files or lines where useful, with short evidence inline where the reader needs it to see the pattern. A finding may cite a count when the count is the observation itself ("the spec file has 3 IDs in the legacy 1000-block alongside semantic-naming IDs"), but never as a grade.
- The **LID principle** it relates to, cited by name with a plain-English gloss appended inline.
- **Why this matters**: a sentence or two on what follows from leaving the drift in place, or what fixing it brings. Draw on the principle's *why it matters* in `SKILL.md`, grounded in *this* user's project: what gets harder, what compounds, what gets more reliable. A finding that says what to do but not why it matters is a grader's move.
- A closing **recommended action**: concrete, naming the file and the move, or the command (*Recommended-action targets* below). Never a general verdict ("your LLDs could be better").

> **F2 — Medium. Two superseded LLDs are still living in `docs/intent/` beside the current ones.** `reminders/paper-notices-design.md` describes itself as replaced by the email reminders, and `old/loans-by-phone-design.md` sits in an `old/` folder. Under *docs carry current intent* — docs say what is true today, and git keeps the history — these are leftovers. While they stay, every future session has to work out which design is live before it can reason about reminders or loans, and that gets harder as more sessions touch the same components. Removing them makes the live designs the obvious ones to read. Try deleting both; run `git log` on each first if you'd like to confirm that nothing in them is still needed.

Use bullet lists within a finding only for genuinely parallel items ("the following four files…"), not as its backbone.

## Remedies for decision capture and tenet conflicts

A finding's remedy is given here, when the user asks about it, not in the first report.

- **Under-captured decision.** Recommend the smallest capture that settles the question, usually a fuller Decisions row naming the rejected alternative and the accepted cost. A healthy project has few decision docs. Reserve recommending one for a choice that warrants a debate on the record: researched options weighed against criteria, at a resolution a future reader could re-run, where the memory of that deep work shapes the intent of the rest of the system. A debate having happened is not the test; a table row can come out of a long argument. When other design nodes restate or rely on the decision's reasoning (they repeat its numbers, or size and schedule themselves around it), say that a decision doc is an option if the team wants the full option space on record. Name it as an option, not a recommendation over the row; the doc itself is written in the core workflow, where its options can be argued with the user, not drafted by the coach from the landed docs. Reliance never makes a decision worth flagging; it only makes the doc worth naming once a decision is flagged.
- **Tenet or goal conflict.** Offer the remedies as the user's choice, without picking one: change the design, record the exception (a Decisions row naming the tenet or goal traded against, and why), or revise the tenet. When you also reported a decision-capture finding on the same choice, one row can close both, as long as it names the rejected alternative and the accepted cost too. Say so, and word that row for the user beside the other options: "Late fees | None | A fee after two weeks, rejected: members stop coming back. Accepted cost: popular tools stay out longer, against *Every tool gets its turn*." The user may still choose a different remedy for the tenet.

## Remedies for reliance and rule-placement findings

These follow the core workflow's rules for decisions other nodes rely on.

- **Restated decision.** The relying node cites instead of restating: its spec cites the owner's spec ID (or heading where there is no ID), and its `## Relies on` entry points to the decision and says in one line what the node does with it.
- **Undeclared reliance.** Add the `## Relies on` entry, pointing to the decision's heading and the owner's spec IDs, with a pinning test where a test could reach it.
- **Reliance on the owner's internals.** Offer the user two remedies to choose between: the owner states what the node needs as a decision, which the entry then points to, or the node stops depending on it.
- **Entry that no longer resolves.** Repair the pointer to where the decision now lives rather than dropping the entry, since the reliance may still be real; move it to the node's References section where the decision now reaches the node from an ancestor; bring it to the user when the decision no longer exists anywhere. Remove an entry only when the node no longer relies on the decision.
- **Missing or copied pin.** Add a test in the relying node's own segment, annotated with that node's spec, that drives the owner through what it states and takes from it both the expected outcome and any test data whose size or shape the decision governs; name the test in the entry. Rewrite a test that copies the decision's current value the same way. Where no test can reach the reliance, the entry says it is unpinned instead.
- **Rule that binds a class of nodes, stated too low.** State it once, at the lowest node whose subtree holds every node it binds (their nearest common ancestor, which is the HLD when they sit under different top-level nodes), saying in the project's own words which nodes it binds; don't copy it into each node, keep it in a separate list of shared rules, or move it to a node that does not hold them all, such as the node that owns the rule's content. When another node owns the rule's content and is not an ancestor of every node bound, the node that now states the rule keeps a `## Relies on` entry pointing to that owner, so the link moves with the rule.

## Recommended-action targets

- **Configuration** (directives, the `## LID` block, scope, missing design files, a change of mode): **`/update-lid`**. The same command sets LID up and reconciles a project that already has it. Never reconcile configuration yourself.
- **Fresh project, with a code change in mind**: **`/linked-intent-dev`**, with a description of what the user wants to build. Its first phase sets LID up as a sub-step and then walks the change forward.
- **Structural** (orphans, reverse orphans, drift between adjacent levels): **`/arrow-maintenance`**, which enumerates precisely the pattern you noticed.
- **Drift the design docs settle**: the one `linked-intent-dev` change the report offered, covering all of them. When walking through one, point back to that offer rather than proposing a separate fix or showing a diff.
- **Arrow shape that departs from the canonical one**: ask whether the user chose it. Weigh with them what it gives the project and which of the arrow's checks it loses, and have a deliberate one written down in the HLD.
