# Protocol: a fair test of the whole check

**Status:** revised after an independent review. Not frozen. The pilot comes first.

## The question

**What do steps 1 to 4 of the [plan](plan.md) add to a blinded reader, and is that worth more than simply adding a second reader?**

A reader alone already finds most faults ([results.md](results.md)), and a second reader is the cheap alternative. So that's what the check has to beat. The test also reports how many findings are real, what each step adds, and what it costs.

Passing means the check gets designed into the core skill. It isn't the bar for shipping it, which stays as the plan has it.

## Specs

- **Finance tool:** 25 specs marked `[x]`, drawn at random by a fixed seed from the 340 not used before.
- **Game:** 25 drawn the same way from the 692 not used before.

Nobody looks at a drawn spec until everything below is frozen. Each project's specs are split at random into five groups of five, and every method and run uses the same groups.

## Planted gaps

Natural faults never come with a complete answer key, so they can't give a true catch rate. Planted ones can. There are **30, 15 in each project**, on the first specs in the drawn order that can take one. Skips are recorded.

| Kind | How many | Proof that it's a real gap |
|---|---|---|
| A test weakened so one part of the spec is no longer covered | 20 | a break of that part fails the original tests and passes the weakened ones |
| Code unhooked, so the program no longer uses it | 4 | the compiler check reaches it before and not after |
| A tag moved to a neighbor's code | 3 | the change itself |
| A test pointed at a copy or a stand-in | 3 | a break of the real code fails the original tests and passes the changed ones |

The planter is an agent that hasn't seen the check, its word list or its instructions. The list stays sealed until scoring.

## What runs

| Method | Runs | What it does |
|---|---|---|
| **Reader** | 3 | a blinded agent reads and reports gaps |
| **Whole check** | 3 | steps 1 to 4, then the matching reader run as step 5, unchanged |
| **Two readers** | 3 | runs 1 and 2, 1 and 3, and 2 and 3 put together; nothing extra to run |
| **Today** | 1 | an agent carries out Phase 6's coherence verification as the shipped skill words it |

- **Today is a baseline, and no rule depends on it.** Its checks ask whether tests pass and tags resolve, and they never compare a test with its spec, so it isn't expected to catch a plant.
- **Steps 1 to 3 run once,** because they give the same answer every time. Step 4's agent writes a fresh set of breaks in each run.
- **Every agent** is Claude Sonnet 5.6 at medium effort, in a sealed container, on one group of five specs. The container has no git history and no original tests, and every file has the same date.
- **A run that fails** is tried once more, then counts as empty.
- **One container at a time builds code,** and everything stops if the computer has less than 10 GB free. Breaks are tested outside the containers, with no network.

## Frozen before the draw

- `ears_parts.py`, with its word list
- the instructions for the reader, the break writer and the Phase 6 run
- the compiler check
- the scoring rules and the rule for deciding

Their hashes go in this file. Changing the word list, the instructions or a rule means a new draw. Fixing a tool that broke doesn't, but it's noted here.

## Pilot

Five weakened tests go into the finance specs that earlier rounds already used. One reader and one break writer run on them.

- **If the reader catches all five,** the plants are too easy, and the planter's instructions get harder before anything is frozen.
- **The costs** from the pilot give the estimate for the full run.

## Scoring

1. **One form.** Every finding, from every method, is rewritten as a spec, the part of it that's affected, and the evidence. The agent that writes breaks gives each one a break where a test run can settle it. This hides where a finding came from.
2. **Plants need no judge.** A weakened test counts as caught when the finding's break passes the weakened tests and fails the originals. An unhooked function or a moved tag counts when the finding names it.
3. **Merge first.** A gap is one part of one spec. A judge who can't see the method merges findings that describe the same gap, before anyone decides whether it matters.
4. **Real means true, and it matters.** The test run settles whether it's true where it can. Two judges, Claude Opus 5.6 and GPT 6.3 Astra, decide whether it breaks something the spec requires, for an input the program could really meet. A minor finding counts as not real.
5. **Disagreements** go to the maintainer for the finance tool. For the game they go to Claude Fable 5.2, and nothing that would spoil the game leaves the judges' notes.

**Missing tags are counted separately.** Most specs in the finance tool have no `@spec` in the code, which step 1 reports every time and the reader is told to ignore. They stay out of every figure below.

## What gets reported

- **Plants caught** by each method, by kind, and split by whether a word on the list points to the affected part.
- **Real gaps found,** beyond the plants.
- **What steps 1 to 4 add** to the same run's reader, next to what a second reader adds.
- **What each step finds** that no other step does.
- **The share of findings that were real.**
- **Cost and time** for each spec.

Results are given for both projects together and for each alone. The main ones get a range, worked out by resampling specs.

## The rule for deciding

Both projects count together, using the average of the three runs. The check goes on to be designed into the core skill if all three hold:

1. **Steps 1 to 4 add at least five real gaps** to the same run's reader, and more than a second reader adds.
2. **At least 24 of the 30 plants are caught.**
3. **At least nine in ten findings are real,** with no more than two wrong in either project.

A step is dropped if, across both projects, it finds nothing that the others miss. If the check falls short, this page says so, and the plan changes before anything else is tried. If the two projects point in opposite directions, that's reported as a reason for caution, whatever the total says.

## What it can't show

- Whether the check works in other languages, or on projects not built with LID. Both of these are in Rust and belong to LID's maintainer.
- A precise catch rate. If it catches 24 of the 30 plants, the true rate could be anywhere from about 61% to 92%.
- How it does while someone is making a change. This tests finished code.
