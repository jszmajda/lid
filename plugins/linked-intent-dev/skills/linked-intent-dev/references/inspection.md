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
