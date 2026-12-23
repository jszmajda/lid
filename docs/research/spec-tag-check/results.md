# First results: what each way of checking finds, and what it costs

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

## What it doesn't show

- **Real projects.** This one is about 100 lines and its tests take a fifth of a second. In the finance tool, one change and test run takes about five seconds, and there's far more to read.
- **How often each way is right.** Each agent ran once per scenario, and the scenarios differ by one change, so the "of 10" counts aren't ten independent tests.
- **Unfamiliar faults.** The agents were told what kinds to look for, and the bisect script was written by someone who knew what was planted.
- **Bisecting's false alarms.** It reported nothing false on the base project, but only after that project was fixed using what it found.

## Next

- Fix the gaps above, then rerun with faults that nobody involved in the patterns has seen.
- Try bisecting on the finance tool's 25 sampled specs, where an agent has already found 15 faults, to see what it catches and how long it takes.
- [#155](https://github.com/jszmajda/lid/issues/155) rules out full mutation testing. Bisecting is close to it, so that line needs another look.

To repeat this: `bisect_code.py --json found.json`, then `score.py found.json`. For the agents, `agent_probe.py`. The agents' raw output is kept on the maintainer's computer.
