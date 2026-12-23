# Plan: check that spec tags are true

LID checks that every spec has a citing test and that every tag names a real spec. This plan is for checking that those links are true ([#155](https://github.com/jszmajda/lid/issues/155)). For a spec marked `[x]`, that means three things:

- the tagged code is what makes the spec true;
- the spec's tests would notice if any part of it broke;
- the project really uses that code.

It also covers the other direction: all code inside an arrow should trace to a spec.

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

1. **The commonest fault is a test that checks less than its spec says:** 12 of the 23 faulty specs.
2. **Emptying the whole function misses most faults.** It flagged 4 of the 23. A partial test still fails when the whole function is gone, so it looks sound.
3. **Emptying functions also raises false alarms.** Two agents went on to empty nearly every tagged function they could, covering 987 specs. For 65 of them, the spec's own tests didn't notice, and 43 of those were fine. Most say what the system must *not* do, or have an empty value as the right answer.
4. **Some code is built, tagged and tested, and the app never uses it:** four of the finance tool's 25.
5. **Tags drift.** In two projects, someone had added a helper between a tag and its function, so the tag now sat on the helper. In the private app, 215 specs have tags that also describe the requirement, and for 15 of them the description fits a different one.

**What this doesn't show:** whether breaking code finds more than careful reading does. The agents read first and broke code to confirm, so we can't tell the two apart. Breaking code is the expensive step, so the test below measures it separately.

## The check

Three pieces, cheapest first. The agent follows written steps, and there's no tool to install.

**A. While writing tests (Phase 5).** For each part of the spec, name the assertion that fails if that part is wrong. This goes after the commonest fault before any code exists.

**B. By reading, once the code is done (Phase 6).** For each spec whose text, tests or tagged code the change touched:

1. **Links:** there is tagged code and a citing test. The tag names the right requirement and sits on the code that does the work, not on a helper or a wrapper.
2. **Path:** the project's real entry points reach that code, with real values. For a library, those are its public functions. The tests run that same code, not a copy or a stand-in.
3. **Parts:** each part of the spec has an assertion that would fail without it.

Code the change added or edited also has to trace to a spec. When it doesn't, the person decides: a missing tag, a missing spec, or code to remove.

**C. By breaking code.** In a scratch copy:

1. Run the spec's tests first. If they already fail or are flaky, stop and say so.
2. Break one part of the spec with the smallest change that does it. For a "shall not", make the forbidden thing happen.
3. Run the spec's tests. One must fail on an assertion. A crash or a failed build doesn't count.

The breaks come from the parts of the spec, never from the code. That's the line between this and mutation testing, which #155 rules out.

**Afterward.** The agent repairs what the design docs settle and brings the rest to the person. An open fault holds up completion the way LID's other structural checks do, and the person can waive it. "Couldn't tell" has to say what was tried.

**In the audit,** B and C can run over a whole segment or a sample, including a list of untraced code.

**What it leaves out:** undeclared reliance, which the audit already searches for, and behavior no spec states, which the experimental differential audit looks for.

## The scenarios

[README.md](README.md) describes the fifteen that exist. Before testing:

- **Give the base project an entry point,** so that "the app never uses it" can happen.
- **Move two:** a mail server that does nothing (s05) becomes a must-catch, because step B2 should find it. Undeclared reliance (s08) leaves.
- **Add faults:**
  - right code with a test that covers only part of the spec, in several forms;
  - a helper added between a tag and its function;
  - a tag that names the neighboring requirement;
  - a test that checks its own copy of the rule;
  - a test that only searches the source text;
  - tagged and tested code that's never used;
  - tests that cover a near-copy of the code that runs;
  - assertions in a loop that never runs.
- **Add sound cases:** a "shall not" spec, an empty value as the right answer, a test that asserts through a helper, and a tag written as a range of IDs.
- **Add a few where the agent makes a change,** since that's when A and B are meant to run.
- **Hold some back.** Someone who hasn't seen the instructions writes a set that isn't used until the end.

## How we'll test it

**Three versions, all told the same list of fault types,** so none of them loses for not knowing what to look for:

1. what Phase 6 checks today;
2. A and B;
3. A, B and C.

The second against the first shows whether the check helps. The third against the second shows whether breaking code earns its cost.

**Small first.** Eight scenarios, one mid-tier model, three runs each: 72 runs. That tells us what a run costs and whether any version is clearly ahead. Only then do we decide on the full set and a second, stronger model.

**Then on real projects,** with fresh random specs from the finance tool and the game. The game matters for false alarms, because most of its specs are sound. A second reader settles disagreements and also checks a sample of the agreements.

**Sealed off.** The answers are in this repository, on a public pull request, and in notes on the maintainer's computer, which agents there load on their own. So each run happens in a container that holds one project and the instructions, and nothing else. Its network reaches only the model's API. We check the logs for any attempt to look elsewhere.

## Deciding

A and B go into the core workflow if they pass, and C joins them only if it clearly beats reading alone. Otherwise C stays for audits and doubtful specs, or goes. Suggested bar, to be settled before the first run:

- at least 80% of the faults caught, each in most of its runs;
- at least 25 points better than today's Phase 6 checks;
- at least four in five reported faults are real, on real projects;
- no more than about 20% extra tokens on a typical change.

The core skill has about 300 bytes left under its size limit, so all but a line or two goes in a reference file.

## Open decisions

1. **Does a spec ID in a comment, without `@spec`, count as a tag?** Suggested: yes, when it's directly on a definition. In the finance tool's sample, 9 of 14 specs without the marker were faulty and 5 of 9 with it, which is no clear difference. The core spec should say so, so that every check agrees.
2. **Does an untagged helper count as traced when tagged code uses it?** Suggested: yes, within the same segment. Tags mark a behavior's entry point (`LID-CORE-022`). One tag very high up would cover everything beneath it, so the check reports that.
3. **Is the suggested bar right?**
