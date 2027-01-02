---
parent: arrow-maintenance
prefix: SCALE-MAINT
---

# LLD: arrow-maintenance maintenance Skill

## Context and Design Philosophy

The `maintenance` skill is the navigation and audit half of the `arrow-maintenance` plugin. It is the skill invoked as `/arrow-maintenance` and the one that runs ambiently when a project carries the `docs/arrows/` overlay. Its job is to keep that overlay legible and honest: orient the agent through it, audit it for drift, repair the unambiguous parts in place, and execute the lifecycle operations that restructure it.

The shared design this skill rides on — the `docs/arrows/` overlay, the `index.yaml` schema, the progressive-disclosure navigation model, the arrow-doc format, the lifecycle-event mechanics, and the coordination/authority rules with `linked-intent-dev` — is specified in the parent sub-HLD at `docs/intent/arrow-maintenance/arrow-maintenance-design.md`. This LLD does not re-specify them; it describes how *this skill* uses them across its two modes. Terms like *arrow*, *segment*, *drift*, *coherence*, and *cascade* are defined in the HLD's Glossary section.

This LLD owns the `SCALE-MAINT` segment and its specs at `docs/intent/arrow-maintenance/maintenance/maintenance-specs.md`. The specs cover the command-mode behavior (which produces verifiable project-state changes); ambient-mode behavior is pure prose guidance verified by dogfooding.

**A note on actors.** "The skill" refers to the prose guidance; the agent is the actor. All surfacing, audit-running, and file-writing happens through the agent acting on skill guidance.

## The Two Modes

The skill operates in two modes that share the same audit semantics but differ in what they are permitted to write.

### Intent (ambient mode)

When a project uses the `docs/arrows/` overlay, shape the agent's work on arrow-adjacent tasks so that:

- navigation starts from `index.yaml` rather than from file listings (per the parent sub-HLD's progressive-disclosure navigation model);
- cascade and audit findings update `index.yaml` and per-segment arrow docs in place;
- drift is surfaced explicitly, not silently corrected;
- arrow lifecycle events (split, merge, rename, re-parent, status transitions) are recorded, not erased.

In ambient mode the skill is pure prose guidance — it biases how the agent uses the overlay without executing a procedure. File modifications are not forbidden in ambient mode; they happen opportunistically when the surrounding conversation authorizes them (for example, when the user has asked for a change and `linked-intent-dev` is already editing a segment, the ambient guidance tells the agent to update the arrow doc in the same cascade). What ambient mode does *not* do is initiate a systematic audit-and-update pass on its own — that is command-mode behavior. Projects without `docs/arrows/` see no ambient behavior.

### Intent (command mode)

When invoked explicitly as `/arrow-maintenance`, the skill runs an audit-and-update pass. The implied user intent is "audit my arrows and update what you find." The skill then:

- fixes any broken state in `docs/arrows/` (malformed `index.yaml`, missing per-segment docs referenced by the index, stale schema versions) — these are the skill's domain, so they are always repaired when the command runs;
- runs the audit checks described below;
- updates each affected arrow doc's `## Spec Coverage` table and `index.yaml` `status` / `next` / `drift` / `audited` / `audited_sha` fields in place;
- cleans up `unmapped.docs` by assigning entries to segments where it can, and flagging the rest for user assignment;
- produces a structured report of findings that could not be resolved automatically.

Command-mode behavior produces verifiable project-state changes and is therefore behavioral — EARS specs cover its assertions and the eval suite gates changes to its prompt.

### State dispatch (command mode)

`/arrow-maintenance` dispatches on the project's LID state:

- **Overlay present.** Run the audit-and-update pass described above.
- **LID docs but no `docs/arrows/`.** Create the overlay from existing LLDs and specs — one arrow doc per leaf LLD (the EARS-owning nodes), the design tree's nesting recorded in `index.yaml` via `parent`/`children` links, no upstream skeleton generation (LLDs already exist).
- **A Lite project.** Create no overlay: its design is one file, which needs no map. Run the checks that read the design, specs, tests, and code, taking `docs/design.md` as all of the first two, and leave out those that read the overlay and the replay of history for segments that change together, since moving a boundary inside one file costs almost nothing. Report the findings without writing any arrow docs. When no mode is recorded, `docs/design.md` carries node markers, and there is no `docs/high-level-design.md`, ask whether the project is Lite before doing anything else (`linked-intent-dev` § Mode Detection Mechanics).
- **No LID docs at all.** Describe what was found and offer both routes, letting the user choose. `/linked-intent-dev` (invoke with a description of what to build; the workflow bootstraps LID as part of Phase 1) is dispatched inline on the user's answer, without a second manual invocation. `/map-codebase`, for mapping an existing codebase, is user-invoked only (see the `map-codebase` LLD), so this skill names it and its cost for the user to run rather than starting it. The skill does not silently run the audit-and-update pass on such a project.

### Triggering (ambient mode)

Ambient triggering is on prompts that touch arrow-adjacent work — navigating the codebase, auditing specs, investigating drift — in projects where `docs/arrows/` exists. Presence of the directory is the sole detection signal. If the directory is absent, the ambient skill does not trigger; the core `linked-intent-dev` skill alone is sufficient for projects that do not need the overlay.

## Navigation and Session Startup

The skill drives the index-first, detail-on-demand loading order specified in the parent sub-HLD. At the start of any session where the agent will touch arrow-adjacent work in a project that has `docs/arrows/`, it guides the agent through a consistent startup sequence:

1. Load `docs/arrows/index.yaml`.
2. Query for segments ready for active work, as the parent design's *Work ordering and readiness* defines it: status not `OK`, `OBSOLETE`, or `MERGED`; not a grouping node; and every segment in `blockedBy` at `OK` or `AUDITED`.
3. When the user names a segment or the conversation implies one, load only that segment's arrow doc (`docs/arrows/{segment-path}.md`).
4. Follow the arrow doc's `## References` section to the LLD, spec file, tests, or code as needed for the current task.
5. If no specific segment is implied and the user is orienting broadly, summarize the `next` and `drift` fields from the index for in-flight segments rather than loading every arrow doc. Where the tree nests, walk `parent`→`children` to summarize a subtree under a grouping node rather than the whole project.

This sequence exists because loading the full project is often infeasible at this scale; the index-first pattern is the ambient-mode user experience that makes the overlay worthwhile.

## Audit

Audit runs in both modes — ambiently when the skill notices drift during other work, and explicitly when invoked as `/arrow-maintenance`. The semantics are identical across modes; only the write authority differs.

### Audit checklist

The core audit checks:

1. **Reference coherence** — do the pointers in the arrow doc still point to real files? Are the EARS specs cited still present? Are the LLD section headings named as referenced?
2. **Coverage** — for each implemented spec, does a test cite its ID in an `@spec` annotation? Specs marked `[inferred]` that have no test are listed apart, since those read out of existing code wait for the person to confirm them, and those a change built should have one. So are those a design's Open Questions list as confirmed during mapping and not yet tested (`core` § Coherence verification).
3. **Staleness** — how long since the segment was last audited? Measured by two fields in `index.yaml`: `audited` (calendar date) and `audited_sha` (git commit SHA at time of audit). The SHA enables incremental audit — on subsequent runs the skill checks only segments whose files changed since `audited_sha`, rather than re-auditing the whole project. The reliance check reaches past those segments: it also covers every `## Relies on` entry that points into a changed segment, wherever the entry sits, and every use of a changed segment from elsewhere, since a change at an owner breaks its dependents' pointers without touching their files.
4. **Drift signals** — code files modified since `audited_sha`; specs changed without corresponding test updates; tests passing but missing `@spec` annotations; `@spec` annotations pointing to IDs not present in any spec file (*reverse orphans* — the spec ID is referenced but doesn't exist). For reverse orphans the skill asks the user how to resolve: create the missing spec, delete the annotation, or treat as an alias of an existing spec.
5. **Orphan artifacts** — LLDs, specs, or code files not listed in any arrow doc's References section.
6. **Misplaced EARS** — every `-design.md` in the intent tree (sub-HLDs and the root HLD included) is scanned for EARS-labeled intent the design doc itself *defines* rather than references. The full-form violation is mechanically detectable: a requirement line with status marker, bold spec ID, and requirement text. The subtler form drops the marker: a spec-ID-labeled statement that introduces or extends normative content in place — behavior the system shall exhibit — instead of pointing at a line in a specs file. The test is **definition versus reference**: a reference adds no normative content beyond what the cited specs-file line carries; a definition does. Findings carry the suggested resolution — extract the content to the owning `{node}-specs.md` (creating or narrowing the spec line there) and leave a reference behind — and are never auto-repaired. Bare spec-ID mentions, within or across segments, are navigation, not ownership, and are not flagged. Neither are requirement lines in a marked section of a Lite project's `docs/design.md`: that section is a component with no folder yet, so it is its node's spec file as well as its design doc, and every check that reads spec files reads it too, the reference script's included. Between two such sections a cited spec ID declares the reliance, so the reliance check looks for no entry.
7. **Reliance** — do the design docs' `## Relies on` entries still resolve to existing headings and spec IDs, and do the nodes still rely on them? Where the project has tests, does each entry whose reliance shapes behaviour name a test that still exists and still pins it, or say the reliance is unpinned? A search of the code and docs between segments looks for reliance no entry declares, and for reliance on another node's internals. Entries a brownfield mapping left marked `[inferred]` are checked, and order work, like any other. Most of these findings are settled, since the core workflow repairs them without a ruling: a pointer whose decision now lives elsewhere, an entry its node no longer relies on, a missing or ineffective pin, and reliance on a stated decision that no entry declares. A pointer whose decision no longer exists, and reliance on internals, are left open. The `blocks`/`blockedBy` work ordering is regenerated from the declared reliance. An edge no declared reliance implies is put to the human, who says whether it is reliance to declare or an ordering to drop, and a reliance cycle is reported with the edge the ordering leaves out. For a rule an ancestor states whose content another node owns, does each node it binds whose behaviour depends on that content pin it in a test naming the rule? The stating node's own entry is unpinned there, since that node has no tests of its own.
8. **Arrow structure** — the audit replays the project's history for pairs of segments that keep changing together, using the core workflow's co-change signal (*Decisions other nodes rely on*, in the core design). It recommends improvements to the arrow's structure: moving a boundary, merging or splitting segments, or moving a decision to the node that should own it. Each pair is judged on its five most recent changes, the window the core workflow uses, not on any earlier stretch of its history. Each recommendation carries its evidence and the cost of the move, for the human to accept or decline; where a pair changes together for a reason its boundary should keep (a feature and its settings screen, say), the audit recommends keeping the boundary and says why. A restructuring a change deferred to a maintenance run is picked up here for as long as its pair still meets the signal; no record of the deferral is kept.

The overlay is uniquely positioned to catch these classes of drift: reference rot (arrow-doc pointers to files/sections that no longer exist), spec-to-code drift (specs whose cited `@spec` annotations have disappeared), uncovered specs (implemented, with no test citing them), stale segments (`audited`/`audited_sha` lagging current work), orphan artifacts (files not listed in any arrow doc), misplaced EARS (requirement content defined in design docs), reliance that is stale, undeclared, unpinned without saying so, or on another node's internals, and segment boundaries that history shows changing together. The reserved underscore subtrees are excluded from all of these — `_experiments/` (owned by `lid-experimental`) and `_map-codebase/` (the brownfield bootstrap's transient sweep files); see the parent sub-HLD.

### What the skill writes per mode

Surfacing is structured: the skill produces a report naming each finding and its location. The report also names each check that found nothing, so the user sees what the audit looked at as well as what it found.

- **Ambient mode.** The skill surfaces findings but does not *initiate* file writes. It may *participate* in writes the surrounding conversation is already doing — for instance, updating an arrow doc's coverage table alongside a `linked-intent-dev` edit on the same segment. Systematic corrective writes — touching files the user hasn't asked about — are reserved for command mode.
- **Command mode.** The skill updates arrow docs and `index.yaml` in place for findings that have unambiguous resolutions (coverage-table regeneration, `blocks`/`blockedBy` regeneration from declared reliance, status transitions, `audited` / `audited_sha` refresh, `unmapped.docs` cleanup), and surfaces the rest for user decision.
- **Drift the design docs settle.** Specs, tests, and code that differ from intent the design docs cover are repaired, not left in a report (HLD tenet *Repair what differs from intent, whichever change finds it*). The report marks each finding as settled by the design docs or left open by them. In command mode, once it has surfaced the open findings and given its report, the skill offers to carry the settled ones straight away as one change through the `linked-intent-dev` workflow, with the phase stops that workflow has in this project; in ambient mode, the change already in progress repairs them as the core workflow does. Apart from the date described below, the skill's own writes stay within the overlay, and what the design docs leave open stays in the report for the human. A decision still marked `[inferred]` settles nothing (`core` § Drawing out intent), so a difference from one is reported as open. The same goes for a spec that carries the marker. The report also counts the decisions and specs still marked that way in each segment it audits, because later work is being built on them.

The skill does not prescribe an audit cadence. "Run audit every N commits" or "run weekly" is surface growth — users decide when the staleness signal is worth acting on, and the user chooses the rhythm. What the skill doesn't rely on is the user remembering to look: the core workflow mentions an audit that is overdue when a change is finished (`core` § Suggesting upkeep). So a completed command-mode audit writes its date in the `- Upkeep:` bullet of the project's `## LID` block, by the rules `core` gives there. It writes nothing where the project has no such block or the bullet reads `off`. That date says when an audit last ran. Each segment's `audited` and `audited_sha` say what that audit looked at.

### Reference tooling

The audit checks above are expensive when performed by the agent via `Read`/`Grep` — enumerating every `@spec` annotation, comparing to every spec file, walking every `index.yaml` entry, checking every referenced file path. For projects large enough to need the overlay, the cost becomes real.

The skill therefore delegates deterministic checks to a project-local coherence script when one is **declared** in the project's instruction file under a `## LID Tooling` section. Declaration format:

```markdown
## LID Tooling

- **Coherence check**: `bin/coherence-check.mjs`
```

Language and path are the user's choice; the declaration is authoritative. The plugin ships a reference implementation in Node at `plugins/arrow-maintenance/skills/arrow-maintenance/references/coherence-check.mjs`; users may copy it, adapt it, or write their own in Python, bash, or any other language.

When the declaration is missing or the declared path does not resolve, the skill falls back to in-prompt audit. A coherence script is not required and not installed by default. It is an opt-in performance accelerator. The audit's *semantics* (what checks are run, what findings mean) live in the skill; the script is one implementation of those checks.

## Lifecycle Execution

The five lifecycle events (split, merge, rename, re-parent, status transition) and their atomicity guarantees are specified in the parent sub-HLD's *Lifecycle Events* section. This skill is the owner that executes them on an existing overlay — it has the richest guidance for multi-segment events and owns the atomic rename/re-parent operation that rewrites path-concatenated EARS IDs and their `@spec` annotations across spec files, docs, `index.yaml`, and code in one session.

`linked-intent-dev` recognizes a lifecycle event mid-change (for example, an HLD change that dissolves a segment boundary) and hands off to this skill rather than re-specifying the mechanics. When a split is detected while `linked-intent-dev` is mid-change on the affected segment, the skill asks whether to split now or defer; deferring is preferred — split at a clean break, not mid-edit.

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| Dual-mode (ambient prose + behavioral command) | One skill, two modes | Separate ambient skill and audit command; ambient-only | Ambient guidance and a directed audit pass are the same audit semantics applied with different write authority. One skill keeps the surface minimal; users with a naive mental model reach for a command when they want to update arrow state, and command mode respects that. Keeping command mode behavioral (verifiable outputs) makes it eval-gateable. |
| Checks that found nothing | The report names them | The report lists findings only | A report that leaves a clean check out reads the same as an audit that never ran it. Naming it costs a line and tells the user what was looked at. |
| `/arrow-maintenance` state dispatch | Audit when overlay present; bootstrap-from-docs when LID docs but no overlay; in Lite, the checks that need no overlay; a choice of routes when no LID | Always require `/map-codebase` for any direct invocation; error when no overlay | Users reach for the command in different project states. Dispatching on state lets one command serve them all without a second manual invocation, except for `/map-codebase`, which only the user starts. Bootstrap-from-docs needs no brownfield sweep because the LLDs already exist. |
| Repair broken overlay state on every command run | Always repaired | Report-only; ask before repairing | Malformed `index.yaml`, missing referenced docs, and stale schema versions are the skill's own domain — there is no user-intent ambiguity in fixing them, unlike spec/code drift. Always repairing them keeps the overlay self-consistent without prompting. |
| Reverse orphans | Surfaced for user resolution | Auto-create the missing spec; auto-delete the annotation | A `@spec` pointing at a missing ID could mean any of three things (spec to be written, dead annotation, alias); the skill cannot know which. Auto-resolving would guess wrong some of the time and erase signal. |
| Misplaced EARS | Surfaced for user resolution | Auto-extract the content to the specs file | Definition versus reference is a judgment; the right fix could be extraction, deletion, or rewording the design prose, and auto-moving content would relocate errors along with the intent. |
| Audited state tracking | `audited` (date) + `audited_sha` (git SHA) | Date only; SHA only | Date is human-readable for staleness judgment; SHA enables incremental audit on subsequent runs, a large performance win on big projects. (Schema home is the parent sub-HLD.) |
| Audit cadence | No prescribed cadence; the core workflow mentions an overdue audit when a change is finished, and the user decides whether to run it | Staleness surfaced only when the overlay is consulted; every N commits; scheduled; CI-enforced | Projects have different rhythms, so the user chooses when to act. A signal shown only on consultation never reaches the person who forgot to consult it: LID's own repository went about 70 commits and a release without an audit while its overlay recorded exactly that (issue #95). A schedule or a gate would take the choice away. |
| Coherence-check script | Ship optional reference implementation; delegate when declared, fall back to in-prompt | Require script; never ship one; bake checks into skill always | Real-world use (Threadkeeper) shows agents reach for such scripts constantly because in-prompt checks are expensive. Shipping an optional reference acknowledges the pattern without imposing a runtime dependency. Language-neutral — any equivalent script works. |
| What the coverage check counts | A test whose `@spec` annotation cites the spec; inside LID's own repository, an eval assertion whose `spec_ids` names it, since a skill's tests are its evals | Eval assertions in every project; no coverage check | An ordinary project keeps tests, not eval suites, and core already has tests cite the specs they verify, so the test is the rung the check can find. Eval suites with `spec_ids` are a convention of LID's own repository, where prose skills cannot carry `@spec`. Dropping the check would leave an implemented spec with no test unreported, a gap the overlay sees across segments at once. |

## Open Questions

### Resolved

1. ✅ Dual-mode: ambient (pure-prose) navigation/audit guidance and a behavioral `/arrow-maintenance` audit-and-update command. No separate audit command.
2. ✅ `/arrow-maintenance` always repairs broken `docs/arrows/` state when it runs.
3. ✅ `/arrow-maintenance` state-dispatches: audit when the overlay is present; bootstrap-from-docs when LID docs exist but no overlay, except in Lite, where it runs the checks that need no overlay and creates none; and the choice of `/map-codebase` (brownfield) or `/linked-intent-dev` (greenfield) when no LID docs exist.
4. ✅ Reverse orphans are surfaced for user resolution, not auto-repaired.
5. ✅ `audited_sha` tracks git head at last audit; enables incremental audit on subsequent runs.
6. ✅ No prescribed audit cadence; the core workflow mentions an overdue audit, and the user chooses when to run one.
7. ✅ Split detected mid-change asks the user and prefers deferral.
8. ✅ Coherence-check script shipped as an optional reference implementation; the skill delegates when one is declared under `## LID Tooling`.

### Deferred to implementation

1. **Orphan artifact handling at scale.** Bulk reporting is the direction, but sizing (how many orphans before the report needs pagination or grouping) matters. To be refined on a real mid-sized project. (Shared with the parent sub-HLD.)
2. **Status enum extension surfacing.** How the skill surfaces a project-local status-enum customization is TBD. (Schema-level question lives in the parent sub-HLD.)

## Relies on

- Checks that each `## Relies on` entry points to a heading and spec IDs that exist and that its node still relies on the decision, sorting an unresolved pointer by where the decision went (`core` § Decisions other nodes rely on, *Declaring reliance*; LID-CORE-097, LID-CORE-098, LID-CORE-105). Unpinned.
- Checks that each entry whose reliance shapes behaviour names a test that pins it or says it is unpinned (`core` § Decisions other nodes rely on, *Pinning reliance in a test*; LID-CORE-107–109, LID-CORE-111, LID-CORE-144). Unpinned.
- Searches between segments for reliance no entry declares, counting reliance an ancestor's rule carries as declared, and for reliance on what an owner does not state, which it puts to the user with the two remedies the core workflow offers (`core` § Decisions other nodes rely on, *Declaring reliance*, *Rules that bind many nodes*, *Carrying the cascade*; LID-CORE-101, LID-CORE-102, LID-CORE-113, LID-CORE-114, LID-CORE-127, LID-CORE-143). Unpinned.
- Replays the project's history for pairs of segments that meet the co-change signal, judging each on the window it uses (`core` § Decisions other nodes rely on, *Advice on boundaries*; LID-CORE-130–134). Unpinned.
- Marks each finding as settled by the design docs or left open by them, as the core workflow tells the two apart, counting as settled the reliance repairs the core workflow makes without a ruling (`core` § Cascade discipline, *Cascade and inconsistent arrows*; § Decisions other nodes rely on, *Declaring reliance*, *Carrying the cascade*; LID-CORE-033, LID-CORE-105, LID-CORE-106, LID-CORE-129, LID-CORE-140). Unpinned.
- In a Lite project, reads each marked section of `docs/design.md` as a design doc and spec file in one, so its requirement lines aren't reported as misplaced (`core` § Lite mode; LID-CORE-212, LID-CORE-213). Unpinned.
- Reads `[inferred]` as the workflow defines it, so that a guess is never repaired toward (`core` § Drawing out intent; LID-CORE-183). Unpinned.
- Writes the date of a completed audit in the `- Upkeep:` bullet, in the form the workflow reads (`core` § Suggesting upkeep; LID-CORE-231). Unpinned.
- The reference-coherence audit reads each LID-on-LID spec file's header for its design-doc pointer and implementing artifacts (`project-structure` § Spec-file headers; PROJ-STRUCT-090). Unpinned.
- Inside LID's own repository, the coverage audit (SCALE-MAINT-005) counts a skill's spec as covered when an eval assertion's `spec_ids` names it, and checks the specs the coverage rule reaches (`project-structure` § Eval suites; PROJ-STRUCT-093, PROJ-STRUCT-096). Unpinned.
- The coverage audit counts a spec as covered when a test's `@spec` annotation cites it, as the core workflow has tests cite the specs they verify (`core` § The six phases, LID-CORE-021). Unpinned.
- The reference-coherence audit looks for `@spec` annotations where the core workflow places them (`core` § The six phases, LID-CORE-022). Unpinned.

## References

- `docs/intent/arrow-maintenance/arrow-maintenance-design.md` — parent sub-HLD; authoritative for the `docs/arrows/` overlay, `index.yaml` schema, navigation model, arrow-doc format, lifecycle-event mechanics, the coordination/authority split with `linked-intent-dev`, and the reserved `_experiments/` namespace.
- `docs/intent/arrow-maintenance/maintenance/maintenance-specs.md` — the `SCALE-MAINT` command-mode specs this LLD owns.
- `docs/intent/arrow-maintenance/map-codebase/map-codebase-design.md` — sibling leaf; the brownfield-bootstrap skill that produces the overlay this skill maintains.
- `plugins/arrow-maintenance/skills/arrow-maintenance/` — the compiled skill (`SKILL.md` + `references/`).
- Threadkeeper's `docs/arrows/` overlay (a private project) — the working reference implementation this design is modeled on.
