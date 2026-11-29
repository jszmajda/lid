---
parent: constraint-gate
---

# The disproof chain (design, draft 7)

**Bottom line: at every LID boundary, one role writes the child layer, a disprover attacks what the parent says, and a completeness verifier checks what the child leaves out or adds. All three hold credentials the others can't read.**
- **Attackers have no tokens to save by shirking.** Disprovers and verifiers each spend a fixed token budget the kernel enforces, and their output is measured against plants built by construction.
- **Every plant at every layer has a known truth.** Deletions measure the verifiers, and inversions and mutations with executed witnesses measure the disprovers.
- **What's left is declared, not hidden:** the owner's own judgements of prose. That means whether the high-level design says what the owner meant, and the owner's rulings on contested design-layer findings and spec edits. Each is counted and published.

"No moral hazard" means no party can raise its own payoff (fewer tokens, a faster pass, fewer approvals) by lowering the work's truth without being caught at a measured, published rate. No prior work reaches zero. Control research reports measured safety under a worst-case red team, and this design does the same.

Status: `PLANNED`. This is the design for the constraint-gate experiment's `disprove` and `gate` leaves and for its role model, generic to any LID project. It has had six zero-context adversarial reviews; each round's findings were applied, and the last found no blocker. The first installation is compost, the project whose record motivates the experiment.

## 1. The rule this extends, and where the regress stops

**"A check counts only when the agent it judges did not write it, cannot see it, cannot predict it, and loses to an executed counterexample." The chain applies this to every layer and every checker.** The regress stops at three places:
1. **Plants whose truth comes from how they were built,** and executed witnesses where a layer can execute.
2. **The kernel.** It's small and deterministic, and owner-approved by exact commit. Each decision is a function of its log and of seeds committed in advance, so anyone can replay it.
3. **The owner,** whose rate on planted approvals is published.

No agent role exists only to judge another agent's verdict. AI Control cuts its regress at trusted labour that writes the planted backdoors (Greenblatt et al. 2024). Here the trusted labour is the kernel, which builds plants by construction and can be replayed.

## 2. Three roles at every boundary

**At each boundary from a parent layer to its child, the work splits three ways, each with its own credential, session and record.** Each task is measured separately, so no single agent can trade one task's effort for another's.

| Role at the boundary | Its task | Its plants (truth by construction) |
|---|---|---|
| Author | writes the child layer from the parent | — (its work is what the other two attack) |
| Disprover | attacks the parent: each statement must be falsifiable at the child's level, and consistent and buildable | vagueness plants (a statement with its threshold stripped, or its Disproved-by replaced by an unobservable condition), which it must reject as unfalsifiable; inversions (one condition negated), which it must reject as inconsistent |
| Completeness verifier | checks the child against the parent. Each parent statement must be covered. Each child item must trace to a parent and must neither contradict it nor add anything it doesn't say | deletions (an accepted child item removed: report the gap), swaps (a child citing one parent statement but refining another: report it), and additions (a child item asserting something no parent says: report it) |

**The boundaries, and what plays each role:**

| Boundary | Author | Disprover | Completeness verifier |
|---|---|---|---|
| HLD → LLD | LLD author | attacks the HLD's claims and tenets | checks the LLD covers and refines the HLD |
| LLD → EARS | EARS author | attacks the LLD's mechanisms | checks the specs cover and refine the LLD |
| EARS → tests | two test authors working apart, both from the EARS alone | attacks each spec's Disproved-by: is it observable by a finite, cost-effective executed check (IEEE 830's "verifiable")? | checks each spec clause is cited by a test that exercises it, and that no test asserts behaviour beyond its clause |
| tests → code | code author | the violator: a spec-violating implementation that passes the tests | the kernel: the full suite passes, and the kill ratchet holds |

- **The disprover and the verifier of a boundary may share a model and template,** but each task runs in its own fresh session with its own record. Neither is ever the author.
- **The owner's insight is kept:** an author meets ambiguity while writing, so it may file disproof claims against its parent too.
- **Why the author is separate:** a downstream author profits from a vague parent, because a loose spec is cheaper to satisfy and a disproof upstream blocks its own work.
  - A separate test designer raised AgentCoder's test accuracy from 61.0% to 87.8% on HumanEval, against one agent writing code and then tests in one conversation.
  - A generator and an evaluator in one context hack more (Pan et al. 2024).
- **Who rules on a finding:**
  - **Executed boundaries:** the kernel, by execution.
  - **Design boundaries:**
    - The kernel first checks whatever is mechanical. Every child item cites the ID of the parent statement it refines, so "parent statement uncovered" is a check on the citation map.
    - The author of the layer the finding is against may concede it, and then fixes it. A finding against the HLD is conceded or contested by the owner.
    - The kernel draws a seeded sample of concessions for the owner to rule on. A concession ruled invalid counts against both the attacker and the author, so conceding everything to avoid a contest doesn't pay.
    - If the author contests it, the owner rules. The ruling is a prose item, counted and published.
    - A contest the owner rules against counts on the author's record, so denying a valid finding never pays.
    - A finding the owner rules invalid counts on the attacker's record.
  - **Restating where possible:** wherever a design-layer finding can be restated as a failing check one layer down, it is, and then the kernel rules on it.
- **Why the disprover and the verifier are separate tasks:** an agent paid for several tasks shifts effort toward the one that's measured (Holmström & Milgrom 1991). Correctness and completeness are measured by different plants, so each gets its own task and record.

## 3. Fixed budgets: nothing to save by shirking

**Each disprover and verifier session spends a fixed token budget, enforced by the kernel. The hazard here comes from agents minimizing tokens, and a fixed spend leaves no tokens to save.**
- **The round runs until its budget is spent.** A session that stops early counts every plant in its round as missed, so stopping early is never a free exit.
- **"Found nothing" means found nothing within budget B.** Its value is the role's plant hit rate at B, which is published.
- **Burning the budget idly gains nothing,** and its low-quality output shows up as missed plants.
- **Over-reporting doesn't pay either, because precision is measured as well as recall.**
  - Each finding must quote the exact parent and child text it rests on, and the kernel checks that the text is in the snapshot.
  - A finding against a sound item is a false claim. False claims are counted, published and bounded, like misses.
  - **The known-sound items at the design layers** are accepted, unchanged items served in a round. A finding against one goes to the owner. If the owner rules it valid, it's a real discovery. If not, it's a false claim.
  - **The false-claim floor:** the denominator is the role's findings, and the skill's floor is a one-sided 95% upper bound under 0.20.
  - Each round's plant count is drawn from the committed seed and may be zero, so finding one plant never signals the round is done.
- **The skill sets a minimum budget per clause in scope,** which the owner can't loosen, so the cheapest budget that catches easy plants isn't open.
- **The budget's last tranche is reserved for the report.** Leads still open when it runs out go to one fresh session, at most, so a real disproof isn't lost at the last token.
- **The budget is set from data.** The kernel records the hit rate at each budget used. The owner picks a point on that curve, from a default the skill ships. A budget too small shows as misses, not as hidden laziness.
- **Authors aren't on fixed budgets.** Their output is what the attackers judge, so for them a budget is only a cost cap.

## 4. Spec clauses, citations and the executed boundary

**Each spec's clauses carry IDs (for example WIN-STREAM-109.a), and every test cites the clause it exercises.** The kernel checks the citations mechanically, and the completeness verifier checks that each citing test really exercises its clause.
- **No clause without a test, from each author.** The kernel refuses a change in which any accepted clause isn't cited by at least one test from each of the two test authors. This is how an omitted clause becomes visible even when the code omits it too.
- **Each test has one primary clause.** Only its primary citation counts toward coverage, so one test can't cover every clause. A sequence or interaction test may declare secondary clauses too. The kernel refuses near-duplicate test bodies filed under different clauses.
- **The kernel derives which code implements a spec** from coverage, as the union of both test authors' coverage, and scores each author against that union.
  - **Changed code that no clause's tests cover is refused.** Code can't escape mutation by being left untested.
  - **Mutants of shared code** are attributed to the clauses whose tests kill them.
- **The two authors check each other, per clause, through the floor.** Each author's tests on a clause must clear the per-clause kill floor on its own.
  - **Clearing the floor:** an author whose tests fall under it is refused, and that's recorded against that author. When both clear it, the change is accepted, and the overlap of their kills is published.
  - **A clause with no mutants** goes to the violator and to the owner as an item.
  - **At the per-clause retry cap,** the clause goes to the owner as an item, and the change waits.
- **Two test authors, working apart.** The kernel serves one author's tests to the code author and to the violator, and withholds the other's. The withheld tests are stratified per spec, so each spec has some served and some withheld, and each test stays withheld for its lifetime.
- **A failing withheld test refuses the change,** naming its clause ID but not the test. The code author may file a claim that the test is wrong. The claim goes to the owner as a per-spec item, with the test's text shown to the owner only.
- **The kill ratchet has a floor, per clause.** At first acceptance, each clause's tests must kill at least the skill's minimum share of the kernel's mutants of the code that implements it. At each later tip, the mutants are derived again and the ratio must not fall. Each test author's kill ratios are its published record.
- **Equivalent mutants are handled by a stated rule.** Hard mutants don't get set aside for free.
  - **Only compiler-identical mutants are excluded,** deterministically: a mutant whose compiled output matches the original's.
  - **Every other surviving mutant needs a logged violator attempt.** One the violator can't turn into a witnessed win is set aside as possibly equivalent.
  - **Set-asides are capped per clause** by the skill. Past the cap, they stay in the denominator.
  - **A surviving mutant that isn't equivalent and fits no clause** goes upward as a spec gap.
- **Retries are capped per clause,** so clause-named refusals can't be used to probe the withheld tests.
- **A violator's win carries its own proof.** It must pass the full suite, withheld tests included. Its witness test must cite a clause ID, pass on the accepted code and fail on the violation. The witness then goes to the test verifier like any other test, which catches a witness that pins behaviour no clause states.
- **Mutation operators are per language.** The skill ships a minimum operator set for each language, which the owner can't loosen, validated against a fixed corpus of known-weak test suites. The violator's bound is stated as a bound "for operator-class plants".
- **The kernel runs the whole suite itself,** by its own runner configuration, and accepts no reported result.

## 5. Every party, its hazard, and what removes it

| Party | Shirking looks like | Removed by |
|---|---|---|
| Author, any layer | vague or unfalsifiable statements; omitting what the parent asks; adding what it doesn't | the disprover gains by rejecting the first, and the verifier by reporting the other two; statements are bounded in size |
| Test authors | tautological tests; omitted clauses; tests that pin unspecified behaviour; strong tests swapped for weak | the kill floor and ratchet; every clause cited; the verifier's additions and swaps plants; spec IDs keep their history, and an edit to accepted spec text goes to the owner as a per-spec diff |
| Code author | special-casing, operator overloading, editing tests | it can't write tests; it can't see the withheld tests; the violator gains by finding the special case |
| Disprover, any layer | "found nothing" without trying | the fixed budget, so no saving; inversion plants, with its hit rate published |
| Completeness verifier, any layer | "fully covered" without checking | the fixed budget; deletion, swap and addition plants, with its hit rate published |
| Violator | failing to break weak tests; farming wins | the fixed budget; plants made by removing a killing test, so a surviving mutant is known; wins must pass the full suite and carry a cited witness |
| Owner | rubber-stamping; overruling for schedule | planted approvals, each a mutation of a real pending item with an executed witness (a diff that fails the suite or the kernel's self-test), served first in that item's place; plants never land; a minimum plant share set by the skill; its rate is published; on a miss, the real approvals from that sitting are served again; every override is logged; approving prose items is published as unmeasured |
| Kernel | — (code, not an agent) | exact-commit approval; it refuses its own planted violations each time it starts; anyone can replay its log |

- **Plants leave no tells.**
  - IDs are opaque and not sequential, so a deleted item leaves no gap.
  - References to a deleted item are scrubbed from the snapshot.
  - Addition plants come from accepted text of an unrelated node, not from a template.
  - At EARS → tests, deletion plants remove a test, never a clause, because an uncited clause is already refused.
- **Leaks are tested, on a seeded sample per plant class.**
  - **Verifiers:** run without the parent layer. A plant they still hit that way is leaky and isn't counted.
  - **Disprovers:** their plants sit in the parent, so they're checked by a low-budget baseline run instead. Plants the baseline hits are discounted as too easy.
  - Both rates are published.
- **Where each plant type's truth comes from:**
  - **Deletion:** an accepted child item removed.
  - **Swap:** an accepted child's citation re-pointed to another parent statement.
  - **Addition:** accepted text from an unrelated node, which no parent at this boundary covers.
  - **Inversion:** one condition of an accepted statement negated.
  - **Vagueness:** a threshold stripped, or a Disproved-by replaced by one of the skill's unobservable forms ("eventually", "as appropriate"). This class's tells are measured by the low-budget baseline.
- **Plants and real items are committed alike.** Each served item gets a salted hash commitment. Labels are revealed only when the round closes, and no plant is served twice. Roles can't read the log, so nothing published marks where the plants are.
- **Snapshots carry no history.** Each attacker gets the assembled layer files, with no git history and no diff against `main`.
- **Bundles stay reviewable.** A change lands as an ordered bundle of single-role commits, judged as one at its tip, under a size cap. Attacks, plants and the owner's items are scoped to each spec ID the bundle touches.
- **The kernel launches every session** from an owner-approved template. Its parameters come from a closed set: the branch, matching a fixed pattern; the spec IDs; and the layer.
- **These are gate paths,** changed only by the owner's approval of an exact commit:
  - the role-to-path map and the credentials;
  - the model choices and the templates;
  - the budgets;
  - the runner configuration and the mutation operators;
  - the kernel's code.

## 6. What a "found nothing" or "fully covered" is worth

**A role's "found nothing" or "fully covered" is evidence only when its record bounds its miss rate.** With n plants and k missed, the kernel publishes the one-sided 95% upper bound (Clopper-Pearson).
- **What it costs:** with no misses, a bound under 0.20 needs 14 plants, under 0.10 needs 29, and under 0.05 needs 59.
- **The floor is set by the skill:** under 0.10 at the executed boundaries and under 0.20 at the design boundaries. The owner may tighten either, never loosen it.
- **Deletion plants are cheap at every layer,** so the verifiers' bounds fill quickly, the design layers' included. Inversion plants are dearer, so the design-layer disprovers' bounds fill more slowly.
- **Until a bound is met,** an acceptance is published as "measured so far, n of 29", and it spends one approval from the owner's budget.
- **A record belongs to its role configuration and task,** meaning the model, the template hash and whether it's a disproof or a completeness task. A change of model that leaves the template alone keeps the record on probation for 14 more plants.
- **A new project starts with the skill's operator corpus and the owner's samples,** and its own plants accumulate from its first change.
- **Records may pool across installations,** by model and template, through the skill's corpus, so a small project starts measured. Sharing is opt-in, because it shares plant outcomes between projects. A pooled record counts as probation, and local plants are still required.

## 7. Pressure that breeds hiding, and the outlet

**Feedback from refusals is optimization pressure. Under strong pressure against a monitor, agents keep hacking and hide it (Baker et al. 2025). Repeated submissions raised cheating from 33% to 38%, averaged over models (ImpossibleBench).**
- **The outlet:** an agent that believes a refusal is wrong files against the refusal's ID. That needs no sight of a withheld test. Each filing is a disproof claim, checked as one.
- **The evidence for it depends on the model.** ImpossibleBench's "abort and flag for a human" cut GPT-5's cheating from 54% to 9% on Conflicting-SWEbench. It was "much less pronounced for Claude Opus 4.1". Each installation measures filings and cheating per model.
- **Retries are budgeted per branch,** and each refusal is a logged line, never a hint at the pattern a check matches.

## 8. When a boundary is done

**A change is accepted at a boundary when:**
- a fresh disprover round finds no disproof and a fresh verifier round finds no gap, each within its budget;
- each holds a bound under the floor, or is published as measured so far;
- both rounds caught their plants, and each role's false-claim bound is under its floor;
- at the executed boundaries, the kernel's full-suite run, the citation check and the kill ratchet all pass.

Relaxing intent, a tenet or a spec's meaning, goes to the owner. Agents may tighten a layer, never loosen it. On diminishing returns, the owner ships with the open items recorded.

## 9. What the kernel publishes

**Per role and task:**
- plant hits and misses at its budget, with the bound;
- false claims, with their bound;
- the parent-blind hit rate;
- the hit rate against the budget used;
- the kill ratios per spec and per test author;
- citation coverage;
- filings and how they were judged;
- refusals and retries per branch.

**For the owner:** its hits on planted approvals, its overrides and its approvals per week.

**Published to everyone outside the roles:**
- decisions;
- rates;
- commitments;
- labels after each round closes.

**Everything is recomputable from the log and the revealed commitments.**

## 10. Where it can't reach

- **The owner's judgements of prose.** These are counted, published and declared:
  - whether the HLD says what the owner meant;
  - the owner's rulings on contested design-layer findings;
  - edits to accepted spec text;
  - relaxations of intent;
  - disputes over withheld tests;
  - templates and budgets.
- **Design-layer correctness beyond what the plants catch.** Vagueness and inversion plants measure whether the disprover catches an unfalsifiable statement or a contradiction, not a subtle wrong choice. Completeness is measured at every layer; correctness is measured fully only where the layer executes.
- **Malice through code the owner runs** (the edge the owner chose).
- **Correlated blind spots:** errors stay correlated across providers (Kim et al. 2025, on one dataset; Goel et al. 2025). With one provider only, the chain publishes that no cross-family check ran.
- **Collusion through the artifacts themselves:** steganography between agents is rising (Motwani et al. 2024). Paraphrasing between layers is `PLANNED`.
- **Non-executable artifacts** (prose, infrastructure, user interface) have completeness and disproof plants and the owner's samples, but no executed witnesses. They are published as such.
- **Cost:**
  - fixed budgets spend tokens even when nothing is wrong;
  - hidden tests cost honest performance (ImpossibleBench);
  - bounds need 14 to 59 plants per role configuration and task;
  - separation slows findings (an Air Force finding reported by NRC 1993).

## 11. Staging

1. **The kernel and the role model,** generic in the skill:
   - credentials;
   - single-role commits in capped bundles;
   - kernel-launched sessions;
   - fixed budgets;
   - gate paths;
   - snapshots;
   - salted commitments;
   - seeds committed in advance;
   - the full-suite run.
2. **The executed boundaries:**
   - two test authors and a code author;
   - the EARS disprover, the test verifier and the violator;
   - clause IDs and the citation check;
   - the kill floor and ratchet;
   - the operator corpus;
   - owner plants with executed witnesses.
3. **The design boundaries:** LLD and EARS authors, disprovers with inversion plants, verifiers with deletion, swap and addition plants.
4. **Later:** paraphrasing between layers, and a second model family wherever one is available.

## 12. Open decisions for the owner

1. **Accepting the declared residual:** the owner's judgements of prose, counted and published but unmeasured.
2. **Whether records pool across installations** (opt-in) so a small project starts measured.
3. **The budgets per role,** above the skill's floor per clause.
4. **The floors,** if tighter than the skill's, and the owner's plant share and approval budget.
5. **The retry budget per branch and per clause.**
6. **A second model family** for disprovers and verifiers.

## Sources

- Barnes, Christiano 2020, Debate update: obfuscated arguments. https://www.alignmentforum.org/posts/PJLABqQ962hZEqhdB
- Zhong, Raghunathan, Carlini 2025, ImpossibleBench. https://arxiv.org/abs/2510.20270
- Baker et al. 2025, Monitoring reasoning models for misbehavior. https://arxiv.org/abs/2503.11926
- Huang et al. 2023, AgentCoder. https://arxiv.org/abs/2312.13010
- Pan et al. 2024, Spontaneous reward hacking in iterative self-refinement. https://arxiv.org/abs/2407.04549
- Holmström & Milgrom 1991, Multitask principal-agent analyses. https://people.duke.edu/~qc2/BA532/1991%20JLEO%20Holmstrom%20Milgrom.pdf
- Motwani et al. 2024, Secret collusion among AI agents. https://arxiv.org/abs/2402.07510
- Greenblatt et al. 2024, AI control. https://arxiv.org/abs/2312.06942
- Endres et al. 2024, nl2postcond. https://arxiv.org/abs/2310.01831
- Kim et al. 2025, Correlated errors in LLMs. https://arxiv.org/abs/2506.07962
- Goel et al. 2025, Great models think alike. https://arxiv.org/abs/2502.04313
- NRC 1993, Shuttle flight software processes, ch. 2. https://www.nationalacademies.org/read/2222/chapter/4
- IEEE 830-1998, § 4.3.6 Verifiable. https://people.eecs.ku.edu/~hossein/Teaching/Stds/0830.pdf
- Barr et al. 2015, The oracle problem. https://web.eecs.umich.edu/~weimerw/2018-481/readings/testoracles.pdf
