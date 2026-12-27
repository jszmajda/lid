# arrow-maintenance command-mode specs

**LLD**: docs/intent/arrow-maintenance/maintenance/maintenance-design.md
**Implementing artifacts**:
- plugins/arrow-maintenance/skills/arrow-maintenance/SKILL.md
- plugins/arrow-maintenance/skills/arrow-maintenance/references/index-schema.md
- plugins/arrow-maintenance/skills/arrow-maintenance/references/arrow-doc-template.md
- plugins/arrow-maintenance/skills/arrow-maintenance/references/audit-checklist.md
- plugins/arrow-maintenance/skills/arrow-maintenance/references/lifecycle-events.md
- plugins/arrow-maintenance/skills/arrow-maintenance/references/coherence-check.mjs

**Scope**: These specs cover the `/arrow-maintenance` command-mode behavior. Ambient-mode behavior (the skill's prose guidance when auto-triggered on arrow-adjacent prompts) is verified by dogfooding per the HLD's dual-mode variant, not by these EARS.

Status markers: `[x]` implemented · `[ ]` active gap · `[D]` deferred

---

## Invocation Dispatch

- `[x]` **SCALE-MAINT-001**: When the user invokes `/arrow-maintenance` on a project where `docs/arrows/` is present, the system SHALL run an audit-and-update pass.
- `[x]` **SCALE-MAINT-002**: When the user invokes `/arrow-maintenance` on a project that has LID docs (`docs/high-level-design.md` and at least one LLD) but no `docs/arrows/` directory, the system SHALL create the overlay from the existing LID docs — populating `docs/arrows/index.yaml` and one arrow doc per leaf LLD at its tree-mirrored path — without generating new HLD, LLD, or EARS skeletons.
- `[x]` **SCALE-MAINT-003**: When the user invokes `/arrow-maintenance` on a project with no LID docs (a Lite project's `docs/design.md` counts as LID docs), the system SHALL describe what it found (no LID installation). It SHALL offer both routes and let the user choose: `/linked-intent-dev` (invoked with a description of what to build), which it SHALL dispatch inline on the user's answer without requiring a re-invocation; and `/map-codebase` for mapping an existing codebase, which it SHALL name with its cost for the user to run themselves, and SHALL NOT start. The system SHALL NOT silently run the audit-and-update pass on such a project.
- `[x]` **SCALE-MAINT-047**: When the user invokes `/arrow-maintenance` on a project in Lite mode, the system SHALL create no overlay and write no arrow docs. It SHALL run the checks that read the design, specs, tests, and code, leave out those that read the overlay and the co-change check (SCALE-MAINT-037), and report what it finds. When the project records no mode and has a `docs/design.md` with a LID node marker and no `docs/high-level-design.md`, it SHALL ask whether the project is Lite before anything else, and SHALL act on the answer as `linked-intent-dev` § Mode Detection Mechanics says.

## Audit Checks

- `[x]` **SCALE-MAINT-004**: During an audit, the system SHALL check reference coherence — every pointer in each arrow doc (to HLD section, LLD file, EARS spec file, tests, code paths) resolves to an existing file or section; every EARS spec cited in an arrow doc is present in a spec file.
- `[x]` **SCALE-MAINT-005**: During an audit, the system SHALL verify that every EARS spec marked implemented has at least one test citing its ID in an `@spec` annotation, SHALL report each that has none, listing apart from the others those marked `[inferred]` and those a design's Open Questions list as confirmed and not yet tested (SCALE-MAP-049), and SHALL say so in the finding where the spec states something no test can reach. Inside LID's own repository, where a skill's tests are its eval assertions, an assertion whose `spec_ids` names the spec counts as that test.
- `[x]` **SCALE-MAINT-006**: During an audit, the system SHALL compare each segment's `audited` date and `audited_sha` in `index.yaml` against current repository state to flag segments whose files have changed since the last audit.
- `[x]` **SCALE-MAINT-007**: When a segment has an `audited_sha` value and git history is available, the system SHALL run the audit in incremental mode — inspecting only segments whose files changed since `audited_sha`, together with every `## Relies on` entry that points into such a segment, whichever segment holds it, and, in the search for undeclared reliance, every use of such a segment from elsewhere — rather than performing a full repository re-audit.
- `[x]` **SCALE-MAINT-008**: During an audit, the system SHALL detect drift signals — specs changed without corresponding test updates, tests passing but missing `@spec` annotations, and code files modified since `audited_sha` that belong to segments not marked as in-flight.
- `[x]` **SCALE-MAINT-009**: During an audit, the system SHALL detect reverse orphans — `@spec` annotations in code or tests that reference spec IDs not present in any spec file.
- `[x]` **SCALE-MAINT-010**: During an audit, the system SHALL detect orphan artifacts — LLD files, spec files, or code files not listed in any arrow doc's References section.
- `[x]` **SCALE-MAINT-032**: During an audit, the system SHALL check that each `## Relies on` entry in the design docs points to a heading that exists in the owner's design doc and to spec IDs that exist, where it names any, and SHALL report entries whose pointer no longer resolves or whose node no longer relies on the decision; an unresolved pointer is a finding the design docs settle where the decision now lives elsewhere (LID-CORE-105), and one they leave open where it no longer exists; an entry whose node no longer relies on the decision is a finding they settle.
- `[x]` **SCALE-MAINT-033**: Where the project has tests, during an audit the system SHALL check that each `## Relies on` entry whose reliance shapes behaviour either names a test in the relying node's segment that still exists and still pins the reliance, or, where no test can reach the reliance, says it is unpinned, and SHALL report each entry that does neither, including an entry that says it is unpinned where a test could reach it, as a finding the design docs settle. For a rule an ancestor states whose content another node owns, the system SHALL check that each node the rule binds whose behaviour depends on that content has a test in its own segment that pins that content and names the rule, and SHALL report each that has none as a finding the design docs settle; the stating node's own entry for the rule, which has no tests of its own to name, says it is unpinned there, and an entry that says so is not a finding.
- `[x]` **SCALE-MAINT-034**: During an audit, the system SHALL search the code and docs between segments for reliance that no `## Relies on` entry declares and for reliance on something the owner's design doc and specs do not state, and SHALL report one finding per relying node and decision; reliance on a decision the owner states that no entry declares is a finding the design docs settle (LID-CORE-106).
- `[x]` **SCALE-MAINT-035**: When `index.yaml` holds a `blocks`/`blockedBy` edge that no declared reliance implies, the system SHALL ask the user whether it is reliance the design docs should declare; if so, SHALL keep the edge and include the declaration, in the relying node's design doc, in the change it offers under SCALE-MAINT-040, since the audit's own writes stay within the overlay; and otherwise SHALL drop the edge.
- `[x]` **SCALE-MAINT-036**: The system SHALL derive each segment's `blockedBy` list from the reliance on other segments that its design doc declares (entries still marked `[inferred]` included), including reliance an ancestor declares for a class of nodes that binds it, and its `blocks` list as the inverse, leaving out ancestors, grouping nodes, and owners outside the repository, and SHALL NOT edit either list otherwise. An entry relying on a grouping node's decision SHALL contribute an edge to each segment whose spec the entry cites as carrying the decision out.
- `[x]` **SCALE-MAINT-037**: During an audit, the system SHALL replay the project's history for pairs of segments that meet the core workflow's co-change signal (LID-CORE-131 through LID-CORE-134), which finds a pair a change deferred to an arrow-maintenance run for as long as the pair still meets the signal (no record of the deferral is kept), and SHALL recommend for each a structural improvement — moving a boundary, merging or splitting segments, or moving a decision to the node that should own it — with its evidence and the cost of the move, for the user to accept or decline; the system SHALL judge each pair on its five most recent changes only, and, where a pair changes together for a reason its boundary should keep, SHALL recommend keeping the boundary, with that reason.
- `[x]` **SCALE-MAINT-039**: When an audit reports its findings, the system SHALL mark each finding as one the design docs settle or one they leave open, except the untested specs SCALE-MAINT-005 lists apart, which it SHALL give by themselves, without asking about them or offering to carry them.
- `[x]` **SCALE-MAINT-040**: When a command-mode audit finds drift the design docs settle, the system SHALL offer, as the pass's last step after its report (SCALE-MAINT-021), to carry the repair of every such finding straight away as one change through the `linked-intent-dev` workflow, with the phase stops that workflow has in this project, and SHALL NOT edit design docs, specs, tests, or code within the audit pass itself.
- `[x]` **SCALE-MAINT-041**: During every audit, the system SHALL regenerate the `blocks`/`blockedBy` lists from declared reliance, keeping an edge no declared reliance implies until the user answers SCALE-MAINT-035, and SHALL NOT remove an edge because the work it orders has finished.
- `[x]` **SCALE-MAINT-042**: The system SHALL treat a segment as ready for active work when its status is not `OK`, `OBSOLETE`, or `MERGED`, it has no `children`, and every segment in its `blockedBy` list has status `OK` or `AUDITED`.
- `[x]` **SCALE-MAINT-043**: When declared reliance forms a cycle, the system SHALL leave one edge of the cycle out of the derived lists, SHALL name that edge in the `drift` of the segment it would have blocked, and SHALL report the cycle for the user to resolve.
- `[x]` **SCALE-MAINT-044**: When a `## Relies on` entry relies on a grouping node's decision and cites no descendant spec that carries it out, the system SHALL add no edge for the entry and SHALL report it as a finding: settled when a descendant's spec carries the decision out, the repair adding that spec's ID to the entry; open when none does, with the unrealized decision named in the relying segment's `drift`.
- `[x]` **SCALE-MAINT-046**: During an audit, the system SHALL leave the reserved subtrees `docs/arrows/_experiments/` and `docs/arrows/_map-codebase/` out of every check, and SHALL NOT clean up or regenerate any file under them.
- `[x]` **SCALE-MAINT-048**: In a Lite project, every check that reads design docs or spec files, the reference coherence script's included, SHALL read each marked section of `docs/design.md` as both, and SHALL take a spec ID cited from another section as the declaration of that reliance, looking for its pin among the citing section's tests (LID-CORE-108).
- `[x]` **SCALE-MAINT-049**: The system SHALL report code, a test, or a spec that differs from a decision or spec marked `[inferred]` as a finding the design docs leave open.
- `[x]` **SCALE-MAINT-050**: The report SHALL give, for each segment audited, how many decisions and how many specs are still marked `[inferred]`.

## Fix and Update

- `[x]` **SCALE-MAINT-011**: When running in command mode, the system SHALL repair broken `docs/arrows/` state — malformed `index.yaml`, missing segment docs referenced by the index, stale schema versions — as part of the audit-and-update pass.
- `[x]` **SCALE-MAINT-012**: For findings with unambiguous resolutions — coverage-table regeneration, status transitions where state is clear, `audited` / `audited_sha` / `next` / `drift` field refresh, and `unmapped.docs` cleanup — the system SHALL apply the fix in place.
- `[x]` **SCALE-MAINT-013**: When a reverse orphan is detected, the system SHALL ask the user how to resolve it — create the missing spec, delete the annotation, or treat as alias of an existing spec — and SHALL NOT apply any automatic repair.
- `[x]` **SCALE-MAINT-014**: For findings that require user judgment (ambiguous segment assignment, orphan artifacts, candidate lifecycle events), the system SHALL surface each in a structured report with location and suggested resolution rather than auto-applying.

## `unmapped.docs` Cleanup

- `[x]` **SCALE-MAINT-015**: During an audit, the system SHALL examine each entry in `index.yaml`'s `unmapped.docs` list and assign entries to segments where the assignment is unambiguous (e.g., an unmapped LLD whose filename matches a segment name).
- `[x]` **SCALE-MAINT-016**: For `unmapped.docs` entries where segment assignment is ambiguous, the system SHALL retain them in the list and flag them for user assignment rather than silently picking a segment.

## Lifecycle Events

- `[x]` **SCALE-MAINT-017**: When executing a split, merge, rename, or re-parent lifecycle event, the system SHALL walk all cross-references — `parent`/`children` tree links, `merged_into`, `taxonomy` membership, arrow-doc `## References` sections, and the node names, headings, and spec IDs in `## Relies on` entries and in the spec lines that cite them — and update them atomically within the same session, and SHALL then regenerate `blocks`/`blockedBy` from the updated entries (SCALE-MAINT-036) rather than editing those lists.
- `[x]` **SCALE-MAINT-018**: When an audit detects a candidate split or merge based on drift signals (e.g., one segment's code growing to cover two clearly separate concerns), the system SHALL surface the candidate as a finding for user decision rather than executing the lifecycle event automatically.
- `[x]` **SCALE-MAINT-028**: When executing a rename of a leaf segment, the system SHALL rewrite every path-concatenated EARS ID under that segment's leaf prefix (e.g., `AUTH-UI-001` → `IDENTITY-UI-001`) across the spec files AND every `@spec` annotation in code and tests that cites those IDs, in the same session as the arrow-doc filename, `index.yaml` entry key, and cross-reference updates — landing all together or not at all.
- `[x]` **SCALE-MAINT-029**: When executing a re-parent of a subtree to a new parent node in the design tree, the system SHALL rewrite the path-concatenated EARS IDs of every spec in the moved subtree (e.g., `PEVAL-RUN-014` → `ORCH-RUN-014`) and every `@spec` annotation citing them across code, tests, and docs, AND update the `parent`/`children` links in `index.yaml` for the moved node and both the old and new parents, atomically within the same session.
- `[x]` **SCALE-MAINT-030**: The system SHALL treat path-concatenated EARS IDs as stable under ordinary growth, rewriting them ONLY as part of a deliberate rename or re-parent operation, and SHALL NOT leave a partial application in which IDs are rewritten in spec files but not in their `@spec` annotations (or vice versa).
- `[x]` **SCALE-MAINT-031**: During an audit, the system SHALL scan every `-design.md` in the intent tree for EARS-labeled intent the design doc defines rather than references — requirement lines with status markers, and marker-less spec-ID-labeled statements that introduce normative content in place — other than those in a marked section of a Lite project's `docs/design.md`, and SHALL surface each as a finding with the suggested resolution of extracting the content to the owning `{node}-specs.md`, without auto-repairing.

## Derived Views

- `[x]` **SCALE-MAINT-019**: When regenerating an arrow doc's `## Spec Coverage` table, the system SHALL rescan the relevant source files (spec files, test files, code files) rather than relying on the existing table's contents.
- `[x]` **SCALE-MAINT-020**: When regenerating an arrow doc's `## References` section, the system SHALL rescan source files for `@spec` annotations and actual file paths rather than relying on the prior section's contents, except that it SHALL keep a listed file that still exists and carries no `@spec` annotation, as in a segment `/map-codebase` drafted.
- `[x]` **SCALE-MAINT-045**: When creating an arrow doc, the system SHALL write it in the format `arrow-maintenance` § Arrow Doc Format states.

## Report Output

- `[x]` **SCALE-MAINT-021**: At the end of a command-mode audit, before any offer under SCALE-MAINT-040, the system SHALL produce a structured report listing each finding discovered during the audit and naming each check that found nothing.
- `[x]` **SCALE-MAINT-022**: The report SHALL distinguish findings that were automatically resolved from findings that require user decision, and SHALL include each finding's location (segment, file, line where applicable).

## Authority and Timestamps

- `[x]` **SCALE-MAINT-023**: When updating segment state, the system SHALL write to `index.yaml` as the primary source of truth, then regenerate arrow-doc derived views (References, Spec Coverage) from `index.yaml` plus source scans.
- `[x]` **SCALE-MAINT-024**: After completing an audit in command mode, the system SHALL refresh each audited segment's `audited` field to today's date and `audited_sha` to the current git HEAD SHA.
- `[x]` **SCALE-MAINT-051**: When a command-mode audit completes, the system SHALL write its date as the `arrow-maintenance` date in the `- Upkeep:` bullet of the project's `## LID` block, in the form and the way LID-CORE-231 and LID-CORE-239 give, unless the project has no such block or the bullet reads `off`.

## Coherence-Script Delegation

- `[x]` **SCALE-MAINT-025**: When the instruction file contains a `## LID Tooling` section with a `Coherence check: {path}` entry and the declared path resolves to an executable file, the system SHALL invoke that script for audit and treat its output as authoritative for the deterministic checks it performs (such as reference coherence, reverse-orphan detection, the misplaced-EARS mechanical screen, and coverage counts), and SHALL perform the rest in-prompt. When the declaration is missing or the declared path does not resolve, the system SHALL perform the equivalent checks in-prompt.
- `[x]` **SCALE-MAINT-026**: The system SHALL NOT require a coherence script. The script is an opt-in performance accelerator, declared per-project in the instruction file.

<!-- Starting-a-Session workflow is ambient-mode prose guidance per the arrow-maintenance LLD; it is verified by dogfooding, not EARS. See arrow-maintenance.md § Starting a Session. -->

## Index.yaml Integrity during Overlay Bootstrap

- `[x]` **SCALE-MAINT-027**: When bootstrapping the overlay on a project with existing LID docs (per SCALE-MAINT-002), the `index.yaml` the system writes SHALL conform to the schema defined in `docs/intent/arrow-maintenance/arrow-maintenance-design.md § index.yaml Schema` — one `arrows:` entry per design-tree node (a leaf entry per leaf LLD, a grouping entry per sub-HLD node), each with `status: MAPPED`, `sampled: {today}`, `audited_sha: null`, and `parent`/`children` links recording the tree's nesting — and the system SHALL create one per-segment arrow doc per leaf LLD at its tree-mirrored path (`docs/arrows/<path>/<leaf>.md`), creating no arrow doc for sub-HLD nodes.
