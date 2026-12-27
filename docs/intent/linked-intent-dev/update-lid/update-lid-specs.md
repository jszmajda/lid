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
- `[ ]` **LID-UPDATE-004**: When invoked on a project that has LID directives in the instruction file but no well-formed `## LID` block — none present, or a malformed one (mode merged into the heading as `## LID Mode: …`, a missing `- Mode:` bullet, or stray non-template bullets) — the system SHALL write the canonical block (a bare `## LID` heading with `- Mode:` defaulting to Full except as LID-UPDATE-061 says, and `- Version:` where the project records one), normalizing a malformed block in place rather than appending a second block. When the block already records a `- Version:`, the system SHALL keep that version (read as `LID-UPDATE-055` says) for the version checks to act on, rather than writing the installed version. When the project records no `- Version:`, the fix SHALL NOT write one; the project is walked from the start (`LID-UPDATE-038`) and the walk writes it (`LID-UPDATE-042`, `LID-UPDATE-043`). The system SHALL make this fix without first asking for confirmation, explaining it as LID-UPDATE-060 says, and SHALL report it with its other changes (LID-UPDATE-027).
- `[ ]` **LID-UPDATE-060**: Except where LID-UPDATE-061 has it ask first, before normalizing the `## LID` block, the system SHALL state in its reply what is wrong with the block and what it is changing it to, and SHALL then make the edit in the same turn; where the harness asks the user to approve the edit, that approval SHALL be the user's go-ahead, with no separate request for it in the reply.
- `[ ]` **LID-UPDATE-061**: When the project records no mode, a `docs/design.md` with a LID node marker exists, and `docs/high-level-design.md` doesn't, the system SHALL ask whether the project is meant to be in Lite mode before it writes a `- Mode:` bullet, and SHALL write `Lite` on a yes, and on a no the mode the person gives, or `Full`.
- `[ ]` **LID-UPDATE-005**: When invoked on a fully-configured project with no mode change requested, the system SHALL check for convention drift — design files missing that the project's mode requires (`docs/high-level-design.md` and `docs/intent/`, or in Lite mode `docs/design.md`), outdated instruction-file directive sections (including a malformed `## LID` block per LID-UPDATE-004), a node folder holding a design doc or spec file other than its own `<node>-design.md` and `<node>-specs.md` (an LLD not yet relocated into its own node folder), a design doc whose `prefix:` frontmatter is an array, or in Scoped mode a `## LID Scope` section that is missing or names no paths — detecting the structural-marker categories independently of version lag — and surface each detected difference as a proposed update requiring user confirmation, except a malformed `## LID` block, which is not one of its proposed updates: it is fixed as LID-UPDATE-004 and LID-UPDATE-060 say. When a required design file is missing and the project's design is where another mode keeps it, the system SHALL say so and ask which mode is meant, and SHALL create no design file until the person answers.
- `[ ]` **LID-UPDATE-006**: When invoked with an explicit mode change request, the system SHALL execute the appropriate mode transition (promotion or demotion), except where LID-UPDATE-075 says there is none.
- `[x]` **LID-UPDATE-058**: When invoked on a project with no LID directives, and the memory the harness places in the agent's context does not show that this person has met LID before, the skill SHALL read the `linked-intent-dev` skill's `references/tour-offer.md` and follow its offer in its first turn with the person.
- `[x]` **LID-UPDATE-059**: The skill SHALL NOT make the newcomer tour offer when a calling skill passed the mode, when the workflow's Phase 1 applies its bootstrap branch inline, or on a project that already has LID directives.

## Instruction-File Anchor

- `[x]` **LID-UPDATE-045**: On a fresh bootstrap, the system SHALL create `AGENTS.md` as the canonical instruction file and a repo-root `CLAUDE.md` symlink alias resolving to it; where the environment cannot create symlinks (e.g., Windows without Developer Mode), it SHALL instead create a `CLAUDE.md` whose sole content is a single `@AGENTS.md` import line. The system SHALL NOT branch on host identity when choosing the instruction file.
- `[x]` **LID-UPDATE-046**: When detecting or updating an already-configured project, the system SHALL treat `AGENTS.md` as the instruction file when it is present and otherwise `CLAUDE.md`, and SHALL update the existing file in place — it SHALL NOT migrate a `CLAUDE.md`-centered project to `AGENTS.md`.

## Mode Interaction

- `[x]` **LID-UPDATE-007**: During a full bootstrap, the system SHALL prompt the user for the intended mode before writing the mode marker, **unless** the caller (e.g., `/map-codebase` invoking `update-lid` at terminal verification) has already determined the mode and passed it through — in which case the caller-provided mode is used without re-prompting.
- `[ ]` **LID-UPDATE-008**: When the user does not explicitly specify a mode during bootstrap, the system SHALL select Full LID, unless the person has asked for a single design file or the light version, or has accepted the recommendation in LID-UPDATE-063, either of which SHALL count as choosing Lite.
- `[ ]` **LID-UPDATE-009**: The system SHALL persist the selected mode as a `- Mode: {Full|Lite|Scoped}` bullet in the `## LID` block of the project's instruction file.
- `[ ]` **LID-UPDATE-010**: When the user expresses uncertainty about mode selection during bootstrap, the system SHALL describe the differences between Full, Lite, and Scoped LID before requesting a choice.

## Mode Transitions

- `[x]` **LID-UPDATE-011**: When promoting a project from Scoped to Full LID, the system SHALL migrate arrow artifacts from scope-local locations into the standard Full LID positions — the `docs/intent/` design tree (each node a folder with its `{node}-design.md` and `{node}-specs.md`) and `docs/high-level-design.md`.
- `[x]` **LID-UPDATE-012**: When scoped arrows have overlapping components during promotion, the system SHALL surface overlaps one pair at a time and request user reconciliation before proceeding.
- `[x]` **LID-UPDATE-013**: The system SHALL NOT automatically merge overlapping scoped-arrow content during promotion.
- `[x]` **LID-UPDATE-014**: When demoting from Full to Scoped LID, the system SHALL update the `## LID` block's `- Mode:` bullet without performing file migration.
- `[ ]` **LID-UPDATE-075**: When asked for a transition into Lite, or from Lite to Scoped, in a project that has LID directives or design docs, whether or not it records a mode, the system SHALL say that no path is defined and SHALL change nothing. LID-UPDATE-061 comes first where it applies.

## Lite Mode

### Setting up Lite

- `[ ]` **LID-UPDATE-063**: When setting LID up, the system SHALL propose a mode only after the person has answered or passed over the opening question (LID-UPDATE-062, LID-CORE-008), and SHALL recommend Lite when what they have answered or asked for shows a project of the kind `core` § Lite mode says Lite suits. When they passed over the question and haven't asked for Lite, it SHALL propose Full and say in a sentence how Lite differs. It SHALL NOT recommend Lite or rule it out by the number of features or rules.
- `[ ]` **LID-UPDATE-064**: Before it sets a project up in Lite, the system SHALL tell the person that the phases run without review stops, so they won't be shown the design or the specs before the code is written; that the agent works straight through what they have settled and stops along the way to ask about what they haven't, but can miss a choice they would have caught by reading; where the host offers no subagents, that the agent's checks are of its own work; that they can have the stops by asking; and that the project can move to Full later without losing anything. It SHALL then wait for their reply, also when they asked for Lite themselves. When their first request asked for Lite, it SHALL tell them this in the same message as the opening question (LID-UPDATE-062, LID-CORE-008), or, where no question is asked, in the message that proposes the setup. When they ask for it later, it SHALL tell them in its next message.
- `[ ]` **LID-UPDATE-065**: When setting a project up in Lite, the system SHALL write `- Mode: Lite`, SHALL create `docs/design.md` from the template in the workflow skill's `references/lite-mode.md`, and SHALL create neither `docs/high-level-design.md` nor `docs/intent/`. In the instruction file, the navigation table SHALL name `docs/design.md`, and one line SHALL send an agent without the `linked-intent-dev` skill to the part of the workflow doc that covers Lite.
- `[ ]` **LID-UPDATE-066**: When the project already has a `docs/design.md` without LID node markers, the system SHALL say what is in it and ask whether to build the Lite file from it or keep it under another name, and SHALL NOT overwrite it.
- `[ ]` **LID-UPDATE-067**: When setting up Lite in a project that already has code, the system SHALL start the file with the purpose and any tenets and SHALL name in it the parts of the code it doesn't cover yet, leaving each component's section to the change that first touches the component.

### Moving from Lite to Full

- `[ ]` **LID-UPDATE-068**: When moving a project from Lite to Full, the system SHALL propose the move once, as a whole, SHALL apply it on a single yes, and SHALL move every section in the same run. When the person has already accepted the workflow's offer (LID-CORE-226), the system SHALL NOT ask again whether to move. When the person asked for the move themselves, it SHALL still propose it before applying it.
- `[ ]` **LID-UPDATE-076**: Before moving a project from Lite to Full, the system SHALL ask whether to divide differently any sections that the history of `docs/design.md` shows changing together, SHALL carry out any new division in that file first, as a change of its own, and SHALL suggest committing first when the project has uncommitted work.
- `[ ]` **LID-UPDATE-069**: The move SHALL turn `docs/design.md` into `docs/high-level-design.md`, keeping its purpose and tenets, adding the other standard sections, writing into them only what the project's docs and the conversation already say, and marking the rest "not yet specified".
- `[ ]` **LID-UPDATE-070**: The move SHALL turn each marked section into a node folder: its specs in `docs/intent/{node}/{node}-specs.md`, the rest in `{node}-design.md` beside it, the marker as `parent:` and `prefix:` frontmatter, each citation of another section's spec as a `## Relies on` entry naming the test that pins it or saying it is unpinned (LID-CORE-111), and any existing decision doc about that component alone moved into the node's `decisions/` folder. A decision doc about several components SHALL stay in `docs/decisions/`.
- `[ ]` **LID-UPDATE-071**: The move SHALL NOT change any spec ID, `@spec` annotation, status marker, or `[inferred]` marker.
- `[ ]` **LID-UPDATE-072**: The move SHALL change the `- Mode:` bullet and the navigation table in the same run, and SHALL then check that the project has the same spec IDs as before, each in exactly one spec file, that every `@spec` annotation resolves, and that the project's tests pass as they did before.
- `[ ]` **LID-UPDATE-077**: When a check in LID-UPDATE-072 fails, the system SHALL repair the move or put the files back as they were, and SHALL tell the person what failed and which it did.
- `[ ]` **LID-UPDATE-073**: After the move, the system SHALL tell the person that phases now stop for review unless they would rather not, SHALL handle a wish for no stops as LID-CORE-245 says, and SHALL name the decisions still marked `[inferred]` and the sections still open, and offer to start on what prompted the move. It SHALL NOT make any of that a condition of the move.

## Upkeep Record

- `[ ]` **LID-UPDATE-074**: When a run that set LID up or checked the project for drift completes, including one that found nothing to change, the system SHALL write its date as the `update-lid` date in the `- Upkeep:` bullet, in the form and the way LID-CORE-231 and LID-CORE-239 give, and when the run set LID up SHALL write the same date as the `suggested` date. While the bullet reads `off`, it SHALL write nothing there.

## Directory Structure

- `[ ]` **LID-UPDATE-015**: When performing a full bootstrap in Full or Scoped mode, the system SHALL ensure `docs/`, `docs/intent/`, and `docs/high-level-design.md` exist, creating any that are missing (specs live inside node folders under `docs/intent/`).
- `[ ]` **LID-UPDATE-016**: When creating `docs/high-level-design.md` on bootstrap, the system SHALL populate it from the HLD template, writing in only what the person has said about the project and marking every other section "not yet specified".
- `[ ]` **LID-UPDATE-062**: When setting LID up, the system SHALL ask the workflow's opening question about what the project is for (LID-CORE-207, or in Lite mode LID-CORE-219) before it proposes a mode, unless the person's own words already say what a good result and a bad one would be or `/map-codebase` or the workflow's Phase 1 (LID-CORE-008) called it. It SHALL write the answer into the design file it creates, or, when the person passes over the question, what LID-CORE-241 says.
- `[x]` **LID-UPDATE-017**: The system SHALL NOT create `docs/planning/` during bootstrap or during any subsequent invocation.
- `[x]` **LID-UPDATE-035**: The system SHALL NOT create decision-doc directories (`docs/decisions/` for project-level decisions, `docs/intent/<segment>/decisions/` for segment-level decisions) at bootstrap. Each SHALL be created lazily — only when the first decision doc at that level is written.

## Legacy Artifact Handling

- `[x]` **LID-UPDATE-018**: When invoked as `/update-lid` on a project containing a `docs/planning/` directory, the system SHALL flag the directory as obsolete, describe its contents, and offer to remove it.
- `[x]` **LID-UPDATE-019**: The system SHALL NOT remove `docs/planning/` without explicit user confirmation.

## Idempotency

- `[ ]` **LID-UPDATE-020**: When invoked on a well-configured project with no mode change requested and no convention drift detected, the system SHALL change nothing but the date LID-UPDATE-074 writes.
- `[x]` **LID-UPDATE-021**: When invoked on a well-configured project with no changes needed, the system SHALL still inform the user what was detected (mode, overlay presence, directory status) rather than silently no-op.

## Detection Signals

- `[x]` **LID-UPDATE-022**: The system SHALL detect existing LID setup by searching the instruction file for the literal strings `"linked-intent-dev"` or `"Linked-Intent Development"`. Either match indicates LID directives are present.
- `[ ]` **LID-UPDATE-023**: The system SHALL detect mode by reading the `- Mode: {Full|Lite|Scoped}` bullet in the instruction file's `## LID` block (case-insensitive on the mode name, whitespace tolerated), and SHALL detect the project's conventions version by reading the `- Version: {X.Y.Z}` bullet in the same block.
- `[x]` **LID-UPDATE-024**: The system SHALL detect the arrow-maintenance overlay by the presence of a `docs/arrows/` directory at the project root.

## Arrow-Maintenance Coordination

- `[x]` **LID-UPDATE-025**: When generating or updating the LID directives block in the instruction file, the system SHALL include arrow-navigation rows pointing at `docs/arrows/index.yaml` and per-segment arrow docs if and only if the arrow-maintenance overlay is detected (LID-UPDATE-024).
- `[x]` **LID-UPDATE-026**: The system SHALL re-check arrow-maintenance presence on every invocation, so that installing the overlay after initial setup triggers an instruction-file update on the next `/update-lid` run.

## Memory→Intent Directive

- `[x]` **LID-UPDATE-047**: When generating or updating the LID directives block in the instruction file, the system SHALL include a tool-agnostic memory→intent directive instructing the agent to test, before persisting durable project knowledge to any memory mechanism, whether the knowledge is project intent (would a fresh agent, in any tool, next session, need it to build the system right?) and, if so, to record it in the arrow rather than memory.

## Workflow-Doc Vendoring

- `[x]` **LID-UPDATE-048**: The system SHALL NOT offer to vendor the workflow doc; when the `## LID` block carries a `- Workflow doc: declined` bullet, the system SHALL preserve it on every pass.
- `[x]` **LID-UPDATE-049**: When vendoring the workflow doc, the system SHALL copy the plugin's shipped `references/workflow-doc.md` asset to `docs/lid/workflow.md`, preserving its generated-file header naming the source plugin version and stating that changes belong upstream or in the instruction file.
- `[ ]` **LID-UPDATE-050**: The system SHALL write the instruction file's workflow section in one shape for every project, apart from the line LID-UPDATE-065 adds in Lite mode: a capability-conditional pointer that directs a harness without the `linked-intent-dev` skill to read `docs/lid/workflow.md` and, when it is missing and the `## LID` block records no decline, to offer the user once to add it from the release URL of the shipped asset at the project's recorded `- Version:`; the workflow in one line; and the bug-fix line.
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
- `[ ]` **LID-UPDATE-032**: When the chosen mode is Full or Lite, the system SHALL NOT write a `## LID Scope` section to the instruction file. A missing section means "entire project in scope."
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
- `[x]` **LID-UPDATE-043**: When a version-walk does not fully reconcile the project (e.g., the user defers a judgment step), the system SHALL still apply the confirmed mechanical steps, advance `- Version:` to the installed version — a project that has taken the release's defining structural moves is on the new conventions, and residual cleanup markers do not hold the version back — and report every deferred resolution and persisting marker, leaving those markers in place so that reconcile-conventions (LID-UPDATE-005) and later invocations re-surface them until resolved. When the user turns down the mechanical steps, the system SHALL leave `- Version:` as recorded, so that the next run offers them again.
- `[ ]` **LID-UPDATE-044**: When the system surfaces a transient migration marker — a node folder holding a design doc or spec file other than its own `<node>-design.md` and `<node>-specs.md` (an LLD not yet relocated into its own node folder), or a `prefix:` array on a design doc — whether during a version-walk (LID-UPDATE-039) or during reconcile-conventions (LID-UPDATE-005), it SHALL name the node in the project's own terms and recommend a resolution (promote the extra LLD into its own child folder, collapse a multi-prefix node into `<LEAF>-<TYPE>` facets, or split into sibling leaves), applying the resolution only on user approval. The system SHALL neither silently leave the marker nor silently auto-resolve it.
