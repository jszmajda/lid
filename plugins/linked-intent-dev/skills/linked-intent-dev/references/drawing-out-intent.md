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
