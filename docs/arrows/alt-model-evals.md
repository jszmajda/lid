# Arrow: alt-model-evals

The alternate-model eval runner — runs LID's existing behavioral eval suites on non-Claude models through OpenRouter, driving the opencode coding agent inside a hardened container and capturing outputs in `skill-creator`'s per-eval shape for grading. Optional evidence for maintainers, never a merge gate.

## Status

**MAPPED** — leaf segment (#78), sampled 2026-09-27, not yet audited. 131 of 132 specs implemented, including the module interface the packaging checks use (`ALT-EVAL-API-001`–`003`); the `ALT-EVAL-REC` process specs are satisfied by `tested_with` entries: 001 to 004 by the 1.4.0 capability roster's, and `ALT-EVAL-REC-005` (recording a batch run on a copy with the capability subsystem removed) by the Gemini 4 Argon and Muse Glimmer 30B entries of 2026-10-16. `ALT-EVAL-REC-006` (cost probes are never graded or recorded) is marked once a recording follows it.

## References

### HLD
- `docs/high-level-design.md` § *Code and tests for LID* — *Alternate-model runs* (optional evidence); tenets *Design for the pair, not the model* and *LID runs on the agent, not a runtime*

### LLD
- `docs/intent/alt-model-evals/alt-model-evals-design.md`

### EARS
- `docs/intent/alt-model-evals/alt-model-evals-specs.md` (132 specs, prefix `ALT-EVAL-*`, facets `CLI`, `KEY`, `STAGE`, `BOX`, `RUN`, `ROSTER`, `COST`, `OUT`, `API`, `REC`)

### Tests
- `tools/alt-model-evals/test_run_eval.py` — 145 tests against a stub `docker`/`npx`/`git` (`testdata/stub_harness.py`) and a local copy of OpenRouter's model list, plus recorded opencode 1.18.32 event streams (`testdata/opencode-events-*.jsonl`). Run: `python3 tools/alt-model-evals/test_run_eval.py`.

### Code
- `tools/alt-model-evals/run_eval.py` — the runner (stdlib Python, 3.9+)
- `tools/alt-model-evals/Dockerfile` — the harness image
- `tools/alt-model-evals/rosters.json` — roster presets (`capability`)

## Architecture

**Purpose:** Widen the set of models LID's eval results speak for, without making any contributor need an OpenRouter key, a container runtime, or the runner.

**Key Components:**
1. **Staging** — per run, a random scratch directory under `$XDG_CACHE_HOME/lid-alt-evals/` holding the fixture (a one-commit git repo), a copy of the invocation's `plugins/` snapshot (exactly the files its recorded tree ID covers, minus every `evals/` and `*-workspace/`), and the generated harness config.
2. **Harness container** — opencode (pinned) with the fixture read-write, plugins read-only, read-only root, dropped capabilities, 2 GiB / 512-process limits, key passed by name only.
3. **Capture container** — a second container with no network and no key produces `changes.patch` and `git-log.txt`, so host git never runs over the model-writable `.git`.
4. **Outputs** — `skill-creator`'s per-eval shape plus `batch.json` recording the `plugins/` git tree ID, which makes a dirty-tree batch citable once the tested text is committed.
5. **Rosters** — presets in `rosters.json` (`capability`: a model's capability-flag evidence roster) run across suites and models, batches interleaved by model and run in lanes, with per-model harness-error and cost stops.
6. **Cost** — every turn priced at OpenRouter's published prices; `--estimate` projects a batch's or roster's cost and time from a two-run probe, and `--max-cost` caps each model's spend.

## Spec Coverage

| Category | Spec IDs | Implemented | Gaps |
|---|---|---|---|
| Invocation | ALT-EVAL-CLI-001 to 018 | 18 | 0 |
| Credentials | ALT-EVAL-KEY-001 to 004 | 4 | 0 |
| Staging | ALT-EVAL-STAGE-001 to 015 | 15 | 0 |
| Harness and sandbox | ALT-EVAL-BOX-001 to 019 | 19 | 0 |
| Run lifecycle | ALT-EVAL-RUN-001 to 013 | 13 | 0 |
| Rosters | ALT-EVAL-ROSTER-001 to 012 | 12 | 0 |
| Cost | ALT-EVAL-COST-001 to 020 | 20 | 0 |
| Outputs | ALT-EVAL-OUT-001 to 022 | 22 | 0 |
| Module interface | ALT-EVAL-API-001 to 003 | 3 | 0 |
| Recording (process) | ALT-EVAL-REC-001 to 006 | 5 | 1 (REC-006, marked at the next recording) |
| **Total** | | **131** | **1** |

## Key Findings

1. **The sandbox has to hold in both directions.** Capture runs in its own container because host git executes programs named in a repository's own config (`core.fsmonitor`, filter and diff drivers); the tests plant such a config and a symlinked `.git` and assert the host never touches them.
2. **The event-stream parser is pinned to real output.** Recorded opencode 1.18.32 streams are committed test fixtures, so a harness bump that changes the stream's shape fails a test rather than silently mis-grading.
3. **Spend tracks reasoning, not price.** Across the models run so far, spend on the same roster varied more than tenfold, mostly with how much a model reasons, so the runner estimates from a two-run paid probe rather than from earlier rosters' token counts.
4. **Reliance.** The runner reads eval suites in the shape `project-structure` § Eval suites defines (PROJ-STRUCT-094), graded results go into `tested_with` in the entry form it states (PROJ-STRUCT-097), and a batch run on a capability-stripped copy is recorded when the copy meets the evidence-run rule that section states (PROJ-STRUCT-098). The `capability` preset's test projects, the default effort, and the rule for repeating a run cut short follow `linked-intent-dev` § Capability Flags, which LID-CORE-149 carries out. Pinned by `test_shipped_suites_read_as_the_runner_reads_them`, `test_capability_preset_runs_the_flags_test_projects`, and `test_default_effort_is_the_evidence_effort`. So `blockedBy` holds `core` and `project-structure`.
5. **Others rely on this segment.** The packaging checks run opencode in the runner's container through its stated module interface (`ALT-EVAL-API-001`–`003`). `project-structure`'s eval-suite conventions name the runner's `changes1.patch` and `changes.patch` as what a follow-up eval's assertions are graded on (`ALT-EVAL-OUT-007`, `017`; PROJ-STRUCT-095), and its `.claude/settings.json` allows the runner's entry point (`ALT-EVAL-CLI-010`). With this segment's reliance on `project-structure`, that forms a cycle; the edge project-structure → alt-model-evals is left out of the lists.

## Work Required

### Nice to Have
1. Deferred in the LLD: baseline (without-skill) runs, a second harness, a per-batch minted key, egress limited to OpenRouter.
