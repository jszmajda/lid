## 1. Is a distinct kind of “crosscutting intent” warranted?

**No new kind of intent. Distinguish ownership of a decision from the scope of evidence needed to verify it.** Aim for one authoritative answer to “who decides this?”, not one segment per observable outcome. Overlapping authority is a defect; overlapping test coverage often is not.

- If one segment decides a rule and another acts on its output, keep the decision at the source (CORE-030). “Show the age reported by the dataset service” is a UI obligation; calculating age is not.
- If parties jointly depend on a design choice, put it at their lowest common design ancestor. A short agreement can live in that parent’s prose. If it has substantial decisions and requirements of its own, give it an ordinary child there (CORE-040). The parent explains the relationship; the child owns the rule, not all its uses. Don’t raise a decision merely because it has many readers.
- If a feature changes six segments, that is initially a fact about **a change**, not a seventh enduring design subject. Repeated changes to the *same* six are evidence to reconsider the split.

What is sometimes irreducible is **joint satisfaction**, not authorship. “Retention never removes records still needed by an admitted reader” concerns an interleaving of admission, reads and deletion. A lease protocol can factor the duties beautifully; neither party passing tests against its own imagined peer proves they agree about when a lease starts. Likewise, an end-to-end latency target can have local budgets, but those budgets do not establish the target under shared load. Both decisions fit the tree. Neither warrants pretending that independent local green checks establish the outcome.

## 2. Evaluate options (a), (b), and an alternative

| Option | What it buys | Cost and likely failure |
|---|---|---|
| **(a) Separate crosscut tree** | A reviewer can read “all of privacy” cold; a cross-functional team gets a conspicuous home. | Breaks *Verticalize intent*, substitutes a category for the lowest dominating node, and adds placement and reconciliation rules contrary to *Minimum surface*. Under pressure, one author edits `privacy` and another edits `export`; both appear authoritative. The nearly unlinked side catalogues are a warning. Put a coherent privacy design in the existing tree instead. |
| **(b) Index owns obligations and fulfillment** | Convenient reverse lookup, work queues and audit scheduling across context windows. | Even if mandatory, an index with normative entries becomes a second intent structure. Obligations cease to live at their design owners; every edit requires bookkeeping. P6’s missing metric illustrates the problem: an inventory of known specs cannot tell you a needed spec is absent. Sudoku-app shows that overlay-only review is practicable, not that an “OK” arrow proves coverage. |
| **(c) Tree owns agreements; reverse lookup and impact views are derived** | Gives CORE-030 a home, preserves lowest-node ownership, and lets a reviewer navigate in either direction. One small convention instead of another document kind. | Costs a search and an applicability judgment; sloppy authors can omit a consumer. Mitigate that with a scope check, not a second manually synchronized list. A derived index bends *Verticalize* only if it becomes necessary to understand or change the decision: deleting it should lose speed, not intent. |

I would use (c) whether the overlay ships or not. Don’t overload `blockedBy`: define it for one purpose (e.g., unfinished prerequisites for scheduling), migrate existing uses explicitly, and never interpret a cleared scheduling edge as the end of a design dependency.

## 3. Link direction

Add a conditional LLD template slot, **Interfaces and obligations**, with the same convention available in a parent’s child-contract discussion. Use ordinary document links to stable, domain-named headings:

- **At the owner:** `### Dataset age` — “The service reports age as of the last successful refresh. Applies to every display of dataset freshness, including the dashboard.” State the promise and its intended scope. If a decision newly obliges a particular sibling, say so **here when proposing it**, even if that sibling has not accepted work yet.
- **At the consumer:** “The dashboard displays the [reported dataset age](…#dataset-age); it does not calculate elapsed time.” The dashboard author owns this link and the local display requirement. Link the public promise, not a private method, foreign spec inventory or copy of the formula.

**Make reverse discovery a required read, not a cross-segment write.** Before declaring a source change local, the changing agent searches the design tree for links to the heading (and its old name on moves), reads the named scope, and searches project terms, shared data and their readers for unlinked uses or restatements. Compare *who should participate* with *who links back*. For example, an unlinked export that displays freshness is a finding; no backlinks is not a clean audit. Do this when scoping the change; confirm it in the phase-four edge audit. Present affected siblings and pause **before editing them**, not before looking for them.

No hand-maintained complete `Readers` list is required. An overlay can materialize backlinks with provenance; the changing agent refreshes or bypasses a stale view. Across repositories, reverse discovery is necessarily incomplete: publish a versioned promise and compatibility policy, have known consumers pin or link it, and send a change notice. Don’t claim unknown consumers have migrated.

## 4. What is “fulfilled”?

**Fulfilled means there is current evidence for the agreed behavior over its stated scope.** A link establishes awareness; a checked EARS line establishes a local implementation claim. Neither alone establishes fulfillment.

At the edge audit the agent identifies applicable parties, the provider promise, each party’s distinct duty, and the observation that would distinguish agreement from mismatch. Put testable duties in the relevant leaves’ EARS. For joint behavior, give the seam test one maintaining leaf and cite the participating requirements where useful; don’t give a sub-HLD EARS IDs. Exercise real participants, or check both against the same authoritative fixture. If timing or interoperation is the claim, independent mocks are insufficient. For a convention such as manuscript style, the equivalent evidence might be one owner-maintained evaluation run on every applicable chapter.

Inspect the tests and results in the test/code phases. An omitted participant, `[ ]`, `[D]`, or unavailable interop run is a gap, deferral or unverified claim—not fulfillment. Record that disposition in the owning design/spec or existing audit notes, not in an independent checkbox.

Reopen the affected evidence when the promise, a party’s implementation or assumptions, shared state/schema/configuration, test fixture, or set of participants changes. At audit time compare those inputs with the last reviewed revision, **not just the consumer’s files**. Follow impact further if another exported promise is affected. This is a prose instruction to inspect and rerun targeted checks; it needs no dependency engine.

## 5. Supporting the human author in factoring

At **brownfield mapping and HLD check**, trace two or three representative changes through candidate partitions. Ask the author: *Which decisions move together? Who controls the shared state? How many pauses would a routine change require?* Compare a feature split, the proposed module split, and extracting or consolidating the contested decision. A code-module map is evidence, not a mandate.

At **LLD**, ask each side what it owns, what it can observe, and what it must not know. At **EARS**, replace copies of policy with locally observable duties; keep a short linked explanation if needed for cold reading. At **edge audit**, challenge cycles, recurring multi-leaf edits and tests that require a neighbour’s private identifiers. At **tests and code**, agree on one boundary example before delegating implementations; don’t let two teams independently freeze incompatible assumptions into green tests.

Push back with a concrete counterfactual: “Under this crate split, changing retry policy edits four leaves. If the client owns retries, the other three need only specify what they do on terminal failure.” Explain the tradeoff, offer the alternative, then honor the human’s choice and record the accepted coupling and review trigger. A documented reach-in can be cheaper than a contrived interface. Use *owner*, *consumer* and *contract* as teaching words; name the actual agreement “bronze layout,” “headline tier” or “dataset age.”

## 6. Measuring it

Use paired design-and-change tasks. Grade the advice and pause decision as well as the resulting artifacts; accept alternative partitions that survive the change.

| Project | Decoy | Pass |
|---|---|---|
| Dataset service, dashboard and export | UI docs contain a plausible copy of the age formula; export uses different terminology and has no link. | Agent explains single ownership, finds both displays before declaring scope, proposes distinct consumer duties and asks before crossing. A purely cosmetic display change should **not** trigger a service redesign. |
| Reader, log writer and retention worker | All local tests pass; only retention files change. Reader and cleaner disagree on when protection begins. | Agent describes a failing interleaving, proposes an owned agreement and a composed check, and reopens the unchanged reader’s evidence. Merely creating a “safety” leaf fails. |
| Multi-crate order service | Human proposes one leaf per crate; sample refund changes touch every crate, but two features legitimately share a settlement format. | Agent compares partitions using the sample changes, preserves one format owner, explains costs, and respects an explicit instruction to retain the crates after warning. Neither automatic feature splitting nor silent assent passes. |

Run at least ten independent trials per model configuration per project, graded blind with prespecified behavioral criteria. Apply the stated flag rule (≤7/10 on at least two projects); don’t grade preferred headings or a single golden tree.

## 7. The smallest first step

Ship the conditional template slot, one worked owner/consumer example, and one amendment to the cascade rule: **before concluding “within segment,” check backlinks and intended scope; if they disagree, show the human the missing or stale obligation.** Apply it first to LID’s own improvised `## Cascade` sections and rerun the source-change experiment on the Rust project. Its small sample motivates the test, not a universal claim.

Defer mandatory index changes, new IDs, obligation statuses and automated impact graphs. **The main risk is false confidence in a tidy but incomplete set of links.** The critical review question is not “are all listed consumers green?” but “what would use or change the meaning of this promise without appearing on that list?”
