# Plan: check that spec tags are true

LID checks that every spec has a citing test and that every tag names a real spec. This plan is for checking that those links are true ([#155](https://github.com/jszmajda/lid/issues/155)). For a spec marked `[x]`, that means three things:

- the tagged code is what makes the spec true;
- the spec's tests, taken together, would notice if any part of it broke;
- the project really uses that code.

It also covers the other direction: all code inside an arrow carries an `@spec` tag to at least one spec, helpers included.

A spec can have as many tests as it needs, and a test can cover more than one spec. What matters is whether a spec's tests cover all of it between them.

## What three real projects show

One agent per project checked 25 `[x]` specs picked at random. It read each spec, its code and its tests, then broke code in a scratch copy to confirm what it could. All three projects belong to LID's maintainer.

| | Private app | Game | Finance tool |
|---|---|---|---|
| `[x]` specs | 1,128 | 717 | 365 |
| With a citing test | 533 (47%) | 717 (100%) | 365 (100%) |
| With tagged code | 678 (60%) | 708 (99%) | 134 (37%), and 216 more named in a comment without `@spec` |
| Untagged public functions that no tagged code reaches | up to 658 of 1,445 | at least 3 of 353 | at least 79 of 493 |
| **25 random specs:** sound | 9 | 21 | 10 |
| Faulty | 4 | 4 | 15 |
| No test, or no link at all | 12 | 0 | 0 |
| Faulty specs that emptying the whole function flagged | 1 of 4 | 0 of 4 | 3 of 15 |

The samples are small, and the three agents didn't draw the line for "faulty" in the same place. Treat the rates as rough.

1. **The commonest fault is a gap in the tests:** in 12 of the 23 faulty specs, some part of the spec isn't checked by any of its tests.
2. **Emptying the whole function misses most faults.** It flagged 4 of the 23. Tests that cover only part of a spec still fail when the whole function is gone, so they look sound.
3. **Emptying functions also raises false alarms.** Two agents went on to empty nearly every tagged function they could, covering 987 specs. For 65 of them, the spec's own tests didn't notice, and 43 of those were fine. Most say what the system must *not* do, or have an empty value as the right answer.
4. **Some code is built, tagged and tested, and the app never uses it:** four of the finance tool's 25.
5. **Tags drift.** In two projects, someone had added a helper between a tag and its function, so the tag now sat on the helper. In the private app, 215 specs have tags that also describe the requirement, and for 15 of them the description fits a different one.

6. **Many specs have no real tag.** In the finance tool, 231 of 365 have no `@spec` in the code. Most of those are named in a comment, which a search can't tell apart from a passing mention.

**What this doesn't show:** whether breaking code finds more than careful reading does. The agents read first and broke code to confirm, so we can't tell the two apart. Breaking code is the expensive step, so the test below measures it separately.

## Who may say a check passed

An agent's word about its own work isn't evidence. A result counts only when it comes from one of two places:

- **a command whose output settles it,** such as a search or a test run;
- **a blinded agent,** which gets the specs, the tests and the code, and nothing about how or why they were written.

The agent that did the work never marks it. When no blinded agent can run, the check says "not checked" and asks the person. It doesn't fall back to the author ([#65](https://github.com/jszmajda/lid/issues/65)).

## The check

It covers each spec whose text, tests or tagged code the change touched.

**A. Links, settled by a search.**

- Every `[x]` spec has at least one `@spec` tag in code and at least one test that cites it.
- Every function the change added or edited has a tag, and every tag names a real spec.

**B. Judgment, by a blinded agent.**

- Each tag names the right requirement, and sits on code that helps make it true.
- The project's real entry points reach that code, with real values.
- The tests run that same code, not a copy or a stand-in.

**C. Coverage, settled by test runs.** A blinded agent does this in a scratch copy:

1. Run the spec's tests. If they already fail or are flaky, stop and say so.
2. List the parts of the spec from its text alone, before reading the tests.
3. For each part, make the smallest change that breaks it. For a "shall not", make the forbidden thing happen.
4. Run the spec's tests. At least one has to fail on an assertion. A crash or a failed build doesn't count.

The test run decides, not the agent. The breaks come from the parts of the spec, never from the code. That's the line between this and mutation testing, which #155 rules out.

**Afterward.** The author repairs what the design docs settle and brings the rest to the person. An open fault holds up completion the way LID's other structural checks do, and the person can waive it. Each result shows its evidence: the search, the break and the test that failed, or what the blinded agent read.

**An aid that isn't a check:** while writing tests, the author names the assertion that covers each part of the spec. It should lead to better tests. It never counts as proof.

**In the audit,** all three can run over a whole segment or a sample.

**What it leaves out:** undeclared reliance, which the audit already searches for, and behavior no spec states, which the experimental differential audit looks for.

## How it works on any harness

Breaking code sounds like it needs a mutation testing tool. It doesn't. It needs two things that tests-first already needs: a copy of the project, and a way to run its tests. In a first try, agents given only written steps wrote their own throwaway script, in Python and for Rust ([results.md](results.md)).

| What's there | What happens |
|---|---|
| Tests that run | The agent follows the written steps and a fixed list of ways to break code. This is the floor |
| A blinded agent, when the person allows one | It also chooses breaks of its own, which is where the subtler gaps turned up |
| A mutation tool the project already has | The project can name it under `## LID Tooling`, as it can a coherence script. It's used, never required |
| No way to run tests | The check says "not checked" and asks the person |

This follows two rules LID already has: *LID runs on the agent, not a runtime*, and *Harness capabilities: used when present, never required*.

**The floor doesn't rest on the author's word.** The list of breaks is fixed, the test run decides, and the report shows each change and what noticed it. Without a blinded agent, the report says that only the standard breaks were tried.

**Keeping it safe.** Broken code can do the very thing a guard was there to stop. So the check:

- works in a copy, never in the person's own files;
- runs only tests that stay on the machine, with no real service, account or data. If the agent can't tell, it asks;
- gives every run a time limit, because a break can cause an endless loop;
- proves itself first: it has to catch a break that a test is known to cover, and every change has to really change the code.

**How it differs from mutation testing.** It breaks only code that serves the specs a change touched. Its result is a list of specs with gaps, never a score. It needs no toolchain, and it doesn't block a merge.

## How hard it looks

The person chooses, in their own words, for the whole project, one area or one change. It works the way review depth does: "break every part for anything that touches tax" is enough, and there's no setting to learn.

**The levels aren't set yet.** What each includes, and which is the default, waits for costs from a real project. [results.md](results.md) has the first numbers, from the small one. Whatever the levels turn out to be:

- **A always runs,** because it's only a search.
- **The agent can suggest looking harder.** It never looks less hard without being told to.
- **Every result names the level that ran and what wasn't checked,** so a quick pass can't be mistaken for a thorough one.

This covers part of [#64](https://github.com/jszmajda/lid/issues/64), which asks for a way to mark parts of a system as high-risk.

## The scenarios

[README.md](README.md) describes the fifteen that exist. Before testing:

- **Tag the base project's helpers,** which the tagging rule now requires. A missing helper tag becomes a fault to catch.
- **Give the base project an entry point,** so that "the app never uses it" can happen.
- **Move two:** a mail server that does nothing (s05) becomes a must-catch, because step B should find it. Undeclared reliance (s08) leaves.
- **Add faults:**
  - right code whose tests, between them, leave part of the spec unchecked, in many forms;
  - a helper added between a tag and its function;
  - a tag that names the neighboring requirement;
  - a test that checks its own copy of the rule;
  - a test that only searches the source text;
  - tagged and tested code that's never used;
  - tests that cover a near-copy of the code that runs;
  - assertions in a loop that never runs.
- **Add sound cases:** a spec covered by several tests between them, one test that covers several specs, a "shall not" spec, an empty value as the right answer, a test that asserts through a helper, and a tag written as a range of IDs.
- **Add a few where the agent makes a change,** since that's when the check is meant to run.
- **Hold some back.** Someone who hasn't seen the instructions writes a set that isn't used until the end.

## How we'll test it

**What the tests have shown so far** ([results.md](results.md)). On the small project, breaking code found the most. On a real one, blinded agents that only read caught 14 of 15 known faults in under six minutes, and a script that broke code caught 3 in two hours. So the likely shape is now:

1. **A blinded agent reads,** and says which parts of a spec it thinks no test would notice.
2. **Each claim gets one small break,** and the test run settles it. The reader finds; the test run proves.

That keeps the rule that only a command or a blinded agent may say a check passed. It also needs a handful of breaks instead of thousands. The steps below haven't been rewritten to match, because this pairing hasn't been tried yet.

**Three versions, all told the same list of fault types,** so none of them loses for not knowing what to look for:

1. what Phase 6 checks today, done by the author;
2. A and B;
3. A, B and C.

The second against the first shows what blinding and the tag rule add. The third against the second shows whether breaking code earns its cost.

**Small first.** Eight scenarios, one mid-tier model, three runs each: 72 runs. That tells us what a run costs, and rules out any version that's clearly not good enough. It can't show that a version reaches the bar: catching 24 out of 24 would only show a rate of at least 88%.

**Then the full set.** Showing a catch rate of at least 95% takes about 60 different faults with none missed, or 93 with one missed. Repeating the same fault doesn't count. The base project's specs have 21 parts, so most of these can be built the same way as the ones we have.

**Then on real projects,** with fresh random specs from the finance tool and the game. The game matters for false alarms, because most of its specs are sound. A second reader settles disagreements and also checks a sample of the agreements.

**Sealed off.** The answers are in this repository, on a public pull request, and in notes on the maintainer's computer, which agents there load on their own. So each run happens in a container that holds one project and the instructions, and nothing else. Its network reaches only the model's API. We check the logs for any attempt to look elsewhere.

## Deciding

The bar is for proving the check once, before it ships, and again when its instructions change or a new kind of model runs it. It isn't something each change has to prove. To go into the core workflow:

- **A, settled by search: 100%.** There's no judgment in it.
- **The thorough level: at least 95% of the faults caught in a single run.** The default level is measured on the same faults, and its rate is published, so people know what they're choosing.
- **At least nine in ten reported faults are real,** on real projects. Without this, a check could reach 95% by reporting everything.
- **Clearly better than today's Phase 6 checks.** C also has to beat A and B alone, or it stays for audits.

95% is demanding and has some precedent. LID's differential audit, which uses blinded agents, caught [23 of 24 planted gaps](https://github.com/jszmajda/lid/blob/main/site/src/research/differential-catch-rate/index.md) in an exam its report calls too easy. It used about 343,000 tokens per requirement, which would be far too much for every change. So cost isn't part of the bar: we measure it, then decide whether the check runs on every change or only in audits.

The core skill has about 300 bytes left under its size limit, so all but a line or two goes in a reference file.

## Settled

- **`@spec` is a firm part of the contract.** A spec ID in a comment without it isn't a tag. A comment can name a spec to contrast with it, and a search can't tell the difference ([Discussion #33](https://github.com/jszmajda/lid/discussions/33)).
- **Helpers carry tags too.** When a spec changes or goes away, one search then finds all the code that served it. This changes `LID-CORE-022`, which says to tag the entry point and "not every helper", and `lid-coach`, which treats tags spread through helpers as a warning sign.
- **A long list is a warning sign.** A helper names each spec it directly serves. When the list passes about ten, either the function does too much, or it's a piece of behavior that needs a spec of its own. The audit counts, because a search can. `lid-coach` helps decide which it is.

**What tagging helpers costs.** A script estimated the lists for untagged helpers in two of the projects, from who calls them:

| Helpers that would list | Finance tool | Game |
|---|---|---|
| 1 to 3 specs | 71 | 78 |
| 4 to 9 | 42 | 56 |
| 10 or more | 28 | 36 |
| Longest list | 45 | 139 |

So about half would be short, and one in five would raise the warning. On functions that already have tags, a list that long is rare: three across both projects. The estimate matches functions by name and leaves out names used more than once.

The risk is drift, because more tags means more that can go stale. Steps A and B are there to catch that.
