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
