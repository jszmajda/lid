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
