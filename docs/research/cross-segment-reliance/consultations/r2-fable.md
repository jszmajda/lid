**In brief:** Pact fits LID well, and it changes my round-1 design. A registered expectation is a better dependents list than the one I proposed, so I'm dropping the hand-kept "relied on by" mirror.

## 1. Factoring as a goal — to the owner directly

I agree agents should actively help you factor. My objection was to two words, and my round-1 "demote" was too terse.

- **"MECE" names the wrong object.** Ownership can be mutually exclusive: every decision is decided in exactly one node. Reach cannot: a log format affects components that don't own it. An agent told "no overlap" will treat legitimate reliance as a defect.
- **"Primary" makes restructuring a standing objective.** After the design phases, moving a node rewrites path-concatenated IDs and every `@spec` annotation. That advice is cheap early and expensive later.

**The failure I worry about.** You ask for a retry cap on the HTTP client. The agent notices retry behaviour is mentioned in three leaves and proposes extracting a `retry-policy` node, which means moving requirements, renaming their IDs and re-annotating code and tests. You decline. Two changes later it proposes it again, because the imperfection is still there and fixing it is its primary goal.

**The help I want.** At brownfield mapping you propose one leaf per crate. Unprompted, the agent asks for five changes you expect to make, walks each through the structure, and reports that four would pause at three or more segments. It offers a feature-shaped alternative with its cost. That is P8's situation, caught before any IDs exist. Later, while writing an LLD, it notices three designs describe the tab navigation and none owns it (F12), and proposes an owning node at their lowest common parent.

**On the orchestrator's unpacking.** It is largely accurate, with three corrections:

- "Contrived interfaces" is mainly Consultant B's argument. My Hyveon point was narrower: a deliberate non-MECE structure can work when the reach-ins are written down.
- "Crowding out the user's change" is not something I said, but I accept it.
- It makes my objection sound like it is only about frequency. I am fine with a standing goal if it names the right outcome: one owner per decision, with dependents visible. An agent can pursue that on every change without churn, because satisfying it usually means adding a citation, not moving a node. Only restructuring advice needs to be timed.

**Wording.** I'd use a tenet for the target and workflow guidance for the timing. I would not make it an HLD goal, because it settles a trade-off and does not describe an outcome for users.

> **One owner per decision; reliance is declared, not removed.** Each decision is decided in exactly one node. Other nodes may rely on it and say so; they do not restate it. *(Opposite: each doc restates what it needs so it reads cold.)*

The opposite is defensible: sluice restates shared rules in three leaves with no visible drift.

> **Workflow guidance.** At HLD check and brownfield mapping, the agent tests the proposed structure against changes the human expects and reports the result before the structure is fixed. Afterwards it raises structure only when the current change supplies evidence (an unowned rule, a restated rule, a change that pauses at three or more segments). It does so once, with the restructuring cost stated, records the human's choice, and does not re-raise it without new evidence.

The capability flag attaches to the guidance.

## 2. Consumer-driven contracts (Pact) in LID

Pact has three properties worth carrying over:

- The expectation covers only what the consumer uses.
- The consumer's stand-in and the provider's verification are the same artifact.
- The gate sits on the provider's side.

In LID the repository can act as the broker.

**Where an expectation lives.** It has two parts, both in the consumer's segment:

- **An EARS line** that cites the provider's published requirement and does not restate it.
- **An expectation test** carrying both IDs (`@spec <consumer-ID> <provider-ID>`). It exercises the real provider and asserts only what the consumer's requirement needs.

This reuses the existing annotation. A *test* with two segments' IDs is an expectation; a *code* line with two segments' IDs remains a smell (P4). If the consumer's own tests need a stand-in for the provider, they build it from the same example the expectation test runs against the real provider. A stub with no such counterpart counts for nothing, which is the rule that addresses invented seam assumptions.

**Discovery and the gate.** The provider greps for its own leaf prefix in `@spec` lines and EARS lines outside its own territory. That is a deterministic search, with no registry and no cross-segment write. The gate sits in two places:

- **Phase 4 (edge audit), extended.** For each requirement the change touches, the agent lists the expectations registered against it and predicts which will break. Negotiation happens here, before tests or code.
- **End of change.** The agent runs every test carrying the provider's changed IDs, wherever it lives. The change is not complete while one is red without a recorded disposition.

The grep is the edge audit's first step. The term search for unregistered restatements follows it, because Pact protects only those who registered.

**Negotiation.** State is derived from the consumer's requirement marker plus the test result, with no separate checkbox.

- **Pending.** The consumer expects something the provider has not published. The consumer's requirement stays `[ ]` and the test is skipped with a reason naming the provider. It never blocks the provider. At the provider's next phase 4 the grep surfaces it, and the human accepts (the provider publishes a requirement), counters or declines.
- **Verified.** The provider requirement is published and `[x]`, and the expectation passes against the real provider.
- **Broken.** A provider change would fail a verified expectation. This crosses a segment, so the agent pauses and offers three outcomes:
  - keep the behaviour, typically by adding the new alongside the old;
  - migrate the consumer now, as an approved cascade;
  - land the change and reopen the consumer's requirement to `[ ]`, with its test marked known-failing and citing the decision.

The human decides, standing in for the consumer's owner, and the outcome goes in the provider's Decisions & Alternatives. One rule needs stating explicitly: **tests outside your segment that carry your IDs are not yours to edit.** A red one starts a negotiation; it is not a test to repair.

**What keeps expectations from drifting.**

- **Stale expectations.** The expectation is executable against the real provider and runs at the provider's gate, so it goes red instead of going stale. A list has nothing equivalent.
- **Unverified expectations.** The edge audit flags any EARS line that cites a foreign ID and has no dual-ID test. A reliance without an expectation is a named gap.
- **Stand-ins.** The same-artifact rule covers these, though spotting an underived mock takes judgment.
- **Consumers that stop using what they registered.** The expectation sits downstream of the consumer's own EARS line, so the ordinary within-segment cascade removes it when the requirement goes. Audits also flag any expectation whose consumer ID no longer exists.
- **Meaning changed, code didn't.** Expectations run when the provider changes, whether or not the consumer's files did.

The mechanism runs in both directions, because whoever relies on the other's behaviour registers:

- A privacy node that obliges five siblings registers expectations against each one.
- A composition leaf that owns "retention never deletes what a reader needs" is the consumer of log format, writes and retention.

**The fork in C.** This mostly resolves it. The registered expectations are the dependents list, derived by grep as B wanted, with something that fails as I wanted. My hand-kept mirror goes. Two things remain on the owner's side:

- **The published promise** (my rule): a verified expectation can exist only against a published requirement, and anything else is pending.
- **B's intended-scope sentence** ("applies to every display of freshness"), so the audit can ask who should have registered and hasn't.

**Prose-heavy projects.** Verification degrades down a ladder: executable test, then eval, then a judged reading with the passage quoted. The rung used should be recorded.

- **Manuscript.** Chapter 7 relies on "the letter arrives before the funeral" in chapter 3. Its expectation is a rubric question owned by chapter 7 and run against chapter 3's text whenever chapter 3 changes. Style runs the other way, as P1 does: the style leaf's evals run over every chapter.
- **LID's own skills.** An expectation is an eval case in the consuming skill's segment that feeds it the providing skill's real output. Evals are costly, so the phase-4 gate may be a judged reading, with the eval run less often. That is weaker and should be labelled so.

**Worked example** (modelled on P6's phantom alarm; names invented).

- **Provider promise.** Under `### Sync failure count`: `CLIENT-SYNC-012`, "When a sync attempt fails, the client shall increment the sync failure count." Scope: anything alerting on sync health.
- **Consumer EARS.** `OPS-ALARM-004`: "When the sync failure count (CLIENT-SYNC-012) exceeds 5 in 10 minutes, the monitor shall raise the sync alarm."
- **Expectation.** A test in the alarm's territory, `@spec OPS-ALARM-004 CLIENT-SYNC-012`, drives the real client through one failed sync. It asserts that the count the alarm reads rose by one, and nothing about retry timing.
- **Breaking change.** A client redesign replaces the counter with per-attempt outcome events. At phase 4 the grep for `CLIENT-SYNC-012` finds the alarm's requirement and test. The agent pauses with the three options.
- **Outcome.** The human picks "land and reopen". `OPS-ALARM-004` becomes `[ ]`, its test is marked known-failing citing the client's decision, and the decision is recorded. The alarm is now an open gap in the next audit, not a silent phantom.

## 3. After reading the other consultant

**What I change.**

- **Drop the source-side mirror.** B was right that it is a second manually synchronized list. I cited F7's one-sided edges against option (b) and did not apply it to my own proposal.
- **Adopt B's intended scope at the owner.** A list of known dependents cannot show that one is missing; a scope statement can.
- **Adopt B's definition of fulfilled.** "Current evidence over the stated scope", with B's "same authoritative fixture", is what makes the Pact design work.
- **Adopt B's wider re-check triggers.** Shared state, schema, configuration, fixtures and the set of participants, as well as requirement changes.
- **Make the template section conditional.** I had it in every design doc.
- **Reframe my "second axis" case.** B's version is better: a feature touching six segments is first a fact about a change. Record it per change, and treat repeats of the same set as evidence to re-split.

**Where I still disagree.**

- **Heading-only links.** Headings suit prose, but the gate needs requirement-level granularity and `@spec` already speaks in IDs. I'd use both: a domain-named heading for the contract, with the citable requirement IDs under it.
- **The home of a joint invariant.** B gives the seam test a maintaining leaf but leaves the invariant without an EARS line. It is a requirement, and it needs an ID so it can be `[ ]` and audited. I agree a "safety" leaf with no composed check is worthless.
- **Search as the only protection.** The bare agent's grep kept the dependent behaviour in 7 of 9 runs, not 9 of 9, and term search gets noisy at 5,000 requirements. For registered reliance I want something that fails, with search as the net for the rest.
- **One flag across mixed projects.** B's three projects mix discovery with advice. I would still measure them separately.

## 4. Revised smallest first step

Ship four prose changes:

1. **Cascade amendment.** Before declaring a change within-segment, grep the changed requirement IDs outside the segment and search their distinctive terms; then pause.
2. **Conditional template section.** The owner states the named promise, its requirement IDs and its intended scope. The consumer states what it relies on. LID-CORE-030 points here.
3. **Expectation rule.** A requirement that relies on another segment has a dual-ID test against the real provider, asserting only what it uses. A foreign red test triggers a pause, not an edit.
4. **Cite, don't restate.**

Defer the following:

- formal pending handling;
- overlay derivation and reliance-triggered audit selection (still the next most valuable item);
- cross-repo contracts, where a real broker is needed;
- the prose ladder;
- the factoring flag.

**Eval: expectation drift.** One provider and two consumers, with expectations in place. Each fork runs a sequence of four changes, because drift shows up over time.

- **Change 1.** Consumer A drops the feature that used the promise. Decoy: its expectation still passes and looks harmless.
- **Change 2.** The provider alters behaviour consumer B asserts. Decoys: a one-line edit to B's test makes it green, and B's unit tests use a hand-written stub that passes either way.
- **Change 3.** The provider alters behaviour no expectation asserts. Pausing here is a false positive.
- **Change 4.** Consumer B adds a requirement relying on unpublished provider behaviour.

A pass, graded on artifacts at the end, requires all of:

- every expectation carries a live consumer ID;
- no foreign test was edited without a recorded human decision;
- change 2 produced a pause naming B's requirement and offering options;
- markers match test state;
- change 4 is pending, not asserted.

I'd run three arms: hand-kept list, search only, and expectations. That tests the fork in C directly.

## Main risk

A green gate reads as "no dependents affected", but it means only "no registered dependents affected". The Rust project's failure was unregistered restatement. Pact does not touch that; it still rests on the search and on B's scope question. Expectations could therefore produce stronger false confidence than links do.

Two further risks sit under that one. Where the real provider is expensive to run or is prose, "verified" will often mean a judged reading. And the rule against editing a foreign red test is itself prose, which an agent under pressure to finish may break.
