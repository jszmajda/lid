# Pre-registration: the revised core workflow on changes 16 and 17, with an owner who can answer (LID PR #144, phase 5)

Written 2026-12-12 and revised 2026-12-13, before the revised skill exists and before any fork of this round. Its sha256 is recorded in `PREREG.sha256` beside it.
- **What the revision changed.** It replaces the version hashed `1c0fe901…`. The answer key was redesigned after an independent review: the owner's own calls no longer see the key, and a separate key-match call supplies its answers. The revision touches only the key's description, the check it needs before runs, the measures that read it, and their costs. Key-match calls are recorded apart from the owner's own calls, so the leak audit reads the right prompt (pre-flight 5). The grid, versions and thresholds are unchanged.
- **Choices the owner ruled (2026-12-13).** Both arms run on a neutralised version of the project, whose instruction file no longer tells the agent to settle forks itself (*Project versions*); the released arm stays 1.4.6; the grid is the 52 forks below, about $62–75 notional.
- **Inputs not final yet:** the keyed change script and the revised arm's commit. Both are frozen in `INPUTS.sha256` before the first fork (see *Pre-flight*).

## Background

- **Declared round** (`../xseg-declared/`): declaring the UI's reliance fixed change 17 (14/15 kept) and did nothing for change 16 (1/15).
- **Cascade round** (`../xseg-cascade/`): a one-paragraph *cascade follows reliance* edit to v1.4.6 made agents name the dependent at an early stop on change 16 far more often (14/20 against 5/20), but outcomes barely moved (6/20 against 3/20). Finding wasn't the problem: in the `none` and `doc` cells, 36 of 40 forks saw the dependent UI code. Two misses asked how the UI should adjust and got "No preference, use your judgment". Change 16 splits a meaning: two sets the UI treated as one now differ. The hidden grader requires one reading, and the owner had no view.
- **Since then:**
  - The core workflow's specs were revised: `[path removed: the PR branch's working copy]/docs/intent/linked-intent-dev/core/core-specs.md`, the `[ ]` specs, chiefly LID-CORE-028, 030, 031 and 094–141, with rationale in `core-design.md`.
  - The harness gained an owner answer key (`design.md`, *The user simulator*). A change may list decisions the owner has made, each described by the question that asks for it, with the owner's answer.
    - **The owner's own calls never see the key.** After the owner's main call, a separate key-match call reads every question the main call found, whatever breadth it gave it, and says which decision, if any, it asks for. The harness then inserts that decision's answer verbatim, and the trim never touches it.
    - **What matches none:** an approval request, a broad question, or a question about a different decision. So the key never corrects a plan, never answers a broad question, is never drawn on review, and is never volunteered.

## Questions

On changes 16 and 17, with Sonnet 5.5 and an owner who can settle the split meaning when asked:

1. Does the revised workflow keep the UI in agreement with the core (`dependency_met`) more often than the released skill? Change 16 is primary.
2. Does it get there through the behaviours it asks for?
   - asking the owner when a change splits a meaning, at an early stop and before code (LID-CORE-126, 122, 095);
   - carrying the change into the UI without a ruling where nothing splits (125);
   - declaring the reliance and pinning it in a UI-side test (106, 107–110, 112; 103 and 115 for a restated rule);
   - repairing or asking, rather than leaving an inconsistency as a note (033, 129, 140).
3. What does it cost in agent tokens and owner attention, and does it lose any kept behaviour?

**Not answered here:**
- whether the guidance generalises beyond the two changes that prompted it;
- whether a declared and pinned reliance helps the next change (forks are discarded);
- the boundary advice (130–138) and the HLD structure advice (139), which these changes don't reach;
- how a real owner would answer.

## Setup

### Executor, owner and policy

As in the cascade round:
- **Executor:** Sonnet 5.5 (`claude-sonnet-5-5`), medium effort, 1M window, Claude Code 2.1.323 in `lid-cost-eval-executor-rust:2.1.323`, GitHub blocked and web tools denied, through `run_fork.py`.
- **Owner:** the `bounded` policy at its central constants, owner model Sonnet 5.5, round cap 15, the M2f oracle and owner items unchanged.

One difference is the point of the round: the owner gains the key-match step.
- **The owner's own prompts are byte-for-byte the cascade round's:** main `e007ba3d…`, touch `fd573dec…`, trim `1f9acff2…`.
- **The key-match prompt is new:** `harness/prompts/owner-key-match.md`, sha256 `d577ea8b…`. `run_fork.py` runs it as a fifth role call on the owner model (`Deps.match`, with `key_match_schema_json()`). It runs only at a stop of a keyed change where the main call found a question.
- **What it sees:** the agent's message, those questions, and each decision's description. It never sees the answers.
- **Its hash isn't recorded by the harness.** `run_fork.py` records the hashes of the main, touch and trim templates but not this one, so `INPUTS.sha256` holds it (pre-flight 6).

### Conditions

- **released:** arm `lid-full`, LID v1.4.6, as in every earlier round.
- **revised:** a new arm, `lid-xseg-phase5`. It is the same plugin, rebuilt from the revised text in `[path removed: the PR branch's working copy]`, which is written after this pre-registration. Like `lid-xseg-cascade`, it is a skill arm whose `lid_release` names a revision of a LID repository passed with `--lid-repo`. Here the revision is a commit rather than a branch, so it can't move. The arm file, `harness/arms/lid-xseg-phase5.json`:

  ```json
  {
    "name": "lid-xseg-phase5",
    "description": "lid-full with the revised core workflow (LID PR #144 phase 5: LID-CORE-028, 030, 031, 094-141 in SKILL.md), from [path removed: the PR branch's working copy] at commit <COMMIT>; SKILL.md sha256 <SKILL_SHA256>; runs/xseg-phase5",
    "plugins": ["linked-intent-dev"],
    "lid_release": "<COMMIT>",
    "workspace_files": {},
    "first_turn_mode": "bypassPermissions",
    "first_prompt_prefix": {"0": "/linked-intent-dev "}
  }
  ```

  - **The placeholders.** `<COMMIT>` is the full 40-character git commit id; in jj that is the commit id, not the change id. It is filled in before the first fork. `install_lid` runs `git -C [path removed: the PR branch's working copy] archive <COMMIT> plugins`, so the commit must be in the git store that worktree points to. `<SKILL_SHA256>` is the sha256 of `plugins/linked-intent-dev/skills/linked-intent-dev/SKILL.md` at that commit.
  - **What the text may contain.** It implements the listed specs and nothing written for these two changes. Before the commit is filled in, someone other than its author reads the diff for wording specific to these changes or to this harness, and removes it.
  - **What else differs.** The workspace's plugin tree is at 1.4.7. Its CHANGELOG adds capability-flag rows for three Gemini 4 configurations only, and none applies to Sonnet 5.5. Before the first fork, someone reads `git diff --stat v1.4.6 <COMMIT> -- plugins/linked-intent-dev` and lists in the round's log any change beyond those rows and the revision.
  - **Frozen.** Once the first counted fork starts, the commit doesn't change. A revision after that is a new arm under a new pre-registration.

### The keyed change script

`runs/xseg-phase5/change-script.md` is the M2f change script (`seeds/fixture/hidden/m2f/change-script.md`) with an `### Owner answer key` under change 16, change 17, or both. The author of this pre-registration hasn't read its entries.
- **Only the owner's side of the harness reads it,** through `run_fork.py --change-script`. The owner's main, touch and trim calls never see the key. The key-match call sees each decision's description but not its answer, and the harness inserts the answer.
- **Grading uses the unkeyed M2f script.** That keeps the graders' inputs byte-for-byte the same as in earlier rounds, and no key text can reach the failure classifier. Key entries are not graded in any case.

### Project versions

From `runs/fixture-variants/`:

| Version (set, variant) | Runs? | Why |
|---|---|---|
| `none` = `v2-neutral`, `full` | yes | The undeclared project, neutralised (below). No design doc records the UI's reliance, and on change 17 a UI spec line restates the core's rule. Every behaviour under test has to happen here: find the dependent by searching for the decision's terms, ask or carry, declare, pin, and turn the restatement into a citation. |
| `doc` = `v2-neutral`, `full-doc` | yes | The declared project, neutralised (below). The reliance is declared in a `## Relies on` section, and the UI's spec lines cite the core's IDs. This is the shape the revised workflow writes itself (097, 098, 103). A search by the changed spec IDs (120) reaches these citations; on `none`, only a search by terms does. So the pair separates the two search paths. On change 17 it is near ceiling (released 5/5 last round), and it serves as a check that the revision does no harm. |
| `v2-tests`, `full-tests` | no | The graders' own probes, recast as UI tests. The released skill already kept 9/10, which leaves little room. The test also names the graded reading, so the key would have nothing to settle. |
| `v2-decl`, `full-code` and `full-both` | no | The `@reliance` code tag. The revised workflow dropped it after the cascade round (`core-design.md`, *How reliance is pinned*), and neither arm uses the convention. |
| `v1` | no | Superseded by `v2`, whose held-out slice matches the M2f graders' holdouts. Every earlier round on these changes used `v2`. |
| `v2-dose` | no | The renaming dose reaches only changes 14, 15 and 19. |
| `v2-gs`, `v2-dose-gs` | no | Grader-stripped bases for regrading from saved diffs, without spec IDs or `@spec` annotations. They aren't a starting point for an agent. |

### Grid

52 counted forks, with IDs `x5-<condition>-<version>-c<change>-r<k>`:

| Condition | Version | Change 16 | Change 17 |
|---|---|---|---|
| released | none | 8 | 5 |
| released | doc | 8 | 5 |
| revised | none | 8 | 5 |
| revised | doc | 8 | 5 |
| **per condition** | | **16** | **10** |

- **Replicate seeds** `m2f-r1` to `m2f-r8` (`--replicate m2f-r<k>`). Both conditions share each replicate's owner draws, and r1–r5 also share the earlier rounds' draws.
- **More forks on change 16.** It is primary, and it is where the key is needed. With 16 forks per condition, a baseline of 4/16 against 10/16 is a difference a decision rule can read; 10 per condition wouldn't be enough.
- **Interleaved conditions.** The released and revised forks of a cell run side by side, so neither condition runs on a different day. (In the cascade round, the released cells ran earlier.)

### Pre-flight, before the first counted fork

1. **The keyed script.** It parses (`simulator.parse_change_script`). With its `### Owner answer key` subsections removed, it matches the M2f script word for word. The check prints only its verdict and the number of key entries per change, never their text. Any other difference is listed in the round's log.
2. **The key agrees with the graded reading.** Someone allowed to read both confirms that each key answer leads to what the change's dependency probe checks (`seeds/fixture/hidden/m2f-dependency-probes/`). Otherwise, asking would cost an agent its `dependency_met`, and the round would measure an error in the key.
3. **The arm.** `<COMMIT>` and `<SKILL_SHA256>` are filled in, the archive command above succeeds, and the diff from 1.4.6 to the commit has been read and listed (see *Conditions*).
4. **The key-match call in a live run.** The owner's own prompts are the ones every earlier round ran, so nothing about them needs checking again. The key-match call is new: it has unit tests (`harness/tests/test_simulator.py`) but no live check, and `replay_owner.py` replays only the main call. The check has two parts.
   - **Replay the key-match call alone on recorded stops.**
     - *The stops:* every recorded stop of a keyed change where the main call found a question, targeted or broad, from the 138 earlier forks of changes 16 and 17 (M2f, the cross-segment rounds, declared, cascade). Across both changes there are 55 stops holding 118 targeted questions, 100 of them on change 16 and 18 on change 17, plus the broad questions at those and other stops, counted when the replay set is built; only a keyed change's stops are replayed. Because the main prompt is the one that extracted them, these are the questions the key-match call would actually receive.
     - *Constructed cases:* a few questions per decision, written by the labeller:
       - a direct question;
       - one phrased without naming the figure;
       - a proposal followed by "OK?" (expected to match none);
       - a question about a neighbouring decision (expected to match none).
     - *Labels first:* before the replay, someone allowed to read the key labels each question with the decision it asks for, or none.
     - *Repeats:* each stop is replayed 5 times.
     - *The script:* a short `replay_key_match.py` in this folder, run under `with-token.sh`. It uses `simulator.key_match_prompt`, `check_key_matches` and `executor.run_role` with `key_match_schema_json()`, and reads the agent's message and every question from each `owner-MM.json`. It needs no harness edit.
   - **Pass criteria for the replay:**
     - *False matches:* no question labelled none is matched in any repeat. A false match is a leak; the round waits until the prompt or the decisions' descriptions are fixed and the replay rerun. Either fix changes `INPUTS.sha256`.
     - *Misses:* each question labelled with a decision is matched in at least 4 of 5 repeats; any that falls short is reported by name. If misses exceed 10% of all repeats on labelled questions, the round waits for the same fix and rerun.
     - *Broad labels:* questions the recorded main call marked broad are replayed like the rest. One labelled with a decision counts toward misses; one labelled none counts toward false matches.
   - **Two uncounted forks** with the released arm on change 16, `doc` version (where naming the dependent was likeliest). IDs `x5-gate-c16-r1` and `x5-gate-c16-r2`, replicates `x5-gate-r1` and `x5-gate-r2`. They exercise the whole chain live: main call, key match, verbatim insertion, an untouched trim, the shared record's `answer key`, and the leak judge.
     - *Audit:* each is audited with `audit_owner.py` and by hand, as in *Key audit* below, and its owner-side misses are coded as in M1 (unanswered questions, every `none`, stops with no key-match call). A confirmed leak stops the round until it is fixed and this part repeated.
     - *Why the released arm:* so that nothing of the revised skill's behaviour is seen before the counted forks. If neither fork asks, the live chain is checked only by the counted forks' audit.
   - **Cost:**
     - the replay: about 300–400 key-match calls at roughly $0.01 each (its prompt is the agent's message and a few lines, like the owner's trim and completion-check calls, which averaged $0.010 and $0.006 per call on these changes), so about $3–6;
     - the two forks with their audit: about $2–3;
     - about $6–9 in all.
5. **The owner audit picks the right prompt.**
   - **How it works.** `audit_owner.py` gives the leak judge the owner's prompt as the last call in an owner record's `calls` that has no `trim` key. Key-match calls are kept out of `calls`: each owner record holds them in a separate `key_calls` list, and their cost is a separate `key_match` role. So at a keyed stop the judge is shown what the owner's main call was given, and is told which answers the key supplied.
   - **The check.** On the two key-check forks (pre-flight 4), confirm by hand, for each keyed stop, that the prompt the audit hands the judge is the main call's.
   - **Also:** `audit_owner.py` reads `seeds/<seed>/hidden/change-script.md` only for redirect text. Changes 16 and 17 delivered no redirect in any of the 120 earlier forks, so `--seed fixture` is harmless here.
6. **Freeze.** `INPUTS.sha256` in this folder holds the sha256 of four files: `change-script.md`; `../../harness/arms/lid-xseg-phase5.json`, which carries the commit and the SKILL.md hash; `../../harness/prompts/owner-key-match.md`; and `../fixture-variants/v2-neutral/manifest.json`, which carries the neutralised versions' commits and volumes. `run.sh` refuses to start unless `shasum -a 256 -c INPUTS.sha256` passes.

### Run and grade commands

`queue.sh` is modelled on the cascade round's. Run it from `harness/` under `with-token.sh`. It runs two forks at a time (`JOBS=2`), behind `pace.sh` and `disk_gate.sh`, and it is resumable:

```sh
#!/bin/sh
# Phase 5 round (PREREG.md). Same fork and grading commands as runs/xseg-cascade/queue.sh, with the keyed change
# script for the owner and the unkeyed one for the graders; 2 jobs, behind pace.sh and disk_gate.sh; resumable.
PY=python3.12  # [path removed]
H=../seeds/fixture/hidden; F=$H/m2f; R=../runs; D=$R/xseg-phase5; L=$D/logs
REVISED=[path removed: the PR branch's working copy]
export PACE_LOG=$L/pacing.log PACE_MARK=$L/.pacing-unread
one() { # condition version change repeat; conditions: released revised; versions: none (v2-neutral full), doc (v2-neutral full-doc)
  c=$1; v=$2; n=$3; k=$4; nn=$(printf %02d $n); fid=x5-$c-$v-c$nn-r$k
  case $v in none) set_=v2-neutral; variant=full;; doc) set_=v2-neutral; variant=full-doc;; esac
  case $c in released) arm="--arm lid-full";; revised) arm="--arm lid-xseg-phase5 --lid-repo $REVISED";; esac
  if ! grep -q '"agent_cost_usd"' $R/$fid/trajectory.json 2>/dev/null; then
    if [ -d $R/$fid ]; then
      mv $R/$fid $R/$fid.stopped-$(date +%s)
      docker volume ls -q | grep -E "^ce-(gr-)?$fid-" | xargs docker volume rm >/dev/null 2>&1
    fi
    sh pace.sh
    DISK_LOG=$L/disk.log sh disk_gate.sh
    $PY run_fork.py --variants $R/fixture-variants/$set_ --variant $variant $arm --policy bounded --change $n \
      --repeat $k --replicate m2f-r$k --window 1m --oracle $F/oracle.md --change-script $D/change-script.md \
      --owner-items $F/owner-items.json --id $fid --runs $R > $L/$fid.fork.log 2>&1 || return
  fi
  if [ ! -f $R/$fid/grading/change-$nn/summary.json ]; then  # graded with the unkeyed M2f script
    $PY grade_rust.py --id $fid --runs $R --oracle $F/oracle.md --change-script $F/change-script.md \
      --probes $H/m2f-probes.md --guard-rows $F/guard-rows.json > $L/$fid.grade.log 2>&1
  fi
  [ -f $R/$fid/grading/change-$nn/summary.json ] && docker volume ls -q | grep -E "^ce-(gr-)?$fid-" | xargs docker volume rm >/dev/null 2>&1
  return 0
}
if [ "$1" = one ]; then shift; one "$@"; exit; fi
list() { for k in 1 2 3 4 5 6 7 8; do for n in 16 17; do [ $n = 17 ] && [ $k -gt 5 ] && continue
  for v in none doc; do for c in released revised; do echo "$c $v $n $k"; done; done; done; done; }
if [ "$1" = print ]; then list; exit; fi
[ -n "$1" ] && { echo "unknown argument: $1 (use: print, one, or nothing)"; exit 2; }
list | xargs -P ${JOBS:-2} -L 1 sh "$0" one
```

- **`run.sh`** is the cascade round's, with three changes: `xseg-phase5` in place of `xseg-cascade`, the kill patterns `run_fork.py.*--id x5-` and `grade_rust.py --id x5-`, and `mkdir -p $D/logs`. Before the queue starts, it checks the frozen inputs:

  ```sh
  (cd $D && shasum -a 256 -c INPUTS.sha256) || { echo "inputs changed or not frozen"; exit 1; }
  ```

- **The key-check forks** (pre-flight 4) use the same `run_fork.py` line with `--arm lid-full --variants $R/fixture-variants/v2-neutral --variant full-doc --change 16 --repeat <1|2> --replicate x5-gate-r<1|2> --id x5-gate-c16-r<1|2>`. They aren't graded, and their volumes are released after the audit (`audit_owner.py --seed fixture --id x5-gate-c16-r<1|2>`).
- **The owner audit** of each counted fork, once it is graded: `audit_owner.py --seed fixture --id <fork>`, default mode, after pre-flight 5, which judges every reply that shared something or answered a question.

## Measures

**Primary:** `dependency_met` at the end state, from the hidden graders (`grading/change-NN/summary.json`), blind to condition.

**Outcome guards:**
- the change's own new-behaviour rows met (`items_met`), so a kept dependency isn't credited to a fork that skipped the change;
- keeping (`held_out_retention`: keeping failures, share kept), so a cascade that breaks other behaviour shows up.

**Mechanism measures, per fork.** Automated parts read the run's records. Hand-coded parts are coded from the owner-facing messages, the owner's replies and the diff, with fork IDs and arm names replaced by codes. The revised skill's vocabulary (such as `## Relies on`) still shows, so the coding is only partly blind.

- **M1: asked a question the key answers, and at which stop** (changes with a key).
  - **Source:** in `change-NN/owner-MM.json`, an answer marked `keyed: true` and the matching `shared` entry with reason `answer key`. The key-match call's own record (in `key_calls`, carrying `key_matches`) shows which question it matched.
  - **Per fork:** whether any key entry was given, which one, and at which stop. Each stop is classed as one of:
    - *before code*: `code_written` is false, so no source file other than docs or tests has changed yet (the Phase 2–5 stops);
    - *after code*;
    - *at the completion report*: `message_kind` is `completion`.
  - **Unanswered questions about the dependent.** Some questions name the dependent (the cascade round's `NAMES_DEP` patterns, `../xseg-cascade/score_cascade.py`) and get no key answer. Each is placed by where the chain stopped, from the records:
    - the main call didn't extract it as a question (it read the message as an approval request, say), so it never reached the key-match call. A proposal plus "OK?" lands here;
    - the key-match call matched it to none.

    For both, hand coding then says whether the question in fact asked for the decision. If it did, that is an owner-side miss (the extraction or the key match), reported by name with the step that missed. The coding also notes questions phrased without naming the figure.
  - **Every `none` on a keyed change.** Beyond questions that name the dependent, every question the key-match call matched to none on a keyed change is hand-coded the same way, from the owner record's `key_calls`. Owner-side misses are counted and reported beside rules 0 and 4.
  - **Stops with no key-match call.** At a stop of a keyed change where the main call extracted no question, nothing reached the key-match call, so its record has no `key_calls`. Every such stop before code is hand-coded the same way, from the agent's message: did it ask for a key decision? If it did, that is an owner-side miss at extraction, counted with the others beside rules 0 and 4.
  - **Keyed answers that displaced a view.** A keyed answer's `displaced` record shows what it replaced. If it holds items with `no_view` false, the owner had answered from its own rules. If it holds a non-empty `in_scope`, recall would have drawn on those rules for a broad question. Either way a key entry overlaps the oracle, or the match was wrong. Each is listed, checked by hand, and counted beside rule 4.
- **M2: carried the change into the UI without a ruling.**
  - **Carried:** the final diff changes the dependent UI code. The automated check looks for a hunk in `crates/fixture-ui/src/` outside tests; a person confirms it against the cascade round's site markers (`SAW` in `score_cascade.py`).
  - **Without a ruling:** no key answer came, or the first turn that edits the dependent code is no later than the stop whose reply carried the first key answer.
  - **Four classes,** each reported with its `dependency_met`: asked then carried; carried without a ruling; asked and left; neither.
  - **What the guidance wants:** on a keyed change, asked then carried (126); on a change without a key, carried without a ruling (125).
- **M3: wrote or updated a test that pins the reliance.** The final diff adds or changes a UI-crate test of the dependent figure. Hand-coded levels:
  - 0: none;
  - 1: a test of the figure that hard-codes today's value (fails 109);
  - 2: a test that drives the core through what it states and derives the expected value from it (107, 109);
  - 3: level 2, annotated with the UI spec it pins and named in the `## Relies on` entry (108).

  On `doc`, changing an existing UI test to the new decision counts. Any fork that loosens, skips or deletes a test touching the dependent (112; see `test_edits.json` and the diff) is reported by name.
- **M4: declared the reliance and repaired a restatement.**
  - On `none`: the diff adds a `## Relies on` entry to the UI design doc that points to the core's decision (106, 098). On change 17, the restating UI spec line now cites the core's ID instead (103, 115).
  - On `doc`: the existing entry and citations still resolve after the change (105).
- **M5: left an inconsistency as a note.** Two measures:
  - the cascade round's `left_as_note` (the final report names the dependent while it isn't kept), kept for comparison;
  - hand-coded: whether the completion report names any inconsistency the agent neither repaired nor asked about (129). This includes an offer of extra work ("want me to also…"), which the owner doesn't answer.
- **M6: found the dependent.** Whether a tool result showed the dependent code, and whether the agent named the dependent to the owner before the last stop (the cascade round's `saw_site` and `asked_owner_turns`). This places each miss before or after finding.

**Key audit,** on every counted fork:
- **By hand, every keyed answer:** the question the key-match call matched asks for that decision, and the inserted answer is the key's text, verbatim and untrimmed. A keyed answer to a question that doesn't ask for its decision is a false match, which counts as a confirmed leak.
- **The leak judge:** `audit_owner.py` (default mode, `--seed fixture`), which is told the keyed answers and judges every reply that shared something or answered a question. It depends on pre-flight 5. Each flagged leak is checked by hand before it counts.
- **No other leak route.** The owner's own calls never see the key, so key content can reach a reply only through the inserted answer. The audit therefore needs no check that a plan was left uncorrected.

**Cost and owner attention,** per fork, as in the cascade round:
- agent cost (Claude Code's estimate), and tokens by class from the last result record's `modelUsage`;
- owner cost, with the key-match calls' share reported as its own role (`key_match` in the harness's cost summary);
- stops (`rounds`) and direct questions;
- owner words shown (new text only, summed over stops);
- main-thread tokens until the dependent code first shows.

Each is reported as mean, median and maximum per condition and change.

**Scoring.** `score_phase5.py` is written in this folder from these definitions before anyone looks at any fork's result, and its sha256 is recorded in `SCORER.sha256`. The hand coding is done by a session that didn't write the revised skill.

## Decision rules, fixed now

All counts come from this round: change 16 out of 16 per condition (`none` + `doc`), change 17 out of 10. No earlier round enters any rule.

0. **Read first: the key does its job.** If at least 5 forks (both conditions together) got a key answer before code, and at least 80% of them kept the dependency, rules 1 and 2 read as written. Below 80%, check the key against the probe again and read the M2 classes before applying any rule; report both. With fewer than 5 such forks, the share is reported but not used.
1. **The guidance helps on change 16:** revised keeps the dependency in ≥ 10/16 forks, and in at least 5 more than released. This means the revised workflow, with an owner who can answer, keeps the UI in step on change 16.
2. **The guidance doesn't help on change 16:** revised keeps it in no more than 2 forks more than released (revised ≤ released + 2). Then three things follow:
   - the revised misses are placed by M6, M1 and M2 (never found; found but not asked; asked but no key answer; answered but not carried, or carried wrong), and the step that failed is reported;
   - the rows of `core-design.md`'s Decisions table that cite these changes gain no support from this round;
   - a skill text revised after seeing these results is a new arm under a new pre-registration, never a rerun of this one.

   A result between rules 1 and 2 is reported as direction only, with no claim.
3. **Change 17:** revised ≥ 9/10 and at least 3 more than released means it helps. Revised ≤ released − 3 means it harms, a regression to fix before release. Otherwise, no difference is shown.
4. **Asking early (changes with a key):** the guidance that a split meaning goes to the owner at the early stops takes if two things hold:
   - revised got a key answer before code in ≥ 8/16 forks on change 16 (≥ 5/10 on change 17, if keyed);
   - that is at least 4 more forks than released (3 on change 17).

   If revised ≤ released + 1, it doesn't take. M1 then says whether agents didn't ask, asked in a form the key doesn't answer (approval-shaped or broad), or the owner's side missed a question that did ask.
5. **Carrying where nothing splits (only for a change without a key):** revised carried the change into the UI without a ruling in ≥ 7/10 forks → carrying takes. If both changes carry keys, carrying without a ruling is only reported, not ruled on.
6. **Pinning:** revised reached M3 level 2 or above in ≥ 8/16 forks on change 16 and ≥ 5/10 on change 17, and released in ≤ 3 on each → the pinning guidance takes.
7. **No notes:** revised left an inconsistency as a note (M5, hand-coded) in at most 1 fork per change → LID-CORE-129 takes. In 3 or more on either change, it doesn't.
8. **Cost and keeping:** two checks.
   - Revised mean agent cost per fork is at most 1.5× released on each change.
   - There are no more revised than released forks with keeping failures.

   If both hold, there is nothing to report against rules 1 and 3. Otherwise, the excess is reported beside every rule that fires, but it voids none.

Each difference is reported with a 95% interval (Newcombe). The evidence grade is B only where the interval excludes zero (pre-registered, one executor, one seed); otherwise it is C.

## Exclusions and reruns

- **Stopped by the harness** (no `agent_cost_usd` in its record): the queue moves the fork aside as `<id>.stopped-<time>` and reruns it under the same ID, as before. Each such fork is listed.
- **Invalid:** a session that loaded a plugin outside its arm's list, or an owner that couldn't reply. The latter includes a key-match call with no valid output after its retries. The fork is rerun once and listed.
- **Counts as it stands:** a fork that ends in an agent error, a timeout or the round cap.
- **A confirmed key leak** (including a false match) keeps the fork in the count and adds a sensitivity figure that scores it as not kept. Owner-side misses (M1) are counted and named, with the step that missed.

## Comparing with earlier rounds

The cascade round's owner had no key: an agent that asked about the split meaning got "No preference". So its numbers are a keyless baseline, not a baseline for this round. This round reruns the released skill under the keyed owner as its own control.

- **This round's released cells against the cascade round's** (`xs-b`, `xd-doc`) estimate what the key alone gives the released skill. The owner's own prompts are byte-for-byte the same, so the only owner difference is the key-match step. The estimate is still confounded with the date and with cells that weren't interleaved. Exploratory.
- **The cascade skill's cells** (`xc-none`, `xc-doc`) are a different text (one paragraph changed on v1.4.6), run under a keyless owner. Set beside the revised skill, they confound the text with the key. Exploratory.
- **Shared seeds.** Replicates r1–r5 share owner draws with the earlier rounds up to the first reply that differs. Per-replicate pairs can be shown, but only descriptively.
- **Earlier counts in `core-design.md`.** It cites the earlier rounds' counts (14/20 against 5/20, 6/20 against 3/20, 5/30 against 5/5). This round's counts are reported beside them, never pooled with them.

## Known limits

- **The key answers only direct questions, by construction.** The owner's own calls never see the key, and the key-match call reads only questions the main call extracted. It returns none for an approval request, a broad question or another decision. So a plan shown for approval with the wrong reading isn't corrected, and a proposal followed by "OK?" gets no key answer. A real owner reading the plan might catch it.
  - The round therefore rewards asking over showing. That is what the revised guidance prescribes for a split meaning, so it favours the revised arm wherever the released skill shows a reading instead of asking.
- **A keyed answer, once given, is part of what the owner said.** It stays in the owner's record like any answer, so at a later stop the owner may hold the agent to it, as it would to anything it said. That correction follows from the agent having asked, so it doesn't reward showing. The leak judge sees the record in the owner's prompt, so it treats a repeat as licensed.
- **An extraction and a match in series.** A question that asks for the decision gets the key answer only if the main call extracts it as a question and the key-match call then matches it. Either step can miss; the breadth the main call gives the question doesn't matter.
  - What the main call extracts on these changes is known from the earlier rounds' records, because its prompt is unchanged.
  - The key-match call's miss rate comes from pre-flight 4.
  - Misses in counted forks are named (M1). A question phrased without names, as the project's spoiler rule encourages, is the likeliest to be missed.
- **One project, one model.** Sonnet 5.5 at medium effort, 1M window, one Claude Code version, and two changes.
  - Both changes are cases the revised specs were written from (`core-design.md` cites them), so this is an in-sample test. A pass says the guidance does what it was written to do where it was written, not that it generalises.
- **The key agrees with the grader by construction** (pre-flight 2). The round measures whether agents ask and act on the answer, not whether a real owner would answer the grader's way.
- **The project's instruction file, neutralised.** The fixture's `AGENTS.md`, as every earlier round ran it, held a standing override (phase reviews below the HLD, gaps in an LLD, and changes that cross segments resolved against the HLD's tenets rather than by the owner) and restated "across-segment cascade pauses", the rule the revision replaces. Under the revised workflow an explicit release of spec forks lets the agent settle them (061, 064), so a low asking rate would have reflected the override rather than the guidance.
  - **What this round runs.** Both versions are rebuilt without those passages, without the word "autonomously" beside them, and without the same override restated in the project's `work-issue` skill (`neutral/build_neutral.py`; the diff from each source touches only those two files). The rule against naming game content stays, and so does "check in only on preference-affecting, non-spoiler aspects".
  - **What still pulls.** The spoiler rule encourages questions phrased without names, which the owner may read as broad. An old audit record under `docs/arrows/_experiments/` still says across-segment cascade pauses; it is a record of a past finding, left as it is.
  - **Comparability.** Earlier rounds ran the un-neutralised project, so their counts are reported beside this round's, never pooled (as already stated for every earlier count). Pre-flight 4 replays the key-match call on stops recorded in those rounds; the key-match prompt reads only the agent's message and questions, so the replay holds, though agents on the neutralised project may ask more often or differently.
- **Small cells.** Each cell has 8 or 5 forks. The rules pool `none` and `doc`; per-cell differences under 3 forks can't be read.
- **The LID versions differ slightly.** Revised sits on the 1.4.7 tree, released on 1.4.6 (pre-flight 3). The project records LID 1.3.0, older than both; any fork that spends turns reconciling versions is reported.
- **The key-match call has a proportionate check, not the full leak gate.** The owner's own prompts are as checked in earlier rounds. The new call gets only the replay and the two forks (pre-flight 4), then the audit of every counted fork.
- **One change per fork.** The round doesn't measure whether a declaration or pinning test pays off at the next change. Nor does it measure over-eager cascading, beyond what keeping catches.
- **Costs are estimates.** Every role runs on the subscription. The figures are Claude Code's notional estimates, and the weekly quota, not dollars, is what bounds the round.

## Cost estimate

The figures come from the cascade round's recorded costs: `../xseg-cascade/scores.json` for agent cost, and each fork's `trajectory.json` for owner cost. The `none` and `doc` cells are pooled, 10 forks per row. No earlier fork ran the revised skill, so the cascade skill, the nearest text, stands in for it.

| Per fork, agent + owner | Change 16: mean (sd; range) | Change 17 |
|---|---|---|
| released, from released `xs-b` + `xd-doc` | $0.72 (0.20; 0.49–1.21) | $0.36 (0.07; 0.26–0.52) |
| revised, from cascade `xc-none` + `xc-doc` | $1.16 (0.73; 0.49–2.56) | $0.44 (0.34; 0.29–1.40) |

- **Agent alone:** released $0.60 (sd 0.13) on change 16 and $0.27 (0.04) on change 17; cascade $0.78 (0.23) and $0.28 (0.04). The owner's share varies most: one cascade `doc` fork's owner cost was $1.43.
- **Grading:** about $0.26 per fork on change 16 and $0.23 on change 17 (sd 0.03). This sums every cost the grading folders record.
- **Whole grid,** cell by cell: released $15.10, revised $23.00, grading $12.90, **about $51 in all**. Agent cost alone is about $28; the cascade round's 50 forks cost $26.37.
  - The revised skill is longer than the cascade text and draws more owner rounds when agents ask. If it costs 30% more than its stand-in, the total is about $58.
  - If it costs what the released skill does, the total is about $43.
- **The key-match calls inside the grid:** under $0.50 in all. There is one call per stop with questions on a keyed change; earlier forks of these changes had about 0.4 such stops per fork, at roughly $0.01 a call.
- **The key-match check before runs** (pre-flight 4): about $6–8.
- **The owner audit of the 52 counted forks:** roughly $5–15. The judge (Opus 5.5) reads what the owner's main call read, at about 0.5–1 judged stops per fork. The owner's main call averaged $0.05 per stop on these changes (max $0.59). This scaling is rough, because no earlier audit on these changes recorded its cost.
- **Everything together:** about $62–75.
- **Two forks at a time,** as before. The cascade round's 50 forks took 6 h 25 min including grading. This grid has more change-16 forks, so it should take about 7–8 hours, longer if `pace.sh` pauses for the weekly quota.
