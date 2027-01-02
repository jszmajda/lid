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
