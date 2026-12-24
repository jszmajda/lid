# Results: what each way of checking finds, and what it costs

**In short:** no single way finds everything, but three together covered all 15 known faults in a real project: breaking each part of a spec that its wording names, asking the compiler what the app really uses, and one blinded reader. On 50 fresh specs, that combination found far more than a second reader would, for very little money, but [too much of what it found didn't matter](#the-fair-test). It isn't ready to build in.

Three ways of checking spec tags, on the same small projects (December 2026). This is a first look at cost. It isn't a test of any bar.

- **Bisect:** a script changes each function one small piece at a time, runs all the tests after each change, and compares which specs' tests notice with what the tags say. No model.
- **Read:** a blinded agent reads the project. It can't run anything.
- **Break:** a blinded agent chooses what to break, runs the tests, and also reads.

Both agents were Claude Sonnet 5.6 at medium effort, told the same list of fault types. Each ran in a sealed container that held one project, with no way out except the model's API.

| Ten scenarios, one run each | Bisect | Read | Break |
|---|---|---|---|
| Planted faults caught, of 9 | 8 | 9 | 9 |
| Time for one project of 11 specs | about 10 seconds | 35 seconds | 72 seconds |
| Average cost, at list price | nothing | $0.09 | $0.11 |
| Same answer every time | yes | no | no |

## The gaps nobody planted

The base project was meant to be sound. It isn't. Bisecting found one gap: nothing tested that returning a tool early costs nothing. That was fixed before the agents ran. The agents then reported more. Breaking the code by hand confirmed each of these:

| Real gap in the "sound" project | Bisect | Read | Break |
|---|---|---|---|
| REPORT-001's test can't tell reminders from loans | no | 10 of 10 runs | 10 of 10 |
| NOTICE-001's test never mixes due dates | no | 0 | 7 |
| NOTICE-002's test never checks spacing | no | 2 | 6 |
| REPORT-002's test never reaches the fee cap | no | 0 | 6 |
| NAME-001's code gets apostrophes wrong ("Carpenter'S Square") | no | 2 | 3 |

One run also found that no test notices returned tools still being listed. And most runs pointed out that `borrow` and `give_back` lack tags for specs they help to serve, which is true under the rule that all code carries its tags.

## What this suggests

1. **Bisecting is fast, free and repeatable,** and it caught nearly every planted fault. It suits a check that runs on every change.
2. **It only finds what its built-in changes can reach.** It missed the spec whose code was never written (s10), because there was nothing to break. It also missed every gap in the table above, because those need a change that someone thinks of, like "count all the loans instead".
3. **Breaking finds more than reading.** The two agents did equally well on the planted faults. On the unplanted gaps, the agent that broke code found more, for about 30% more money and twice the time.
4. **The agents' extra reports were real.** Each distinct test gap we checked held up. Not every report was checked.

## Second round: better patterns, and no tool at all

**The script was limited by its patterns.** Two new ones came from looking at what it missed:

- **Break something a function calls, but only for that caller.** The script had broken `reminders` everywhere, so the tests for `reminders` always caught it. Broken only where the report uses it, nothing noticed.
- **Make a filter decide once for the whole list,** instead of for each item.

With them, the script finds three of the five gaps in the table above, all of them real, and reports nothing false there. It takes about 15 to 30 seconds for each project instead of 10. The two it still misses need a specific idea (dropping only the spacing step) or a new input (a name with an apostrophe). It still can't see code that was never written.

**An agent can write the script itself.** Seven more runs gave a blinded agent only written steps, with no script. All seven wrote and ran one: six on the Python scenarios, one on the Rust project. They took about 90 seconds and $0.12 each, much the same as the agent that broke code by hand.

| Gap | Shipped script, improved | Agent's own script, 6 Python runs |
|---|---|---|
| REPORT-001, reminders or loans | yes | 5 |
| NOTICE-001, mixed due dates | yes | 6 |
| NOTICE-002, spacing | no | 4 |
| REPORT-002, fees | yes | 5 |
| NAME-001, apostrophes | no | 1 |

The Rust run also found a real fault in a project that was meant to be sound: ARCH-002 says an unlisted field stops the build, but it only stops the tests. The agent added a field and built it to show that.

**A caution:** the written steps name the patterns that came from these very gaps. So this shows that agents can follow the recipe, not that the recipe finds unfamiliar gaps.

## Third round: a real project

The finance tool from the [plan](plan.md), at a public commit: about 880 functions, 805 tests, and 25 specs picked at random. An agent had already found 15 of the 25 faulty. The breaking patterns were fixed before this round, and nothing was added for this project.

| The same 25 specs | Script, no model | Agents that only read |
|---|---|---|
| Known faults caught, of 15 | 3 | 14 |
| Reports made | 30, after sorting | 30 |
| Judged real | 15 | 27 |
| Judged true but minor | 15 | 2 |
| Judged wrong | 0 | 1 |
| Time | 2 hours, unfinished | under 6 minutes |
| Cost at list price | $2.27, to sort what it found | $3.82 |

The reading agents were five runs of Claude Sonnet 5.6, five specs each, sealed and told only what kinds of fault to look for. The scoring was done by a separate agent that saw all 60 reports shuffled, with nothing to say that they came from two methods.

**Why the script fell behind:**

- **Too many possible changes.** The code behind 25 specs allowed about 1,800. It tried 332 in two hours, because each one has to rebuild the project's test programs.
- **Too much to sort.** No test noticed 138 changes. A blinded agent judged that 30 of them broke something a spec requires, and the scorer called half of those minor.
- **Some faults have nothing to break.** Four of the 15 are features that are built, tested and never used. You find those by following what the program runs.

The scorer found 12 more of its reports real, though they aren't among the known faults. Two are about crashes in the terminal screens that no test would catch.

**The written steps didn't get a fair try.** Three runs were stopped when the computer ran short of disk, because each change leaves build files behind. One had used about 10 GB in 20 minutes. That's a real cost of breaking code on an ordinary laptop.

**Reasons to be careful with these numbers:**

- **The known faults favor reading.** They were first found by an agent that mostly read, so what reading tends to miss isn't on the list.
- **It's one project, one model and one run of each.**
- **One reading report counted as both a catch and a mistake:** it pointed at the right weak test, but other tests cover the same code. Without it, reading caught 13.

## Fourth round: let the spec say what to break

**The idea.** Random changes waste time, and readers miss things. But a requirement's own words say what a test should cover: *each*, *up to*, *never*, *sorted*, a number, a list. `ears_parts.py` splits a spec into parts from its wording alone, with no model. An agent writes one small break for each part, and the test run decides.

**On the same 25 specs:**

| | |
|---|---|
| Parts found by the script | 91 |
| Repeats, or nothing to test | 13 |
| The code doesn't do it at all | 3 |
| Breaks run | 75, in 24 minutes |
| Breaks no test noticed | 33 |
| Findings an independent scorer judged real | 35 of 36 |
| Real findings that none of the seven readers had made | 9 |

**"Each" is the risky word.** Tests missed 11 of the 14 breaks for *each*, *every*, *all* or *any*, because they usually check one. They missed 8 of the 28 for a plain "shall". The other counts are too small to compare.

**Asking the compiler** is the other new check. Marking every function, building without the tests, and following the calls from `main` shows what the app never uses. It took one build of about two minutes.

| Known faults covered, of 15 | |
|---|---|
| Script making random changes, two hours | 3 |
| Emptying each spec's whole function | 3 |
| Compiler: what the app never uses | 4 |
| Breaking each part the wording names | 10 |
| **The last two together** | **12** |
| One reader alone | 11 to 15 |
| **The last two, plus any one reader** | **14 or 15** |

The two checks and Haiku covered 14. With any of the other readers, they covered all 15. The three faults that needed a reader were a fake that behaves better than the real thing, fields the spec doesn't name, and a result that's worked out and then thrown away.

**The readers' own claims were proven the same way.** Of 38 claims that a test run could settle, 33 were true. [notes.md](notes.md) has that and the comparison of models.

**The weak point:** the list of words was written by someone who had already seen these faults, and at least one word, "stacked", comes from one of them. The agent that wrote the breaks hadn't seen them. The next test has to use fresh specs and leave the list as it is.

## The fair test

Fifty specs that no earlier round had used, drawn from a public random number after [everything was frozen](protocol.md). The check had to pass all three rules. **It passed two and missed one.**

| Rule | Needed | Result | |
|---|---|---|---|
| 1. Adds more real gaps than a second reader | 5 more a run | **16.7 more** (95% range 8.7 to 26.3) | passed |
| 2. What it adds is real | 9 in 10 | **between 71% and 84%** | missed |
| 3. Price of each gap it adds | $2 and 10 minutes | **$0.23 and 1.9 minutes** | passed |

The judges split on 15 of the finance tool's gaps, which are waiting for the maintainer. No way of settling them changes which rules passed: at worst rule 1 stands at 15.7, and at best rule 2 reaches 84%.

| Real gaps in a run, on average | Finance tool | Game | Both |
|---|---|---|---|
| One reader finds | 27.3 | 9.7 | 37.0 |
| A second reader adds | 3.3 | 1.0 | 4.3 |
| Steps 1 to 4 add | 13.0 | 8.0 | 21.0 |

These count undecided gaps as not real. Both projects point the same way on every rule.

**What fell short was true but didn't matter.** Of the 13 gaps from steps 1 to 4 that were settled as not real, all were minor and none was wrong. In the finance tool, where the details can be given, they were of three kinds:

- a break in a situation the program can't get into today
- a leftover helper that only tests use, while other code does the job
- code that doesn't follow the spec's words but still gives the reader of the screen what the spec wants

**The two extra questions:**

- **"Each" isn't the risky word.** We predicted that tests would miss more breaks for *each, every, all* and *any* than for a plain "shall". They missed 18 of 72, against 53 of 188. That's no more, so LID shouldn't teach it as a rule.
- **Unused code is common, at least in one project.** The compiler check found code the program never uses behind seven of the finance tool's 25 specs. We predicted at least two. In the game it was one of 25.

**Noticed afterwards, so these are ideas and not conclusions:**

- The reader's own findings were no more accurate: between 67% and 83% were real. Six of its gaps were wrong outright.
- Counted by spec instead of by gap, steps 1 to 4 found something real in 7.3 specs a run where the reader found nothing. A second reader managed 1.0.
- The reader repeats itself. It found 30 of its 43 real gaps in all three runs, which is why running it again adds so little. Steps 1 to 4 did that with 25 of 54.

**How it went.** Every agent finished on its first try. Of 612 breaks, four couldn't be used. All 200 of step 4's finance breaks were run again in a shuffled order, and every answer was the same. The whole experiment cost about $48 at list price, $5 of it through OpenRouter.

**What happens next** was decided before the draw: the way breaks are written gets fixed, then tested on a new draw.

## What it doesn't show

- **Other real projects.** The third and fourth rounds and the fair test ran on real code, but on two projects by one maintainer, both in Rust.
- **How often each way is right.** Each agent ran once per scenario, and the scenarios differ by one change, so the "of 10" counts aren't ten independent tests.
- **Unfamiliar faults.** The agents were told what kinds to look for, and the bisect script was written by someone who knew what was planted.
- **Bisecting's false alarms.** It reported nothing false on the base project, but only after that project was fixed using what it found.

## Next

- Fix the gaps above, then rerun with faults that nobody involved in the patterns has seen.
- **Change how breaks are written, then test on a new draw.** The likely fix is to make the agent name something a user could do that would reach the break, and to report unused code only when nothing else does its job. Neither has been tried.
- [#155](https://github.com/jszmajda/lid/issues/155) rules out full mutation testing. Bisecting is close to it, so that line needs another look.

To repeat this: `bisect_code.py --json found.json`, then `score.py found.json`. For the agents, `agent_probe.py`. The agents' raw output is kept on the maintainer's computer.
