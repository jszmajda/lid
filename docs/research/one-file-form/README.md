# What today's LID does with a one-file project

Issue [#160](https://github.com/jszmajda/lid/issues/160) proposes a one-file form of LID for very small projects: the whole design in `docs/high-level-design.md`, one section per area. Before designing it, these scenarios ask what LID 1.5.0 already does with a project shaped that way.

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
