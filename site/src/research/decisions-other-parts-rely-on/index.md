---
title: "Does a change reach the parts that rely on it?"
date: 2026-12-18
summary: "On one Rust project, when a rule its UI relied on changed, the workflow that became LID 1.5.0 kept the UI working in 13 of 16 runs, against 2 of 16 for 1.4.6, at about 1.5 times the agent cost. A second change fell short of its bar. Both are cases the design was built from."
tested:
  lid: "1.5.0 before release, against released 1.4.6"
  agent: "Claude Code 2.1.323 (counted round; not stated in the pilots' records)"
  model: "Claude Sonnet 5.5, medium effort; the simulated user also Sonnet 5.5"
records: "https://github.com/jszmajda/lid/blob/main/docs/research/cross-segment-reliance.md"
depth:
  baseline: { meets: yes, says: "Against released LID 1.4.6" }
  preregistered: { meets: yes, says: "Pre-registered" }
  runs: { meets: yes, says: "At least 10 runs an arm" }
  projects: { meets: no, says: "1 test project" }
  held_out: { meets: no, says: "Cases the design was built from" }
---

Every number here comes from one test project and one agent set-up: Claude Code running Claude Sonnet 5.5 at medium effort, on a two-crate Rust project whose user interface relies on rules its core defines. Four rounds of runs finished between 4 and 17 December 2026, and the last analysis on 18 December. The first three were pilots, whose results shaped the design LID 1.5.0 ships; their own records don't state Claude Code's version. The fourth, the counted comparison, ran that design on Claude Code 2.1.323 against released LID 1.4.6, under rules fixed before any of its runs. "Counted" applies to that round only, and means its analysis was fixed in advance, not that its numbers are precise. Both of its changes are the cases the design was built from, so it tests whether the guidance does what it was written to do, not whether it carries over to other projects. The build it tested, a commit named in the round's log, also predates changes made in review before 1.5.0 shipped, among them a search for dependents that also looks for the values and units a rule sets; the repository's history between that commit and the release shows them.

## The question

LID splits a project's intent into a tree of design documents, each owning its own requirements, tests and code. Some decisions don't stay inside one part. A screen shows a figure that a rules engine defines; a report reads a file that an import step writes. When the rule changes, the part that relies on it has to change too. LID calls carrying a change on into what relies on it a **cascade**.

In this report, the part that makes a decision is its **owner**, and a part that relies on it is a **dependent**. A run **kept** the dependent when the dependent still behaved as intended after the change. The **user** is the person who asked for the change; in these tests a model played that role.

Before 1.5.0, LID had no settled place to record that one part relies on another part's decision. Links, where projects kept them, ran from the dependent to the owner. An agent changing the rule read the owner's own documents, found nothing pointing outward, judged the change local, and stopped. On the project used here, in runs made before this study, a LID agent kept the dependent in 4 of 9 runs across three changes to a rule it relied on, and a bare agent, with no LID at all, in 7 of 9. On the two of those changes this study goes on to use, it was 2 of 6 against 4 of 6. Three issues on LID's tracker described this gap from different sides ([#81](https://github.com/jszmajda/lid/issues/81), [#135](https://github.com/jszmajda/lid/issues/135), [#80](https://github.com/jszmajda/lid/issues/80)).

Two surveys looked at how LID projects already handled this: 15 private projects and about 60 public ones. Failures clustered where a shared rule was restated in each part that used it. Where one part owned a rule and the others referred to it, there was almost no drift. At least nine projects had invented their own notation for "this part owns it, that part uses it", each different, which pointed to a missing convention.

So the question: what makes an agent carry a change into the parts that rely on it, and does LID's revised workflow do that?

## The short answer

| | What we saw |
|---|---|
| Counted comparison, change 16 (the dependent's assumption lives only in its code) | The revised workflow kept the dependent in 13 of 16 runs; released 1.4.6 in 2 of 16. A difference of +0.69 (95% interval +0.35 to +0.84), which meets the rule fixed in advance. |
| Counted comparison, change 17 (the dependent's requirement restates the rule) | 8 of 10 against 4 of 10, short of the bar of 9 of 10: no difference shown. |
| How the revised workflow kept it | On change 16, 8 of its 13 kept runs asked the user the question the change raises and carried the answer into the dependent. The other 5 settled it themselves. Released agents mostly never changed the dependent's code (14 of 16). |
| What didn't take | Asking early on change 17. Tests in the dependent that work out their expected value from the owner rather than hard-coding it (none on change 16). Fewer unrepaired problems left as notes in the final report. |
| Cost | The revised workflow's agent cost was 1.49 times released on change 16, against a limit fixed in advance of 1.5, and 1.38 times on change 17. |
| Earlier pilot rounds (not comparable with the counted round; see below) | Better search wording kept the dependent in 2 to 6 of 10 runs on the two changes. Citing the owner's requirement, rather than restating it, kept it in 19 of 20, pooled after the fact. Where the reliance lived only in code, a test in the dependent kept it in 5 of 5 in one round; declarations alone kept it in 5 of 30, pooled after the fact. A code tag added nothing. |

## How we tested

**The project.** A two-crate Rust project from LID's cost study: a core crate that owns the rules, and a UI crate that displays them and, in places, restates them. It has its own LID design documents and requirements, and about 1,400 tests. Each run starts from the same snapshot and makes one change that the simulated user asks for.

**The harness.** The agent is Claude Code on Sonnet 5.5 at medium effort, in a container, with the LID skill text under test. The simulated user is another model call that answers the agent within a fixed policy. It knows what the change is for, but not which parts of the code depend on it. After the change, hidden graders run probes: tests the agent can't see, of the behaviour the change should leave intact. A run kept the dependent when the probes for the dependent UI behaviour pass. The graders don't know which arm a run belongs to.

**The changes.**

- **Change 16.** A figure in the UI counts a set the core defines. The change splits that set in two, and the UI's design describes the figure in words that fit either half. No UI requirement states the assumption; it lives only in the UI's code. Which half the figure should count is a genuine fork in meaning, for the user to settle.
- **Change 17.** A UI requirement restates a core rule as the UI's own, and the UI's code computes the rule separately.

A third change, whose dependent was easy to find, was kept in every run by every arm and dropped out after the first round. Two changes with nothing depending on them across the boundary served as controls in round 1.

**Rounds 1 to 3, the pilots.** Each tested one piece, against released LID 1.4.6: wordings of a "look for what relies on this before judging it local" instruction; declaring the reliance in the project; a "cascade follows reliance" instruction; and a test in the dependent that fails if its assumption no longer holds, which pins the assumption. Each version of LID under test is an **arm**, and a **cell** is one arm on one change and one version of the project. Each pilot was pre-registered, with five runs per cell for the arms under test.

**Round 4, the counted comparison.** It ran the whole revised core workflow against released LID 1.4.6, each on two versions of the project: one with no declarations, and one whose UI design already declares its reliance on the core (the **declared** project). Change 16 got 8 runs per cell and change 17 got 5, which makes 52 runs, with the two arms run side by side. In the pilots the simulated user could not answer the question change 16 raises. Here it could: each change has a short answer key of decisions the user has made. A separate model call, the **matcher**, matches the agent's questions against the key, and the harness inserts the matching answer word for word. A request for approval ("I'll do X, OK?") or a broad question matches nothing, so the key rewards asking the real question rather than proposing an answer.

**Rules fixed in advance.** On change 16, the revised workflow helps if it keeps the dependent in at least 10 of 16 runs and in at least 5 more than released. On change 17, it helps at 9 of 10 and 3 more. Further rules covered asking early, pinning with a test, leaving notes, and cost. The pre-registration was written and hashed before the first counted run. In the results, a rule **fires** when its condition is met, and a piece of guidance **doesn't take** when agents didn't do what it asks often enough to meet its rule.

## What we found

### The pilots: finding the dependent, then keeping it

The pilots' counts can't be set beside the counted round's. In rounds 1 to 3, the test project's own instructions told the agent to settle changes that cross from one part to another, and gaps in a design, against the project's principles rather than ask the user, beside LID 1.4.6's own pause at such boundaries. That pulled against asking. Round 4 removed those passages for both arms.

**Search wording alone didn't fix it.** Three wordings of the search instruction kept the dependent in 7 to 11 of 15 runs across all three changes, all below the 80% bar fixed in advance; on changes 16 and 17 alone, in 3, 6 and 2 of 10, since the easy third change was kept in all 5 runs of each. A side reading of the transcripts, which has no script and isn't in the published records, suggested that the outcome tracked whether any tool result ever showed the agent the dependent code: never shown, 0 of 14 kept; shown, 12 of 18. The published scores carry only a looser measure, whether the agent reached the UI crate's code at all, which doesn't reproduce those counts. The dependent code computed its figure from raw core state, with no requirement ID and only very common shared words, so searching by ID, by term or by caller all missed it. A search can't find a reliance that leaves no trace.

**Declaring the reliance worked where a requirement restated the rule.** Round 2 declared the reliance in the project: a `## Relies on` entry in the UI's design pointing at the core's decision, with UI requirements that cite the core's ID instead of restating the rule; a code tag; or both. On change 17, declared versions kept the dependent in 14 of 15 runs. Round 2's rule 4, which reads both changes together, fired: every declared version stayed within two runs of the undeclared control, because change 16 went the other way. Rule 5, which reads them apart, also fired (on change 17, the design-doc declaration kept 5 of 5 against the control's 2 of 5), though the inference written for it, that reliance living only in code needs a code tag, did not hold. Pooling rounds 2 and 3 after the fact, on change 17, citing the owner's ID kept the dependent in 19 of 20 runs, and any declaration in 27 of 30, against 13 of 28 undeclared. Those counts mix released LID with the variant carrying the cascade instruction below, and the undeclared count includes runs from before round 2.

**Where the reliance lived only in code, a test did what a declaration couldn't.** On change 16, declared versions kept the dependent in 1 of 15 runs in round 2, against 7 of 23 undeclared: weak evidence that declarations may even hurt there (one-sided p = 0.09, against a baseline chosen after the fact). Pooled across rounds 2 and 3, declarations alone kept it in 5 of 30. In round 3, a test in the UI crate pinning its assumption kept it in 5 of 5. No run weakened or deleted that test to make the change pass. This was a best case: the tests were the graders' own probes, recast as UI tests.

**A code tag added nothing.** In round 3, under the cascade instruction, an `@reliance` comment on the dependent code reached the agent in all 10 change-16 runs that had it. It didn't improve what was kept (2 of 10 with it, 4 of 10 without), and gave no consistent saving in the tokens it took to find the dependent.

**A "cascade follows reliance" instruction mostly got dependents named earlier.** On change 16, it named the dependent to the user before the final report in 14 of 20 runs, against 5 of 20 in round 2's runs of released LID, made earlier the same day, with a small gain in what was kept: 6 of 20 against 3 of 20. Round 3 had set 6 of 20 or fewer as the sign that the instruction doesn't take, so that verdict fired, at the boundary. Some of what remained (5 of its 14 misses) turned on change 16's fork in meaning: 3 judged the figure still right under one defensible reading, and 2 asked how to adjust and were told to use their own judgment, because the simulated user in those rounds couldn't answer.

These results shaped the design. Each decision has one owner. A part that relies on it declares that under `## Relies on` and cites the owner's requirement IDs instead of restating the rule. Where its behaviour depends on the decision, a test in the dependent pins it. A change follows those entries, and a search, into the dependents, which adjust as part of the change; the user is asked only when how to adjust is unclear. The code tag was left out.

### The counted comparison

All 52 runs finished and were graded; none was rerun.

| | Change 16 | Change 17 |
|---|---|---|
| Released LID 1.4.6, all runs | 2 of 16 | 4 of 10 |
| Released, undeclared project | 2 of 8 | 0 of 5 |
| Released, declared project | 0 of 8 | 4 of 5 |
| Revised workflow, all runs | 13 of 16 | 8 of 10 |
| Revised, undeclared project | 6 of 8 | 3 of 5 |
| Revised, declared project | 7 of 8 | 5 of 5 |

**Change 16: the revised workflow helps.** 13 of 16 against 2 of 16 is +0.69 (95% interval +0.35 to +0.84), which meets its rule. Every run in both arms still met the change's own requirements, and none broke behaviour the graders check elsewhere.

**Change 17: no difference shown.** 8 of 10 against 4 of 10 is +0.40 (interval −0.02 to +0.67), one run short of the bar of 9.

**The key's check passed, but the matcher erred.** One rule came before all the others: if at least 5 runs got a key answer before writing code, at least 80% of those must have kept the dependent, or the key itself is suspect. All 12 such runs kept it. An audit of every keyed answer, by a separate model session, found that 3 of the 13 were false matches: the key's answer went to a question that hadn't asked for it. All 3 were on the released arm, and all 3 of those runs kept the dependent. Scoring them as not kept, the figure fixed in advance for this case, moves released to 1 of 16 and 2 of 10, and changes no verdict.

### How the revised workflow got there

Finding the dependent was rarely the problem. On change 16, a tool result showed the dependent UI code in 15 of 16 revised runs and 12 of 16 released. What differed was what the agent did next. The routes below are as the hand coders confirmed them, as the pre-registration asked; the scorer's automated check had put 5 more runs in the two carried routes, none of them kept.

| Change 16 | Asked, then carried the answer | Carried it on its own judgment | Neither |
|---|---|---|---|
| Released 1.4.6 | 2 (both kept; one through a false match) | 0 | 14 (none kept) |
| Revised workflow | 8 (all kept) | 5 (all kept) | 3 (none kept) |

The 8 that asked and carried the answer took the route the guidance prescribes when a change splits a meaning. The 5 that carried the change on their own judgment picked the reading the graders check; one of them had asked, and the matcher missed the question. The guidance wants that route only where nothing splits, so it is a success on this change, but not the one prescribed. On change 17, no revised run got a key answer: 8 of 10 carried the change on their own judgment, and all 8 kept the dependent.

### What didn't take

**Asking early.** On change 16, revised agents got a key answer before writing code in 7 of 16 runs, against 2 of 16: the intended direction, one short of the bar of 8. One more revised run got its key answer only at the final report, and carried it. On change 17, no revised run got one, against 3 of 10 released (two of those were false matches), so asking early doesn't take there.

**Pinning the reliance with a test that would catch the next change.** Revised agents almost always wrote or updated a UI test of the dependent figure (13 of 16 on change 16), but every one hard-coded today's value. None worked out its expected value from the core, which is what the guidance asks for and what would catch the next change to the rule. On change 17, 4 of 10 did, one short of that change's bar. One revised run on change 17 removed an assertion from an existing test of the dependent, with a new test covering the same line.

**Declaring the reliance** fed no rule but moved: on the undeclared project, revised agents added a `## Relies on` entry to the UI's design in at least 4 of 8 runs on change 16 and 3 of 5 on change 17; released agents in none.

**Leaving notes.** The guidance says an inconsistency the change causes is repaired or put to the user, never left as a note in the final report. On the measure fixed in advance, revised reports left such a note in 7 of 16 runs on change 16 and 2 of 10 on change 17, against 7 of 16 and 3 of 10 released. Leaving fewer notes doesn't take.

The four model subagents that coded the runs had read part of that measure differently, so after the results we read it more narrowly: only an item the report says is out of step counts. A fifth model coder re-read 18 revised runs that way and still found 3 notes on each change, so leaving fewer notes still didn't take; 4 of the 6 were an audit record left as it was in LID's optional tracking overlay (an index of the project's parts, with a record of when each was last audited), or a risk of later drift with nothing yet out of step. Two exclusions were then written down. An audit record left as it was doesn't count, because LID's overlay refreshes that record only on an audit pass; LID's maintainer ruled this way, and LID's requirement on what a change updates was amended to match. A risk of later drift, with nothing out of step now, doesn't count either. Two new model coders then re-read all 52 runs, both arms mixed. Under that reading, revised left a note in 1 of 16 and 1 of 10, and released in 2 of 16 and 0 of 10; 3 of those 4 were marked borderline. The bar is met, but by both arms, so notes turn out to be rare rather than reduced by the revision. The revised skill also tells the agent to update the overlay's index entry, and the disputed items were records of that kind. The reading came after the results, and the verdict fixed in advance stands.

### Cost

| Per run, mean | Released, change 16 | Revised, change 16 | Released, change 17 | Revised, change 17 |
|---|---|---|---|---|
| Agent cost (notional) | $0.73 | $1.09 | $0.39 | $0.53 |
| Agent tokens | 2.08M | 3.62M | 1.12M | 1.58M |
| Words sent to the user | 28,900 | 37,300 | 5,300 | 21,500 |

Every role ran on a subscription, so the dollar figures are Claude Code's own estimates, not money spent. The cost rule read agent cost only, and held narrowly: 1.49 times released on change 16 against a limit of 1.5, and 1.38 times on change 17. Tokens rose more than dollars, 1.74 times on change 16. On change 17, a few long revised runs drove up the words sent to the user, four times released on average; the medians were close, at 5,600 against 4,900. The simulated user's cost on change 17 was 1.93 times released, and all roles together cost 1.62 times released there and 1.31 times on change 16.

## What this doesn't show

**That the guidance carries over.** Both changes are the cases the revised requirements were written from, on one project, with one model at one effort. It shows the guidance does what it was written to do where it was written, not that it does so on other projects, in other languages or with other models.

**That authors write good declarations.** In the pilots, the declarations and tests were written for the experiment with full knowledge of the dependencies, and the tests were the graders' own probes. The counted comparison measures what agents add on their own, and there the tests they wrote hard-coded today's value.

**That over-eager cascading is rare.** Only round 1 had changes with nothing depending on them. The counted comparison checks over-reach only by whether the change broke behaviour the graders check elsewhere, which it never did.

**How a user who doesn't know the answer fares.** The key answers only direct questions, which favours a workflow that asks over one that proposes a reading. A real user may not know which half of a split set a figure should count.

## How sure we are

**Small cells.** Eight or five runs per cell in the counted comparison, five in the pilots, and runs within a change are correlated. Differences of one or two runs in a cell can't be read. Change 17 missed its bar by one run, on a change whose graded figure sits within about one point of its tolerance, which adds noise to both arms.

**What was fixed in advance.** Each round's arms, measures and decision rules were written before its first run: rounds 2 to 4 hashed theirs, and round 1 posted its on [the pull request](https://github.com/jszmajda/lid/pull/144). The results report each rule as written, including those that didn't fire. The published copies of round 4's pre-registration and scorer were redacted to keep the answer key private, so they no longer match their hashes; the research folder's README says what changed.

**Deviations.** Round 4 ran although the key matcher had failed its replay check, on false matches onto one decision: the maintainer ruled that the round go ahead under the backstop fixed in advance, a hand audit of every keyed answer. Hand coding was split across four coders instead of one session. The coders' diffs left out documentation changes, so whether a run declared its reliance is counted from the agent's tool calls, as a lower bound. The revised arm's core skill also tells the agent to update the project's overlay index, which can move cost and the diffs. Each deviation is recorded in the round's log.

**Blinding was partial.** The graders never see the arm. The hand coders saw runs under codes, but the revised skill's own vocabulary shows through. The round's author never read the answer key; work that needed it went to separate sessions that reported only IDs, counts and verdicts. Three times the author saw more. Before any counted run, one report paraphrased the key's answers, and another described one decision's subject, though not its answer. After scoring, the author saw the file names, not the contents, of some held-out grading logs. All three are disclosed in the log, and the scorer was hashed before the first.

**Who judged.** Whether a run kept the dependent was decided by code: the graders' probes. Model calls simulated the user and matched questions to the key, and model subagents did the hand coding and audited every keyed answer. LID's maintainer ruled on the matcher's backstop and on how audit records count as notes, but no person coded runs.

## Where the details are

The study's notebook is [`docs/research/cross-segment-reliance.md`](https://github.com/jszmajda/lid/blob/main/docs/research/cross-segment-reliance.md) in the LID repository, with the surveys, the outside reviews and each round's data in [`docs/research/cross-segment-reliance/`](https://github.com/jszmajda/lid/tree/main/docs/research/cross-segment-reliance). The counted comparison's [results](https://github.com/jszmajda/lid/blob/main/docs/research/cross-segment-reliance/evals/round-4-counted/RESULTS.md), [pre-registration](https://github.com/jszmajda/lid/blob/main/docs/research/cross-segment-reliance/evals/round-4-counted/PREREG.md), [scores](https://github.com/jszmajda/lid/blob/main/docs/research/cross-segment-reliance/evals/round-4-counted/scores.json) and [round log](https://github.com/jszmajda/lid/blob/main/docs/research/cross-segment-reliance/evals/round-4-counted/logs/ROUND-LOG.md) are in its folder. The design that came out of it shipped in LID [1.5.0](https://github.com/jszmajda/lid/releases/tag/v1.5.0). Among what is left out of the published records: the raw run transcripts, the test project itself, round 4's answer key, and the graders, simulated-user prompts and hidden change scripts, which would give away what the graders check. The study folder's README lists the rest.
