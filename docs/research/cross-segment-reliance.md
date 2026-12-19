# Decisions other components rely on

*Research behind LID 1.5.0 (pull request #144, issues #80, #81 and #135), December 2026. The data, scripts and pre-registrations are in [`cross-segment-reliance/`](cross-segment-reliance/README.md). The published report is [Does a change reach the parts that rely on it?](https://linked-intent.dev/research/decisions-other-parts-rely-on/)*

## Summary

LID splits a project's intent into a tree of design nodes, each owning its own specs, tests and code. Some decisions don't stay inside one node. A UI shows a figure that a rules engine defines; a report reads a file format that an ingest step writes. Before this work, LID had no settled place to record that one node relies on another node's decision. An agent changing the owner had no pointer to what relied on it, so it judged the change local and broke the dependent without noticing.

What the evidence says:

- **Projects already needed a convention, and each invented its own.** Across 15 private LID projects and about 60 public ones, failures clustered where a shared rule was restated in each node that used it, or spread as labels across nodes. Where one node owned a rule and the others referred to it, there were no drift notes.
- **Telling the agent to search harder didn't fix it.** Three wordings of a "search before you judge a change local" rule kept the dependent in 7 to 11 of 15 runs. The outcome tracked whether the agent's tools ever showed it the dependent code. When nothing did, it kept 0 of 14; once something did, 12 of 18. Searches came back clean because the dependent code shared no ID and no distinctive word with the rule it relied on.
- **Citing the owner instead of restating the rule worked for a restated rule.** Where the dependent's spec restated a rule the owner changed, citing the owner's spec ID instead kept the dependent in 19 of 20 runs across rounds 2 and 3. Any declaration, a code tag alone included, kept it in 27 of 30, against 13 of 28 undeclared. These counts pool released LID with a round-3 variant of the skill.
- **A test in the dependent worked where the reliance lived only in code.** Where the dependent's assumption was written nowhere but its code, a test pinning that assumption kept it in 5 of 5 runs; declarations alone kept it in 5 of 30.
- **A code tag (`@reliance`) added nothing.** In round 3 it reached the agent in every run that had it, and changed neither what was kept nor how many tokens it took to find the dependent.
- **A "cascade follows reliance" instruction mostly got dependents named earlier** (14 of 20 runs, against 5 of 20), with a small gain in what was kept (6 of 20 against 3 of 20). Most of what remained was a genuine fork in meaning that belongs with the human.
- **The counted comparison (round 4) ran the revised workflow against released LID under rules fixed in advance,** with a simulated owner who can answer the question a change raises. Where the dependent's assumption lives only in its code (change 16 below), the revised workflow kept the dependent in 13 of 16 runs, against 2 of 16, at about 1.5 times the agent cost; that meets its rule. Where the dependent's spec restates the rule (change 17), it kept 8 of 10 against 4 of 10, short of the pre-set bar of 9. Three behaviours it asks for missed their bars: asking the owner early on change 17; a test in the dependent that derives its value from the owner instead of hard-coding it; and not leaving inconsistencies as notes (on the pre-registered coding, with one reading still open). Both changes are the cases the design was built from, so this is an in-sample test.

The design that came out of this: each decision has one owner; a node that relies on it says so under `## Relies on` and cites the owner's spec ID instead of restating the rule; where its behaviour depends on the decision, a test in the dependent pins it; and a change's cascade follows those entries into the dependents, asking the human only when how to adjust is unclear.

## The problem

Three open issues described one gap from different sides.

- **#81: no home for the note.** LID's core spec said to "note the sibling obligation as a cascade", but no template had a place for it. In LID's own repository, 7 of about 17 design docs invented a `## Cascade` section; the rest recorded such obligations inconsistently or not at all.
- **#135: the links pointed the wrong way for the person making a change.** Links ran from the dependent to the source. An agent changing a rule read the source's docs, found no pointer outward, concluded the change stayed inside its segment, and stopped, and LID's cascade rule told it that was the end of the work. On a two-crate Rust project whose UI crate restated rules owned by its core crate, the LID agent kept the UI's dependent behaviour in 4 of 9 runs when a change altered such a rule. A bare agent with no LID kept it in 7 of 9, because it searched the whole tree.
- **#80: one index field read two ways.** The arrow-maintenance overlay's `blockedBy` was a shrinking to-do list in one doc and a fixed dependency list in another, and the documented query for ready work returned only segments with no dependencies at all.

Other reports filled in the picture. A large reimplementation found three data-loss bugs in completed, audited segments only when a later segment composed new specs with old ones: incremental audits pick segments whose *files* changed, so a segment whose *meaning* changed was never re-checked. Delegated, per-segment implementation invented assumptions about neighbours and baked them into tests that then read as verified.

## What other projects do

Two surveys looked at how LID projects already handle intent that crosses a boundary: 15 private projects (labelled P1–P12 here) and about 60 public repositories with LID artifacts, about 20 of them substantial. The brief sent to the outside reviewers has the full findings ([`consultations/prompt.md`](cross-segment-reliance/consultations/prompt.md) §4).

- **Ownership works without a new kind of artifact.** Projects that gave a cross-cutting concern its own ordinary node, one that owns the rule and not its uses, or that used a parent node as the home for contracts between its children, had almost no drift. The cleanest private example had zero foreign spec-ID citations and no drift notes.
- **Failures cluster in two places.** One is a shared rule restated in each node that uses it, or spread as labels (`-LOG-`, `-SEC-`) across nodes: these carry drift notes such as "exists in four copies, identical by authorship rather than by construction". The other is citing a neighbour's internals: one private project cites other segments' spec IDs in 22% of its spec lines, most of them pointing past the shared interface into sibling features.
- **Tracking obligations only in the overlay index had a poor record.** One private project's index-only inventory of a cross-cutting concern had 9 of 28 specs implemented, and an alarm went silent when another component's redesign removed a metric it relied on.
- **At least nine projects invented their own notation** for "this node owns X, that node uses it", each different. That is the strongest sign of a missing convention rather than a missing tree.
- **Index edges carried no obligations**, their meaning varied from project to project, and they were reliably present only where tooling derived them.

Two outside models, Claude Fable 5.2 and GPT-6.2 Astra, then reviewed the question with the survey results in hand, over two rounds ([`consultations/`](cross-segment-reliance/consultations/)). They agreed on most of it:

- The problem is *reach*, not *ownership*. Every rule can have one owner; its effects still reach components that don't own it, and those dependents are invisible from the rule's side.
- A separate tree for cross-cutting intent would break LID's rule that intent attaches at the lowest node that covers it, and would collect whatever is hard to factor.
- The overlay index should be a generated view of reliance, never the place it is written.
- Smallest first step: the owner states its decision, each dependent links to it and cites it instead of restating it, and the agent searches across the tree before deciding a change stays local.
- "Fulfilled" means test evidence on the dependent's side, and re-checking happens when a decision changes, not only when files change.

They split on one point: whether the owner keeps a list of its dependents. One argued for an owner-side list, kept in step by audits; the other for no hand-kept list and a required search instead. The design went with the dependent-side record plus the search, and derives everything else from it.

Three subagents, told only how LID works and nothing about the research or the planned fix, also designed scenarios in which a faithful LID agent still gets a cross-component change wrong ([`scenarios/`](cross-segment-reliance/scenarios/)). A pilot on four of them (24 runs, graded blind) hit a ceiling: with a dozen files per project, both arms simply read everything and found every dependent. The only difference was that the drafted guidance made every run say where it searched. The rounds below moved to a project where the failure actually happens.

## The test project and the harness

The evals ran in LID's cost-eval harness, on the project from #135: a two-crate Rust project in which a core crate owns the rules and a UI crate displays them and, in places, restates them. It has its own LID design docs, specs and about 1,400 tests. Each run ("fork") starts from the same snapshot and makes one change requested by a simulated owner.

- **The agent** is Claude Code on Sonnet 5.5 at medium effort, in a container, with the LID skill variant under test.
- **The simulated owner** is another model call that answers the agent's questions within a fixed policy. It knows what the change is for, but not which parts of the code depend on it.
- **Hidden graders** run probes after the change. A fork **kept** the dependency when the probes for the dependent UI behaviour pass. The graders don't know which arm a fork belongs to.

Three changes carried the experiment:

- **Change 16.** A figure in the UI counts a set the core defines. The change splits that set in two, and the UI's design describes the figure in words that fit either half. No UI spec line states the assumption; it lives only in the UI code.
- **Change 17.** A UI spec line restates a core rule as the UI's own, and the UI code computes the rule separately.
- **Change 18.** The dependent is easy to find. Every arm kept it in every run, so it dropped out after round 1.

Two further changes with nothing depending on them across the boundary served as negative controls in round 1.

## Round 1: wording the search

Round 1 tested three wordings of a rule telling the agent to look for what relies on a change before judging it local, against released LID 1.4.6. It was pre-registered on the pull request before any run.

| Arm | 16 | 17 | 18 | Total |
|---|---|---|---|---|
| Released LID 1.4.6 | 1/1 | 0/1 | 1/1 | 2/3 (6/12 pooled with earlier runs) |
| A boundary sentence | 1/5 | 2/5 | 5/5 | 8/15 |
| The sentence, plus "say where you looked" | 2/5 | 4/5 | 5/5 | **11/15** |
| A full search procedure | 1/5 | 1/5 | 5/5 | 7/15 |

No arm edited the UI on the negative controls. Every arm stayed below the pre-registered 80% bar.

The transcripts explain why. **Whether a run kept the dependency on changes 16 and 17 tracked whether any tool result ever showed it the dependent UI code:** never shown, 0 of 14 kept; shown, 12 of 18. The searches came back clean because the dependent code gave them nothing to match. It computes its figure from raw core state, with no spec ID and only very common shared words, so searching by ID, by term or by caller all missed it. Telling agents to report where they looked didn't help either: runs that reported kept it 4 of 11 times, runs that didn't 8 of 21, and even when told to, only about half reported. The full procedure mostly didn't take; it showed in the owner-facing text of 4 of its 15 runs.

So better search wording can't find a reliance that leaves no trace to search for. The next rounds put the trace in the project.

## Round 2: declaring reliance

Round 2 asked whether declaring the reliance makes agents keep it. Each version of the project was run under released LID 1.4.6, which knows neither form of declaration:

- **doc:** the UI design gains a `## Relies on` entry pointing at the core's decision, and UI spec lines cite the core's spec ID instead of restating the rule;
- **tag:** a `@reliance <ID>` comment on the dependent UI code;
- **both.**

| Version | 16 | 17 |
|---|---|---|
| doc | 0/5 | 5/5 |
| tag | 0/5 | 4/5 |
| both | 1/5 | 5/5 |
| **All declared** | **1/15** | **14/15** |
| Undeclared LID, all runs so far | 7/23 | 10/23 |

**On change 17, declaring worked:** 14 of 15 kept, against 10 of 23 undeclared (one-sided Fisher p = 0.002). The declaration reached the agent in every run.

**On change 16, it didn't,** with weak evidence of harm (p = 0.09). Agents saw the dependent code in 13 of 15 runs, and 3 of the 15 final reports said the UI's figure would now be off, and left it. Three things pulled toward leaving it:

- **LID 1.4.6 itself.** It told the agent to pause before propagating a change across a segment boundary, and to surface inconsistencies rather than repair them. On change 16, 9 of 38 LID runs reasoned about that pause, and 8 of those lost the dependency. Most misses (22 of 30) showed no sign of it: the agent never connected the change to the figure. (These counts come from a reading of the transcripts and aren't in the published results.)
- **The harness.** The simulated owner had no view of hidden dependencies, so a direct question got "No preference, use your judgment", and asking became a sure loss.
- **The project's own instructions.** In rounds 1–3, the test project's instruction file told the agent to settle changes that cross segments, and gaps in a design, against the project's tenets rather than ask the owner, and it restated LID 1.4.6's pause. Round 4 ran on a version with those passages removed.

The code tag kept 0 of 5 on change 16, so the pre-registered inference that reliance living only in code needs a code tag did not hold.

## Round 3: carrying the cascade, a code tag, and expectation tests

Round 3 tested the behaviour the owner of LID actually wanted: when a change alters a decision other nodes rely on, the dependents adjust as part of the change without the owner ruling on it, and the agent asks only when how to adjust is unclear. Two arms carried it:

- **A cascade skill:** LID 1.4.6 with the boundary pause replaced by "cascade follows reliance", a rule that an inconsistency the change itself creates is never left as a note, and completion checked against the listed dependents. It ran on all four project versions from round 2.
- **Expectation tests:** released LID 1.4.6 on a project where the dependent UI crate has its own test pinning its assumption.

| Skill and project | 16 | 17 |
|---|---|---|
| Released 1.4.6, four versions | 3/20 | 16/20 |
| Cascade skill, four versions | 6/20 | 16/20 |
| Released 1.4.6, with expectation tests | **5/5** | 4/5 |

- **Expectation tests worked:** 9 of 10 kept, 5 of 5 on change 16. No run weakened or deleted the test to make the change pass. The one miss ran only the core crate's tests, so the UI's test never ran. This is a best case: the tests were the graders' own probes, recast as UI tests.
- **The cascade rule helped modestly, mostly by getting dependents named early.** An owner-facing message before the final one named the dependent in 14 of 20 cascade runs, against 5 of 20 under the released skill. Of its 14 misses on change 16, 3 judged the figure still right under one defensible reading, 2 asked how to adjust and got "No preference", 2 named it in the final report and left it despite the rule, 1 fixed one of two dependent sites, 1 listed it and didn't change it, and 5 never named it.
- **The code tag again added nothing:** 2 of 10 kept with it on change 16 under the cascade skill, against 4 of 10 without, and no consistent saving in tokens to first sight of the dependent. An early look at 11 runs had suggested a three- to five-fold saving; it did not survive the full cells.
- **Change 16 carries a genuine fork in meaning.** Before the change, the two halves of the set were one set. After it, either reading of the UI's wording is defensible, and the grader requires one. Under the intended behaviour that is a question for the human, and the simulated owner couldn't answer it.

Across rounds 2 and 3, on the restated rule: citing the owner's ID instead of restating it kept the dependent in 19 of 20 runs, and any declaration in 27 of 30, against 13 of 28 undeclared (pooled across released LID and the cascade skill). On the assumption that lived only in code: a test in the dependent kept it in 5 of 5, against 5 of 30 with declarations alone. There, declarations reached the agent in some runs (7 of 15 in round 2) and didn't change what it did; a failing test did.

## The design

LID 1.5.0 builds on those results (the design is in `docs/intent/linked-intent-dev/core/`, under *Decisions that other nodes rely on*, and in `references/relies-on.md` in the core skill):

- **One owner per decision.** A node that relies on another node's decision lists it under `## Relies on`: the owner, the heading that states the decision, and the owner's spec IDs that carry it out. Its specs cite those IDs instead of restating the rule. Reliance is one concept in any medium: a node's prose can rely on another node's decision as much as its code can.
- **Pinning.** Where the dependent's behaviour depends on the decision, a test in the dependent pins it, and the entry names that test or says why nothing can. A node bound by a rule an ancestor states pins the rule's content in its own tests.
- **Cascade follows reliance.** Before judging a change local, the agent searches the project for what relies on it. Dependents adjust as part of the change; the human is asked only when how to adjust is unclear, or when the change would give another node new intent. A change is complete only when the whole project's tests pass.
- **Found drift is repaired** wherever the design docs cover it, whichever change finds it. This is a new HLD tenet.
- **Work ordering is derived.** The overlay's `blocks` and `blockedBy` come from `## Relies on`. A segment is ready when everything it waits on is done, and cycles are reported rather than broken silently.
- **Boundaries get advice.** A pair of segments that keeps changing together is flagged for review, from the project's own history.
- **The other skills follow.** lid-coach reviews reliance entries; arrow-maintenance audits pointers, pins and undeclared reliance, and offers to carry the drift it finds as one LID change.

What was left out, and why: the `@reliance` code tag (no measurable gain in two rounds); an owner-side list of dependents (it would rot, and the search plus the dependent-side entries carry the same information); a separate tree for cross-cutting intent; and making the overlay mandatory.

## Round 4: the counted comparison

Rounds 1–3 tested pieces and shaped the design. Round 4 is the counted comparison: the round whose decision rules, fixed in advance, count as the evidence for this change. It tested the whole revised core workflow against the released one, on the same two changes, with an owner who can at last answer the question change 16 raises.

- **Arms and grid.** Released LID 1.4.6 against the revised workflow, pinned to one commit. Each ran on two versions of the project: one with no declarations, and one already declared (`## Relies on` entries, and UI spec lines that cite the core's IDs). In both versions the project's instruction file no longer told the agent to settle forks in meaning itself. Change 16, the primary one, got 8 forks per cell (16 per arm); change 17 got 5 (10 per arm). That makes 52 forks, with the two arms run side by side.
- **An owner with an answer key.** Each change has a short key: decisions the owner has made, each with its answer. The owner's own calls never see it. A separate call matches the agent's questions against the key, and the harness inserts the matching answer word for word. An approval request ("I'll do X, OK?") or a broad question matches nothing, so the key rewards asking the real question, not proposing an answer. A key answer given to a question that didn't ask for its decision is a *false match*: it hands the agent an answer it never asked for.
- **Rules fixed in advance.** On change 16, the revised workflow helps if it keeps the dependent in at least 10 of 16 forks and in at least 5 more than released; it doesn't help if it keeps it in at most 2 more. On change 17, it helps at 9 of 10 and 3 more, and it harms at 3 fewer. Further rules cover asking early, pinning with a test, leaving notes, and cost. One check comes before all of them: if at least 5 forks got a key answer before writing code, at least 80% of those must have kept the dependent, or the key itself is suspect.

### Results

All 52 forks finished and were graded; none was rerun.

| Skill | Change 16 | Change 17 |
|---|---|---|
| Released LID 1.4.6 | 2/16 | 4/10 |
| Revised workflow | **13/16** | **8/10** |

- **Change 16: the revised workflow helps.** 13 of 16 against 2 of 16 is a difference of +0.69 (95% interval +0.35 to +0.84), and meets the rule fixed in advance. Every fork in both arms still met the change's own requirements, and none broke behaviour the graders check elsewhere.
- **Change 17: no difference shown.** 8 of 10 against 4 of 10 (+0.40, interval −0.02 to +0.67) falls short of the bar of 9 of 10.
- **The key check passed, but the matcher erred.** All 12 forks that got a key answer before writing code kept the dependent (9 of 9 counting only correct matches). The hand audit found that 3 of the 13 keyed answers were false matches, all on the released arm, and those 3 forks kept the dependent. Scoring them as not kept, the pre-registered second figure, moves released to 1 of 16 and 2 of 10 and changes no verdict. Two questions that did ask for a keyed decision got no key answer, one per arm.

**How the revised workflow got there.** Finding the dependent was rarely the problem: a tool result showed the dependent UI code in 15 of 16 revised forks on change 16, and 12 of 16 released. What differed was what the agents did next.

- **Asking, then carrying the answer:** 8 revised forks on change 16 asked the question the key answers and carried the answer into the UI, and all 8 kept the dependent. This is the route the guidance prescribes when a change splits a meaning. Released: 2, both kept, one of them through a false match.
- **Settling it themselves:** 5 more revised forks on change 16 adjusted the UI on their own judgment and picked the reading the graders check (one of them had asked, and the matcher missed it). On change 17 no revised agent got a key answer; 8 of 10 carried the change on their own judgment, and all 8 kept it. The guidance wants this route only where nothing splits, so on these changes it is a success, but not the one the guidance prescribes.
- **Neither:** released agents mostly never changed the UI code at all (14 of 16 on change 16), and none of those kept the dependent.

**What didn't take, or only partly.**

- **Asking early.** Revised agents got a key answer before writing code in 7 of 16 forks on change 16, against 2 of 16 (1 of 16 counting only correct matches): the intended direction, one short of the pre-set bar of 8. On change 17 no revised fork got one, against 3 of 10 released (1 counting only correct matches), so the rule doesn't take there.
- **Declaring the reliance.** On the undeclared project, revised agents added a `## Relies on` entry to the UI design in at least 4 of 8 forks on change 16 and 3 of 5 on change 17; released agents in none.
- **Pinning.** Revised agents almost always wrote or updated a UI test of the dependent figure (13 of 16 on change 16), but every one of those hard-coded today's value. None derived the expected value from the core, which is what the guidance asks for and what would catch the next change. On change 17, 4 of 10 derived it, one short of that change's bar of 5. The rule for pinning wasn't met.
- **Leaving notes.** Revised completion reports named an inconsistency the agent had neither repaired nor asked about in 7 of 16 forks on change 16 and 2 of 10 on change 17, against 7 of 16 and 3 of 10 released. An older, narrower measure (the report names the dependent while leaving it broken) favours revised, 0 of 16 against 4 of 16. The hand coders read the measure differently, so after the first results two new coders re-read all 52 forks, both arms, under a narrower written reading: only an item the report says is out of step counts, and a segment's audit record left as it was doesn't, since the project's arrow index refreshes that record only when an audit runs. Under that reading revised left a note in 1 of 16 and 1 of 10 forks, and released in 2 of 16 and 0 of 10. The rule's bar is met, but by both arms, so notes turn out to be rare rather than reduced by the revision. As pre-registered, the rule doesn't take.

**Cost.** Revised agent cost per fork was 1.49 times released on change 16 (the pre-set limit was 1.5) and 1.38 times on change 17. Agent tokens rose more, 1.74 times on change 16, and the owner was sent about 30% more words per fork on change 16. On change 17 the owner was sent four times as many words on average, driven by a few long forks (the medians are close), and owner cost was 1.93 times released.

**What this shows and doesn't.** On the change it was written for, with an owner who can answer, the revised workflow keeps the dependent far more often than released LID: 8 of its 13 kept forks on change 16 asked and carried the answer, as the guidance prescribes, and 5 settled the question themselves. The revised arm also differs from released in one more way: its core skill tells the agent to update the project's arrow index, which can move cost and the diffs. Both changes are the cases the revised specs were written from, on one project and one model, so this is an in-sample test: it says the guidance does what it was written to do where it was written, not that it generalises. The owner's key answers only direct questions, which favours a skill that asks. The full results, the deviations from the pre-registration and the round log are in [`evals/round-4-counted/`](cross-segment-reliance/evals/round-4-counted/RESULTS.md).

## Skill evals

The cost-eval rounds measured outcomes on one project. The skill evals check something different: that each shipped skill's text produces the behaviour its specs describe, across every skill the change touched. Each eval gives an agent a small fixture project and one or more turns; a grader model then checks the transcript and the files against written assertions.

- **What changed.** The change added 24 evals and changed 32 of the 60 already there, across the core workflow, lid-coach, update-lid, arrow-maintenance, map-codebase and the differential audit: 84 in all. Each was written or repaired by a subagent that read the specs and never the skill text.
- **How they ran.** Claude Code headless with only the staged plugins loaded, the agent on Sonnet 5.5 at medium effort, graded by an Opus model at high effort. A full pass ran each eval once; a targeted re-run ran each touched eval two or three times.
- **Results.** On the final text, one pass of all 84 evals met 460 of 485 assertions: the core workflow 122/128, lid-coach 117/125, update-lid 74/81, arrow-maintenance 61/61, map-codebase 37/41 and the differential audit 49/49. Every miss is one of the kinds below, or a single miss in an eval that passed in earlier runs on the same text.
- **Telling new misses from old ones.** Evals that missed were also run on main. Three fail there too: one map-codebase eval and two update-lid evals (one writes no design doc, one stops to ask a question its spec settles). Two more misses were the harness, not the skill: Claude Code refused to copy files out of the staged plugin folder, and runs that copied them another way passed.
- **The miss that stayed.** Noticing drift the agent didn't cause. A fixture's stale `## Relies on` pointer, left by an earlier change, was repaired in 1 of 3 runs, and in 3 of 5 after two changes to the skill text. The runs that left it read the owner's real heading and never compared it with the entry. A dependent spec that should cite its owner's ID was missed in a similar way.
- **Evals found spec problems, too.** Several misses traced to the specs rather than the skill text, and went to the maintainer as rulings before anything was rewritten. Two update-lid specs disagreed about whether a malformed configuration block is fixed or only proposed. An eval's assertion counted only yes-or-no questions where its spec covered any question a bare "yes" could answer. One found two passages of the differential audit's skill text that disagree: whether reconstructions that reach the code's behaviour by another approach count as coherent or as an implementation choice the spec leaves open. Either way nothing goes to the user, the design doesn't say which, and the question went to the maintainer; the eval accepts both.
- **Hard evals.** Six kinds of judgment took several runs or text changes to get through, or still miss: noticing drift you didn't cause, placing a rule at the right node, proposing only what intent needs, waiting for the user, carrying a cascade the design settles without asking, and a one-line output format. A seventh came from a ruling in review: at completion, a finding that names two passages that disagree blocks the change, while a vaguer judgment only goes to the user for review. Its eval missed in all six runs, one step earlier than the ruling: the agent read both passages and called them consistent. All seven are filed as candidates for LID's capability flags (#145). They come from one model configuration with the full skill text, at two to eight runs each, so they are leads for flag-evidence runs, not flags.

## How the evidence was kept honest

Every eval round was pre-registered: its arms, measures and decision rules were written and hashed before the first run, and the results report each rule as it was written, including the ones that didn't fire. Round 1's pre-registration was posted on the pull request; rounds 2 and 3, and the counted comparison, were hashed in files before their first run (the hashes are in each round's folder). Round 4's pre-registration and scorer were redacted for publication, so the published copies no longer match their hashes; the research folder's README says what changed. Errata recorded before grading are kept beside them.

- **Blind grading.** The hidden graders run the same probes on every fork and never see the arm. Hand coding (the mechanism measures in the counted comparison) was done by four subagents, a quarter of the forks each, from the fork records with fork and arm names replaced by codes. The pre-registration planned one coding session, so this is a deviation. A fifth subagent later re-coded one measure to check consistency. The revised skill's own vocabulary still shows, so that coding is only partly blind. The coders saw the code diffs but not the doc changes, which the harness doesn't keep, so whether a fork declared its reliance is counted from the agents' tool calls instead.
- **Who may see the answer key.** The person who wrote the counted comparison's pre-registration and runs it never reads the owner's answer key. Work that needs it (labelling questions, diagnosing the matcher, auditing keyed answers) went to separate subagents that report only IDs, counts and verdicts. Twice a report said more than that: once a paraphrase of the key's answers, once the general shape of one decision. Both are disclosed in the round's log, and the scorer was written and hashed before either.
- **Evals written blind.** Every skill eval in this change was written or repaired by a subagent that never read the skill text it tests, from the specs alone.
- **Cold reads.** LID works in six phases, from the high-level design (Phase 1) through specs and tests to the shipped code (Phase 6). Two outside models read the Phase 1 design cold, twice; three blind readers probed the drafted specs for forks in meaning at Phase 4; Claude Fable reviewed Phase 5's evals and harness change and Phase 6's shipped text in zero-context rounds; GPT-6.3 Astra reviewed the shipped text; and a last Fable pass read the changes that came out of that review. Each finding was fixed, ruled on by the maintainer, or filed as a follow-up issue on the pull request. That last pass caught a fix of mine that went further than the design: it settled a classification question the design leaves open. The fix was backed out and the question went to the maintainer.
- **The answer key's own check.** From the counted comparison on, the simulated owner answers a question about a fork in meaning from a short pre-written key. A separate model call decides whether a question asks for a keyed decision; if it does, the key's answer is inserted word for word. Matching too loosely would hand the agent an answer it never asked for, so before the round a replay ran that call five times on each of 132 questions, recorded in earlier rounds or written for the purpose, each labelled by a reader allowed to see the key. The replay never passed. Two fixes to the matching prompt cut false matches from 7 to 4 and misses from 16% to 7% on that set, but the last four false matches, all onto one decision, didn't move. A held-out set of 25 questions, written after the second fix by a reader who saw none of the tuning, had no false matches; with it added, misses were 3.5%. A stronger matcher (Opus 5.5) cut false matches to 2 and raised misses to 6%. The maintainer then ruled that the round go ahead on the pre-registered backstop instead of waiting, which is a deviation from the pre-registration and is recorded in the round's log. Under the backstop, every keyed answer is checked by hand. A false match counts as a leak: the fork stays in the count, and a second figure scores it as not kept. Every question the matcher sent to no decision is hand-coded for owner-side misses. The replay put the exposure at about 3 of some 70 earlier forks on that change. In the round, the audit found that 3 of the 13 keyed answers were false matches, all under the released skill.

## Limits

- **One project, one agent model, one effort setting.** Every eval round ran on the same two-crate Rust project, with Claude Code on Sonnet 5.5 at medium effort. Larger projects, other languages and other models may behave differently, in either direction.
- **Small cells.** Five runs per cell in rounds 1–3, and eight or five in round 4; runs within a change are correlated. Differences of one or two runs in a cell can't be read.
- **Declarations and tests were best cases.** In rounds 2 and 3 they were written with full knowledge of the dependencies, and the expectation tests were the graders' own probes. Nothing here says whether authors, human or agent, would write them as well; that is what the counted comparison and the skill evals measure.
- **The simulated owner is a model.** Until the answer key, it could not answer a question about a fork in meaning, so the asking path went untested in rounds 1–3. Its answers since come from a short pre-written key, matched to questions by another model call, which can miss or over-match.
- **Negative controls.** Only round 1 had changes with nothing depending on them across the boundary. Over-eager cascading is checked in the counted comparison only by the keeping guard (no behaviour the graders check elsewhere may break), not by dedicated controls.
- **The test project's instructions in rounds 1–3** told the agent to settle cross-segment changes against the project's tenets rather than ask, beside LID 1.4.6's own pause. That pulled against asking in all three rounds. Round 4 ran both arms without those passages, so its counts aren't comparable with the earlier rounds'.
- **Round 4's change 17** has a graded figure within about one point of its tolerance, which adds noise to the change where rule 3 missed by one fork.
- **The skill evals grade the agent's text and files.** They show the skill text produces the behaviour each spec describes, at the depth an eval assertion can check; they are not a measure of outcomes in real projects.
