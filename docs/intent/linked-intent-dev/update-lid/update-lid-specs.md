# update-lid specs

**LLD**: docs/intent/linked-intent-dev/update-lid/update-lid-design.md
**Implementing artifacts**:
- plugins/linked-intent-dev/skills/update-lid/SKILL.md
- plugins/linked-intent-dev/skills/update-lid/references/agents-md-template.md
- plugins/linked-intent-dev/skills/update-lid/references/workflow-doc.md (generated at release from the core skill source)

Status markers: `[x]` implemented · `[ ]` active gap · `[D]` deferred

---

## Invocation

- `[x]` **LID-UPDATE-001**: When the user invokes `/update-lid`, the system SHALL dispatch to the `update-lid` skill. The skill SHALL also be reachable as a sub-step from `/linked-intent-dev` (the workflow skill) when the workflow detects an unconfigured project, and from `/map-codebase` at its terminal verification step.

## State Dispatch

- `[x]` **LID-UPDATE-002**: When invoked on a project with no instruction file and no `docs/` directory, the system SHALL perform a full bootstrap — creating required directories and creating the instruction file (per LID-UPDATE-045) with LID directives and a mode marker.
- `[x]` **LID-UPDATE-003**: When invoked on a project with an existing instruction file that contains no LID directives, the system SHALL append LID directives to that file in place, without overwriting or removing its existing content.
- `[x]` **LID-UPDATE-004**: When invoked on a project that has LID directives in the instruction file but no well-formed `## LID` block — none present, or a malformed one (mode merged into the heading as `## LID Mode: …`, a missing `- Mode:` bullet, or stray non-template bullets) — the system SHALL write the canonical block (a bare `## LID` heading with `- Mode:` defaulting to Full, and `- Version:` where the project records one), normalizing a malformed block in place rather than appending a second block. When the block already records a `- Version:`, the system SHALL keep that version (read as `LID-UPDATE-055` says) for the version checks to act on, rather than writing the installed version. When the project records no `- Version:`, the fix SHALL NOT write one; the project is walked from the start (`LID-UPDATE-038`) and the walk writes it (`LID-UPDATE-042`, `LID-UPDATE-043`). The system SHALL make this fix without first asking for confirmation, explaining it as LID-UPDATE-060 says, and SHALL report it with its other changes (LID-UPDATE-027).
- `[x]` **LID-UPDATE-060**: Before normalizing the `## LID` block, the system SHALL state in its reply what is wrong with the block and what it is changing it to, and SHALL then make the edit in the same turn; where the harness asks the user to approve the edit, that approval SHALL be the user's go-ahead, with no separate request for it in the reply.
- `[x]` **LID-UPDATE-005**: When invoked on a fully-configured project with no mode change requested, the system SHALL check for convention drift — missing required directories (`docs/intent/` is not one where the one-file form is in use, LID-UPDATE-064), missing required files (including `docs/high-level-design.md`), outdated instruction-file directive sections (including a malformed `## LID` block per LID-UPDATE-004), a node folder holding more than its `<node>-design.md` plus optional `<node>-specs.md` pair (an LLD not yet relocated into its own node folder), or a design doc whose `prefix:` frontmatter is an array — detecting the structural-marker categories independently of version lag — and surface each detected difference as a proposed update requiring user confirmation, except a malformed `## LID` block, which is not one of its proposed updates: it is fixed as LID-UPDATE-004 and LID-UPDATE-060 say.
- `[x]` **LID-UPDATE-006**: When invoked with an explicit mode change request, the system SHALL execute the appropriate mode transition (promotion or demotion).
- `[x]` **LID-UPDATE-058**: When invoked on a project with no LID directives, and the memory the harness places in the agent's context does not show that this person has met LID before, the skill SHALL read the `linked-intent-dev` skill's `references/tour-offer.md` and follow its offer in its first turn with the person.
- `[x]` **LID-UPDATE-059**: The skill SHALL NOT make the newcomer tour offer when a calling skill passed the mode, when the workflow's Phase 1 applies its bootstrap branch inline, or on a project that already has LID directives.

## Instruction-File Anchor

- `[x]` **LID-UPDATE-045**: On a fresh bootstrap, the system SHALL create `AGENTS.md` as the canonical instruction file and a repo-root `CLAUDE.md` symlink alias resolving to it; where the environment cannot create symlinks (e.g., Windows without Developer Mode), it SHALL instead create a `CLAUDE.md` whose sole content is a single `@AGENTS.md` import line. The system SHALL NOT branch on host identity when choosing the instruction file.
- `[x]` **LID-UPDATE-046**: When detecting or updating an already-configured project, the system SHALL treat `AGENTS.md` as the instruction file when it is present and otherwise `CLAUDE.md`, and SHALL update the existing file in place — it SHALL NOT migrate a `CLAUDE.md`-centered project to `AGENTS.md`.

## Mode Interaction

- `[x]` **LID-UPDATE-007**: During a full bootstrap, the system SHALL prompt the user for the intended mode before writing the mode marker, **unless** the caller (e.g., `/map-codebase` invoking `update-lid` at terminal verification) has already determined the mode and passed it through — in which case the caller-provided mode is used without re-prompting.
- `[x]` **LID-UPDATE-008**: When the user does not explicitly specify a mode during bootstrap, the system SHALL select Full LID.
- `[x]` **LID-UPDATE-009**: The system SHALL persist the selected mode as a `- Mode: {Full|Scoped}` bullet in the `## LID` block of the project's instruction file.
- `[x]` **LID-UPDATE-010**: When the user expresses uncertainty about mode selection during bootstrap, the system SHALL describe the differences between Full and Scoped LID before requesting a choice.

## Mode Transitions

- `[x]` **LID-UPDATE-011**: When promoting a project from Scoped to Full LID, the system SHALL migrate arrow artifacts from scope-local locations into the standard Full LID positions — the `docs/intent/` design tree (each node a folder with its `{node}-design.md` and `{node}-specs.md`) and `docs/high-level-design.md`.
- `[x]` **LID-UPDATE-012**: When scoped arrows have overlapping components during promotion, the system SHALL surface overlaps one pair at a time and request user reconciliation before proceeding.
- `[x]` **LID-UPDATE-013**: The system SHALL NOT automatically merge overlapping scoped-arrow content during promotion.
- `[x]` **LID-UPDATE-014**: When demoting from Full to Scoped LID, the system SHALL update the `## LID` block's `- Mode:` bullet without performing file migration.

## Directory Structure

- `[x]` **LID-UPDATE-015**: When performing a full bootstrap, the system SHALL ensure `docs/`, `docs/intent/`, and `docs/high-level-design.md` exist, creating any that are missing (specs live inside node folders under `docs/intent/`); in the one-file form it SHALL NOT create `docs/intent/`.
- `[x]` **LID-UPDATE-016**: When creating `docs/high-level-design.md` on bootstrap, the system SHALL populate it from the HLD template, or in the one-file form from the one-file template, rather than leaving it empty.
- `[x]` **LID-UPDATE-017**: The system SHALL NOT create `docs/planning/` during bootstrap or during any subsequent invocation.
- `[x]` **LID-UPDATE-035**: The system SHALL NOT create decision-doc directories (`docs/decisions/` for project-level decisions, `docs/intent/<segment>/decisions/` for segment-level decisions) at bootstrap. Each SHALL be created lazily — only when the first decision doc at that level is written.

## One-File Projects

- `[x]` **LID-UPDATE-061**: When setting up LID in a project the agent expects to need no more than about 50 EARS specs in all, the system SHALL recommend the one-file form in the message that proposes the setup.
- `[x]` **LID-UPDATE-062**: The system SHALL use the one-file form only when the user chooses it or asks for a single design file, whatever size it expects the project to reach, and SHALL tell the user that the phases then run without review stops and that they can ask for the stops back.
- `[x]` **LID-UPDATE-063**: When writing the LID directives of a project where the one-file form is in use (LID-UPDATE-064), the system SHALL include the template's one-file paragraph; in any other project it SHALL omit it.
- `[x]` **LID-UPDATE-064**: The system SHALL detect the one-file form by the literal string `One-file project` in the instruction file or a `<!-- node:` marker in `docs/high-level-design.md`; either one indicates it.

## Legacy Artifact Handling

- `[x]` **LID-UPDATE-018**: When invoked as `/update-lid` on a project containing a `docs/planning/` directory, the system SHALL flag the directory as obsolete, describe its contents, and offer to remove it.
- `[x]` **LID-UPDATE-019**: The system SHALL NOT remove `docs/planning/` without explicit user confirmation.

## Idempotency

- `[x]` **LID-UPDATE-020**: When invoked on a well-configured project with no mode change requested and no convention drift detected, the system SHALL produce no file changes.
- `[x]` **LID-UPDATE-021**: When invoked on a well-configured project with no changes needed, the system SHALL still inform the user what was detected (mode, overlay presence, directory status) rather than silently no-op.

## Detection Signals

- `[x]` **LID-UPDATE-022**: The system SHALL detect existing LID setup by searching the instruction file for the literal strings `"linked-intent-dev"` or `"Linked-Intent Development"`. Either match indicates LID directives are present.
- `[x]` **LID-UPDATE-023**: The system SHALL detect mode by reading the `- Mode: {Full|Scoped}` bullet in the instruction file's `## LID` block (case-insensitive on the mode name, whitespace tolerated), and SHALL detect the project's conventions version by reading the `- Version: {X.Y.Z}` bullet in the same block.
- `[x]` **LID-UPDATE-024**: The system SHALL detect the arrow-maintenance overlay by the presence of a `docs/arrows/` directory at the project root.

## Arrow-Maintenance Coordination

- `[x]` **LID-UPDATE-025**: When generating or updating the LID directives block in the instruction file, the system SHALL include arrow-navigation rows pointing at `docs/arrows/index.yaml` and per-segment arrow docs if and only if the arrow-maintenance overlay is detected (LID-UPDATE-024).
- `[x]` **LID-UPDATE-026**: The system SHALL re-check arrow-maintenance presence on every invocation, so that installing the overlay after initial setup triggers an instruction-file update on the next `/update-lid` run.

## Memory→Intent Directive

- `[x]` **LID-UPDATE-047**: When generating or updating the LID directives block in the instruction file, the system SHALL include a tool-agnostic memory→intent directive instructing the agent to test, before persisting durable project knowledge to any memory mechanism, whether the knowledge is project intent (would a fresh agent, in any tool, next session, need it to build the system right?) and, if so, to record it in the arrow rather than memory.

## Workflow-Doc Vendoring

- `[x]` **LID-UPDATE-048**: The system SHALL NOT offer to vendor the workflow doc; when the `## LID` block carries a `- Workflow doc: declined` bullet, the system SHALL preserve it on every pass.
- `[x]` **LID-UPDATE-049**: When vendoring the workflow doc, the system SHALL copy the plugin's shipped `references/workflow-doc.md` asset to `docs/lid/workflow.md`, preserving its generated-file header naming the source plugin version and stating that changes belong upstream or in the instruction file.
- `[x]` **LID-UPDATE-050**: The system SHALL write the instruction file's workflow section in one shape for every project: a capability-conditional pointer that directs a harness without the `linked-intent-dev` skill to read `docs/lid/workflow.md` and, when it is missing and the `## LID` block records no decline, to offer the user once to add it from the release URL of the shipped asset at the project's recorded `- Version:`; the workflow in one line; and the bug-fix line.
- `[x]` **LID-UPDATE-051**: During a version-walk on a project where `docs/lid/workflow.md` is present and unmodified from its stamped version, the system SHALL re-copy the current shipped workflow-doc asset as a mechanical step; a locally-modified doc is excluded from the mechanical batch and routed through reconcile surfacing (LID-UPDATE-052) instead.
- `[x]` **LID-UPDATE-052**: When reconcile-conventions finds a vendored workflow doc whose version stamp or content differs from the shipped asset, the system SHALL surface the difference with a recommended resolution (re-sync; relocate local additions upstream or to the instruction file) and SHALL NOT overwrite a locally-modified doc without confirmation.
- `[x]` **LID-UPDATE-053**: When the user wants deterministic instruction loading for Aider, the system SHALL offer a committed `.aider.conf.yml` carrying a `read: AGENTS.md` entry rather than any Aider-specific instruction file.

## Verification / Show-What-Changed

- `[x]` **LID-UPDATE-027**: After making any file changes (bootstrap, append directives, mode transition, drift reconciliation), the system SHALL read back the modified files and surface a summary to the user naming the files changed and the sections added or modified.
- `[x]` **LID-UPDATE-028**: The system SHALL NOT complete its invocation without either reporting changes made (per LID-UPDATE-027) or explicitly reporting that no changes were needed (per LID-UPDATE-021).
- `[x]` **LID-UPDATE-029**: When convention drift is detected (per LID-UPDATE-005) and the user declines every proposed update, the system SHALL still inform the user of what was detected before exiting, exercising the same inform-and-skip pathway as LID-UPDATE-021.

## Scope Declaration (Scoped mode)

- `[x]` **LID-UPDATE-030**: When the chosen mode is Scoped, the system SHALL prompt the user for the initial scope patterns (paths to include and, optionally, paths to exclude) before writing the `## LID` block with `- Mode: Scoped`.
- `[x]` **LID-UPDATE-031**: When writing a Scoped-mode configuration, the system SHALL append a `## LID Scope` section to the instruction file immediately after the `## LID` block (which carries `- Mode: Scoped`), with bulleted "Paths in scope" and (if any were declared) "Paths explicitly excluded" subsections using gitignore-style glob patterns.
- `[x]` **LID-UPDATE-032**: When the chosen mode is Full, the system SHALL NOT write a `## LID Scope` section to the instruction file. A missing section means "entire project in scope."
- `[x]` **LID-UPDATE-033**: During a mode transition from Full to Scoped, the system SHALL prompt the user for scope patterns and write a new `## LID Scope` section following LID-UPDATE-031.
- `[x]` **LID-UPDATE-034**: During a mode transition from Scoped to Full, the system SHALL remove any existing `## LID Scope` section from the instruction file.

## Version Walk

- `[x]` **LID-UPDATE-036**: When performing a full bootstrap, or appending LID directives to an existing instruction file (LID-UPDATE-003), the system SHALL write a `- Version:` bullet in the `## LID` block set to the installed `linked-intent-dev` plugin version (the `version` field in `plugins/linked-intent-dev/.claude-plugin/plugin.json`).
- `[x]` **LID-UPDATE-037**: On invocation, the system SHALL compare the major.minor of the project's recorded `- Version:` with the major.minor of the installed `linked-intent-dev` plugin version, and WHEN the project's is lower it SHALL perform a version-walk before reconcile-conventions. A difference in the patch number alone SHALL NOT trigger a version-walk.
- `[x]` **LID-UPDATE-054**: WHEN the project's recorded `- Version:` is newer than the installed plugin's version, patch included, the system SHALL tell the user to update their LID plugins and SHALL make no changes; this check SHALL precede every other dispatch, a requested mode change included.
- `[x]` **LID-UPDATE-055**: WHEN the project's `- Version:` is present but does not read as `X.Y.Z`, the system SHALL read what parses — dropping a leading `v`, taking a missing patch as `0` — and version-walk from that version; when nothing parses, it SHALL treat the project as predating versioned conventions (`LID-UPDATE-038`). It SHALL NOT write the installed version into `- Version:` without a walk. A `- Version:` that reads as the installed major.minor but is not written as `X.Y.Z` is convention drift, which reconcile-conventions normalizes (`LID-UPDATE-057`).
- `[x]` **LID-UPDATE-056**: The `update-lid` skill SHALL NOT declare `disable-model-invocation`, so the model may invoke it — as `/map-codebase`'s terminal step does — as well as the user.
- `[x]` **LID-UPDATE-057**: WHEN reconcile-conventions applies an update to the project, the system SHALL set `- Version:` to the installed version; when it applies none, `- Version:` SHALL stay as recorded. Fixing a malformed `## LID` block (LID-UPDATE-004) is not such an update.
- `[x]` **LID-UPDATE-038**: When a project has LID directives but records no `- Version:` (a `## LID` block with no `- Version:` bullet, or no `## LID` block at all), the system SHALL treat the project as predating versioned conventions and version-walk it from the start.
- `[x]` **LID-UPDATE-039**: During a version-walk, the system SHALL read the migration section (`### Migration (v1.3 → v1.4)`) of each minor or major release between the project version and the installed version, in ascending order, from the CHANGELOG at `plugins/linked-intent-dev/CHANGELOG.md`, and reconcile the project against those sections.
- `[x]` **LID-UPDATE-040**: During a version-walk, the system SHALL batch the mechanical migration steps (e.g., backfilling `parent:`/`prefix:` design-doc frontmatter, bumping `docs/arrows/index.yaml` `schema_version`) and apply them only after a single user confirmation.
- `[x]` **LID-UPDATE-041**: During a version-walk, the system SHALL surface each judgment migration step (e.g., formalizing an ad-hoc sub-HLD) individually as a proposed decision and SHALL NOT auto-apply it.
- `[x]` **LID-UPDATE-042**: When a version-walk fully reconciles the project to the installed conventions, the system SHALL refresh the project's `- Version:` bullet to the installed version (once at the end of a multi-release walk).
- `[x]` **LID-UPDATE-043**: When a version-walk does not fully reconcile the project (e.g., the user defers a judgment step), the system SHALL still apply the confirmed mechanical steps, advance `- Version:` to the installed version — a project that has taken the release's defining structural moves is on the new conventions, and residual cleanup markers do not hold the version back — and report every deferred resolution and persisting marker, leaving those markers in place so that reconcile-conventions (LID-UPDATE-005) and later invocations re-surface them until resolved.
- `[x]` **LID-UPDATE-044**: When the system surfaces a transient migration marker — a node folder holding more than its `<node>-design.md` plus optional `<node>-specs.md` pair (an LLD not yet relocated into its own node folder), or a `prefix:` array on a design doc — whether during a version-walk (LID-UPDATE-039) or during reconcile-conventions (LID-UPDATE-005), it SHALL name the node in the project's own terms and recommend a resolution (promote the extra LLD into its own child folder, collapse a multi-prefix node into `<LEAF>-<TYPE>` facets, or split into sibling leaves), applying the resolution only on user approval. The system SHALL neither silently leave the marker nor silently auto-resolve it.
