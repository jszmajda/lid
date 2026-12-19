# Research data: cross-segment reliance (PR #144)

This folder holds the research behind pull request #144, which changes how LID records a decision that one design node relies on from another, and how an agent finds those dependents when the decision changes. It has the surveys and questions sent to two outside models and their replies, the cold reads of the draft, three sets of blind evaluation scenarios, a small pilot eval, four rounds of evals on a test project, and the Phase 4 edge audit. Some files were edited before publication; see "Changed for publication" below. The write-up that draws the evidence together is [`../cross-segment-reliance.md`](../cross-segment-reliance.md).

The eval test project ("the fixture") is a two-crate Rust project: a core crate that owns the rules and a UI crate that displays and restates some of them. Changes to it are referred to by number ("change 16").

## Files

- `phase2-carryover-kdd.md`: the longer draft of the HLD's Key Design Decision *Decisions that other nodes rely on*, kept when review slimmed the HLD entry to principles. Its mechanics were carried into the core design in Phase 2.

### `consultations/`: outside review (backs the research summary, which a later article writes up)

- `prompt.md`: the first-round brief sent to both models: LID in brief, the owner's question, known failures, and the results of the two surveys (15 private projects, labelled P1–P12, and about 60 public repositories).
- `fable.md`, `astra.md`: the first-round replies from Claude Fable 5.2 (Consultant A) and GPT-6.2 Astra (Consultant B).
- `r2-prompt-A.md`, `r2-prompt-B.md`: the second-round prompts. Each holds the first brief, both replies, the summary shown to the owner, the owner's feedback, and the new questions. The two differ in one line, which tells the reader whether it is Consultant A or B.
- `r2-fable.md`, `r2-astra.md`: the second-round replies.
- `coldread-prompt.md`, `cr-fable.md`, `cr-astra.md`: the first zero-context cold read of the Phase 1 diff and PR description, and both models' findings. Backs the cold-read comment.
- `coldread2-prompt.md`, `cr2-fable.md`, `cr2-astra.md`: the second cold read, after revision.

### `scenarios/`: blind scenarios (backs the scenarios comment)

Three subagents each designed scenarios in which an agent that follows LID faithfully still gets a cross-component change wrong. None was told about the research or the planned fix. The word "fixture" in these files means each scenario's own made-up project.

- `open-brief.md`: scenarios from an open brief.
- `observed-failures.md`: scenarios built from a list of failures seen in real projects.
- `change-sequences.md`: sequences of changes over time, including projects that are not software.

### `evals/`: evals (backs the results comment and the pre-registration comment)

The four rounds ran in LID's cost-eval harness, in folders named `runs/xseg/`, `runs/xseg-declared/`, `runs/xseg-cascade/` and `runs/xseg-phase5/`. The scripts still use those names.

- `search-pilot/`: a small pilot of the drafted search instruction, run before round 1 on four of the blind scenarios (24 runs, graded blind). `gen/fixtures.py` and `gen/fixtures.json` build the scenario projects, `gen/run.py` runs them, `gen/insert.md` is the drafted instruction, `gen/workflow-baseline.md` and `gen/workflow-treatment.md` are the workflow given to each arm, `rubric.md` and `grades.md` are the grading, and `key.json` maps the blind run names to scenario and arm. What the treatment adds (`gen/insert.md` and one sentence in the boundary rule) is exactly what round 1 added to LID v1.4.6 as arm D.
- `round-1-search/`: round 1, the lean round, which tested wordings of the boundary rule (arms C, C+ and D) against released LID (arm B). Its pre-registration and results are in the PR comments; this folder has `scores.json` (one row per fork), `score.py` (how it was scored), `rebuild_arms.py` (rebuilds the three skill variants), and the run scripts `run.sh` and `xseg-queue.sh`, with `STATUS`.
- `round-2-declared/`: round 2, which asked whether declaring the reliance makes agents keep it. `PREREG.md` (with `PREREG.sha256`, written before any fork ran) and `PREREG-ERRATA.md`, `RESULTS.md`, `scores.json`, `score_declared.py`, and the run scripts `run.sh` and `queue.sh`, with `STATUS`.
- `round-3-cascade/`: round 3, which tested a skill that carries the cascade into what relies on the change, the `@reliance` code tag, and expectation tests. `PREREG.md` (with `PREREG.sha256`), `RESULTS.md`, `scores.json`, `score_cascade.py`, `build_arm.py` (builds the cascade skill variant from LID v1.4.6), and the run scripts `run.sh` and `queue.sh`, with `STATUS`.
- `round-4-counted/`: round 4, the counted round, which ran this PR's revised core workflow against released LID on changes 16 and 17, with a simulated owner who can answer the question each change raises. `PREREG.md` (with `PREREG.sha256`), `RESULTS.md`, `scores.json` (one row per fork: automated measures, hand codes and the key audit's verdict), `score_phase5.py` (the pre-registered scorer), `sensitivity_pass2.py` (the leak sensitivity figure and two corrections the scorer doesn't make), `sensitivity_m5_all.py` (rule 7 under the narrower notes reading, re-coded on all 52 forks after scoring), `CODING-BRIEF.md`, `M5-RECODE-BRIEF.md` and `KEY-AUDIT-BRIEF.md` (what the hand coders, the notes re-coders and the key auditor were told), the run scripts `run.sh` and `queue.sh` with `STATUS`, and `logs/` (the round log and the scorer's output).

### `edge-audit/`: the Phase 4 edge audit of LID's own specs (backs the Phase 4 comment and the rulings comment)

- `prompt-A.md`, `prompt-B.md`, `prompt-C.md`: the prompts given to three blind readers, each with one batch of the drafted EARS lines.
- `triage.md`: how each reported fork was settled: narrowed to match the approved design, brought to the LID author, or left as is.
- `dependents.md`: this change's own dependents in the LID repository, how each adjusts, and what was checked and found unaffected.
- `setspec.py`: a small helper that replaces or deletes a spec line by its ID.

### `cochange/`

- `cochange.py`: replays a repository's history and reports pairs of segments that keep changing together. It backs the core design's signal for when a boundary needs review: repeated changes that each touch the same set of nodes.

## Changed for publication

- The private projects in the surveys appear only under the labels P1–P12 (with P6b), as they were sent to the outside models.
- Personal names, machine names and local file paths were removed or replaced. Where text was removed, it is marked "[path removed]" or explained in a comment.
- The fixture's name is replaced with "fixture", its UI crate is called "fixture-ui", and its UI segment "ui". Spec IDs, identifiers and text from the fixture in the scoring scripts are replaced with placeholders in angle brackets. The scripts show the method; they do not run as they are.
- Round 3's `RESULTS.md` describes change 16 in general terms, without the fixture's own words.
- Rounds 2 and 3's `PREREG.md` files are unchanged and match their `PREREG.sha256`, the hash of each file as written before its round ran.
- Round 4's `PREREG.md` had local paths and the fixture's words replaced, so it no longer matches its `PREREG.sha256`, which is the hash of the file as written before the round ran. Its other files had the same replacements, and its scorer's fixture markers are placeholders, as in round 3. Its `scores.json` keeps counts and codes and leaves out the message text the scorer stored, the coders' notes and the key audit's notes. The LID author's name in its round log is replaced with "the LID author".

## Left out

- Raw run transcripts, fork and grading logs, and agent workspaces, which contain the fixture's content and the evaluation's answer key.
- The fixture itself, its built variants, and the scripts that built them (`build_variants.py`, `build_tests_variant.py`), because they edit the fixture's code and docs and name the dependencies the graders check.
- The graders, the simulated owner's prompts, and the hidden change scripts, which are the evaluation's answer key.
- Round 1's `scope-sentences.json`, which quotes agents' messages about the fixture, and a small side analysis of how forks opened the UI code, which has no script or notes saying how it was made.
- The copy of the LID repository holding the skill variants (`runs/xseg/lid-arms`); `rebuild_arms.py` and `build_arm.py` rebuild them from LID's tagged releases.
- Raw API output from the consultations (`.json` and `.err` files), where the reply is already here as Markdown. The `.json` files also held the models' reasoning text.
- The pieces the consultation prompts were assembled from, which repeat text already in `prompt.md` and `r2-prompt-*.md`.
- The pilot's `bundle.md`, the 250 KB bundle of run outputs that was graded; `grades.md` quotes the evidence for each grade.
- Drafts of the PR description and PR comments, which are already public on the PR.
- Round 4's answer key (in its keyed change script), the replay and held-out question sets the key-match call was checked on, the hand-coding packets, the per-code hand codes (including the M5 consistency check) and their code table, and the key audit's per-fork file: each holds the key's content or the agents' messages about the fixture.
