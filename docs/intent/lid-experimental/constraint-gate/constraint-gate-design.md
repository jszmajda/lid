---
parent: lid-experimental
prefix: EXP-CGATE
---

# Sub-HLD: Constraint Gate (experiment)

**Created**: 2026-11-29
**Status**: STUB. The structure and the contract are written; each leaf's design and specs are still to come.

## Context

**An agent that writes the spec, the test, the code and the links between them, and is graded on whether they agree, can always pass by weakening whichever is easiest to change.** Agents minimize tokens, so a tautological test, a dropped assertion or a suite run on the changed modules alone is the cheapest way through any check the agent can see. Each was observed on the project this experiment was built on. None needed bad intent.

**The one rule:** a check counts only when the agent it judges did not write it, cannot see it, cannot predict it, and loses to an executed counterexample, never to a score or to prose.

This experiment is the method for applying that rule to a project's own development. Its threat is shortcuts, not sabotage.

## What LID ships, and what it doesn't

**LID ships guidance, a contract and templates. The project writes and owns its gate, and the project's owner installs it.**

- LID's Non-Goals say LID does not enforce the arrow with "pre-commit hooks, CI gates, or blocking checks". This experiment asks for an opt-in exception: the skill prepares a gate, and the project's owner, never an agent, installs it. `OPEN` until the maintainer rules. If the exception is declined, the experiment ships outside LID, as a project listed in `EXTENSIONS.md`.
- The skill never holds a privilege. It writes files into the project, and the owner runs the install script those files include.

## Tenet (scoped to this experiment)

**The checked never hold the check.** Where this conflicts with "LID runs on the agent, not a runtime", the conflict is resolved by the split above: the agent writes the gate, and the owner installs and runs it.

## The five parts

**Each part's check is only as strong as the others, so they ship and retire together.**

| Leaf | What it holds | Source |
|---|---|---|
| `stale/` | Stale flags: a higher-level change flags every lower section and spec it contradicts, and the flag outranks the text it sits on | the `tenet-precedence` branch (e1f408b) |
| `evidence/` | Evidence entries: `[x]` rests on a recorded run; `[~]`; the flake rule; evidence counts only from a run under the gate's stated conditions | the `evidence-markers` branch (d50e3bf) |
| `disprove/` | Disproof: claims as conjectures, attacked until a round finds nothing; seven rules after Popper | kpop (falsifiabuddy); the `arrow-gate` branch's disprove design |
| `constraints/` | The owner states a constraint in one sentence; the gate refuses new code that matches it | new |
| `gate/` | Ownership, approval of exact commits, time limits, the fails-without-the-code check, hunk reverts, the stress proof, breakage compared before merging, feedback at the moment a shortcut is tried, executed exits | the gate-method design; the `arrow-gate` branch's gate design |

## Levels

| Level | What it adds | Status |
|---|---|---|
| 1 | Ownership, constraints, time limits, the fails-without-the-code check, the feedback hooks; hunk reverts and the stress proof as reports | being built on the first project |
| 2 | Independent testers writing two-sided tests from specs, launched by a gate-owned launcher | `PLANNED` |
| 3 | Hidden tests, an arbiter for disputes, signed approval, audits with planted faults | `PLANNED` |

## The disproof chain

`PLANNED` **Every boundary of the arrow gets three roles, each in its own credential: an author writes the child layer, a disprover attacks what the parent says, and a completeness verifier checks what the child leaves out or adds. Disprovers and verifiers spend fixed token budgets and are measured against plants whose truth comes from how they were built. A small deterministic kernel runs everything that executes.** The design is in `disproof-chain.md` beside this document. The levels above, and the `disprove/` and `gate/` leaves, will be restated from it.

## Where the contract lives

`plugins/lid-experimental/skills/constraint-gate/references/contract.md` states what a project's gate must do, as testable statements. A project's gate is conforming when each statement it claims has an executed exit.
