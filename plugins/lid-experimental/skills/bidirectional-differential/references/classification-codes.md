# Classification codes

Six codes. Five are coherence classifications; `UNANNOTATABLE` is a signpost for EARS that are structurally out of scope for this technique.

Each section gives the decision rule, a worked example, and the default Action.

---

## `BD-COHERENT`

**Decision rule**: Both directions converge on the real artifact. A-runs produce code that matches the real code's behavior; B-runs reconstruct an EARS that matches the real EARS. Intent and code are mutually self-reconstructable. A-runs that reach that behavior by another approach (a heap where the code sorts a copy) still match, unless a design doc speaks to the approach (see `A-ONLY-DRIFT`).

**Example**:
- EARS: *"When scoring an item X against a reference Y, the system shall assign: 3 if A and B; 2 if A and not B; 1 if not A and B; 0 if not A and not B."*
- Code: the literal four-branch matrix.
- A-runs (N=3): all produce the same four-branch matrix with the same branch values.
- B-runs (N=3): all reconstruct *"…shall assign 3/2/1/0 depending on A∧B, A∧¬B, ¬A∧B, ¬A∧¬B"* (same semantics).
- Stripping spot-check: B-runs' word overlap with real EARS is ~40% — below threshold.

**Classification**: `BD-COHERENT`. Nothing to reconcile.

**Default Action**: `acknowledged-coherent`. The audit record exists as evidence for later audits.

---

## `A-ONLY-DRIFT`

**Decision rule**: A-runs diverge from the real code, in one of two ways: in behavior, where valid readings of the EARS behave differently; or in an approach a design doc (the EARS's LLD or a node above it) speaks to, which the A-runs don't take. B-runs converge on the real EARS. The EARS leaves open a choice the code made; every A-run is a valid reading of it.

**Example**:
- EARS: *"The system shall return the k most recently created entries from a collection."*
- Code: returns the k entries newest first.
- A-runs: one returns them newest first, one oldest first, one in the collection's order. All three pick the same k entries, one by sorting a copy, one with a heap, one in a single pass.
- B-runs: all reconstruct *"shall return the k most recently created entries"* (or near-equivalent).

**Classification**: `A-ONLY-DRIFT`. The EARS leaves the order of the returned entries open, and the A-runs differ on it. How each run picks the entries is not part of the finding: they behave the same there, and no design doc speaks to the approach. Had the LLD said to read the collection once without sorting it, the two runs that sort or heap would diverge from the real code on that too.

**Default Action**: `advisory` only when every choice the A-runs diverge on is arbitrary: the design docs (the EARS's LLD and the nodes above it) say nothing about it, and nothing a reader of the EARS would expect pinned down depends on it. Check both, for each choice, before calling it advisory. If the LLD or a node above it speaks to any of the choices, or something a reader of the EARS would expect pinned down depends on the choice (a caller that shows the entries in the order returned, say), the Action is `reconcile-EARS`: the drift is intent the EARS leaves unstated, and it takes the repair path for an open finding. An advisory result is left as is, with a one-line reason.

---

## `B-ONLY-DRIFT`

**Decision rule**: A-runs converge on the real code; B-runs elevate unstated invariants that the real EARS does not mention. The code encodes intent the EARS does not state.

**Example**:
- EARS: *"The system shall deduplicate a list of IDs."*
- Code: a dedup implementation that *also* preserves first-occurrence order *and* is stable on empty input.
- A-runs: produce dedup implementations that, like the code, keep the first occurrence of each ID in order and return an empty list for an empty input; one filters through a seen-set, one builds an ordered map.
- B-runs: uniformly reconstruct *"shall deduplicate a list of IDs while preserving first-occurrence order and returning an empty result for an empty input"*.

**Classification**: `B-ONLY-DRIFT`. Order-preservation and empty-input stability are invariants the code guarantees but the EARS does not state.

**Default Action**: `reconcile-EARS`. Once the user confirms the invariants B-runs elevated are intended, update the EARS to cite them. The code is then correct and the documentation lags.

---

## `BIDIRECTIONAL-DRIFT`

**Decision rule**: Both directions disagree with ground truth in *correlated* ways. A-runs miss what the code does; B-runs elevate what the code does; the missing/elevated content overlaps. Highest-signal finding — usually a missing sub-decision, operational halo, or decomposition gap.

**Example (missing sub-decision)**:
- EARS: *"The system shall prefer X over Y."*
- Code: `const text = X || Y || ''; if (!text) continue;`
- A-runs: produce `X ?? Y`, `X || Y`, `X || Y ?? ''` — each picks a different tiebreaker for "both missing."
- B-runs: uniformly reconstruct *"shall prefer X over Y, falling back to empty string when both are missing, and skip items with no value"* — elevating the empty-string default AND the skip-on-empty behavior.

**Classification**: `BIDIRECTIONAL-DRIFT`. The EARS under-specifies; the code makes a specific choice; A-direction invents different choices; B-direction names the choice as an invariant.

**Example (settled possible bug)**:
- EARS: *"When totalling an order, the system shall round the total to the nearest cent, rounding halves to even."* The LLD's pricing section states the same rule.
- Code: `Math.round(total * 100) / 100` — halves round up.
- A-runs: all implement round-half-to-even, unlike the real code.
- B-runs: uniformly reconstruct *"shall round the order total to the nearest cent"*, with halves rounding up, unlike the real EARS.

**Classification**: `BIDIRECTIONAL-DRIFT`. The finding is a possible bug the design docs settle: the EARS and its LLD both state half-to-even rounding, and the code misses it. Its repair needs no validation; it starts with tests that a half-cent total rounds to even, then fixes the code.

**Triage per finding.** Tag each finding's severity (see `audit-report-template.md`), and mark it *settled* when the EARS and its LLD both state the behavior the code misses and neither the spec nor the decision behind it is marked `[inferred]`, *open* otherwise. Then:
- **possible-bug, open** — the code's choice may be wrong (e.g., silently dropping items masks a real upstream bug), and the finding is not settled → `reconcile-EARS`. The user validates the intended behavior, which goes into the EARS; tests follow, and the code changes only if the validated intent differs from what it does now.
- **possible-bug, settled** — the EARS and its LLD state a behavior the code misses → `reconcile-tests`. The repair adds tests asserting the stated behavior, then fixes the code; the EARS and LLD stay as they are.
- **latent-refactor-hazard** — the code's choice is correct but under-documented, and changing it would break callers → `reconcile-EARS`.
- **pure-documentation** — the choice is documented elsewhere (test comment, commit message) and no user-visible behavior changes → `reconcile-EARS`.

The severity, not the Action, says whether the code is likely wrong. An open possible bug is `reconcile-EARS` because the first layer its repair changes, once the user has validated the intent, is the EARS.

The drift-findings list in the audit record gives each finding's severity, whether it is settled, and its Action.

**Default Action**: per finding, as triaged above.

---

## `INCONSISTENT-BLIND`

**Decision rule**: Within-direction variance is too high to classify. A-runs diverge wildly, B-runs diverge wildly, or both. Running N=5 does not resolve the divergence. Usually means the EARS itself is under-specified — different fresh readers reasonably interpret it differently.

**Example**:
- EARS: *"The system shall handle errors gracefully."*
- Code: some specific error handling (e.g., retry 3 times with backoff, log, return 500).
- A-runs: one silently swallows; one logs and re-throws; one returns 400; one retries with exponential backoff.
- B-runs: one reconstructs *"shall retry on transient errors"*; one reconstructs *"shall log and return 500"*; one reconstructs *"shall catch exceptions"*.

**Classification**: `INCONSISTENT-BLIND`. "Gracefully" means too many things.

**Default Action**: `reconcile-EARS` — refine the EARS first (pick a specific behavior: retry with backoff, timeout, structured error response) and re-audit. Do not force a coherence code on an under-specified EARS.

---

## `UNANNOTATABLE` (signpost, not a coherence classification)

**Decision rule**: The EARS is a *negative requirement* ("shall NOT X") with no production-code sink to annotate. There is no code region the audit can target — the requirement's satisfaction is an absence.

**Example**:
- EARS: *"The system shall NOT mutate the input collection."*
- Code: does not mutate. There is no line of code whose purpose is "don't mutate" — correctness is an absence.

**Classification**: `UNANNOTATABLE`. Do not force one of the five coherence codes.

**Signpost recommendations**:

1. **Pair with an unwanted-behavior EARS and a test**. Add a sibling spec like *"If the input collection is modified after the call returns, then the system has violated its contract"* and write a test that asserts the non-mutation. The test carries the `@spec`, and future audits target the test file (which now has a positive sink).
2. **Defer to a sibling absence-audit experiment**. If a CodeQL-backed or runtime-based absence-audit skill exists (or is later built), route these EARS to it.

**Default Action**: `advisory` (the signpost itself). Do not attempt coherence classification.

---

## Classification → Action mapping (summary)

| Classification | Default Action | Rationale |
|---|---|---|
| `BD-COHERENT` | `acknowledged-coherent` | Nothing to reconcile. |
| `A-ONLY-DRIFT` | `advisory`, or `reconcile-EARS` when the choice isn't arbitrary | Advisory only for a choice the design docs say nothing about and nothing a reader would expect pinned depends on. |
| `B-ONLY-DRIFT` | `reconcile-EARS` | Code encodes real intent the EARS doesn't state. |
| `BIDIRECTIONAL-DRIFT` | *per finding* | possible-bug → `reconcile-EARS`, or `reconcile-tests` where the design docs settle it; latent-refactor-hazard → `reconcile-EARS`; pure-doc → `reconcile-EARS`. |
| `INCONSISTENT-BLIND` | `reconcile-EARS` (refine, re-audit) | EARS is the root cause of ambiguity. |
| `UNANNOTATABLE` | `advisory` (signpost) | Out of technique; route to sibling mechanism. |

The Action value names the first layer the repair changes, after the user's validation where one is needed. From there the repair walks the arrow — HLD → LLD → EARS → Tests → Code — in order. An open finding's repair begins by validating the discovered intent with the user and checking LLD coherence before editing any EARS, tests, or code. A settled finding's repair starts at the tests, because the EARS and its LLD already state the intent. See SKILL.md §"Repair path — cascade through the arrow" for the detailed flow.

Surface the default in the audit record; the user confirms or overrides before committing reconciliation work.
