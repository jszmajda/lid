# Protocol: a fair test of the whole check

**Status:** run on December 23 and 24, 2026. **The check missed rule 2**, so it isn't ready to design in. The [result](results.md#the-fair-test) says what happened. The rest of this page is as it was before the draw.

## The question

**Do steps 1 to 4 of the [plan](plan.md) find more than a second blinded reader would, at a price worth paying?**

A reader alone already finds most faults ([results.md](results.md)). Adding a second reader is the cheap way to find more, so that's what the check has to beat.

Passing means the check gets designed into the core skill. It isn't the bar for shipping it, which stays as the plan has it.

## Two stages

1. **Untouched code decides.** Every method runs on real specs, exactly as they are.
2. **Planted gaps come later, and only if stage 1 passes.** They give a catch rate, which matters for shipping. Planting faults changes the code being studied, and a reader alone would probably catch most of them, so they can't show what the check adds.

## Stage 1

### Specs

- **Finance tool:** 25 specs marked `[x]`, drawn at random from the 340 not used before.
- **Game:** 25 drawn the same way from the 689 not used before.

A spec counts as used if an earlier round sampled it, or if a finding from one was about it. A few of the finance tool's eligible specs are mentioned in earlier notes. The agents can't see those notes.

The seed is a public random number that doesn't exist yet when this page is frozen, so nobody can pick a lucky draw. Nobody looks at a drawn spec until everything is frozen. Each project's specs are split at random into five groups of five, and every method and run uses the same groups.

### What runs

| Method | How it's made up |
|---|---|
| **Reader** | a blinded agent reads and reports gaps; three runs |
| **Two readers** | runs 1 and 2, 1 and 3, and 2 and 3 put together; nothing extra to run |
| **Whole check** | steps 1 to 4, three runs, each joined to the reader run with the same number |

- **Steps 1 to 3 run once,** because they give the same answer every time. Step 4's agent writes a fresh set of breaks in each run.
- **Step 4's agent sticks to its list.** For each part of a spec, it returns only the code that does it, or "none", and one break. Anything else it reports is thrown away. Otherwise it would just be another reader.
- **The agents being compared,** the reader and step 4's, are Claude Sonnet 5.6 at medium effort, each in a sealed container, with one group of five specs and 45 minutes. They read a copy of the project without its audit notes.
- **Every agent has to finish** and answer for every item it was given. One that fails twice stops the run until it works, and that gets noted here. It never counts as "found nothing".
- **Breaks are tested outside the containers,** in a macOS sandbox with no network and no writing outside its own folder. The project's whole test suite runs until one test fails, which is enough to show that a break was noticed. Tests that fail or vary before anything is changed are set aside and counted.
- **Everything stops** if more than one break in five can't be used, or if the computer has less than 10 GB free.

### Scoring

1. **Merge first.** Claude Opus 5.6, which isn't told where a finding came from, merges findings that describe the same gap. Two findings are the same gap if one added test, or one fix, would close both. The original claims are kept, and only the methods that made a claim get credit for it.
2. **Is it true?** Each gap gets one break where a test run can settle it. A separate agent, Claude Sonnet 5.6, writes it from the merged finding alone, the same way for every method. If it can't be used, the judges decide without it. They see up to three test results for a gap: that one, and any from step 4's own breaks.
3. **Does it matter?** Two judges, Claude Opus 5.6 and GPT 6.3 Astra, decide whether it breaks something the spec requires, for an input the program could really meet. They get three scored examples from earlier rounds, and the project to read.
   - **Real:** true, and it matters.
   - **Minor:** true, but it doesn't matter to the spec. This counts as not real.
   - **Wrong:** not true.
4. **Disagreements** go to the maintainer for the finance tool. For the game they go to Claude Fable 5.2, and nothing that would spoil the game leaves the judges' notes.

**Missing tags are left out for every method.** Most specs in the finance tool have no `@spec` in the code, and the reader is told to ignore that.

### The rule for deciding

Both projects count together. The check goes on to be designed if all three hold:

1. **It adds more than a second reader.** On average, steps 1 to 4 add at least five more real gaps to a reader than a second reader adds.
2. **What it adds can be trusted.** At least nine in ten of the findings from steps 1 to 4 are real. The reader's own findings don't count here, because both sides share them.
3. **It's worth the price.** Each real gap that steps 1 to 4 add to the reader costs no more than **$2 at list price and 10 minutes of test time**. That counts step 4's agents, its breaks, and the test runs before any change, averaged over the three runs. It doesn't count the judging, which only this experiment needs.

**How well these rules work,** estimated from the 25 specs of the earlier rounds. There, a second reader added about 5 real gaps and steps 1 to 4 about 14.

| Rule | A check with nothing to offer passes | A good check fails |
|---|---|---|
| 1. Five more than a second reader | about 12% | about 12% if it really adds 10 more, 1% if 15 |
| 2. Nine in ten real, on 50 findings | about 5% if only 80% are real | about 4% if 95% are real |

If the two projects point in opposite directions, that's reported as a reason for caution, whatever the total says. If the check falls short, this page says so, and the plan changes before anything else is tried.

### What we expect

Written down before the draw, so the result can prove it wrong.

| | Prediction | How sure |
|---|---|---|
| Rule 1 | Steps 1 to 4 add about 10 more real gaps than a second reader. That's about half of what the earlier specs suggest, because the word list was written by someone who had seen their faults, and the game looked sounder | about 80% that it's at least five |
| Rule 2 | About nine in ten of what they add is real. This is the likeliest to fail, because a smaller model now writes the breaks | about 60% that it passes |
| Rule 3 | Well under $1 and about five minutes for each gap | about 95% that it passes |

**After the dry run, and still before the draw,** two of these look less sure. In ten specs, steps 1 to 4 added four real gaps to the reader, and 9 of their 12 findings were real, with one more undecided.

- **Rule 2:** about 40% that it passes, not 60%. The findings that fell short were true but didn't matter to the spec.
- **Rule 3:** about 65%, not 95%. The money is still well under $1 a gap. The time isn't safe, because the game's tests take nearly half an hour for each group of specs. If steps 1 to 4 add 20 gaps a run, that's about 7 minutes each. If they add ten, it's about 15, and the rule fails.

**Two more questions, settled the same way:**

- **Is "each" the risky word?** We expect tests to miss a larger share of breaks for *each, every, all* and *any* than for a plain "shall". Earlier it was 11 of 14 against 8 of 28. If it holds, LID can teach it as a rule: test "each" with at least two different examples.
- **Is unused code common?** We expect the compiler check to find code the program never uses behind at least two of the finance tool's 25 specs.

### What each result would lead to

| Result | What happens next |
|---|---|
| All three rules hold | The check gets designed into the core skill, and stage 2 measures its catch rate |
| It doesn't beat a second reader | LID recommends a second, different reader instead. The compiler check stays if it found anything, because it costs almost nothing |
| It finds more, but too much isn't real | The way breaks are written gets fixed, then tested on a new draw |
| It costs too much | It goes in audits, not in every change |
| The two projects disagree | A third project decides, before any design work |

### Also reported

These are for ideas, not conclusions, because nobody predicted them.

What each step found that no other did, the share of minor findings, and the cost and time for each spec. The advantage over a second reader gets a 95% range, worked out by resampling groups of specs.

## Before the draw

**A dry run came first.** One group of five specs from earlier rounds went through every step in each project, twice. The second try kept the first one's answers from the reader and step 4's agent. The first found these faults in the tools, and the second ran with them fixed:

- **All 17 of step 4's breaks in the finance tool were thrown away,** because the agent wrote file paths the way its container shows them. Paths are now read either way, and the run stops if many breaks can't be used.
- **51 of the game's 1,768 tests failed before anything was changed,** because the sandbox blocked a system command, `ps`. Any of them could have noticed a break. `ps` is now allowed, and every test passes.
- **A break that crashed a whole test program looked unnoticed.** It now counts as noticed.
- **Missing answers counted as "nothing found" or "not real".** They now stop the run.
- **One slow test program held up every break.** The tests now stop at the first failure, which halved the game's time.

## What's frozen

- **The tools and every agent's instructions.** Their hashes are in [frozen.sha256](frozen.sha256), and `fair_test.py` refuses to run if one of them has changed. That covers the word list, the compiler check, and the scoring and deciding rules.
- **The projects.** The eligible specs and the compiler's list of unused code stay on Jess's computer. These are the starts of their hashes:

| | Commit | Eligible specs | Their list | Unused code | The agents' copy |
|---|---|---|---|---|---|
| Finance tool | `ba94c01` | 340 | `12614c59a6dc3ecd` | `ce8e8750ba720af0` | `03be1393f4301214` |
| Game | `29ed195` | 689 | `871bedc6c8a05896` | `494f67f0e871be75` | `699cca0fbc88e741` |

- **The tests.** `cargo test --workspace --locked --offline --no-run` builds them, then each test program runs, six at a time.
- **The seed.** It's the `randomness` of round **6754915** from [drand](https://api.drand.sh/public/6754915), a public source of random numbers. That round comes out on December 24 at 02:14:30 UTC, after this page is pushed.

Changing the word list, the instructions or a rule means a new draw. Fixing a tool that broke doesn't, but it gets noted here.

## Stage 2, if stage 1 passes

Thirty planted gaps, 15 in each project, in specs not used in stage 1: 20 weakened tests, four features unhooked from the program, three tags moved to a neighbor's code, and three tests pointed at a copy or a stand-in.

- **The planter** hasn't seen the check, its word list or its instructions. A script proves each plant, not the planter.
- **A weakened test counts as caught** when, with the finding's break in place, every visible test passes and that plant's own original test fails.
- **Catches are reported by kind,** and by whether a word on the list points to the affected part. The unhooked features are listed apart, because the compiler check finds them by design.

This gives a rough catch rate, not a pass mark. If 24 of 30 were caught, the true rate could be anywhere from about 61% to 92%.

## What it can't show

- Whether the check works in other languages, or on projects not built with LID. Both of these are in Rust and belong to LID's maintainer.
- How it does while someone is making a change. This tests finished code.
- How it compares with LID's checks today. Those never compare a test with its spec, so there's nothing to compare.
