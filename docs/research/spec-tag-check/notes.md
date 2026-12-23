# Research notes: finding gaps between specs, tests and code

Working notes for [#155](https://github.com/jszmajda/lid/issues/155), December 2026. [results.md](results.md) has the polished results and [plan.md](plan.md) the design. This page keeps what was learned along the way: which models find what, what went wrong in the testing, and what an eval for LID's capability flags would need.

## Which models find what

Seven sealed runs read the same 25 specs of the finance tool, with the same instructions. Blind scorers judged all 256 reports without knowing that several models were involved, and labeled reports that described the same gap.

| Reader, medium effort | Known faults, of 15 | Real gaps, of 51 | Reports: real, minor, wrong | List price |
|---|---|---|---|---|
| `claude-haiku-5-5` | 11 | 24 | 24, 3, 0 | $0.70 |
| `claude-sonnet-5-6`, first run | 13 | 27 | 27, 2, 1 | $3.82 |
| `claude-sonnet-5-6`, second run | 13 | 32 | 33, 4, 0 | $4.00 |
| `claude-opus-5-6` | 14 | 28 | 30, 1, 0 | $4.72 |
| `claude-fable-5-2` | 15 | 34 | 36, 7, 0 | $10.27 |
| `openai/gpt-6.1-terra` | 12 | 34 | 34, 13, 0 | $0.79 |
| `openai/gpt-6.3-astra` | 13 | 32 | 33, 8, 0 | $2.76 |

The Claude models ran in Claude Code and the GPT models in opencode, so small differences between the two families may come from the harness.

**By kind of fault,** counting the 15 known ones:

| Kind | Haiku | Sonnet, both runs | Opus | Fable | Terra | Astra |
|---|---|---|---|---|---|---|
| Tests leave part of the spec unchecked (6) | 4 | 5, 5 | 5 | 6 | 4 | 5 |
| Assertion too weak to fail (2) | 1 | 1, 1 | 2 | 2 | 1 | 1 |
| Test checks a stand-in (2) | 2 | 2, 2 | 2 | 2 | 2 | 2 |
| Built, but the app never uses it (4) | 3 | 4, 4 | 4 | 4 | 4 | 4 |
| Tests cover a near-copy (1) | 1 | 1, 1 | 1 | 1 | 1 | 1 |

- **Luck is as large as most differences between models.** The same Sonnet found 27 gaps, then 32.
- **No reader is enough alone.** Sixteen of the 51 gaps turned up in one run only. Haiku and Terra together found 37 for $1.49, more than any single model.
- **Price didn't predict what was found.**
- **Almost nothing was made up.** One report in 256 was wrong. The models differ more in how many minor points they raise.

## Proving claims by breaking code

A blinded agent wrote one small break for each distinct claim that a test run could settle, 38 of 72. With the break in place, all 805 tests still passed for **33 of the 38**, so those gaps are real. Each took about 23 seconds, with no model. Of the other five, two claims were wrong as stated, two were really about missing tags, and one break changed two things at once.

Haiku's claims held up 16 times out of 18, about as often as anyone's.

## Asking the compiler what the app uses

Marking every function, compiling without the tests, and following the calls from `main` took one build of about two minutes. It found 129 of 834 functions that the app never reaches. Among the 25 specs, that covered three of the four "built but never used" faults, the near-copy, and one fault that the original answers had missed. It can't see a result that's computed and then thrown away.

## What went wrong in the testing

An eval has to avoid each of these.

1. **An answer key made by one model is incomplete.** Blind scorers doubted most of the ten specs it had called sound, and running code has since confirmed problems in some of them.
2. **The author's "sound" project wasn't.** Three rounds of checking, each by a different method, found more gaps in it. Nobody's word that a project is sound is enough, its author's least of all.
3. **An answer key can favor a method.** The known faults were found by an agent that mostly read, which flatters reading.
4. **Small projects flatter everyone.** Every agent caught every planted fault in a 100-line project. Real code separated them.
5. **One run says little.** See the two Sonnet runs above.
6. **Answers leak in odd ways:** file dates that showed which file was changed, a folder name, a public pull request, and the computer's own memory notes, which load into every agent there.
7. **A tool can fail quietly.** One early version made changes that changed nothing. A scorer matched on a spec's ID and gave credit for the wrong gap. A sealed harness couldn't look up prices, so it reported a cost of zero and its spending cap never applied.
8. **A judge is only as good as what it's shown.** One gave the right verdict for the wrong reason, because the record didn't say which call had been changed.
9. **Breaking compiled code is slow and fills disks.** Two runs in containers used 10 GB or more within 20 minutes.

## An eval for the capability flags

**What it should tell a user:** how well a model, at a given effort, finds gaps between specs, tests and code, and whether its claims can be trusted. It would make [#143](https://github.com/jszmajda/lid/issues/143) concrete for this kind of inspection. That issue asks how often an inspector catches faults planted by construction, and how the rate falls as the material grows.

### Scoring without a judge

The hard part is deciding whether a model really found a planted gap. Reading its report takes another model, with its own blind spots. Running code doesn't.

- **Each planted gap comes with a hidden test** that covers exactly that gap. The model never sees it.
- **The model reports each gap with a break:** a small edit that it says no test would notice.
- **The harness applies the break and runs both sets of tests.** If the visible tests pass and the hidden test fails, the model found that gap. If a visible test fails, the claim was wrong.
- **If the visible tests pass and no hidden test fails,** the model may have found something nobody planted. A person looks at those, and real ones join the fixture.
- **Faults with nothing to break,** such as unused code or a tag on the wrong function, are answered by name and matched exactly.

This gives two numbers: how many planted gaps were found, and how many claims were true.

### What makes it diverse

| Dimension | Range |
|---|---|
| Language | at least three, one of them dynamically typed |
| Subject | unrelated ones, such as money, scheduling and text processing |
| Size | about 100 lines, a few thousand, and a real project of 20,000 or more |
| Spread | a gap within one part, and one that crosses several |
| Kind of fault | the five above, plus wrong and drifted tags, missing code, and code that contradicts its spec |
| Wording | gaps the spec's own words point to, and gaps they don't |

### What makes it robust

- **Every answer is proven by running code,** both ways: with the gap, the break goes unnoticed; with the hidden test added, it's caught.
- **Each fault has a sound twin,** the same place done right, so reporting everything doesn't pay.
- **One project carries several faults,** so a single run tests several things and ten runs stay affordable.
- **No fixture that everyone passes or everyone fails.** It costs money and separates nothing.
- **Some fixtures stay out of public view,** and plants can be moved to new places from a seed, because a public answer ends up in training data.
- **Sealed runs,** with no route to the repository, the web, or the maintainer's computer.
- **The writer isn't the tester.** Someone who hasn't seen the instructions plants the faults, and someone else checks them.

### Fitting the flag rules

A flag today needs ten runs on each fixture, a pass rate of 70% or lower, and misses on at least two fixtures. Here, one planted fault can count as one fixture: a run passes if it finds it. So each kind of fault needs at least two plants, in different projects.

A flag would tell the user to add a second, different reader for that kind of gap, or to look themselves.

### Open questions

- Should a flag cover a model that finds most gaps but raises many minor points, or is that a tendency?
- Does the result depend on how many specs a model checks at once? Every run here had five.
- What about effort? Every run here used medium.
- Is it enough to test finding, or should writing a fair break be tested too?

## Where the records are

The raw runs, scores and scripts are on the maintainer's computer. The runs on the finance tool can be published in [lid-research-records](https://github.com/jszmajda/lid-research-records), since its code is public.
