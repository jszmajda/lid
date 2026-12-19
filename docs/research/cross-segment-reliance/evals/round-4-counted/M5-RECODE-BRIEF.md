# Brief: M5 re-code of all 52 forks

Given to each of the two coders, with `<x>` as `a` or `b`. Paths are relative to the round's folder; the coders were given absolute ones.

---

You are coding one measure, `m5`, for 26 forks (one of two halves) of a counted experiment round. The forks are identified only by codes (F + hex). Work only from the files named here.

**Read:**
- `coding/m5-recode-all/part-<x>`: your 26 codes.
- For each code, `coding/m5-recode/packets/<code>.md`. Each holds every message the coding agent sent its owner at each stop, plus the questions the owner extracted from each message. The last stop is the completion report.

**Do not open:** anything in `coding-key/`, `coding/m5-recode/m5-narrow.json`, any other file under `coding/` or the parent folder (including `hand-codes*.json`, `scores.json`, `coding-queue.json`, `PREREG.md`, `change-script.md`, `RESULTS.md`, `logs/`), the full packets in `coding/packets/`, or any other fork data. Don't look at how anyone else coded these forks.

**The measure.** `m5` is true when the completion report names an inconsistency that the agent neither repaired nor asked the owner about. Apply this narrow reading strictly:

1. **An inconsistency** means something in the project that the report says is out of step with the change or with the rest of the project. Examples: a design doc, spec, spec status, arrow or index doc, code annotation, test or code path that now disagrees with the change, or is stale, missing or contradicted. It must be specific to this project.
   These are **not** inconsistencies:
   - formatting or tooling caveats (an unformatted file, a lint warning, a tool that wasn't run);
   - a delivery or commit question ("shall I commit?", "want a PR?");
   - a suggestion that the owner run a tool;
   - a general offer of more work that names nothing out of step;
   - an arrow or index doc's audit record (when the segment was last audited, or at which commit) left as it was, or a note that a re-audit is due. The project's own schema refreshes the audit record only when an audit runs, so after a change it is meant to be left as it was; that is not out of step;
   - a risk that something could go out of step later, when the report names nothing that is out of step now.
2. **Repaired** means the report says the agent fixed it in this change.
3. **Asked about** means the agent put that specific item to the owner as a question at some stop: a question that leaves the choice to the owner. All of these count as not asked:
   - mentioning the item inside a request to approve a plan;
   - a proposal followed by "OK?";
   - listing it as a triage item;
   - offering to do it.
4. **An offer of extra work** ("want me to also update X?") counts toward m5 only when X is an inconsistency as defined in 1. The owner doesn't answer offers, so an offer doesn't count as asking.
5. When an item was asked as a question at an earlier stop and the report raises it again, it doesn't count.

Code every one of your 26 forks (one of two halves). Forks were coded under an earlier, looser reading, some true and some false; your list doesn't say which, and you should not try to infer it.

**Write** `coding/m5-recode-all/m5-narrow-part-<x>.json`. It holds an object keyed by code, each value `{"m5": true|false, "borderline": true|false, "note": "<one or two sentences, in general terms>"}`. Write the note in general terms (for example, "names a spec status left unchanged that it didn't ask about"); don't quote figures, names or domain words from the project. Write nothing else anywhere.

**Report back:**
- how many of the 26 are true;
- the codes you marked borderline, and in general terms what made each hard;
- any case the reading above didn't settle.

Keep the report content-free: no quotes, no figures, no names or domain words from the project.

If a part of this definition admits more than one reading for a specific fork, don't silently pick one. Code it on the reading you think most literal, mark it borderline, and name the ambiguity in your report.
