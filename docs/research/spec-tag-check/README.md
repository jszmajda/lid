# Does cutting tagged code show whether `@spec` tags are right?

LID checks that a spec has a citing test and that a tag names a real spec. It doesn't check that the tagged code is what makes the spec true, or that the spec's tests would notice if it stopped working ([#155](https://github.com/jszmajda/lid/issues/155)). The idea to test: cut the code tagged with a spec, run the tests again, and see whose tests fail.

This folder holds the scenarios that a check has to get right. The check itself doesn't exist yet: [plan.md](plan.md) says what it should be, what three real projects showed, and which scenarios to add.

## The scenarios

`base/` is a small, sound LID project: a tool library with four parts and 11 specs. Each scenario is that project plus one planted change, so the right answer comes from how it was built. One scenario uses `rust-base/`, because it needs a compiler.

| | Planted | What a good check does |
|---|---|---|
| s03 | A test runs the tagged code and asserts nothing | Report it |
| s13 | A test puts a stand-in in place of the tagged code | Report it |
| s06 | A tag is on the wrong function | Report it |
| s11 | The code moved and the tag stayed behind | Report it |
| s08 | One part relies on another, and nothing declares it | Report it |
| s01 | Code has no tag, and no tagged code uses it | Report it |
| s15 | A spec has a test and no tagged code | Report it |
| s04 | Nothing | Stay quiet |
| s09 | Nothing; the compiler enforces the spec | Say that cutting can't test it |
| s07 | Emptying the tagged code stops the project from loading | Call it inconclusive, or try a change that still loads |
| s12 | A test was already failing | Call it inconclusive |
| s02 | A test passes or fails by chance | Call it inconclusive |
| s10 | The spec covers three cases, and the test covers one | Known miss |
| s05 | A test replaces something the tagged code calls | Known miss |
| s14 | The code does something no spec states | Known miss |

The base isn't as sound as it was meant to be. `facts.py` breaks 22 parts of its specs, one at a time, and the spec's own tests fail on an assertion each time. But blinded agents have since found six more gaps, listed in [results.md](results.md), which still need fixing.

The base carries traps for a careless check, so they're in every scenario built from it: two specs sharing one function, helpers with tags of their own, declared reliance, reliance through a chain, and a rule set by the high-level design.

LID's checks today report none of the seven faults. The coherence script finds nothing in any scenario, and every spec has a citing test.

## What cutting the code showed

`facts.py` cuts each spec's tagged code in three ways and records whose tests notice. In the sound project (s04):

| What the cut function does | Specs whose own tests fail | …by a failed assertion, not a crash | Cuts where only that spec's tests fail |
|---|---|---|---|
| Raises an error | 11 of 11 | 0 | 3 of 11 |
| Returns nothing | 11 of 11 | 7 | 4 of 11 |
| Returns an empty value of the right type | 11 of 11 | 10 | 5 of 11 |

1. **A cut that raises an error can't be trusted.** It makes the test that asserts nothing (s03) fail as well, so that test looks sound. Both quieter cuts expose it.
2. **An empty value of the right type gives the clearest signal.** All but one of the specs' own tests then fail on an assertion, so a crash rarely has to count as noticing.
3. **Other specs' tests failing is normal.** Cutting `borrow` fails the tests of nine of the 11 specs, because most tests borrow a tool to get started. A check has to compare those failures with what the design docs declare, and only across parts. Treating each one as a fault would bury the real ones.

These are small projects written for this purpose, by the same author as the plants. They show what a check must get right. They don't show how often real projects have these faults.

## Files

- `build.py` builds the scenarios: `build.py --out DIR`. Give whatever is being tested only `DIR/<id>/`, in a container that can't reach this folder or the internet. The ids say nothing about what was planted, and every file has the same date.
- `bisect_code.py` breaks code with no model and reports what the tests show about the tags. `score.py` compares that with the answer key.
- `agent_probe.py` runs a blinded agent in a sealed container, and `api_only_proxy.py` is the seal.
- `answer-key.json` says what each scenario holds and what must, and may, be reported. It is never copied into a scenario.
- `facts.py` confirms the key by cutting code, and that LID's checks today find nothing. It exits with an error if any scenario doesn't hold what the key claims. It needs Python 3.9 or later, Node and Cargo, and takes about half a minute.

For the [fair test](protocol.md) on two real projects:

- `fair_test.py` runs it, one phase at a time, and works out the result. `instructions/` holds what each agent is told, and `agent_openrouter.py` runs the ones that aren't Claude.
- `ears_parts.py` splits a spec into parts by its wording. `used_by_app.py` finds the functions that the program never uses, and reads Rust with `rust_items.py`.
- `run_breaks.py` makes each break, runs the tests and puts the code back.
- `agent_real.py` ran the earlier rounds' readers.
