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
