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
