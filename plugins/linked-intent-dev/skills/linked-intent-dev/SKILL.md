---
name: linked-intent-dev
description: "Guide for linked-intent development (LID). Consult for ALL code changes. Draws out what the person means, writes it down, and walks each change through six phases (HLD → LLD → EARS → edge audit → tests first → code), stopping for review between phases unless the person has chosen to work without the stops. Bugs walk the arrow like any other change. Carries each change into everything that relies on it, and asks before deciding something the person would care about. Also consult when someone asks for the LID tour, or asks how LID or one part of it works."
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

## LID-on-LID exception

Inside LID's own repository, `SKILL.md` files carry no `@spec` tags; each spec file's header points to them.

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
