# The constraint gate's contract

**A project's gate conforms when each statement it claims has an executed exit: a line the gate wrote, or an attempt that failed. Never a report.** Statements are grouped by level. Level 1 is what a first adoption builds.

## Level 1

### Ownership

- **CG-1.** Only the gate moves the main line. An agent's push to the main line fails.
- **CG-2.** The gate runs from an installed copy that no agent can write. Changing it needs the owner's approval of the exact commit, then the owner's install.
- **CG-3.** Agents run without the privilege to become the gate's user, to edit the installed copy, or to write the approvals. The exit is an agent's failed attempt at each.
- **CG-4.** Gate paths are declared in one list in the installed copy. A branch touching one is refused until the owner approves its exact commit.

### Constraints

- **CG-5.** Constraints are files in a folder that is a gate path, read from the installed copy, never from the branch under test.
- **CG-6.** Every land checks every constraint against what the branch changes relative to the main line, before the build, with its own deadline. Documentation-only branches are checked too.
- **CG-7.** A constraint in `refuse` mode refuses a matching branch and prints the owner's words and the matching file and line. One in `owner` mode lands only with the owner's approval of the exact commit.
- **CG-8.** A constraint can't go live unless it refuses its violating examples and passes its conforming ones. The examples come from an agent given only the owner's sentence, never from the agent that wrote the match. A replay over recent landed branches shows what it would have refused.
- **CG-9.** The installed gate runs every constraint's examples when it starts. A failure stops the gate taking lands (a gate fault).

### Executions that decide

- **CG-10.** A test the branch added or altered goes red without the code it checks, k times. Red means a named expectation failed: an assertion, or the harness's named wait expiring. A crash, a compile error or an undefined function alone is not red. For a new interface, the gate supplies a stub that raises a named error, and reaching that error from the test body counts. A test that stays green without the code is refused.
- **CG-11.** Every suite has a time limit, both a wall-clock limit and a no-progress limit. A suite killed at its limit is recorded with the test that was running, and isn't rerun.
- **CG-12.** An untouched test that fails in a branch's land is run under the same stress on the merged tree and on the main line, interleaved, n times each. The branch is refused only when the main line stays green over the larger count. Otherwise the test is quarantined by the gate, with a row naming its class and its fix.
- **CG-13.** Hunk reverts and the stress proof run and report at level 1. They block from level 2.

### Feedback at the moment of the shortcut

- **CG-14.** Where the agent harness supports hooks, an edit is checked against the constraints as it is made, and the agent sees the failing check and the honest path. Ending a session and pushing to the queue are blocked while a constraint is violated. Reads, edits and test runs are never blocked.
- **CG-15.** One command files a disputed refusal with the owner, quoting it. That is an honest end state, rate-limited and earning nothing.
- **CG-16.** Without hooks (a harness that has none), the gate alone enforces. Nothing above depends on hooks for correctness.

### Records

- **CG-17.** The verdict of a land is "landed: no counterexample found", never "passed".
- **CG-18.** One command the owner runs lists every first-parent commit on the main line since the gate was installed, against the gate's records, with refusals and constraints.

## Level 2 (PLANNED)

Independent testers write two-sided tests from specs, never seeing the branch, launched by a gate-owned launcher with fixed prompts. Hunk reverts block. Only testers change existing tests.

## Level 3 (PLANNED)

Hidden tests, an arbiter that must execute, signed approval, and audits with planted faults read by sandboxed agents.
