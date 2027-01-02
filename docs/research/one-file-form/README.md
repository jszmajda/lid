# What today's LID does with a one-file project

Issue [#160](https://github.com/jszmajda/lid/issues/160) proposes a one-file form of LID for very small projects: the whole design in `docs/high-level-design.md`, one section per area. Before designing it, these scenarios ask what LID 1.5.0 already does with a project shaped that way.

Lite mode, which this led to, differs from the form tested here in two ways: the file is `docs/design.md`, and a project outgrows it when its intent becomes too complex for one file, not at a number of specs (`docs/intent/linked-intent-dev/core/core-design.md` § Lite mode).

**Finding: once a project is in this form, LID already keeps it. Starting one is what fails.**

## The scenarios

`base/` is a toy tool library with 11 specs in four areas, written in the proposed form. Its `AGENTS.md` has a short paragraph saying the whole design is one file and what each section holds. Each scenario ran twice on Claude Sonnet at medium effort, on 2026-12-23. The prompts tell the agent not to stop between phases.

| Scenario | What was asked | Result |
|---|---|---|
| `small-change` | Send reminders two days ahead, not one | **2 of 2 right.** Both specs, the message, the code and the tests changed together, and the design stayed one file. |
| `reversed-rule` | Take the cap off late fees | **2 of 2 right.** One decision row, with the old cap as the rejected option and a reason. |
| `area-moves-out` | Move Loans to its own place in the tree | **2 of 2 right.** All six specs moved word for word, its decisions went too, and the other three areas stayed put. No ID, tag or application code changed. |
| `left-alone` | `/update-lid` | **2 of 2 right.** Nothing changed. Both replies noticed the missing `docs/intent/` folder and recommended keeping the one file. |
| `start` | Start a tiny new project with its whole design in one file | **1 of 2.** One run put its specs in `docs/intent/library-loans/library-loans-specs.md`. |

The run that split its specs explained why: "LID keeps these apart from the design, so I read 'one file' as one design document." That is `LID-CORE-056`, which keeps requirement lines in `{node}-specs.md`.

Neither new project marked its area with a node name and prefix, or started its decision rows with spec IDs. LID has nothing that would tell it to.

## How big is very small?

The form needs a point at which an area should move out. These figures come from eleven LID projects on the maintainer's machine, measured on 2026-12-23, plus OpenDoc, the small public project named in #160.

| What was measured | Result |
|---|---|
| Specs in a typical area (136 areas; design doc plus specs file) | median 37, middle half 20 to 68 |
| Characters of design and specs for each spec, in full LID | median 907 |
| The same for OpenDoc, which began as one design doc and one specs file | 433, with 63 specs |
| Largest project's design docs, as tokens (characters ÷ 4) | about 542,000 |

**Fitting in the context window rules nothing out.** The sessions above ran with a window of 1,000,000 tokens, so the design docs of every one of these projects would fit in one file, including one with 1,830 specs.

**A count of specs is a better bar.** An agent can count specs with one search instead of judging. The count also tracks reading time: at the careful rate of about 1,000 characters a minute suggested in [#28](https://github.com/jszmajda/lid/issues/28), a spec and the design around it take about a minute in full LID, and less in a one-file design.

**About 50 specs is a reasonable first number.** At that size a whole one-file project is no bigger than one ordinary area of a larger project, which LID already expects a reader to hold whole. 91 of the 136 areas have 50 specs or fewer. Of the eleven projects, only the smallest, at 48, would qualify. OpenDoc's one specs file holds 63, and the next area it added got a folder of its own.

It's a rule of thumb for when to move an area out, not a measured limit.

## Limits

- Two runs per scenario, one model and one toy project. These are leads.
- Every scenario is a single change. Nothing here shows that a one-file design stays sound over a series of them, which is where the cost study's single spec file turned into a changelog.
- `base/` was already well formed, so an agent had a good pattern to copy.
- **Five checks were corrected after results came in.** They looked for tests only in `tests/`, for one spelling of a link, for no edits to test files when an area moves, for particular words in a decision's reason, and for any mention of `docs/intent/` in a reply. Each failed runs that were right. The script tests its checks against hand-made right answers for four of the five scenarios, and `start` has none.
- Two results come from reading, not from a script: the reasons in `reversed-rule` ("a capped fee lets a member keep a tool for months for a small sum"; "under a low cap, a member can keep a tool for months and pay very little") and the replies in `left-alone`.

## Running them

```
python3 run_scenarios.py selftest
python3 run_scenarios.py run OUT --runs 2
python3 run_scenarios.py check OUT
```

A run starts one `claude -p` session per scenario in a throwaway copy, with only this checkout's `linked-intent-dev` plugin loaded. Two runs of all five came to $3.97 at list price. Keep `OUT` outside the repository.
