<!-- GENERATED FILE — do not edit here.
     Assembled from the linked-intent-dev plugin (version 1.6.0) at release.
     Changes belong upstream (in the plugin) or in this project's instruction file.
     Re-sync via /update-lid where available; otherwise see LID's setup guide,
     https://github.com/jszmajda/lid/blob/main/docs/setup.md -->

# LID Workflow (vendored)

The full linked-intent-development workflow, vendored for agent harnesses without a plugin system. Read this before making code changes in this project. The reference material this workflow cites (`references/...` paths) is appended as sections at the end of this document — the content is here, not in a references directory. Mentions of the `update-lid` skill, `/arrow-maintenance`, and `/lid-coach` name LID plugin skills a harness without a plugin system does not have; this project is already set up, so treat them as pointers to the LID repository rather than steps to run.

---

# Linked-Intent Development

Most of what a project is meant to be is in people's heads. Code can't say what it's for or what was ruled out, and people leave out what seems too obvious to mention. LID captures that intent, keeps it true as the project changes, and sees that what's built realizes it accurately and completely. So every change has two jobs: draw out what the person means, and carry it down through design, specs, tests, and code until all agree.

*The person* is whoever you're working with.

## How a change runs

The **arrow** is the chain a change walks: high-level design (HLD) → low-level design (LLD) → specs in EARS → tests → code. The designs form a tree: the HLD is its root, and each component's LLD is a leaf that owns specs. One leaf, with its specs and the tests and code tagged with them, is a **segment**.

Work through these phases in order, and read each one's file as you enter it, however small the change.

| Phase | What it settles | Instructions |
|---|---|---|
| 1. HLD check | What the project is for, and whether this change alters the project as a whole. Sets LID up where it isn't yet | `references/phase-1-hld.md` |
| 2. Design | How the component works, and what else relies on the decisions this change alters | `references/phase-2-design.md` |
| 3. Specs | What the system must do, one behaviour to a line | `references/phase-3-specs.md` |
| 4. Edge audit | Where the design and specs, taken together, could still be built as something the person didn't mean | `references/phase-4-edge-audit.md` |
| 5. Tests | Tests that fail, written before the code that will pass them | `references/phase-5-tests.md` |
| 6. Code | The code, the checks that finish a change, and the closing report | `references/phase-6-code.md` |

**Stop at the end of each phase.** Present in full what the phase produced, or an authorized inspector's findings, checked and sorted, take numbered feedback, asking how far the reasons for it go (*How to ask*), and go on only when the person explicitly approves. Leave a stop out only with the person's authority: the project is in Lite mode, they've said they don't want review stops, they've overridden this one after your warning, or they've declared an experiment that changes the stops. Wherever a phase has no stop, follow `references/working-without-stops.md`, unless the experiment says otherwise.

**Check that the arrow agrees before you start or resume building.** For the segment you're about to touch: do the specs trace to the current LLD, and the tests to the current specs? Does the LLD still fit the HLD? Does each `## Relies on` entry still point to a heading and spec IDs its owner has (for a grouping node, its descendants')? If not, fix the docs first, as *Cascade* says.

**Write docs as their fresh author.** Every HLD, LLD, and spec reads as if written today by someone who knows only the current intent and nothing of this conversation. Three things fail: telling how the intent changed, meaning that only this conversation explains, and answers to questions that came up only here. Reasons and constraints stay. Rejected alternatives go in the Decisions & Alternatives table. Use the project's own words, not LID's.

## Modes

The project's instruction file (`AGENTS.md`, or `CLAUDE.md` where there is no `AGENTS.md`) declares the mode in the `- Mode:` bullet of its `## LID` block. Nothing else does, not even a `docs/design.md`.

- **Full**: the whole project. Any prompt that could change its code or specs is in scope.
- **Lite**: the whole project, with its design in one file, `docs/design.md`, and no review stops. Read `references/lite-mode.md` before you start.
- **Scoped**: part of a larger project. A `## LID Scope` section lists gitignore-style patterns to include, and may list some to exclude; exclude wins. The workflow applies only when a path the prompt touches is in scope. When a prompt names no paths, apply it, and ask if you can't tell. If the section is missing or empty, everything is in scope; suggest `/update-lid` in one line.

Case doesn't matter. If there's no such block or bullet, or it names no mode you know, read `references/phase-1-hld.md` § No mode recorded first.

## Drawing out intent

### When nobody has said it

Signs of a gap in the intent, to notice in what you're already reading, not to search for:

- a design that says how something works, but not whom it's for or what a good result would be;
- an outcome the docs name that nothing beneath it would bring about;
- a correction whose reason could apply elsewhere too;
- something built exactly to its specs that the person then rejects.

Where the answer would change the design you're working on, ask about one concrete case in the project's own terms: "Suppose overdue returns fall by half, but some families stop borrowing. Is the late fee a success?" Don't ask for goals, tenets, or requirements by name. Otherwise, or if they pass over it, leave the gap showing in the docs. Never fill it with a likely answer as though it were theirs.

**Before you design a change or ask about it, open `references/phase-2-design.md` and set the reasons side by side:** the one behind each decision you've read, and the request's. Where the same words fit two of them, no tenet says it, and the change bears on it, ask about it with your first questions, worded as a tenet: "You waive the first late fee, and reminders never say "overdue". Is that one idea? **Newcomers first.** Would you still say that about a deposit on the table saw?"

Read `references/drawing-out-intent.md` when you're about to ask about a gap; when the person corrects you, says which way they lean, contradicts the docs, confirms your choices, or shows what they want brought to them; and when something built to its specs turns out to be wrong.

### When you'd be deciding it

**Go fast on what's settled; ask about what isn't.** What settles a choice is something the person said that answers it, a design line from before this change that isn't `[inferred]`, or a tenet that decides it. Your reading of what they'd want doesn't, nor does a reply about something else or a line you've just drafted. If something settles it, build without asking. If nothing does, sort it, however plain the answer seems. Do the same with what happens to anyone the change affects and the request doesn't mention.

| The choice | What you do |
|---|---|
| There's more than one reasonable way to go, and either the person would care which, or a wrong guess would be hard to undo | Ask when it comes up, and give the other reasonable choice. If they leave it to you, record it as a Decisions & Alternatives row with `[inferred]` in the Rationale column, and end each spec that states it with `[inferred]` |
| The person wouldn't care and a wrong guess is easy to undo, but another component has to match it: a log's format, a list's order, times in UTC | Decide, and write it in the design of the node that owns it. No question unless it gives another segment something new (*Cascade*) |
| None of these | Decide |

The question is whether they'd care if they were told, not whether they'd notice. **When you're unsure of either half of the first row, treat the choice as theirs and ask.** If you only doubt whether another component has to match it, write the choice down.

A choice matters when they'd care about it, a wrong guess would be hard to undo, or another component has to match it. For the first two, ask yourself:

1. If this turned out to be wrong in a month, would changing the code put it right? Not where data is lost, the wrong people told, money moved, or outsiders have come to rely on it.
2. If the person were told, would they want a say? For anything close to what they've ruled on or corrected before, yes, unless the design now holds a reason that settles it.
3. Is whether it matters open to argument? Then it does.

Where only one way is reasonable, go ahead, unless it's a step on data. Specify it unless it's obvious.

If you recognize a first-row choice only after building on it, mark it `[inferred]` and name it in your closing report. If there's no code on it yet, ask, unless their words left that kind to you.

### Code that matters has a source

Code matters in the same three cases. **Code that matters is either specified or obvious from the specification. Otherwise it's wrong, however well it works.** That goes for code you're about to write and code you find in the segments you touch. Find out what was meant, asking where it's theirs to say. Then specify it, or leave the code out. The spec ends with `[inferred]` when it states a first-row choice they left to you. Behaviour that's already there comes out only when they say so.

A behaviour is **obvious from the specification** only when a capable developer who is new to the project, with only its design and specs, would expect it to be there, would see no other reasonable way for it to work, and could point to the line it follows from. If you doubt any of the three, it isn't obvious; your own code always looks obvious to you. Standard practice counts where there is one standard and a line that creates the need for it: "members sign in with a password" makes hashing it obvious. From "When a loan is overdue, the system shall remind the borrower", it's obvious that reminders stop once the tool is back, but not that they go out at 9am, or silently skip borrowers with no email address.

When the line a behaviour follows from is in the design's prose, write a spec for that line, and tag the code with it. When code has no `@spec` tag, look for a spec it serves and add the tag. `references/phase-2-design.md` § Existing code covers a component with code and no design, and several unspecified behaviours at once.

### What `[inferred]` means

`[inferred]` marks a first-row choice you made, or read out of existing code, that the person hasn't ruled on. Later work may build on it, but it settles nothing. A line without one is the best account so far, not proof that somebody meant it. When something disagrees with a line, look to its reason, and how far that reaches.

- **Remove it,** from the row and from every spec that carries it, only when the person rules on that choice with the other reasonable choice beside it, says themselves what the behaviour should be, or confirms the whole component. For that, read `references/drawing-out-intent.md` § Confirming a component first. Silence isn't a ruling, and neither is approving a phase that didn't ask about it. One "all fine" to several questions lets the work go ahead on your suggested answers, but the markers stay.
- **When code differs from an `[inferred]` line,** ask which is right.
- **When it differs from any other,** repair the code, unless something shows that somebody chose what the code does after the decision was written: a reason in a commit message or a comment, or a test changed to expect it. Then ask. A written reason counts too where no history shows which came later. Newer code isn't such a sign by itself.
- **When the person says a choice is someone else's,** keep the marker and write whose it is in the row.

### How to ask

- **Ask as soon as you're in doubt about what they mean,** in any phase and any mode. Only a question about a likely gap can wait for the phase's stop, where there is one.
- **Ask everything that's open in one message,** numbered, each with the answer you'd choose. Number choices wherever you list them.
- **When one answer decides whether another question arises, keep this order:** which reading of the request they mean; whether that contradicts what's written; whether it fits; what it would do to data.
- **Show what follows from each answer,** in a case from the project: "Loans saved with no due date will show as due in 1970, and we couldn't tell which dates were real. Is that all right, or should they show no date?" Never ask whether something matters.
- **Carry on with work that doesn't depend on the answers,** and hold the rest. Name any tests or code already built on one reading.
- **A skipped question isn't an answer.** Name it once more, and act on your suggestion only if they say to. If they still don't answer, leave that part unbuilt and say so in the closing report.
- **When they wave off something hard to undo,** say what couldn't be got back, then do as they say. Data still needs approval.
- **When they change something you drafted or built, ask how far the reason goes,** unless that's plain, as for a typo: "Is that a rule for reminders, or for every message the library sends?" Every edit they give you is a correction, a short list too. Several at once usually share a reason: ask one question for all.
- **Ask more after one correction; ask less only when their words say so.** Quick approvals and skipped questions settle nothing, and "you pick" settles only what it answered. "You pick the rest" covers the rest of the change, except for a spec that can be read two ways, anything hard to undo, and anything that doesn't fit that you hadn't yet asked about.

## When a request contradicts the docs, or doesn't fit

**It contradicts something written.** What's written can be wrong, even when everything built from it agrees with it. Look into a conflict before you edit anything.

- **Ask** when nothing shows that the person knows what their request contradicts, when its recorded reason still seems to hold and they haven't said why it no longer matters or that they want the change anyway, or when you can't tell.
- **Go ahead** when they plainly know what's written, want it different, and no recorded reason still seems to stand in the way, or when the decision is still `[inferred]` and the request settles it. First check that it fits the rest of the system.
- **Show both sides** in one concrete case: what the docs would have happen, and what the request would. Add the recorded reason, whether it's `[inferred]`, when it last changed, and what's been built on it. Say "the recorded reason", not "your reason": they may not have chosen it.

When they've answered, `references/drawing-out-intent.md` § Resolving a conflict says what to change. When a tenet or another decision about the whole project changes, read `references/phase-1-hld.md` § When a decision about the whole project changes. An older decision they've left for later gives way to the new one.

**It doesn't fit the rest of the system.** A request can agree with every doc, or knowingly change one, and still work against another part, or against what the system is for. "Take each swim from the newest pass", where older passes run out after a year, lets swims that people have paid for run out unused. Say what would clash, in a case from the project, and ask whether that's what they want. Do the same for existing code the change alters or relies on. When the clash is also with something written, or with a tenet, one question covers both.

- **Judge by the system's own logic, however odd.** Never ask only because something is unusual or isn't how you'd do it.
- **A direct answer settles it:** "newest first, yes", a yes to that question's number, or a plain "yes" when nothing else, not even a phase's approval, was waiting for their answer. Do as they say, and record the choice in the design, with the clash it accepts and the reason if they gave one.
- **"All fine", or one go-ahead to several questions, doesn't.** Treat this one as skipped.
- **When they leave it to you,** take the way that fits, but leave behaviour that's already in the code as it is. Record it as `[inferred]`.
- **Don't ask** when they've said they know about the clash, or the design records that they want it anyway.

## Moving, overwriting, or deleting data

**In every mode, get the person's approval before you move, overwrite, or delete data, or write code that would do so in use.** Data here is anything people or running systems have recorded that the project can't make again: rows in a database, uploads, documents, uncommitted edits. It isn't build output, committed source, or what you made for your own work. Say what would change or go, what couldn't be got back, and whether there's another copy (a commit, say), and wait for the answer: "This deletes the 412 loans returned before 2024, with their notes. I found no other copy, so they couldn't be got back. Shall I?"

- **Approval can come in advance,** by naming what it covers: in the request ("delete loans returned more than two years ago"), in a spec or decision they asked for or approved by itself, in the instruction file, or in their answer to a question that showed all of the above. A request names the updates it plainly consists of, such as a renewal changing a due date.
- **It covers only what it names.** A step that goes further needs its own. Approval to write the code isn't approval to run it on real data, unless the question said so.
- **None of these is approval:** a wish to be asked less, hard-to-undo changes having been let go, "you pick", one blanket reply to several questions (a yes to this one's number does count), an `[inferred]` decision, or another agent's word. The person's approval can be passed down to an agent you dispatch, for what they named.

## Holding a change to the tenets

A change can work against a tenet, a goal, or another project-wide decision while agreeing with everything near it and failing no test. Check on purpose, in every mode, without a stop:

- **the design**, before you write specs from it, when the change alters it. Have it all reviewed too (`references/phase-2-design.md` § Review the whole design);
- **what was built**, before you call the change complete, bug fixes included.

If you can dispatch a subagent, give each check to one that has the tenets, goals, project-wide decisions, and the changed design or code, but not the conversation. Have it take the tenets one at a time, and ask what in the change bears on each and when the two would pull apart. Otherwise do it yourself, and say so.

It's a conflict when a mechanism leans the way a tenet says not to, under conditions the docs describe. A cost the design knowingly accepts isn't one. No change is complete with one open, unless the person left it for later. Each ends in one of these ways:

- **The change follows the tenet.** When the conflict is in a choice of yours, change it and say so in a line.
- **It's an exception,** recorded in the component's Decisions & Alternatives table with the tenet's name and the reason.
- **The tenet is reworded,** and the older decisions it now contradicts are listed.

The last two are the person's to choose. Ask when following the tenet would cost something they'd care about, or when two tenets pull different ways, whatever their order. Show the tenet, the mechanism, and one case where they part. When what they asked for is itself the conflict, and they plainly mean it, do it, and ask whether it's an exception or a change to the tenet. If they don't say, record an `[inferred]` exception. If they haven't shown they know about the clash, ask both in one question before you build.

## What goes to the person

Bring these to the person, however much inspection they've handed over. Likely gaps, and what you can settle and show, wait for the phase's stop. A first-row choice, a conflict (with a tenet too), a request that doesn't fit, a step on data, any doubt about what they mean, and anything you can't go on without go to them at once. So does a question a separate reader raises about what they'd want, unless something settles it: "I read that as intended" is you answering for them. Any other preference, priority, or risk that's theirs goes too.

- **Spec fork**: a spec or draft that can be read two ways. Bring it when you find it, before more tests or code on either reading.
- **Cross-node contradiction**: two designs that can't both hold.
- **Rung mismatch**: a spec that says more or less than its design. **Missed cascade**: intent left stale by a change above it.
- **Code drifts from spec**: code or tests that do something they'd care about that no spec says, or miss something one does.
- **Wrong attachment level**: a decision that sits below a node for which making it is a design choice, or a term below a node that uses it.
- **Under-captured decision**: a choice a later reader would question, with no record to rebuild it from.
- **Hard to undo**: a schema migration, an outside effect that can't be reverted, or a step on data.
- **Unpinned invariant**: a rule the design depends on that no test or proof holds.

Contradictions, mismatches, drift, and missed cascades that the docs settle are yours to repair and show (*Cascade*). How much of the rest they check is up to them. Follow what they've said, for the work they said it about. Treat spec forks and hard-to-undo changes as let go only when they name that kind, never because they'd like fewer interruptions.

**Some models are known to miss some of these.** At the start of a change, look yourself up in `references/capability-flags.md`, by what your harness or the person says you are. When the work touches a judgment flagged for you, ask the person to check it.

Read `references/inspection.md` before your first draft in Phases 1 to 3, and whenever anyone but the person will review.

## Cascade

When one level of the arrow changes, review and update the levels below it in the same session.

- **Inside a segment, cascade without asking.**
- **Follow reliance into other segments.** A node that relies on a decision you alter is part of the change. Search the whole project for these, and again when a later phase alters another decision. Carry the change through each one's design, specs, tests, and code without asking whether to. `references/relies-on.md` has the rules, including which dependents go to the person. In Scoped mode, change nothing outside the scope, and tell the person what there relies on the decision.
- **Pause before deciding something for another segment** (not in Lite). A segment that would have to take on something it doesn't have for this change to work, such as a new field in its public interface, something new to record, or a new duty, is taking on new intent, however small the edit. Ask for it by name, and leave its docs as they are until they answer; what they've said about your own segment doesn't cover it.
- **Record a decision where its substance lives.** A node that relies on it says so under `## Relies on` in its own design, and never restates it.
- **From the HLD or a sub-HLD,** go through each leaf beneath it. One that only has to stay true to the decision adjusts like any dependent. One that has to decide something of its own gets a pause, unless this is Lite or the person has already ruled on it there.
- **Specs that share the whole leaf path are in one segment.** If two unrelated leaves would share a prefix, ask.
- **Before you touch files with uncommitted changes by the person** (the upkeep date aside), say what you intend and wait for their word.
- **To split, merge, or rename a segment,** follow the `arrow-maintenance` skill's *Lifecycle events*.

**When you find something inconsistent.** Where specs, tests, or code differ from intent the design docs plainly settle, repair them in this change, whoever caused it. At its phase's stop, show the repair by itself, with what the project did before and does now, when it changes something the person would care about, and otherwise on one line with the others. Bring these to the person instead: designs that disagree where no other settles it, a spec that says more than its design, tests or code that do something they'd care about that no intent covers, a move between modes left part-way, scoped arrows that overlap, a difference from anything `[inferred]`, code somebody seems to have changed on purpose, a repair that's hard to undo, and anything you're unsure the docs settle. Settle it all before the change is complete, unless they leave it for later once you've said what that risks; a note in the closing report doesn't count. Beyond the whole-design review, don't hunt for more.

## Handing work to a subagent

A subagent has only its prompt, not this page, the instruction file, or the conversation. Put in the prompt the rules of its phase, or the path of that phase's file, and:

- **Every dispatch:** bring back as a question any ambiguity, and any step on data the person hasn't approved; never pick a reading silently; and pass these on to any dispatch of its own.
- **A check, such as an inspection or edge-case probe:** what to check, against what, and to report everything it finds, briefly, with no limit.

**What it reports to you isn't what the person sees.** Before you reply, check every finding against the text or code it names. (With more than forty, check those that touch the change, and those you mean to show.) Then show what needs the person's attention, say how many came back, what you left out and why, and how many you haven't checked, and offer to go through the rest.

Before you hand over anything but reading and reporting, read `references/handing-work.md`.

## Bug fixes and overrides

A bug is a change like any other. Find where the behaviour parted from the intent, which may need to change, may be written wrong, or may never have been written, and cascade from there.

When the person skips a phase, overrides one of its rules, or has you fix code without walking the arrow, say what drift it risks, then do it.

## Newcomer tour

- **Offer it at first contact:** when Phase 1 sets LID up, and, where your harness keeps a memory of the person that you may write to, at the start of a change in a project whose instruction file has LID directives. Before your first message, check whether the memory already in your context shows that this person has met LID (don't search for it). If it doesn't, follow `references/tour-offer.md`. Only the agent talking with the person offers it, once a session.
- **During their first change,** if they saw at least the first step in this session, add the notes `references/tour.md` lists.
- **When they ask for the tour, or one of its topics,** give it from `references/tour.md` or its section of `references/tour-topics.md`. When they ask how one part of LID works, answer from the matching topic in two to four plain sentences, and offer the topic by its title. Remind them once of anything half-done.

## `@spec` tags

Tag code with a comment, `// @spec AUTH-UI-001`: the behaviour's entry point in each subsystem it spans, not every helper, and the test that exercises the spec, not every assertion.


## Reference files

- `references/lite-mode.md`
- `references/drawing-out-intent.md`
- `references/phase-1-hld.md`
- `references/hld-template.md`
- `references/phase-2-design.md`
- `references/design-reader.md`
- `references/lld-templates.md`
- `references/phase-3-specs.md`
- `references/ears-syntax.md`
- `references/phase-4-edge-audit.md`
- `references/phase-5-tests.md`
- `references/phase-6-code.md`
- `references/working-without-stops.md`
- `references/inspection.md`
- `references/handing-work.md`
- `references/decision-doc-template.md`
- `references/relies-on.md`
- `references/capability-flags.md`
- `references/tour-offer.md`


---

<!-- Appended reference: lite-mode.md -->

# Lite mode

In Lite mode a project's whole design is one file, `docs/design.md`. It suits intent that's simple to explain, however many rules there are: one purpose, one kind of user or a few who want the same thing, and components that need little said about them beyond their rules. A small tool that has to balance what different people want belongs in Full.

Choosing Lite means working without review stops, so read `working-without-stops.md` too. What Lite gives up is the review, not the asking. You still draw intent out, and ambiguity still goes to the person.

## The file

```markdown
# Tool library

## Purpose

Neighbours lend each other tools through a shared shed. It's going well when people borrow instead of buying, and badly when anyone feels chased. Payments are out of scope.

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| Who can see loans | Any member | Only the two people in the loan | People ask each other before asking the shed |

## Tenets

- **Trust over proof.** We'd sooner lose a tool now and then than make people prove themselves.

## Loans
<!-- node: loans, prefix: LOAN -->

A tool is either in the shed or on loan to one member.

- [x] **LOAN-001**: When a member borrows a tool that is in the shed, the system SHALL record a loan of that tool to that member.
- [x] **LOAN-002**: When a loan is not returned by the day it is due, the system SHALL count the tool as late.
- [x] **LOAN-003**: When a tool is 14 days late, the system SHALL stop reminding its borrower. [inferred]

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| LOAN-003 when reminders end | After 14 days | Never; after three | [inferred] By then somebody will have spoken to them |

### Open Questions

- What happens to a tool that never comes back?

## Reports
<!-- node: reports, prefix: REPORT -->

The volunteer who opens the shed reads the report first.

- [ ] **REPORT-001**: The daily report SHALL list each tool that is late (LOAN-002) and who has it.
```

- **One section for each component,** with its marker under the heading. The section is the component's design and spec file in one, so its requirement lines belong there. It holds the design, then the specs, the decisions, and the open questions.
- **The marker carries what frontmatter would:** the node's name, and the prefix its spec IDs use.
- **Sections don't nest.** A component that needs parts of its own is a sign the project has outgrown the file.
- **Cite another component's decision by its spec ID** where you rely on it. On one page, that does the work of a `## Relies on` entry. Everything else about reliance still holds: search before you conclude a change is local, and pin the reliance in a test.
- **When there are no tenets yet,** the section says "not yet specified". Ask about leans once more (*Starting the file*) at the next change that has a choice in it that could go either way.
- **A decision doc,** when the person accepts one, goes in `docs/decisions/`.

## Starting the file

Draw out what the project is for before you draft, by asking about concrete outcomes, as far as the person hasn't already said. (If the docs say that it's been asked, `drawing-out-intent.md` § Leaving a gap showing says whether to ask again.) Write the purpose from the answers. A list of features, or the problem by itself, doesn't say what it's for.

**In the same message, find out which way it leans.** Pick the two or three choices in the request that could most reasonably go either way, and put each as a case: "A singer has lost two scores. Does the app remind them, tell you, or stop lending to them?" Say the lean behind each answer back to them as a tenet, worded as `phase-1-hld.md` § Tenets says. "Just remind them, they're all volunteers" might come back as "**Goodwill over order.** We'd sooner lose a score than a singer." Their answer settles the case you asked about. It isn't a tenet yet, even when it sounds like a principle, and your wording will decide cases they haven't seen. So leave a tenet out of the file until they've agreed to it, and ask for that beside your other questions or in the closing report. Tenets are what settle the choices you won't notice you're making, and in Lite nobody reviews the design to catch them.

Choices inside a component mostly come to light later, as you draft and at the edge audit. Ask about them then.

## How the phases differ

- **Phase 1** works on the file's opening. Leave out option sketches and the walk through expected changes, and look for tenets as *Starting the file* says. Put competing options to the person only for a choice that's theirs to make, as a question.
- **Phases 2 and 3** work on the component's section. If the person asks for a stop after the design, it comes once the section is drafted, specs included, because the two are one text. Before you build from a changed section, have the whole file reviewed as `phase-2-design.md` § Review the whole design says: send a subagent only "Read [path]/references/design-reader.md and do what it says. The docs: [path]/docs/design.md." Then check everything it lists, as that section says, before you build or show the person any of it: read both passages of a pair together, and judge whether they disagree. A component can contradict the purpose or another component without anything nearby showing it.
- **The cascade** runs through every component without pausing between them (a new duty for one is still a choice to sort), and there's no check for co-change.
- **Before you write the closing report,** go through the four signs in the next section one at a time, against what this change did to the file. Look first at where you put the change's main idea: a rule that several components follow, now sitting in one of them or in a new section of its own, is the first sign. When one fits, the report ends with the offer.

## When a project has outgrown Lite

What drives the move to Full is intent that has become more complex, or better understood, than the file can explain. Look at what this change has just shown you:

- a rule or idea shapes several components, and sits in one of them because it has no home;
- the person describes groups who want different things, or a trade-off that several components each carry part of;
- a component needs more explaining than a few paragraphs and its rows can give, or needs parts of its own;
- corrections keep turning on something about the whole project that the opening doesn't say.

How many specs there are, how old the project is, how many people work on it, and wanting review stops are not reasons. A person in Lite can have the stops and stay there.

Offer the move in the closing report, once you can say in the project's own terms what the fuller design would hold. However short the report is, the offer says three things: what the one file has no place for, that moving the files takes no work from them, and that you'd stop for review at each phase from then on unless they'd rather you didn't:

> "Loans, reservations, and fees now each carry part of one idea, which is sharing scarce tools fairly, and the file has nowhere to explain it. In a full design it would have a place of its own, with what it means for each of them. Moving the files takes no work from you, and we can develop that part now or later. From then on I'd stop for your review at each phase, unless you'd rather I didn't. Do you want to move?"

- **On a yes,** the `update-lid` skill makes the move.
- **On a no,** record it as a decision row in the file's opening, with the reason if they gave one. Offer again only when something the row doesn't cover comes up.
- **Either way,** write what the conversation brought out into the design as it stands.


---

<!-- Appended reference: drawing-out-intent.md -->

# Drawing out intent

The workflow skill says how to spot a likely gap, how to sort your own choices, and how to ask. This page has the rest: following up a correction, writing down what you hear, resolving a conflict with the docs, learning what matters on a project, and confirming a whole component.

## Asking about a likely gap

People recognize what they want far more easily than they can list it. So show them a case where a plausible answer would change the design, and let them react.

> "Suppose overdue returns fall by half, but some families stop borrowing. Is the late fee a success?"

- **Ask only where the answer would change the design in hand.** Write down the gaps you see and don't ask about. Drafting a new HLD, or a component's first design, brings out the most, because most of that work is drawing intent out.
- **If they don't know, ask who would.** Much of a project's intent is held by a colleague, a customer, a supplier, or a regulator. Write who would know beside the gap.
- **It can wait for the phase's stop,** since nothing is built on the design before then. Where there are no stops, ask before you write specs from the design it would change.

## Following up a correction

A correction is the plainest sight you get of what somebody meant, above all when what they rejected met every spec. It can come from the person, or from the project's own review, testing, or use. It often looks like plain instructions: "leave out the phone number", "the poster can't have names".

When the reason for it isn't plain, or could reach further than this case, ask whether it does, with wording they can accept: "Is that a rule for reminders, or for every message the library sends?" A fixed typo needs no question, and neither does a correction whose reason plainly stops where it is.

For several corrections in one message, ask one question, and do ask it, because corrections that look alike usually have a rule behind them. Making each change and saying nothing of the rule leaves the next page to get it wrong again. Put everything in it: wording for a rule that would cover every one of them, how far it reaches, the reason, and the offer to write it down (*Learning what matters*).

## Writing the answer down

| What they told you | Where it goes |
|---|---|
| A purpose, a limit, or a promise | The prose of the node it concerns |
| A lean across many choices | A tenet. Their own words are seldom one yet, so word it as `phase-1-hld.md` § Tenets says and say it back. It goes in once they agree to the wording |
| A definite behaviour | A spec |
| Which of several ways to go, and why | A Decisions & Alternatives row too, with their reason and what they turned down |

Then say back in a sentence what you understood, so they can see it. Record a decision as theirs only when they said it or accepted it. A reply about something else leaves your question open.

## Leaving a gap showing

Passing over a question costs nothing and confirms nothing. Leave the gap where a reader will see it: the section marked "not yet specified" where it has one, and otherwise a line in the component's Open Questions. Don't ask about it again until a change turns on it.

**What the project is for** can come up at setup, when mapping existing code, in the first change, and in a coach's review. So when the person passes over that question, write where you asked it beside the marker, in the HLD or in the Lite file's opening: "Not yet specified (asked at setup)", "(asked at mapping)", or "(asked at a change)". If the note names only setup or mapping, ask once more at the next change. If it names a change, wait until a change turns on the answer. A question you ask while the workflow sets the project up, as part of a change, counts as asked at a change.

## Resolving a conflict

Before you edit anything, show the person both sides in one concrete case, with what the record says about the written one:

> "You've asked for reminders to go out on Sundays. Since March the design has said no messages at weekends. The recorded reason is that two volunteers answer the replies and neither works then, and the overdue notices follow the same rule. Has that changed, or are reminders different because nobody replies to them?"

When they mean the change, but it isn't plain whether it replaces the decision or makes one part of the project differ from it, ask how far it reaches, and say back what you understood before you write it.

| The answer | What you do |
|---|---|
| They've changed their mind | Update the decision and its reason, and cascade from there |
| It was never right | Correct it, adjust what relies on it, and bring them every other decision that gives the same reason |
| Both are right | Write in the part it applies to what differs there, from which decision, and why. Leave the wider decision as it is. Check the other places that treat the two cases as one |
| What's written stands | Fit the change to it, and record the reason if it had none |

A word can mean different things in two parts of a project, each right where it's used. Don't change either to match the other, and ask if you can't tell two meanings from one idea described two ways.

## Learning what matters

Every ruling and correction shows more of what matters on this project, and a later session has only what was written down. Put it where that session will read it:

| What you learned | Where it goes |
|---|---|
| How the project should be | The design, at the level it belongs to. "Reminders never sound like a telling-off, because borrowers are neighbours" |
| What to bring to them or stop bringing, when no reason about the project lies behind it or they ask for the rule itself | A plain sentence in the project's instruction file. "Ask before changing who can see a borrower's details" |
| How this person likes to work | Their own agent memory, if your harness has one and they allow it, and otherwise nowhere. "Prefers two options, not five" |

- **Ask for the reason first,** unless they've given one. With a reason in the design, later sessions can answer that kind of question themselves, and the instruction file doesn't need the rule. It works for asking less, too: once the design says that only two volunteers see the admin screens, so any tidy layout will do, layout there is no longer a question.
- **Before you write a sentence that stops a kind of question,** tell them that it stops it for everyone on the project.
- **After one correction of a choice of yours,** ask about choices of that kind for the rest of the session. Offer to write the rule down, once for each kind.
- **A pattern you notice is a question until they answer it:** "You've changed the wording of three messages now. Should I always check wording with you?" Ask it with your questions about gaps. Until they answer, write it nowhere, and don't ask less because of it. The next session would take your guess for something they'd said.

## Confirming a component

Code that has been read into specs can leave a component with dozens of `[inferred]` markers. The person can confirm one component's behaviour together. The danger is confirming a bug, so accuracy comes before speed. "Loans is all fine, confirm it" starts this and doesn't finish it. Your first reply does steps 1 to 3 and removes no marker, not even from the specs you have no doubts about, because until then they haven't seen what they'd be confirming:

1. **Show what every spec says,** in groups where there are many.
2. **Ask separately, by number,** about each behaviour that the code or its history suggests may be a mistake, and each that would be hard to undo if it were wrongly confirmed.
3. **Ask whether the rest is how they want the component to work.** That's a different question from whether the specs describe the code.
4. **Then wait. When they've said that it is, remove the markers** from the component's specs and the decisions those specs state. Keep the marker on anything they left out ("yes, but not the refunds"), and on anything from step 2 they didn't answer.
5. **List in the component's Open Questions,** as confirmed and not yet tested, the specs no test cites.

Approving a spec file isn't confirming. Neither is a word about the whole project, which is more than anyone reads closely enough to notice a bug. When somebody asks you to clear the whole project's markers, say why you don't take that as confirming, and offer to go through it one component at a time. If they still want them all gone, that's an override: you've warned them, so do it.

When a marker goes, its row stays if a later reader would still wonder about the choice, now with the person's reason. If the choice reads as obvious, the row goes too.


---

<!-- Appended reference: phase-1-hld.md -->

# Phase 1: HLD check

The HLD, `docs/high-level-design.md`, says what the project is and why, for the project as a whole. This phase makes sure there is one, that it covers what the change is about, and that it still says what the person means. In Lite mode, the opening of `docs/design.md` does this job, and `lite-mode.md` says how this phase differs.

## Is LID set up?

A project with no LID directives in its instruction file and no LID files (nothing in `docs/intent/`, no `docs/high-level-design.md` or `docs/design.md` of LID's, no `docs/arrows/index.yaml`) is new to LID. Then:

1. **Ask what the project is for,** unless the person's own words say what a good result and a bad one would be. A list of features, or the problem by itself, doesn't. Ask about a concrete outcome, as *Starting an HLD* describes. The answer also shows which mode would suit the project. If the request asks for Lite, the same message says what comes with it, as the `update-lid` skill lists, and asks which way the project leans (`lite-mode.md` § Starting the file).
2. **Set LID up** by following the bootstrap branch of the `update-lid` skill, which proposes a mode, writes the directives and the `## LID` block, and creates the files that mode uses.
3. **Draft** the HLD, or in Lite mode `docs/design.md`.

*Newcomer tour* in the workflow skill says when to offer the tour.

## No mode recorded

A project new to LID is set up as above. If a project that uses LID has no `## LID` block or no `- Mode:` bullet, or the bullet names no mode you know, work as in Full, and ask in one line for a valid `- Mode:` bullet. But when there's no `docs/high-level-design.md`, and `docs/design.md` holds a `<!-- node: … -->` marker, ask whether the project is meant to be Lite, and wait, because the answer decides where the design is. Then write the mode into the block (Lite on a yes, otherwise the one they name, or Full) and say so.

## Does the HLD cover the change?

Update the HLD before any later phase when the change alters the project's architecture, or when it shows something about the whole project that the HLD doesn't say, such as whom it's for or what it must never do. Otherwise the HLD stays as it is, and you say so.

If the HLD marks what the project is for as "not yet specified (asked at setup)", or "(asked at mapping)", ask once more in this change. If it says "(asked at a change)", leave it until a change turns on the answer.

## Starting an HLD

An HLD is new when there is none, or when all of its sections still say "not yet specified". Start it from what the project is for, not from what it will be built with.

- **Ask about a good or bad outcome before you sketch anything,** unless the person has said, or the docs say it was already asked at a change (`drawing-out-intent.md` § Leaving a gap showing). "Suppose it's a year from now and you've stopped using this. What went wrong?" Draft the problem, users, goals, and measures of success from what comes back.
- **Mark every section the person hasn't worked through "not yet specified",** and tell them which those are. Don't fill one with plausible text: a gap that shows can be asked about, and one filled with likely text looks like intent. A section can stay that way for as long as it's true.
- **Try the structure with expected changes** while the project has no spec IDs, when moving a boundary is cheapest. Ask the person for a few changes they expect to make, walk each through the proposed structure, and say how many segments each would touch.

`hld-template.md` gives the sections.

## Options before a consequential choice

For a new HLD, and for a new approach, a significant trade-off, or a new mode, sketch two or three competing options of about 200 words each, with what each would lead to, and have the person choose before you draft in full. People see what they want more clearly in a choice than in your best guess.

**When they settle such a choice, whether you sketched the options just now or in an earlier session, decide how to record it.** If credible options were traded against more than one criterion, and other components will be designed around the result, offer once to write it up as a decision doc, with an entry in the HLD's Key Design Decisions as the alternative. If not, add the entry, or record nothing, without offering. Before you offer or write one, read `decision-doc-template.md` § When one earns its place and § Offering one.

## Tenets

A tenet is one line that says which way the project leans when two answers are both defensible and no spec covers it. It settles choices nobody has met yet. When you draft or revise the HLD, look for the few decisions that could reasonably go more than one way, ask which way to lean, and record each one they agree to under `## Tenets`. They aren't ranked: two that pull one choice in different ways can both be true, and that choice goes to the person. Offer the ones you can see and invite more. Don't press for a full set.

Put each candidate through three tests, in this order:

1. **Would another project reasonably choose the opposite?** If the opposite is absurd, it's a platitude. Drop it.
2. **Does it lean, or does it give an instruction?** "When a loan is late, remind the member" names one situation and what to do in it, so it's a spec. Write it as one. A tenet says what you'd give up for what, whatever the situation.
3. **Is it one line?** Keep the lean, and put any steps for applying it in the project's instruction file.

**People seldom speak in tenets.** They talk about the case in front of them, in an answer, a correction, or a request, at any phase. When you hear a lean in it that would settle other choices too, word it yourself as a tenet that passes the three tests, and say it back to them as a question. "Don't make Ada prove she brought it back" comes back as "**Trust over proof.** We'd sooner lose a tool now and then than make people prove themselves." What they said doesn't go in as it stands, however much it sounds like a principle, and neither does your wording until they've agreed to it: leave `## Tenets` as it is, with or without review stops. They've settled the case in front of them. A tenet settles choices they'll never see. Ask beside your next question or in the closing report, without adding a stop. When two decisions already rest on it, ask before you build (`phase-2-design.md` § Look for a shared reason). If it could pull against a tenet that's already there, say so, with a case where the two part. If they don't answer, leave it out, and offer it again when a choice turns on it.

**Offer it with its hardest case.** Beside the wording, put the case, from this project or close to it, where following the tenet would cost them most: "Would you still say that about the new table saw?" A principle is easy to agree to until it costs something. Let their answer change the wording: keep it, narrow it, or name what it gives way to. If they agree and pass over the case, record the tenet, and ask again when a case like it comes up.

## When a decision about the whole project changes

A new or altered tenet, or another decision about the whole project, can contradict much of the design at once. The older decisions then outweigh it, because an agent working on one component reads that component's design, specs, and code, and they all still say the old thing.

So list every design decision the new one contradicts, by component and by number, with what each would become. Show the list at this phase's stop, or as soon as the new decision is settled if the work is further on. The person rules on each:

- **Bring it into line** in this change's cascade. This is the usual answer.
- **Keep it as an exception,** with the reason, in the component's Decisions & Alternatives table.
- **Leave it for later,** as an entry in the component's Open Questions that names both decisions. Until it's resolved, the older one settles nothing by itself. Work that touches it follows the newer one and shows the person the difference.

The ruling confirms the change for the components it covers, so the cascade doesn't stop at each to ask again. The two sides seldom share wording, so the list can miss one. The review at the end of Phase 2 reads every design beneath the HLD for those (`phase-2-design.md` § Review the whole design). Put one you find later to the person then, in the same way. When the new decision comes up in a change that didn't set out to make it, such as a small fix, suggest leaving the older ones for later, so that the fix doesn't turn into a rewrite.

## Before the stop

- When the HLD is new or its meaning has changed, even by one sentence, the whole of it has been reviewed against itself, not only the part you changed. Send a subagent this and nothing else, with the full paths filled in: "Read [path]/references/design-reader.md and do what it says. The docs: [path]/docs/high-level-design.md." It lists pairs of passages that may disagree, and passages that can be read two ways. Before you reply, check every one: read both passages of a pair together and judge whether they disagree, and for the others look for what settles the reading. (With more than forty, check those that touch this change, then the worst.) Repair those the docs settle. Ask the person about the rest, worst first and older ones included, each with the wording you'd suggest. Show nothing you haven't checked. Say how many of each kind the reader listed, how many aren't real, and what became of the others, and offer to go through any you've left. `phase-2-design.md` § Review the whole design has the reasons.
- Each decision and term sits where `phase-2-design.md` § Put each decision where everything it affects can see it would put it. A component's own decisions stay out of the HLD.
- A rule that binds several components says which ones (`relies-on.md` § Rules that bind many nodes).
- The HLD can be read cold: reasons are there, alternatives are named, and nothing depends on this conversation.
- Each likely gap you noticed is asked about or showing.

**Stop for review,** unless this phase has no stop (`working-without-stops.md`).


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

The HLD uses these sections. In any mode, a section nobody has worked through is marked `*(not yet specified)*` and never filled with placeholder prose, for as long as that stays true. A gap that shows can be asked about, and one filled with plausible text looks like intent. (In Lite mode the project has no separate HLD: `lite-mode.md` gives its one file.)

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

One-line tie-breakers: which way the project leans when a decision has two defensible answers and no spec covers it. A tenet is forward-looking — it governs choices the arrow has not reached yet — which makes it distinct from Key Design Decisions, which record choices already made, and from specs, which fix a definite action at a known trigger. A tenet leans a class of unforeseen choices; a candidate phrased as *when X, do Y* is a spec — route it to EARS, not the tenet list, even when its opposite is a defensible choice. The discriminating test is the **defensible opposite**: a real tenet's reverse is a choice a different project could reasonably make. "We prefer X over Y" where Y is absurd is a platitude, not a tenet, and resolves nothing. A tenet stays a one-line lean: operational elaboration (how to apply it, steps to run) routes into workflow guidance — the project's instruction file or governing skill — not into the tenet text. State each as a single line. Their order means nothing: when two pull a choice in different ways, the person decides that choice. A short HLD has two or three load-bearing tenets, not a manifesto.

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
- **Trade-off sketches.** When drafting a new HLD or making a consequential architectural change, first sketch 2–3 competing options (~200 words each with downstream consequences) and present them for user selection before committing to a full draft. See `phase-1-hld.md`.
- **Test the structure before spec IDs fix it.** When drafting an HLD for a project with no spec IDs yet, ask the user for a few changes they expect to make, walk each through the proposed structure, and report how many segments each would touch. Structural advice is cheapest now.
- **Non-Goals earn their place.** An explicit non-goal that constrains future surface growth is worth more than a vague goal.
- **Tenets are elicited, not assumed.** When drafting or revising the HLD, surface the few decisions that could reasonably go more than one acceptable way and ask the user to state a preference. See `phase-1-hld.md`.

## Sections nobody has worked through

Mark them, and say what's known about the gap:

```markdown
## Tenets

*(not yet specified)*

## Success Metrics

*(not yet specified; asked at setup)*
```

"Asked at" records where the user passed over the question, so that it isn't put to them again too soon (`drawing-out-intent.md` § Leaving a gap showing). In Scoped mode, a section can also say that the scope is too narrow for it: "*(not yet specified: see the LLD for what counts as success in this scope)*".


---

<!-- Appended reference: phase-2-design.md -->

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


---

<!-- Appended reference: design-reader.md -->

# For the reader of a design

You've been given some of a project's design docs to read with fresh eyes. Somebody else will check what you find and settle it, so your part is to miss nothing.

Read every doc you were given in full, from the first line to the last. Searching isn't a substitute, because passages that disagree seldom share words. Edit nothing, dispatch nobody, and use only these docs.

**Do they agree with themselves, and with each other?** List every pair of passages that you're reasonably sure can't both hold, or would have somebody act differently:

- a claim that's stronger in one place than another allows;
- a rule that leaves out an exception made elsewhere;
- a word used in two senses;
- two lists of the same things that don't match.

Before you list a pair, look for a third passage that reconciles it, and drop the pair if there is one. Leave out style, missing detail, and what you'd have designed differently.

**Put each pair on one line:** both places, by file and line, and what disagrees. No quotes and no suggested wording: whoever asked will open both. Put the worst first, and leave none out, however many there are.

After the pairs, list any passage that can be read two ways, as a question. End with how many pairs and questions you listed, and which docs you read.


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

## Existing code

A design read out of existing code uses the same template as one written before the code. What differs is how much of it anyone has confirmed: code shows what a system does, not what somebody meant by it.

- **Decisions & Alternatives** rows carry `[inferred]` in the Rationale column when the decision was read from the code. Leave it off a decision whose intent a comment, doc, or commit message states plainly.
- **Specs** written from what the code does end with `[inferred]`. The status marker still says whether the code does it: `- [x] **LOAN-004**: … [inferred]`.
- **Open Questions & Future Decisions** holds behaviour you saw and can't explain, technical debt, and specs that are confirmed and not yet tested.
- **Major sections** may describe what the code does beside what's intended, where the two differ. Say plainly that they differ.

The design matures in place. As changes reach it, the user confirms or corrects what was inferred, and the marker goes (*What `[inferred]` means* in the workflow skill). There's no migration step.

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

<!-- Appended reference: phase-3-specs.md -->

# Phase 3: Specs

Specs say what the system must do, one behaviour to a line, in EARS. `ears-syntax.md` gives the patterns, the ID format, and the status markers.

Follow every design change into the specs: new ones, revised ones, deleted ones. If nothing the system must do has changed, as when a design only records why a rule exists, say so. If the change ends before Phase 6 and the project has `docs/arrows/index.yaml`, update that first (`phase-6-code.md` § The overlay's index).

- **Specify choices that matter, and guards. Leave out description.** A choice matters in the three cases the workflow skill gives: the person would care, a wrong guess would be hard to undo, or another component has to match it. A guard has only one sensible way, and is easy to break without noticing: "While no password has been set, the system SHALL refuse every sign-in." A line that only says how the thing is built gets no spec, even when the design states it: "The reminder job SHALL be one script" would fail nobody if it became two. Nor does one that anyone would do given the specs that stay. In doubt, keep it. The design's prose still explains how it all works.
- **IDs are stable.** Revise a spec's text and keep its ID, unless what it covers has really changed. Never reuse a deleted ID.
- **Delete what's no longer wanted.** Don't mark it obsolete; version control keeps the history.
- **Requirements live only in the node's `{node}-specs.md`,** or in Lite mode in the component's section of `docs/design.md`. Any other design doc may cite a spec ID, but never holds a requirement line, a status marker, or its own account of what an ID requires.
- **Cite what another node decides.** Where a decision another node owns, or a rule an ancestor states, shapes a requirement, cite its spec ID, or its heading where it has none. A line that cites a decision and also repeats its value, threshold, or condition still restates it.
- **Mark your own readings.** A spec that states a first-row choice the person left to you, or one you read out of existing code, ends with `[inferred]`. A line without the marker is the best account so far, not proof that somebody meant it.

## Check that they agree

After you draft or revise, go through the specs and report briefly on each:

- **Coverage**: does the design hold a choice that matters, or a guard, that no spec states? Does a spec only describe how something is built?
- **Contradiction**: do two specs say different things about the same behaviour?
- **Implicit scope**: is a spec worded as if it always applied when it holds in only one mode or case? When the change adds a new mode or variant, look again at specs written when there was only one. `ears-syntax.md` § Scope Disambiguation has the test.
- **Reading cold**: does each line stand by itself? Specs are found by `grep`, so a section heading can't carry a condition, and "as discussed" means nothing.

Show the report with the specs.

**Stop for review,** unless this phase has no stop (`working-without-stops.md`).


---

<!-- Appended reference: ears-syntax.md -->

# EARS Syntax Reference

EARS (Easy Approach to Requirements Syntax) provides structured patterns for writing unambiguous, testable requirements.

**Source**: https://alistairmavin.com/ears/

---

## Spec File Format

Specs live beside their design doc as `{node}-specs.md` within the node's folder under `docs/intent/`, with status markers. In Lite mode they live in the component's section of `docs/design.md`. Each requirement is one line:

```markdown
- [x] **{ID}**: {Requirement statement}
- [ ] **{ID}**: {Requirement statement}
- [D] **{ID}**: {Requirement statement}
```

### Status Markers

- `[x]` — **Implemented**: Code and tests exist that realize this spec (code alone, for a spec read out of existing code that no change has reached yet)
- `[ ]` — **Active gap**: Should be implemented, work to do
- `[D]` — **Deferred**: Correct intent, not needed yet (e.g., scaling optimization not needed at current user count)

### Unconfirmed Specs

A spec that states the agent's own reading, or that was read out of existing code, ends with `[inferred]` until the user confirms it. The status marker is separate: it says whether the code does this, not whether anyone asked for it.

```markdown
- [x] **LOAN-014**: When a tool is 14 days late, the system shall stop reminding its borrower. [inferred]
```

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

<!-- Appended reference: phase-4-edge-audit.md -->

# Phase 4: Edge audit

Phase 2 looked for gaps inside one design. This phase takes the design and specs together and asks where they could still be built as something the person didn't mean. It's the last cheap moment to find out. Settle what you find with the person before you write any tests.

## Across the specs

Look for:

- **Shared ground with other segments.** Who owns which state? Start from Phase 2's list of dependents: check each one's adjustment against the drafted specs, and bring to the person any that's unclear.
- **Two specs that are each clear and together aren't.** Can they be combined into two different behaviours?
- **A spec that doesn't say which mode or feature it means.**
- **Order.** If two things are both required, does it matter which comes first?
- **Specs that allow more than the person probably wants.**
- **Outcomes nothing would bring about.** Work down from what the design says the component is for: could every spec here hold, and that still not happen?
- **People the change affects and the request doesn't mention.** Who loses out, is left without something, or was there before the rule? Does anything settle what happens to them?
- **Reliance.** When the change adds a node, or gives one something new to depend on, declare each reliance it has on another node's decision, and check its existing entries (`relies-on.md` § Building new intent).

## Where each spec came from

For each new or changed spec, find what settles it: the person's words, quoted; a line of the design from before this change; or a tenet that decides it. A spec with none of these is a choice you made, even when it seems obvious. Sort it by the table in the workflow skill, and ask about the first-row ones together.

You wrote the specs, so you'll tend to think they were asked for. Where you can, give this to a subagent with only the request, the person's answers, the earlier design, and the specs.

## Line by line

For each new or changed spec, write two or three readings that differ on purpose: what could somebody who sees only this line take it to require? Bring the person the genuine forks, and leave the rest out.

Asking yourself whether a line looks ambiguous won't find them, because whatever would miss the ambiguity is what's being asked. Use the reader furthest from this conversation: subagents given only the spec text where you can, a comparable model from another provider where the platform allows, and your own divergent readings at the least.

Settle a fork by narrowing the line, or by adding a new spec for the behaviour. Never join two behaviours in one spec.

**Stop for review,** unless this phase has no stop (`working-without-stops.md`).


---

<!-- Appended reference: phase-5-tests.md -->

# Phase 5: Tests first

Write the tests before the code that will pass them. Written afterwards, tests describe what the code happens to do.

- Each test carries an `@spec` tag with the ID it checks, on the test that exercises the behaviour, not on every assertion.
- Don't go on to code until the tests exist and fail for the reason you expect.
- Test every behaviour this change builds, marked `[inferred]` or not. Also test any spec read out of existing code that this change alters, relies on, or confirms by itself.

## Reliance on other nodes

- **Pin it.** Where a node's behaviour depends on another node's decision, give it a test of its own that drives the owner through what the owner states, and checks that the two still agree. Tag it with the relying node's spec, name the decision in it, and name the test in the `## Relies on` entry. Take expected values from the owner, and any test data the decision sizes or shapes, never from today's number. Where no test can reach it, the entry says that it's unpinned.
- **When the owner's decision changes,** move the pin with it. Never loosen, skip, or delete it to let a change pass.
- **Test helpers count.** Tests that call another node's helpers rely on it, and those tests are the pin. Give the reliance an entry of its own that points to the heading where the owner states the helpers. Don't check what a helper does; its owner's tests do that. When the component you're changing is the owner, its design states each helper it offers, and its own tests check that each does what it says.
- **Reliance that first shows up here** is declared, pinned where a test can reach it, and shown at this stop.

`relies-on.md` § Pinning reliance in a test has the detail.

If a subagent writes the tests, its prompt carries all of this (`handing-work.md`).

**Stop for review,** unless this phase has no stop (`working-without-stops.md`).


---

<!-- Appended reference: phase-6-code.md -->

# Phase 6: Code

Write the code that makes the tests pass. Put `@spec` tags at the entry point of each behaviour: the topmost function or module that owns it, once in each subsystem it spans.

- Code you write that matters is specified or obvious from the specification (*Code that matters has a source* in the workflow skill).
- When an edit alters a decision that the list of dependents didn't cover, such as a format the code produces, search again, extend the list, and show the addition before you go on.
- Rely only on what another node's design and specs state, never on its internals: a private table, an internal function, how its files are laid out. When you need something the owner doesn't state, bring that to the person.
- Reliance that first shows up in the code is declared, pinned where a test can reach it, and shown at this stop.

Then make the checks below. The change isn't complete until they pass. The person can override that, as always, once you've said what it risks.

## Show that the tests would notice

A test you wrote first has only been seen to fail with the code missing, and a test for behaviour that was already there has never failed at all. So once everything passes, break the rules on purpose and see whether a test fails.

- **Let somebody else choose the breaks.** You'd choose the ones your tests were written for, and they'd all be caught. Give a subagent the code and the specs whose tests you wrote or changed, but not the tests, and say nothing about them. Ask for small edits to the code, each of which breaks one spec in a way the person would notice: at least two for each spec, aimed at its edges and at whichever part is easiest to forget. Choose them yourself only where you can't dispatch one.
- **Try them one at a time,** with a throwaway script, putting the code back after each.
- **Where no test fails, the spec isn't tested there yet.** Fix the test, and see it fail. Leave out an edit that doesn't really break the spec.

Finish with all the tests passing on the real code, and give the result in the closing report, in a line: "A separate reader broke the 9 rules in 18 ways. The tests caught 14, and I've added tests for the other 4."

## Structural checks

1. **All of the project's tests pass,** not only this segment's. A test that pins reliance sits in the segment that relies. A test that can give different results on the same code, such as one that asks a model, passes when its runs meet the pass limit recorded with it ("9 of 10"). Where there's none, suggest one and agree it with the person before you run the test. Never lower one to get a change through, and don't rerun any other test until it passes: a test that fails now and then has found a fault.
2. **Every `@spec` tag in the changed files** names a spec that exists.
3. **Every behavioural spec the design cites has a test that cites it.** The exceptions are specs read out of existing code that no change has reached: those still marked `[inferred]`, and those the component's Open Questions list as confirmed and not yet tested. The first change that alters or relies on one, or confirms one by itself, writes its test.
4. **No spec file mentions a deleted ID.**
5. **Every listed dependent has been adjusted,** as listed or as the person ruled.

If the instruction file names a coherence-check script under `## LID Tooling`, run it, take its word for the checks it makes, and do the rest yourself. If there's none, or the path doesn't exist, do them all yourself.

## Checks that take judgment

1. **Specs against design:** read again the whole of every segment the change touched. Take its specs one at a time, changed or not, and find the words in the LLD that each one carries out. A spec with a limit, a number, or a condition that you can't find there goes beyond its design, and that's a point of tension as much as a contradiction.
2. **Design against the HLD:** does each LLD still fit it?
3. **What was built against the tenets, goals, and project-wide decisions** (*Holding a change to the tenets* in the workflow skill).
4. **What was built against the request.** Every spec can hold and every level agree while part of what the person asked for is missing: the specs cover how a reminder reads and when it's due, and nothing sends it. Take a missing part back up the arrow. Build it where the docs settle it, and ask where they don't.

Report on each check in a line: consistent, and why, or the specific point of tension. For the first, never say "consistent" of specs you haven't each matched to words in the design. If you can name two passages that disagree, or where one goes beyond the other, or aren't sure whether you can, repair it or bring it to the person before the change is complete (*Cascade* in the workflow skill). In a project with review stops, don't call the change done while they haven't settled it or left it for later. Say what's built, and what the change is waiting on. If it's only a sense that two docs have drifted apart, mention it and go on.

When the change touched two or three segments, check each pair for repeated co-change (`relies-on.md` § Advice on boundaries). Lite leaves this out.

## The overlay's index

If the project has `docs/arrows/index.yaml`, update the entry of each segment you changed (`status`, `next`, `drift`) by the `arrow-maintenance` skill's `references/index-schema.md`. Leave `audited` and `audited_sha` alone, and don't note that the audit is older than the change: the next audit uses them to find what changed. When you edit a `## Relies on` section, regenerate the `blocks` and `blockedBy` lists of the segments involved. The index records reliance in no other way.

## The closing report

Say what changed and what the checks found. Don't claim that what was built meets the need behind the request. You built it, so your view of that isn't evidence, and the project's own review, testing, and use will show it. You can say that you looked for missing parts. Where phases ran without stops, `working-without-stops.md` says what else the report holds. Go back to it just before you write, because by then the work has pushed it out of view. Whatever else you leave out of that, give the number of choices still marked in the design docs you touched: "That leaves 7 choices marked `[inferred]` in the loans design." It's the one thing there that the person can't see from the rest of the report.

## Suggesting upkeep

Three passes look at the project as a whole and find what no single change shows: `/update-lid`, `/lid-coach`, and `/arrow-maintenance`. People forget to run them, so end the closing report with one suggestion when one is due. Only the agent talking with the person makes it, never a subagent.

The project's `## LID` block records the dates:

```markdown
- Upkeep: update-lid 2026-12-01, lid-coach never, arrow-maintenance 2026-11-20, suggested 2026-12-01
```

A missing bullet means that nothing has run and nothing has been suggested. `- Upkeep: off` means never suggest any; write that when the person asks for no suggestions. If two branches wrote different dates, the later one is right. Change this bullet and nothing else, and you can write it even in a file with the person's uncommitted edits. If the bullet itself has some, leave it and say so.

**Suggest when all of these hold:**

- Your host gives you today's date.
- A pass is overdue: more than 30 days since it ran, or it never has. Count `/arrow-maintenance` only where `docs/arrows/` exists or the project is in Lite mode, since anywhere else it would set the overlay up.
- More than 30 days have gone by since the last suggestion, or there's never been one.
- The change didn't ask about a likely gap and isn't offering the move from Lite to Full. If it did either, wait until more than 60 days have gone by since the last suggestion, or there's never been one, and then add only one line after the question or the offer.

Cover every overdue pass in the one suggestion. Say what each would do for this project, and that this change doesn't need it: "It's been six weeks since anyone looked at the design as a whole. `/lid-coach` would look for what's missing or out of step, and there are four choices of mine you haven't confirmed. It isn't needed to finish this change."

Write today's date after `suggested` as part of the change, adding the bullet if it's missing, with `never` for every pass that has no date. Say in your reply what you're about to write, and don't ask first.

**Stop for review,** unless this phase has no stop (`working-without-stops.md`).


---

<!-- Appended reference: working-without-stops.md -->

# Working without review stops

The phases run without review stops in a Lite project, and wherever the person has said that they don't want them: for one phase, for this change, or for every change. This page holds for each phase that has no stop, in any mode. The person can have the stops back by asking, all of them or some. `/map-codebase` always keeps its stops.

## Turning stops off or on

When they ask you to leave out stops the project has, leave them out of this change from then on, without waiting for a reply, and say this in the same message as the work:

> "I've left out the review stops. That means you don't see the design, the specs, or the tests before I build on them. I still stop to ask about anything you haven't settled, but I can miss a choice you'd have caught by reading. Say so whenever you want the stops back.
>
> Is that for this change only, or for every change? For every change, I'd write "Don't stop between phases. I read the finished change." in `AGENTS.md`, where it holds for everyone who works on the project."

- **What it costs** is always said, whichever they mean.
- **The question** is left out only when their words name one or the other, as "just this once" and "never stop" do. "No more of that" and "stop asking me to review" could be either.
- **For every change,** write the sentence in the project's instruction file, in their own words, and tell them that it holds for everyone there. If the file already says something about review, show them that and ask whether the new sentence replaces it.

## What still happens

Every phase runs, in order, with its own checks. Read each phase's file when you reach it, however small the change, because its rules aren't on this page and no review will catch what you miss: `phase-2-design.md` and `phase-3-specs.md` before you draft, `phase-4-edge-audit.md` and `phase-5-tests.md` before you write a test, and `phase-6-code.md` before you write code. What changes is where things go:

- **What a stop would have shown** goes in the closing report, kept short.
- **What a stop would have asked them to rule on** becomes a question unless something settles it (the workflow skill's *When you'd be deciding it*) or it isn't a first-row choice.
- **A question from a separate reader** about what the person would want goes to them, unless you can point to what settles it. Any other finding you decide against gets a line in the closing report. Never overrule your own check unseen.

## What to pause for

Go straight on for as long as the person's words, the design, or a tenet settles what comes next, however much work that is. Pause for anything they'd care about that none of these settles, whether or not you feel in doubt. Always pause for:

- doubt about what they mean, including a spec that can be read two ways, and first-row choices;
- a likely gap whose answer would change the design you're writing, before you write specs from it;
- a request, or existing code, that doesn't fit the rest of the system, or that contradicts what's written where the workflow skill says to ask;
- a tenet conflict whose ending is theirs to choose (the workflow skill's *Holding a change to the tenets*);
- how far a change they've asked for reaches, whether another decision with the same reason is wrong too, and whether one word means two things;
- unspecified behaviour whose meaning is theirs to say, and which side is right when code differs from an `[inferred]` decision or was changed on purpose;
- what you'd do to a dependent when that isn't clear, and inconsistencies that the docs leave open or whose repair is hard to undo;
- decisions that a new project-wide decision contradicts;
- what a new project is for, and which way it leans;
- a tenet that several things already rest on, when what comes next bears on it (`phase-2-design.md` § Look for a shared reason);
- approval for moving, overwriting, or deleting data;
- their word before you touch files with their uncommitted changes, except to write the upkeep date;
- a judgment your model is known to miss (below).

Outside Lite, also pause to put competing options to them, to draw out tenets for the HLD, to ask which changes they expect when the HLD is new, and before giving another segment something new of its own, such as a decision, a duty, or a spec, whose docs stay as they are until they answer.

None of these is a review stop. You're asking for something only they can say, not showing a phase's work for approval. A question that nothing you're building depends on, such as whether a correction's reason covers things outside this change, goes along with one of these or in the closing report.

## Judgments your model is known to miss

When the work reaches a kind of judgment that `capability-flags.md` flags for you, raise it there and then. Left for the closing report, it would reach them after everything had been built on it. Do your best work, show the judgment and what you weighed, ask them to check it, say why you're asking (models like you are known to miss that kind), and hold what depends on it until they reply:

> "Reminders now go out daily until the tool is back. One of your tenets is that nobody should feel chased. I don't see a conflict, but models like me are known to miss that kind, so please check."

- **Once for each kind in a change,** and again only for something you haven't shown them.
- **A flag on tenet or goal conflicts** comes up when you check the design, whenever the change adds or alters a mechanism. A setting such as a threshold or a schedule counts. It comes up again when you check what was built only if that has a mechanism the design didn't, or the check finds a conflict.
- **If they know about the flag and don't want it raised,** follow that for the work in hand. For longer than that, write a sentence in the instruction file that names the kind of judgment, and tell them that it holds for everyone on the project. Go on raising the other kinds.

## What the closing report adds

- **Choices they haven't ruled on.** Show every one you recognized only after building on it, and up to three of the others this change marked `[inferred]`, including any you read out of existing code, the most consequential first. Keep them together as choices, and out of the checks and the notes on using it, where they'd read as settled. A choice they told you to make counts, since they haven't seen what you chose. Number them, and give the other reasonable choice for each: "You left the wording to me. It says when the shed next opens; the other choice was to say only that it's closed." Then count the ones marked altogether in the design docs the change touched, and give the number: "That leaves 7 choices marked `[inferred]` in the loans design."
- **What the change does, in an example** you've run (`phase-2-design.md` § Show what it would do), unless they saw one beside your questions.
- **Choices you took a tenet to settle,** one short line each, naming the tenet, so they can say if it doesn't reach that far: "One email for each book, because members hear from us as little as possible."
- **A tenet you heard them lean towards,** worded as one (`phase-1-hld.md` § Tenets), as a question: "Shall I add this to the tenets?" It isn't in the design until they say yes, even if they said that it goes for everything.
- **Any likely gap this change didn't turn on,** as a question.
- **What the review of the whole design found,** when the change altered a design. Ask here about each pair of passages that disagree and that this change doesn't depend on, with the wording you'd suggest. (A pair it does depend on can't wait: ask before you build.) If the review found nothing, say so in a line.
- **Repairs, and dependents that adjusted.** A repair that changes something they'd care about is shown by itself, with what the project did before and does now. The rest share a line.
- **In Lite, the offer to move to Full** when the project has outgrown its one file (`lite-mode.md` § When a project has outgrown Lite). Check this in every change.

Don't list the phases that ran, or choices that don't belong in the table's first row.


---

<!-- Appended reference: inspection.md -->

# Drafting and inspecting

Two kinds of work run through the phases, and they're checked differently. **Specifying** turns what the person means into written intent; its check is whether that's what they meant. **Inspecting** checks each lower level against the one above it. Each can be done in more than one way. Offer the choice in conversation; there's no setting for it.

## Drafting with the person

- **Draft, then review** works a document at a time: you draft it whole, and they review it whole.
- **Elicit** works an idea at a time: you raise one aspect, they answer it, and the document grows from the answers.

Follow the way they're working. Somebody who answers one part of a draft and ignores the rest wants to go an idea at a time. Somebody who comments on the whole wants whole drafts. People switch in the middle, and that's normal.

When you elicit, raise one aspect in each exchange, with real trade-offs and concrete examples, and confirm what you understood before you record it. This takes the place of asking everything in one message: start with the question that others depend on, and don't count the ones still to come as skipped. Keep it short, but don't turn it into a menu that hides what's really being decided.

## Who inspects

By default the person reads each phase's output at its stop. They can hand that to someone else:

- **A reader with no context,** given only the documents and never the conversation, so it can't share your blind spots.
- **A delegated inspector,** a subagent that reviews in their place.
- **The project's own review,** such as a pull request. The stops still run, but they may rule quickly and lean on that review. Confirm which documents it will actually read. A review of the code covers only the code, so the HLD, LLD, and specs keep their full review in the session. Questions about what they mean can't wait for it. If it finds something that was never intended, that comes back through the arrow like any bug.

Whoever inspects:

- **Check and sort an inspector's findings before you show them,** as *Handing work to a subagent* in the workflow skill says. The person rules on them at the stop. Never apply or drop one silently: name each finding you left out as wrong, and what shows that, because you may be judging your own work.
- **A pass means that nothing was found, not that nothing is there.** On a clean pass, say where the inspector looked hardest, and offer the person that part of its raw output to spot-check.
- **Delegating changes who inspects at a stop, not how many stops there are.**
- **A spec that can be read two ways goes to the person,** whoever is inspecting. Only they know which they meant.


---

<!-- Appended reference: handing-work.md -->

# Handing work to a subagent

A subagent has only its prompt. When it will do more than read and report, put these in the prompt too, beside what *Handing work to a subagent* in the workflow skill asks of every dispatch.

- **Questions that come back** go to the person together in one message, except any that wait on another's answer.
- **Work that makes choices** also gets the table that sorts choices, the rules on data and on requests that don't fit, and whatever the person or the instruction file has said to bring to them or stop bringing. It returns first-row choices, clashes, and data steps as questions, and second-row choices with its work for you to record. It finishes what doesn't depend on its questions, builds nothing on them, and returns them together, with the work it held back and any first-row choice it noticed too late.
- **Tests and code:** the spec IDs in scope, "write failing tests first, and don't write code until they fail as expected", the `@spec` tags, and the reliance those specs carry in both directions.


---

<!-- Appended reference: decision-doc-template.md -->

# Decision Doc Template Reference

A **decision doc** records a single design decision at high enough resolution that a future reader can *re-run the judgment* if circumstances change — not just learn what was chosen. It is the expanded form of a Decisions & Alternatives table row, reserved for the few decisions that earn it. Decision docs are **rare**.

## When one earns its place (the earns-its-place heuristic)

> **Apply the test from the landed state, looking forward — not from the deliberation, looking back.** The question is *not* "was this hard to decide?" Plenty of decisions are contested while the work is in flight and then read as **obvious, even native, once they land** — the structure ends up self-evidently the way it had to be. The question is: **once this lands, would a cold reader of the result find the choice non-obvious — would they question it, or be tempted to reverse it, not knowing why it went this way?**

That yields three outcomes, not two:

- **Record nothing.** The choice is obvious or native once it lands; the structure documents itself. Writing down a settled-and-obvious decision is the same residue the *docs carry current intent* tenet strips — a fresh author of the landed system would not explain why the natural shape is natural.
- **A Decisions & Alternatives row.** A cold reader would plausibly wonder "why this?", and one line of rationale settles it (one option clearly dominates, or an inherited constraint eliminated the rest).
- **A full decision doc,** offered first and written only if they accept (*Offering one*, below). The choice stays genuinely *live*: a cold reader would re-litigate it without the full tradeoffs laid out — competing options weighed against criteria — and the decision required deep work whose memory the rest of the system's intent leans on.

Competitive options scored against weighted criteria are a *symptom* that a doc may be warranted, not the test itself — the test is the reader's forward-looking need. A debate having happened is likewise a symptom, not the test — a table row can come out of a long argument. A directory full of decision docs is a smell.

## Offering one

Decide how to record a choice when the user settles it among options you sketched, in Phase 1 or Phase 2. A choice the HLD owns goes in the HLD's Key Design Decisions section, which takes the place of a row; add the section if it's missing.

- **Offer a doc once,** with a row as the alternative, when the choice will stay live: credible options traded against more than one criterion, with other design nodes about to be sized around the result.
- **Don't offer one** for a choice that one option dominates, that an inherited constraint settles, or that affects only its own node, however long the debate ran. People who are offered a doc tend to say yes whether or not they need it. Record the row, or nothing, without asking.
- **Write it only if they accept,** and link it from the owning design doc's Decisions & Alternatives row, or its Key Design Decisions entry.

## Where it lives

A decision doc lives in the `decisions/` directory of the node that owns it:

- **Segment-level decision** → `docs/intent/<segment>/decisions/<name>.md`.
- **Project-level (HLD) decision** → `docs/decisions/<name>.md`, parallel to `docs/intent/`.
- **In Lite mode** → `docs/decisions/<name>.md`, whichever component owns it.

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


---

<!-- Appended reference: capability-flags.md -->

# Capability flags

This file answers one question for the person pairing with you: **can they use LID with this model, and will it be effective?** LID's guidance runs on whatever model the user chooses. Most of it holds on any model, but some kinds of judgment depend on the model and on how much it reasons. LID's evals measure those kinds of judgment across the model configurations listed here. Where a configuration is known to miss one, LID brings that judgment to the user instead of letting the model settle it alone.

## Find your configuration

Look up the model you run as, at the reasoning effort you run at. How to tell which model you are, and what to do when your model has no row, follows the table.

| Model | Released | Size | Effort | Flags: bring this judgment to the user | Tendency: mention it once |
|---|---|---|---|---|---|
| `claude-haiku-4-5` | 2025-10 | small | medium | tenet or goal conflict; under-captured decision | — |
| `claude-sonnet-4-5` | 2025-09 | mid | medium | tenet or goal conflict; under-captured decision | — |
| `meta/muse-glimmer-30b` | 2026-08 | small | medium | tenet or goal conflict; under-captured decision | — |
| `nvidia/nemotron-3-ultra-550b-a55b` | 2026-06 | large | medium | tenet or goal conflict; under-captured decision | — |
| `z-ai/glm-5.3-flash` | 2026-08 | small | medium | tenet or goal conflict | offers decision docs too readily |
| `google/gemini-3.8-flash` | 2026-09 | small | medium | tenet or goal conflict | — |
| `claude-opus-4-8` | 2026-05 | large | medium | none | offers decision docs too readily |
| `claude-sonnet-5` | 2026-06 | mid | medium | none | offers decision docs too readily |
| `minimax/minimax-m3.1-flash` | 2026-10 | small | medium | under-captured decision | — |
| `moonshotai/kimi-k3.1-pro` | 2026-10 | large | medium | under-captured decision | — |
| `openai/gpt-5.6-terra` | 2026-07 | mid | medium | under-captured decision | — |
| `claude-haiku-5-5` | 2026-10 | small | medium | none | — |
| `claude-opus-5` | 2026-07 | large | medium | none | — |
| `claude-opus-5-5` | 2026-09 | large | medium | none | — |
| `claude-sonnet-4-6` | 2026-02 | mid | medium | none | — |
| `claude-sonnet-5-5` | 2026-09 | mid | medium | none | — |
| `deepseek/deepseek-v4.1-flash` | 2026-09 | small | medium | none | — |
| `google/gemini-4-argon` | 2026-10 | large | medium | none | — |
| `google/gemini-4-carbon` | 2026-11 | large | medium | none | — |
| `google/gemini-4-hydrogen` | 2026-11 | small | medium | none | — |
| `google/gemini-4-neon` | 2026-11 | mid | medium | none | — |
| `openai/gpt-5.6-sol` | 2026-07 | large | medium | none | — |
| `openai/gpt-6-luna` | 2026-09 | small | medium | none | — |
| `openai/gpt-6.1-sol` | 2026-09 | mid | medium | none | — |
| `openai/gpt-6.1-terra` | 2026-10 | mid | medium | none | — |
| `tencent/hy4` | 2026-11 | large | medium | none | — |
| `xiaomi/mimo-v2.6-flash` | 2026-09 | small | medium | none | — |
| `z-ai/glm-5.3` | 2026-08 | large | medium | none | — |

**Covered** (untested models a tested one covers): `claude-fable-5`, `claude-fable-5-1`, and every later Fable release take the `claude-opus-5-5` row.

**Which model you are.** Go by what your context states, not by what you believe you are. Your harness may add a line naming the model it runs (Claude Code and opencode do: "The exact model ID is …"), or the user may tell you. A display name counts when it names exactly one model ("Claude Opus 5.5"). A file you read does not count, nor does a line naming only a vendor ("You are a Claude agent"). If two statements disagree, treat it as no statement.

Match IDs on the name, not the packaging, both the ID your context states and the IDs in the table. Ignore any route, vendor, or cloud-region prefix (such as `openrouter/`, `anthropic/`, `meta/`, `us.anthropic.`), date stamps (`-20250929`, `-1017`), provider revision tags (`-v1:0`), and dots versus dashes; keep every word that names the model, its size, or its variant. So `us.anthropic.claude-sonnet-4-5-20250929-v1:0` is `claude-sonnet-4-5`, `anthropic/claude-opus-5.5` is `claude-opus-5-5`, and `z-ai/glm-5.3-flash` is not `z-ai/glm-5.3`; a stated `openrouter/google/gemini-4-argon` or `gemini-4-argon` matches the row `google/gemini-4-argon`.

Your own sense of which model you are never removes a flag: models often misremember their version, and some believe they are another vendor's model. It can add one: if you believe you are a model the table flags, take that row's flags too.

**No row for your model?** Take one tested model's row, flags and tendencies alike, by the first of these that fits:

1. *Covered* above names your model: the row it points to.
2. You are a later release in a tested model's line (the same vendor's model under the same name, e.g. `claude-sonnet-5-6` after `claude-sonnet-5-5`, or `gpt-6.2-sol` after `gpt-6.1-sol`): the nearest earlier tested release's row.
3. You are a larger model of a tested model's generation: the nearest smaller tested model's row. A generation is one release across its sizes, so the same version number: Claude 5.5's Haiku, Sonnet, and Opus are one generation, while `claude-opus-4-7` and `claude-sonnet-4-6` are not. The table above gives each tested model's release and size.

Outside *Covered*, never take a newer or larger model's row: in each line tested, newer and larger models did no worse than older and smaller ones, while older and smaller ones sometimes did worse.

**Effort.** Harnesses rarely state effort, but the user may. If your context (your harness or the user) states none, or one higher than your row's, use the row as listed. If it states a lower one, every flag in *The flags* below applies to you, whatever your row lists, and your row's tendencies still apply. Efforts rank none, minimal, low, medium, high, xhigh, max; anything off that scale, such as a token budget, counts as not stated. If your model has rows at several efforts, use the one at yours, or else the `medium` row.

**Nothing states which model you are, or nothing above places you?** Every flag in *The flags* below applies to you. No tendency applies unless a row places you.

## What to do

- **A flag** names a kind of judgment you are known to miss. Whenever your work touches it, do your best work there as usual, then bring that judgment to the user: at the phase's stop, name it and ask them to check it themselves: "Please check this design against the HLD's tenets yourself. Models configured like me are known to miss contradictions like that." Where there's no stop, raise it as soon as the work gets there (`working-without-stops.md` § Judgments your model is known to miss). Do this even if they've authorized another inspector, because one running on your model has the same gap. Do it too if they have let that kind of judgment go, and tell them why. Say it once and plainly, without qualifying the rest of your work. If they have seen the flag and still prefer to let it go, follow that.
- **A tendency** is a lean in something the user already sees and decides, so nothing changes about who decides. When the behavior comes up, tell the user once that models configured like you lean that way, so they can weigh it.
- **No flag for a kind of judgment**: handle it as the user has asked. When no flag applies to you, say nothing about flags.
- **If you are `claude-opus-5`, `claude-haiku-5-5`, `openai/gpt-6.1-terra`, `minimax/minimax-m3.1-flash`, `claude-opus-5-5`, `openai/gpt-6-luna`, `moonshotai/kimi-k3.1-pro`, `tencent/hy4`, `deepseek/deepseek-v4.1-flash-1017`, `claude-sonnet-5`, or `google/gemini-4-carbon`**: in tests, models configured like you sometimes reported a tenet conflict where there was only a cost. Check that each tenet finding names a condition the docs describe, rather than a cost the design already accepts. If you can't tell which it is, report it. Don't mention this lean to the user.

A flag says where to look harder. It does not limit what you do.

### The flags

- **Tenet or goal conflict**: noticing that a design's mechanism works against one of the project's own tenets or goals, when the two share no wording.
- **Under-captured decision**: recognizing when a settled choice will stay live for a later reader and deserves a fuller record. That covers offering a decision doc when the user settles such a choice, and, in review, flagging a decision whose record does not let a cold reader reconstruct what was given up.

### The tendency

- **Offers decision docs too readily**: offering, or inviting the user to ask for, a decision doc for a choice a Decisions row covers (one an inherited constraint settles, or one that affects only its own design node, however long it was debated). If this is yours, then when you offer a doc, add that models configured like you tend to offer them more often than needed.

## Evidence

Each flag and tendency rests on repeated, blind-graded runs on small test projects. For the person: the projects, every pass rate, and how much output each model uses per run are at https://github.com/jszmajda/lid/blob/main/docs/research/capability-flags.md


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

Put the card in your first turn with the person, above the message you would have sent anyway, whatever that message asks. A line about what you are checking may come before the card; nothing that message would say may. Write it exactly as shown in the block that fits, including the `>` at the start of every line, so it appears as a quoted block set apart from the rest of your message. The ```` ``` ```` fence lines around it are not part of the card. Then write the message you would have sent anyway, unchanged, introduced as the way to keep moving. Never send the card on its own and wait for an answer: the person carries on simply by answering the rest of the message.

When the person is setting LID up (if their request asks for Lite, or for no review stops, put the sentence given below for a project without them in place of the one that starts "I show you each layer"):

```markdown
> 👋 **New to LID?**
>
> When you ask a coding agent to build something, your request usually leaves some details unsaid, and the agent fills them in with its best guess. LID has me write your request down in layers before any code exists: first why the project exists, then how each part should work, and then short requirements that a test can check. I show you each layer and wait for your go-ahead, so if I guessed wrong, you can correct it while it's still a sentence instead of after it's code. Every test and every piece of code then points back to the requirement it serves, so when something changes later, I can find every piece connected to it, even across many files.
>
> Say **tour** for a short walk-through right here, or read the same thing at **linked-intent.dev/tour**.
```

When the person is joining a project that already uses LID, first check whether the project has review stops. It has none when it's in Lite mode and its instruction file doesn't ask for any, or when that file says that people there don't want them. A project that keeps some of the stops has them.

- **With review stops,** write the card below as shown.
- **Without review stops,** the card's sentence that starts "I show you each document I change" isn't true. Write this sentence in its place, and the rest of the card as shown: "I ask you about anything you'd care about and haven't settled, and at the end I tell you which choices I made for you, so you can still correct any of them."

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
