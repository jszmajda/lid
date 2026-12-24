# Phase 2: Design

This phase settles how the component works and why, before anything is specified. It ends knowing two more things: what else in the project relies on the decisions being altered, and what the design doesn't say yet.

## Find the right design

Is there a leaf LLD for the component being changed? If several look relevant, show the candidates with what each covers, and ask which applies. If there's none, draft one from `lld-templates.md`. If there is one, check that it fits the change and update it.

## Know what it's for

Before you design something people will notice, ask yourself whom it's for, and how it could be built just as asked and still let them down. When neither the request nor the docs answer that, and an answer would change the design, make it your first question, ahead of the ones about numbers, places, and formats, because it often settles those. Ask it through a case, as `drawing-out-intent.md` § Asking about a likely gap says:

> "Suppose every reminder goes out on time, and the tool still isn't back because it broke and the borrower is embarrassed to say so. Has the reminder done its job?"

If they pass over it, write in the design that what it's for is "not yet specified". Don't write a likely purpose as though they'd said it.

## Look for a shared reason

People ask for one thing at a time, and may not have noticed that two of them come from the same reason. So before you design, set the reasons side by side. Put the reason for each decision you've read (in Lite, each one in the file), and for the request, into three or four words. Where the same words fit two of them and no tenet says it, they rest on one idea, and it will settle more than those two.

Compare reasons, not subjects. Two rules about loans may have nothing in common, while a waived first fee and a gently worded reminder may both come from not wanting to put newcomers off.

When this change bears on the idea, ask about it before you build, worded as a tenet. Name the parts it came from, and the case where keeping to it would cost the most:

> "You waive the first late fee, and reminders never say "overdue". Is that one idea? **Newcomers first.** We'd sooner lose a fee than a new member. Would you still say that about a deposit on the table saw?"

- **Ask even when the idea is plain to you** and your design already follows it. The next session will see two separate decisions, and may not.
- **If you only see it once the thing is built,** offer it in the closing report, and say what it would change.
- **If you'd be stretching to join them,** say nothing.

`phase-1-hld.md` § Tenets says how to word it and when to record it.

## Existing code

- **A component in scope that has code and no design:** write down what the code does, from `lld-templates.md` § Existing code, with what you read out of it marked `[inferred]`, except where a comment, a doc, or a commit message plainly says what was meant. Nearly all of it is unspecified, so ask only about what this change alters or relies on, and there only about choices in the first row of the workflow skill's table and behaviour that doesn't fit the rest of the system.
- **Several unspecified behaviours in a component that has a design:** ask about them in one question that lists what each one does, the most consequential first. Write the ones left for later in the component's Open Questions, and raise one again only when a change turns on it.

## Give intent the right shape

"HLD" and "LLD" are positions in a tree. The root is the HLD. Leaves are LLDs, and only leaves own specs. A component that has outgrown one doc becomes a **sub-HLD**, shaped like an HLD for the part beneath it, with child components under it. One HLD over a flat set of LLDs is the default.

When a node seems to hold more than one thing, choose its shape by what kind of things they are, not by how long the doc is:

| What it holds | Shape |
|---|---|
| A concern that spans components and has design decisions of its own (monitoring, security, a cost strategy) | A node of its own, which the others declare that they rely on. Never labels spread across nodes, or a list kept beside the tree |
| Parts of one component that share intent a parent doc should hold | A sub-HLD over child leaves |
| Separate intents with nothing to share | Sibling leaves, each with its own prefix |
| Kinds of requirement within one component (errors, performance) | One leaf, with an optional type segment in the spec IDs |

Before you promote a leaf, ask whether the parent doc would hold real intent or only a table of contents. A table of contents isn't a sub-HLD. A dependency between two nodes is no reason, by itself, to merge or rearrange them; they declare it.

## Put each decision where everything it affects can see it

- **A decision belongs at the lowest node whose subtree holds everything it affects.** If making it is itself a design choice for several siblings, it rises to their shared parent. If a sibling only reads it, shows it, or conforms to it, it stays where it's made, and the sibling declares the reliance in its own design.
- **A term is defined at the lowest node above every node that uses it.** Terms flow down the tree and never up. When a parent or a sibling needs a term that a leaf coined, move the definition up to the ancestor they share.
- **Prefer a plain phrase to a new term.** Coin one only when several nodes need exactly the same idea.
- **Raise a move that crosses a segment boundary** with the person. Don't make it silently.
- **When the change adds a node, or gives one something new to depend on,** read its ancestors for rules that bind it.
- **A rule that binds several nodes** is stated once, at the lowest node above them all, and says which ones it binds. Each of them cites it, and the ones it doesn't bind get no mention of it. Read `relies-on.md` § Rules that bind many nodes before you write one.

## Choices with real trade-offs

When the design turns on a choice that no document settles and that's the person's to make, sketch two or three options with what each would lead to, and have them choose before you draft around it. (In Lite, ask it as a question.)

**When they settle such a choice, whether you sketched the options just now or in an earlier session, decide how to record it.** If credible options were traded against more than one criterion, and other components will be designed around the result, offer once to write it up as a decision doc, with a Decisions & Alternatives row as the alternative. If not, add the row, or record nothing, without offering. Before you offer or write one, read `decision-doc-template.md` § When one earns its place and § Offering one.

## Write down why

When a cold reader of the design would wonder "why this?" and a line settles it, add a row to Decisions & Alternatives with the choice, the reason, and what was turned down. That goes for the person's choices and for yours, in a new design and in one you're updating. A choice that's obvious once it's built gets no row.

## Find what relies on the change

Once you know which decisions the change alters, search the whole project for what relies on them before you conclude that it stays inside its segment: design docs, spec files, tests, code, and other project text. Look for the changed spec IDs, the decision's names and values, those values in other forms, and callers of the code. `relies-on.md` § Finding what relies on a change says what counts as altering a decision and what the search may leave out.

At this phase's stop, **list the dependents**: every node outside the segments you set out to change that relies on an altered decision, declared or not, each with how it adjusts. A hit in the HLD or a sub-HLD counts as outside. List what you checked and found unaffected on one line per node. Then carry the change into the dependents' designs along with its own. A dependent that never declared its reliance gets its `## Relies on` entry now, even where nothing else in its design changes. Three kinds go to the person instead: a dependent that could sensibly adjust in more than one way, code that relies on something the owner never stated, and a file that no node claims (`relies-on.md` § Carrying the cascade).

What this change needs from another segment and doesn't have yet, such as a new field or something it must start to record, isn't a dependent. Ask for it by name, say why this change can't get it another way, and write nothing in that segment's docs until the person agrees (*Cascade* in the workflow skill; not in Lite). What you notice about how that segment works goes in your message, not in its docs.

## Probe the design for its own gaps

After you draft or substantially revise a design, list its "what happens when…" questions: missing states, unstated invariants, error shapes nobody described, assumptions about order. If the design doesn't say whom the component is for, or what would count as it working badly, those are gaps too. Keep to this component; how it meets others is Phase 4's work.

Give the probe to a subagent where you can, since you'll read past your own gaps. Then sort the list: write in what something already settles, and settle yourself what the person wouldn't care about (*When you'd be deciding it* in the workflow skill). Show them the rest, and say how many gaps you settled. They decide which to settle now and which to leave as Open Questions. Where there's no stop, ask about those before you write any specs.

## Check it against the tenets

Do this before you write any specs from the design, as *Holding a change to the tenets* in the workflow skill says. The reader that probes for gaps can do both.

## Show what it would do

Before the person approves a change, work an example through from start to finish, so that they can see what you've understood. Take it from the project, with the names, dates, and amounts filled in, and say what each person or part ends up with:

> "Ben borrows the saw on Friday the 6th for a week. The shed is shut on the 13th, so he brings it back on the 14th. That's a day late, and he's charged for it."

- **Work it from the design you've drafted.** If the result looks wrong, show it as it is.
- **Choose cases that would show a misunderstanding:** an ordinary one, and the one you're least sure about.
- **Go as deep as the change deserves.** One line does for a small one. Then offer another, and work any case they name.
- **Where nobody is involved,** show what goes in and what comes out.

Where this phase has no stop, put the example beside the questions you're already asking. If you have none, run the case once it's built, and give the real result in the closing report.

## Review the whole design

You've been reading for this change, so you've seen the problems near it and not the ones further off. Whenever a change alters what a design doc means, have the whole doc reviewed, against itself and against every design doc beneath it in the tree:

| What changed | What's reviewed |
|---|---|
| The HLD | The HLD, and every design doc in the project (in Scoped mode, in the scope) |
| A sub-HLD | That doc, and every design doc under it |
| A leaf | That doc |
| Anything in a Lite project | The whole of `docs/design.md` |

- **Do it when the designs are done,** with the change carried into each of them, and before you write any specs. The HLD is also reviewed against itself before Phase 1's stop, so that nobody is asked to approve one that contradicts itself.
- **Send a subagent this and nothing else,** with the full paths filled in: "Read [path]/references/design-reader.md and do what it says. The docs: [paths]." That file carries the rules every dispatch needs. Say nothing about the change, or that there was one, because the reader would look where you've already looked. Don't ask in your own words or add another task: readers asked that way listed a third as many, and didn't say so. If there are too many docs for one reader, share them out, and give every reader the changed doc. Where you can't dispatch one, follow the file yourself once your edits are done.
- **Then check every one yourself, before you reply.** Read both passages of a pair together, and judge whether they disagree. For a passage that can be read two ways, look for what settles the reading. (With more than forty, check those that touch this change, then the worst.) Show nothing you haven't checked. Where the docs settle one, repair it and show the repair. The doc that owns a decision settles it for one that only restates it, and so does a recorded reason, or something the person has ruled on since. Nothing marked `[inferred]` settles one. Bring the person the rest, worst first, whether or not this change caused them: both passages, in the project's terms, and the wording you'd suggest. Pointing out that two passages clash, without a suggestion, leaves the work to them. Say which were there before, since those can wait if the person likes. Every pair that touches the change is settled before you go on. When the list of older ones is long, settle the worst, and offer to go through the others.
- **Say what was read, and what became of everything it found:** "I had all five designs read through together. The reader found 14 disagreements: three aren't real, five I've repaired, and two are yours to settle. The other four are older and small. Shall I go through them?" Say so too when nothing was found.

An edit that leaves the meaning alone, such as a corrected typo, needs none of this.

## Before the stop

Read this list again once the review is done, just before you write to the person. By then the review has pushed the rest out of view.

- The whole design has been reviewed, as above.
- Every dependent you listed has a `## Relies on` entry for the decision, written now if it had none, and cites only spec IDs that exist.
- The reply names each node you checked and found unaffected.
- For each file no node claims, the reply gives its path and asks which node it belongs to. Whether to update it is a separate question.
- Every row in Decisions & Alternatives has its reason and names what was considered.
- A reader without this conversation could follow the design.
- The doc's own `## Relies on` entries still resolve.
- The design holds no requirement lines or status markers. Those are written in Phase 3.

**Stop for review,** unless this phase has no stop (`working-without-stops.md`). Show the example with the design. Put what the review found in a part of its own, and end by offering another example, whatever else you've offered: "Would you like to see one that's renewed, or any other case?"
