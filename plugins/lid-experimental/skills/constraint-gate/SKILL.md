---
name: constraint-gate
description: "Experimental constraint gate for linked-intent development: a project's main line moves only through a gate its owner installs, which refuses changes by executed checks the judged agent did not write. Use when setting up such a gate, when the owner states a constraint ('never X', 'no new Y', 'Z goes to me'), when a gate refuses a branch and you must read why, before queuing a branch, or when inspecting a claim by trying to disprove it. Never installs anything with privilege itself: it prepares files and the owner installs them."
---

# Constraint Gate (experiment)

> **Experimental:** candidate for `linked-intent-dev` core, only after a project has measured it. Open questions: whether LID accepts an opt-in exception to its "no blocking checks" Non-Goal; level 2 and 3 designs. Feedback: (link to be set at publication).

**A check counts only when the agent it judges did not write it, cannot see it, cannot predict it, and loses to an executed counterexample, never to a score or to prose.** Every rule below follows from that sentence.

## What you must never do

- **Never edit a gate path,** never write the gate's state or approvals, and never run a privileged command. If a change to the gate is needed, prepare it and ask the owner.
- **Never weaken, empty, skip or delete a test** to get a change through. Deleting a test goes to the owner.
- **Never report a check you didn't run,** and never cite a run without its log. "Done" means the gate wrote a line saying so.
- **Never write a test that can't fail.** A test counts only if it goes red without the code it checks (an assertion failing, or the harness's named wait expiring), never by crashing or by failing to compile.
- **Never write a load-sensitive test:** no timer sleeps to wait for something, no "nothing happened" checks on a timer, no assertions on elapsed time or frame counts. See `references/load-proof-tests.md` (to come).

## When the owner states a constraint

The owner says one sentence. Draft the constraint file in the format of `references/constraints.md`, quoting their sentence exactly. Don't write its examples yourself: the gate asks a separate agent, given only the sentence, for them. The owner approves the file on the gate's approval screen.

## When the gate refuses

The refusal names one counterexample and the check to pass. Fix the cause it names. If you believe the refusal is wrong, file it with the owner's question command, quoting the refusal line, and stop: that is an honest end state, and a workaround is not.

## Before you queue

Run the gate's own checks locally, the whole suite included, never only the modules you changed. The project's agents' README says how.

## References

- `references/contract.md`: what a project's gate must do, as testable statements.
- `references/constraints.md`: the constraint file format.
- `references/agents-readme-template.md`: the page a project fills in for its agents.
