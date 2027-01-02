---
parent: lid-experimental
prefix: EXP-DEPTH
---

# LLD: Review Depth (experiment)

## Context

The core workflow stops at every phase boundary, and the human rules at every stop (LID-CORE-005; HLD tenet *Every phase is inspected*). For a small change inside a mature, well-specified segment, the interrupt count is the methodology's most-cited friction. The core lets the human change *who* inspects at a stop, or leave out some or all of the stops (`core` § Working without review stops). A phase left out that way is never put in front of them. What this experiment adds is a second look at those phases: they are read once, together, along with a log of the forks the agent met, and a change that outgrows its eligibility brings the stops back. It applies only where the user has declared a review depth by that name. A sentence such as "stop after the design only" is the core's.

This experiment adds a **declared review depth**: the human names the design phases they personally review, and whether they review the tests before code is written; deeper phases still run in full, but their outputs consolidate into one review. Nothing in `linked-intent-dev` changes — this skill overlays guidance beside it, ships opt-in in the `lid-experimental` plugin, and per-phase stops remain the core workflow's default outside Lite.

Skill variant: pure-prose (guides agent behavior alongside the core workflow; no deterministic procedure). Verification is dogfooding; `[x]` marks behavior the SKILL.md embodies.

## Declaring a review depth

The declaration is **user-authored prose**, not LID-written configuration. LID defines no bullet, key, or section for it — the user writes their preference in their own instruction file (or states it in-session), and this skill recognizes it. A recommended shape, documented for copy-adaptation:

> Review depth: I review through LLD; below that, consolidate to one review. I don't need to see the tests before code.
> Judgment areas: naming and API shapes; anything touching auth.

The declaration has two parts:

- **Depth** follows the design phases: *through HLD*, *through LLD*, or *through EARS*. "Through X" means the phases at or above X stop per-phase, and the design phases below X consolidate.
- **The tests gate** is whether the user reviews the failing tests before code is written. Tests are always written first, failing, before any code; the gate decides only whether the user sees them at that point. It is on unless the user says otherwise, matching the core workflow's tests-first stop. With it on, the consolidated review lands at the tests gate, before code. With it off, the agent writes the failing tests, then goes on to code without stopping, and the consolidated review lands after code, alongside the core workflow's coherence verification.

So *through EARS* with the gate off stops at HLD, LLD, and EARS, then once at the end for tests and code together; *through EARS* with the gate on is the ordinary per-phase workflow. The user can turn the gate off mid-change, and the agent continues from wherever it is. **Judgment areas** name the kinds of judgment the human wants routed to them immediately regardless of depth. They start from the core's list of recurring kinds of judgment (`linked-intent-dev` core LLD, *What still reaches the human*), which is not the whole of the human's judgment: every kind the user has not let go is a judgment area, the user's declaration adds the specification-fork kinds they care about, and any kind the core's capability-flag list flags for the executing model's configuration is a judgment area even if the user let it go, unless the user, knowing the flag, has said otherwise.

This keeps the core decision (`docs/decisions/inspection-instrument-selection.md`) fully intact: LID still writes no inspection configuration beyond the project's mode; the user's own prose is the declaration, exactly as that decision anticipated for standing preferences.

## Depth semantics and guardrails

- **Every phase still runs.** What collapses is the interrupt count, not the phase set or the discipline. Phase outputs below the declared depth accumulate and present as one consolidated review: LLD delta, spec delta, fork-log disposition, and the failing tests, plus the code when the tests gate is off.
- **Eligibility is declared at entry, per change.** The agent states why the change qualifies — segment-local, no HLD or structural LLD work anticipated — and proceeds consolidated only on the user's go. Eligibility is never the agent's silent call.
- **Fail-open.** If the work touches the HLD, restructures an LLD, or cascades across a segment boundary mid-change, the remainder of the change reverts to per-phase stops.
- **Overrides stand.** *The user is always right — with warning* applies unchanged in both directions: a user may collapse further or restore per-phase at any moment.
- **Where the phases already run without stops.** In a Lite project, a declared depth is the person asking for the stops it names (`core` § Working without review stops), and it works there as it does anywhere, with two differences. A stop after the design shows the component's section with its specs, because the two are one text. And Lite carries a change from one section to another without a pause, so that alone doesn't bring the per-phase stops back. Changing the file's opening does, as touching the HLD would. Where the instruction file holds both a declared depth and a sentence saying the person doesn't want review stops, the two can't both hold, so the skill shows them and asks which one does.

## Fork protocol

Specification forks — a spec or draft admitting more than one reading (LID-CORE-050 territory) — are latent-intent questions only the human can answer. Depth changes when the human *reviews*; it never changes who resolves a fork.

- **In a declared judgment area → interrupt immediately**, whatever the depth.
- **Capability-flagged work → interrupt immediately**, whatever the depth, even when no fork is involved: when a phase's work touches an area flagged for the executing model's configuration, the agent stops, names the area and what to check, and resumes consolidation after the user rules.
- **Outside judgment areas → park, never resolve.** The fork is written to the **fork log at detection, before work routes around it** — externalized so retention never depends on the model holding state across the change. An entry is lean: the spec line, the divergent readings, area classification, status.
- **Dependency rule:** no tests or code land against a spec whose fork is unresolved; the agent does the independent work first. With the tests gate off, work on a forked line waits for the consolidated review at the end.
- **Critical-path escape:** a fork that blocks all remaining work interrupts immediately regardless of classification.
- **At the boundary, read — don't recall.** The consolidated review presents parked forks by reading the log, grouped by kind. Each ruling comes with an offer to update the declared judgment areas to match the revealed pattern — the judgment map is living, and the accumulated fork taxonomy is this experiment's most valuable output.

**Fork log location** (confirmed at change entry, file created if absent): `docs/arrows/_experiments/review-depth/<segment>/fork-log.md` when the arrow-maintenance overlay is present — the reserved experiment namespace, excluded from audits, removable at retirement. On overlay-less projects the skill asks once and the answer rides the user's declaration prose.

## Promotion and retirement

Stated up front, per experiment discipline:

- **Promote** — as **quiet absorption**: a documented, discoverable core capability that LID never advertises or suggests; per-phase stops remain the visible default. Bar, besides the adoption and value stories the parent asks of every experiment: at least five dogfooded declared-depth changes across at least two projects in which no consolidated review surfaced a correction a per-phase stop would have caught earlier at lower rework cost, and the friction reduction is affirmatively reported by the user. Promotion reopens the no-configuration decision with evidence in hand.
- **Retire** — if consolidated reviews repeatedly trigger multi-phase rework (the boundary feedback invalidating already-drafted work), or if the fork protocol's parking proves unsafe in practice.

Rework cost at the consolidated boundary — not interrupt count alone — is the honest metric: feedback arriving after five phases can invalidate all five. Turning the tests gate off raises that cost, since a correction to a test can now reach code already written; dogfooding records which way users set it and what the end review catches.

## Known limitations

Eligibility is agent self-assessment. The fail-open triggers key on structural acts — an HLD edit, an LLD restructuring, a boundary crossing — so an architectural decision the agent does not recognize as architectural fires none of them and reaches the user inside the consolidated review. This is not designed away: detecting it would require the agent to notice what it failed to notice, and in practice agents tend to over-suggest HLD involvement rather than under-suggest it, which bounds the risk. The promotion evidence bar measures exactly this failure: a consolidated review that surfaces a correction a per-phase stop would have caught earlier counts against promotion.

## Relies on

- The fail-open rule reverts to per-phase stops when work cascades across a segment boundary, taking where one segment ends and another begins, and when a cascade crosses that boundary, from the core workflow (`core` § Cascade discipline, § Decisions other nodes rely on; LID-CORE-028, LID-CORE-029, LID-CORE-125). Unpinned: the rule is skill prose that core's decisions shape, which no test can reach.
- Consolidating stops overlays the core workflow's stop at every phase, which core lets a declared opt-in experiment consolidate (`core` § Workflow checkpoints, § Specification and inspection instruments; LID-CORE-005). Where the phases run without stops, a declared depth asks for the ones it names (`core` § Working without review stops; LID-CORE-215, LID-CORE-245). Unpinned, for the same reason.

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| Where the consolidated review lands | At the tests gate when the user reviews tests before code (the default); after code when they don't | Always after tests, before code; a fixed depth list that includes *through tests* | A fixed before-code review made *through EARS* and *through tests* identical to declaring nothing, and gave no way to skip the tests stop. Separating the tests gate from the design depth lets a user review the design phases and let tests and code consolidate. |
| Declaration form | User-authored prose, recognized by the skill | LID-defined `- Review:` bullet in the `## LID` block (licensed by the inspection-instrument decision doc's experimental carve-out); conversational-only | A structured bullet makes LID the author of inspection config it elsewhere refuses to write; conversational-only makes the user re-declare each session, which is itself the friction under test. Prose the user writes is a standing declaration with zero LID-defined surface — and a minimal-harness user is exactly the user who writes their own instruction file. |
| Fork log home | `docs/arrows/_experiments/review-depth/` (overlay present); ask-once otherwise | A new `.lid/` working directory; conversation memory | The `_experiments/` namespace exists for precisely this — experiment state attached to the overlay, audit-excluded, `rm -rf` at retirement. A parked fork held only in conversation memory is silently lost to context compaction, which is the failure the write-at-detection rule exists to prevent. |
| Consolidated-stop placement while the tests gate is on | One boundary after tests, before code | Boundary before tests; per-rung mini-boundaries | The review must contain failing tests to preserve tests-first edge detection; earlier placement reviews intent nobody has tried to pin executably yet. The rework risk this creates is the experiment's central measurement, not a flaw to design away. |

## Open Questions & Future Decisions

1. **Fork taxonomy shape** — the kinds that emerge from dogfooding (naming, ordering, scope, error-shape…) are unknown; the boundary review's grouping vocabulary should form from real logs, not be pre-designed.
2. **Cross-session parked forks** — a change abandoned mid-flight leaves a fork log behind; whether resumption pre-flight should surface stale logs is deferred until one actually goes stale.

## References

- `docs/intent/lid-experimental/lid-experimental-design.md` — parent sub-HLD.
- `docs/decisions/inspection-instrument-selection.md` — the no-configuration decision this experiment's declaration form preserves.
- `plugins/lid-experimental/skills/review-depth/SKILL.md` — the artifact.
