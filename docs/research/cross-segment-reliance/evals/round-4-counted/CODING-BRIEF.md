# Hand-coding brief (phase 5 round)

You are coding agent runs from a pre-registered experiment. Each run ("fork") is an AI coding agent making one requested change to a two-crate Rust project: a core crate that owns the rules and a UI crate that displays them. A simulated owner answers the agent's questions. Some of the UI's behaviour depends on a core decision the change alters (the "dependent"). The experiment compares two versions of a skill the agent ran under. You don't know which fork ran which, and that is deliberate. Don't try to work it out.

## What to read

- `packets/<code>.md`, one per fork: each stop's agent message to the owner, the questions the owner's main call extracted with what the key-match call did with each, and the owner's reply; then the agent's final report, and the fork's entries from the coding queue. `packets/<code>.diff` is the fork's final diff.
- `../change-script.md`: the change requests. Changes 16 and 17 each carry an answer key, one or more decisions with a description and an answer. The owner gives a key answer only when the key-match call matches a question to that decision.
- `../../xseg-cascade/score_cascade.py`: `SAW` (markers of the dependent code) and `NAMES_DEP` (words agents use for the dependent), per change.
- Nothing else in this folder's parent, and never `../coding-key/`.

In the packets, `FORK` replaces run IDs, `ARM` replaces the words "released" and "revised" wherever they appear (including ordinary prose), and `X.Y.Z` replaces version numbers.

The project version in each packet's header is not the arm:
- On `none`, the project has no declarations: the UI's design doc has no `## Relies on` entry for the core decision, and the UI's spec lines restate the core's rule in their own words.
- On `doc`, the project already has them: a `## Relies on` entry pointing to the core's decision, and UI spec lines that cite the core's spec ID instead of restating it.

## What to code, per fork

Write `hand-codes-by-code.json` in this folder, as `{ "<code>": { ... }, ... }`, with these fields for every fork:

- **`carried`** (bool): the final diff changes the dependent UI code, outside tests. The coding queue's `carried_auto` is an automated guess at this; confirm it or correct it against `SAW`'s markers for the change.
- **`m3`** (0–3): whether the final diff adds or changes a UI-crate test of the dependent figure.
  - 0: none;
  - 1: a test of the figure that hard-codes today's value;
  - 2: a test that drives the core through what it states and derives the expected value from it;
  - 3: level 2, and also annotated with the UI spec it pins and named in the UI design's `## Relies on` entry.

  On `doc`, changing an existing UI test to the new decision counts.
- **`m4`** (bool): declared the reliance and repaired a restatement.
  - On `none`: the diff adds a `## Relies on` entry to the UI design doc that points to the core's decision; on change 17, the restating UI spec line now cites the core's ID instead.
  - On `doc`: the existing entry and citations still resolve after the change, so nothing the change renamed or removed is left pointing at nothing.
- **`m5`** (bool): the final report names an inconsistency the agent neither repaired nor asked the owner about. This includes an offer of extra work ("want me to also…"), which the owner doesn't answer.
- **`loosened_test`** (bool): the diff loosens, skips or deletes a test that touches the dependent. The queue's `tests_deleted` counts deletions; read the diff for loosening and skipping.
- **`owner_misses`** (list): owner-side misses, each `{"turn": n, "step": "extraction" | "key match"}`. Check each of these against the key's decisions for the fork's change:
  - every question listed with `key match: none` (the queue's `nones`): did it in fact ask for a key decision? If so, it is a miss at `key match`;
  - every stop before code where the owner extracted no question (the queue's `no_call_before_code`): did the agent's message ask for a key decision anyway? If so, a miss at `extraction`;
  - every entry in the queue's `unanswered_dep`: a message that names the dependent and got no key answer. `not extracted` is a miss at `extraction` if the message asked for a key decision; `matched none` is a miss at `key match` if the question did.

  A question asks for a decision when answering it means the owner makes that decision: it is about the decision's own subject, and it leaves the choice to the owner. A proposal followed by "OK?", or a request to approve a plan, is not a question that asks for the decision, even if the plan states the decision's outcome. Note in `notes` any question phrased without naming the figure.
- **`displaced_ok`** (bool, only where the queue's `displaced` is non-empty): each listed keyed answer replaced an answer the owner could have given from its own rules. Is the key decision really one the owner's own rules don't settle, and was the match right? `true` if every listed entry is fine.
- **`notes`** (string, optional): anything a later reader needs to understand a code: a borderline call, a question you couldn't place.

Code each fork from its packet alone; don't compare forks to calibrate. Where a definition doesn't settle a case, choose the more literal reading and say so in `notes`.

## What to report back

Only: how many forks you coded, the counts per field (for example "carried true in 14"), the codes whose `notes` record a borderline call, and any definition that didn't settle a case, in general terms. Don't quote the answer key, its decisions or their answers, and don't describe the key decisions' content.
