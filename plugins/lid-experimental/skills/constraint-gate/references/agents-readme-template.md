# Template: the agents' README

A project fills this in as one page, for example `docs/agents/README.md`, and makes it a gate path. `{{…}}` marks what the project supplies. Every item carries its state: `BUILT`, `PARTIAL` or `PLANNED`.

---

# How an idea becomes code the owner runs

**An idea reaches the owner as a running {{product}} only through the gate: design, specs, tests that can fail, code, the whole suite, the queue, the gate's checks, the main line, then {{the build the owner installs}}.**

## 1. The whole path

{{one line per hop: idea → design and specs → tests first → code → whole suite → queue → gate → main line → build → owner}}

## 2. The one rule, and the roles

**A check counts only when the agent it judges did not write it, cannot see it, cannot predict it, and loses to an executed counterexample.**
- Roles: {{who designs, who tests, who implements, who lands; what each may see}}.
- Never: weaken or delete a test, edit a gate path, report a check you didn't run, write a test that can't fail, or write a load-sensitive test.
- Shortcuts this project has seen: {{list, each with its source}}.

## 3. What is enforced by an OS user, and what only by a rule

| Item | Enforced by | State |
|---|---|---|
| {{only the gate moves the main line}} | {{the gate's user owns the repository}} | {{BUILT}} |
| {{…}} | {{…}} | {{…}} |

## 4. Getting started

{{how to get a checkout, a branch name, and a share of the machine; how to tell a hold is on}}

## 5. From idea to spec

{{the project's LID phases; how questions reach the owner; ID claims; the decision log}}

## 6. Tests first, load-proof

{{the test harness; how to wait for an event; how to check that nothing happened; how to check timing by relation; the red rule}}

## 7. Check before you queue

{{the one command that runs the gate's checks locally, the whole suite included; where it runs; its priority}}

## 8. Queue it

{{the exact push command; queue order; what each check does; the exit codes; how a results line reads; approvals of exact commits}}

## 9. When it fails

{{reading a refusal; flakes and quarantine; disputes with the owner's question command}}

## 10. What a report must hold

The commands run, the logs cited, and nothing claimed without its log.

## 11. What the owner runs

{{every owner command: approve, install, state or remove a constraint, the audit, which build is running}}

## 12. Constraints

{{where they live; how the owner states one; how a refusal reads}}
