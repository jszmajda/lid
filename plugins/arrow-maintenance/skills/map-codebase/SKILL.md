---
name: map-codebase
description: "Bootstrap LID in an existing (brownfield) codebase. Deep-reads every file in the declared scope, offers lens-based clustering options, generates skeleton LLDs/HLD/EARS bottom-up, then creates arrow docs and prompts the user to flesh out the skeletons. Token-intensive by design. Use when asked to map a codebase, bootstrap arrows, reverse-engineer the design, or start LID on an existing project."
disable-model-invocation: true
---

# Map Codebase (Brownfield Arrow Bootstrap)

This skill maps an existing codebase into the arrow of intent. It works bottom-up: read all the code in scope first, then propose lens-based clusterings for the user to choose among, then generate skeleton docs that describe what actually exists.

See [brownfield-bootstrap.md](references/brownfield-bootstrap.md) for detailed guidance per phase.

## Five Critical Rules

These govern every phase. Apply consistently.

1. **Read actual code, don't guess.** Every claim in generated artifacts traces to file/line evidence. Speculation is flagged explicitly rather than presented as fact.
2. **Each STOP is mandatory.** The workflow has multiple stop points. None are optional. Rushing past a stop is how brownfield mapping produces bad LLDs that poison subsequent work.
3. **LLDs describe current reality, not aspirational design.** Output is what the code *is*, not what a greenfield version *would be*. Inferred design decisions carry `[inferred]` markers; known technical debt and behavioral quirks go in Open Questions.
4. **Thoroughness over speed.** Token budget is real but not dominant; skimming produces mappings that miss behaviors and lock in the wrong segmentation.
5. **Humble but guide.** The agent is not the expert on the user's system; the user is. But don't silently defer — when the user's framing conflicts with the evidence, surface the tension with evidence rather than just going along.

## At invocation

**Newcomer tour offer.** Unless the state dispatch below sends the person to `/arrow-maintenance`, check whether the memory your harness already placed in your context shows that this person has met LID before: a record of the LID tour, or other memories of them working with LID. If it doesn't, load the `linked-intent-dev` skill, read its `references/tour-offer.md`, and follow it as a setup route. That puts a card in your first turn, above the token-intensity warning and your first question. If the `linked-intent-dev` skill isn't installed, make no offer.

Ask one question first, before reading any of the codebase's source files, since its answer sets what the sweep reads (the state dispatch below needs only the docs and the overlay):

- **Whole project, or specific parts?**
  - **Whole project** → implies Full LID mode. Scope is the entire project.
  - **Specific parts** → implies Scoped LID mode. Ask the user to name the parts (directories, file lists, or component names). The declared parts are both the sweep scope and the LID scope going forward.

This question determines scope *and* mode simultaneously — the user is not asked a separate "Full or Scoped?" later at terminal verification. Default to Full (whole project) if the user is undecided.

Then ask:

- **Subagent parallelism** — offer as an option. Recommended for large codebases; single-agent works for smaller ones.

**Token-intensity warning.** Tell the user upfront this is token-intensive by design — reading every file, proposing multiple lenses, drafting skeletons for every segment, multi-step reconciliation. Not a lightweight operation. Users expecting a quick one-shot map should reconsider.

**Undo.** The workflow's STOPs between phases are the undo mechanism — aborting at any STOP leaves nothing written to disk. Agent harnesses also provide their own session-level rewind. LID does not ship a dedicated `/unmap-codebase` command; users roll back via the agent framework's rewind or by reverting a git commit.

## State dispatch

Inspect the project before starting:

- **Partial LID docs exist** (HLD or some LLDs, but not complete). Ask the user: treat existing docs as authoritative (draft skeletons only for uncovered segments) or supersede them? Do not silently overwrite.
- **Full LID docs exist but no `docs/arrows/`.** Redirect the user to `/arrow-maintenance` — that command bootstraps the overlay from existing docs without the brownfield sweep. Do not proceed here.
- **No LID docs, no overlay.** Standard brownfield flow (below).

## Phase 1 — Sweep (Reconnaissance)

Read **every file** in the declared scope. Not a sample. Sampling risks missing behaviors that only surface in edge-case files and locks in segmentation based on incomplete view.

For each file, record a structured summary:

- **Purpose** — what this file appears to do.
- **Exports** — functions, classes, types, endpoints exposed to other parts of the system.
- **Dependencies** — what the file imports or calls.
- **Data shapes** — structures it produces or consumes.
- **Side effects** — filesystem, network, database, logs.
- **Role** — how this file fits into the larger system (UI component, API handler, background job, pure utility, etc.).
- **Observations** — anything unusual, deprecated-looking, or flagged by comments.

Output: a flat list of observed behaviors with file/line references. **No segmentation attempted here.**

**Capacity constraint handling.** If the declared scope exceeds the invocation's capacity (single-agent context window, or the chosen subagent budget), surface the constraint with concrete sizing evidence, warn the user that a sampled sweep produces lower-quality mapping, and recommend narrowing scope or enabling subagent parallelism. The user may override and proceed with sampling anyway. Under override, preserve state across truncation points via per-subagent files (`docs/arrows/_map-codebase/sweep-{N}.md`) or by incrementally writing arrow-doc partial drafts during reconnaissance — never silently discard information the orchestrator cannot hold.

When subagents ran in parallel, each subagent writes its sweep to its own file; the orchestrator processes them in chunks during Phase 2. The `docs/arrows/_map-codebase/` working area is transient handoff state, not overlay content — remove it at terminal verification.

See [subagent-sweep-prompt.md](references/subagent-sweep-prompt.md) for the prompt template given to sweep workers.

## Phase 2 — Seam Identification: Lens Selection

Propose **3–5 fundamentally different clusterings**, each using a distinct *lens*. Not variations on one theme — entirely different mental models.

**Good lenses to propose:**

- **Data flow** — what data originates where, how it moves between modules.
- **User-facing capability** — clusters organized around things a user can do (sign in, check out, export data).
- **Domain concept** — clusters matching domain language (order, inventory, keeper, entry).
- **Behavioral boundary** — where the system changes state in coordinated ways (authentication flow, payment pipeline).
- **Creative / unconventional** — a lens not already tried, presented as a counterweight.

**Anti-pattern lenses to explicitly avoid:**

- Frontend vs. backend split (deployment-location, not intent).
- Files that deploy together (infrastructure grouping, not intent).
- Team ownership (org chart, not intent).
- Utils / shared / common directory (tooling leftover, not a real concept).

For each proposed clustering, present: name, lens, the clusters it produces, pros, cons, and best-for (what kind of reasoning it supports well).

**STOP. User picks a lens.** Multiple lenses are the primary edge-detection mechanism — the user's *choice* of lens reveals latent intent in a way no single clustering can.

See [reconciliation-template.md](references/reconciliation-template.md) for the presentation format.

## Phase 3 — Seam Identification: Slicing Granularity

Within the chosen lens, propose **2–3 slicing variations**:

- **Coarse** — 3–4 large segments. Fewer LLDs to maintain, less precise tracking.
- **Medium** — 6–8 segments. Balanced.
- **Fine** — 10+ finer-grained segments. More precise tracking at the cost of more docs.

Coarse absorbs more code per LLD; fine gives precise segment-scoped tracking. Pick based on project maturity and the user's appetite for maintenance.

When a fine slicing produces more segments than sit comfortably at one level, propose grouping related leaves under sub-HLD (grouping) nodes — a shallow tree rather than a long flat list. Most projects map flat (depth-2: leaves directly under the root); nesting is offered only when the leaf count makes a grouping level genuinely clarifying. The tree placement chosen here drives the `parent`/`children` links and the mirrored artifact paths in Phase 5.

**STOP. User picks a slicing.**

## Phase 4 — User Reconciliation

Present the final candidate clustering (chosen lens + chosen granularity). User:

- Approves, or
- Modifies individual segment boundaries, or
- Rejects and goes back to lens/slicing selection, or
- Combines or splits proposed segments.

Where parallel subagents disagreed on segment assignments earlier, flag those conflicts prominently here.

**Component quality check.** When reviewing, apply the working definition: a segment should be *an independent system achieving an independent purpose*. Flag proposed segments that match anti-patterns (team boundaries, deployment units, file locations, generic "utils") rather than accepting them silently.

Derive segment and component names from the codebase's existing vocabulary — its module and directory names, its domain terms — rather than imposing LID labels on the project (HLD tenet: *Speak the project's language*).

**STOP. User approves the final clustering before artifact generation begins.**

## Phase 5 — Artifact Generation

The design layer is a recursive tree. A leaf node owns EARS and an arrow doc; an intermediate (sub-HLD) node groups its children and owns neither. Where the chosen granularity produces nested structure — leaf segments gathered under a grouping node — that nesting is the design tree, and every artifact path mirrors it. A flat depth-2 mapping (the common case) has every segment at the root level, so the mirrored path collapses to a single folder name. `{segment-path}` below means the root-to-leaf path; at depth-2 it is just the segment name.

Work one segment at a time. For each approved leaf segment in turn, generate these three artifacts in order, with a **STOP after each one**, and finish all three before starting the next segment's arrow doc:

1. **Per-segment arrow doc** at the tree-mirrored path `docs/arrows/{segment-path}.md` (e.g. `docs/arrows/billing/invoicing.md` for an `invoicing` leaf under a `billing` group; `docs/arrows/auth.md` for a root-level `auth` leaf) — References pointing to actual files, initial `status: MAPPED`. Grouping (sub-HLD) nodes are directories, not arrow docs. See [arrow-doc template](../arrow-maintenance/references/arrow-doc-template.md). **STOP.**
2. **Skeleton LLD** at the tree-mirrored node folder `docs/intent/{segment-path}/{segment-name}-design.md` (node-as-folder; e.g. `docs/intent/billing/invoicing/invoicing-design.md`, or `docs/intent/auth/auth-design.md` at depth-2) — standard LLD template ([lld-templates](../../../linked-intent-dev/skills/linked-intent-dev/references/lld-templates.md)), no separate brownfield template. Content carries brownfield state: state what the code does plainly, as current reality, each claim traced to the code that shows it; record each design decision observed in the code on a Decisions & Alternatives row, marked `[inferred]` when you inferred its rationale rather than found it written down (a decision whose intent a comment, doc, or commit message states plainly needs no marker; in most brownfield code, most decisions are inferred); put observed-but-unexplained behaviors and technical debt in Open Questions; leave a section empty rather than guess. The segment's reliance on other segments goes in a `## Relies on` section (see *Reliance between segments* below). **STOP.** At this stop, ask the user to confirm each `## Relies on` entry, and name any decision you added to another segment's skeleton.
3. **EARS spec file** beside the segment's design doc at `docs/intent/<segment-path>/{segment-name}-specs.md` — reserved spec-ID prefix that is the segment's root-to-leaf path (path-concatenated: the leaf prefix is the full path from the root, e.g. a `runner` leaf under `prompt-eval` reserves `PEVAL-RUN`). Ask the user for a namespacing parent if the prefix collides with an existing one. Initial status semantics:
   - `[x]` — behavior is observed as working in current code.
   - `[ ]` — behavior is specified but broken or partial in current code.
   - `[D]` — explicit non-wants (intentional non-features); rare in brownfield.
   **STOP.**

After all segments are generated:

4. **`index.yaml` entries** under `arrows:` with the taxonomy placement and the `parent`/`children` tree links chosen during reconciliation. A leaf segment carries `parent` (its grouping node, or null at the root level) and no `children`; each grouping (sub-HLD) node gets its own entry carrying its `children` list and no `detail`, since mapping writes no design doc for it (it gets one when its design doc is written). The `detail` of a leaf points at its tree-mirrored arrow-doc path. At depth-2 every segment sits at the root level with `parent: null` and no children. A segment's `blockedBy` lists the segments its skeleton's `## Relies on` entries point to, confirmed or still `[inferred]`, and its `blocks` lists the segments whose entries point to it. Derive both from those entries alone: a dependency recorded only under Open Questions, or seen only in the imports, adds no edge. Where the entries form a cycle, leave one of its edges out of both lists, name it in the `drift` of the segment it would have blocked, and report the cycle to the user. Follow the schema in [index-schema.md](../arrow-maintenance/references/index-schema.md).
5. **Skeleton HLD**, if no HLD exists, at `docs/high-level-design.md` — standard template ([hld-template](../../../linked-intent-dev/skills/linked-intent-dev/references/hld-template.md)), bodies marked `*(not yet specified)*` rather than filled with placeholder content. If an HLD already exists, skip this step — never modify an existing HLD. **STOP.**

### Reliance between segments

Where the sweep recorded one segment depending on another (calling its functions, reading its values or formats, following its rules), the relying segment's skeleton LLD declares that reliance under `## Relies on`. Write each entry as the [linked-intent-dev skill](../../../linked-intent-dev/skills/linked-intent-dev/SKILL.md) writes `## Relies on` entries: the owning segment, the heading in its skeleton that states the decision (with its spec IDs, where they exist), and one line on what this segment does with it, pointing to the decision without restating it. The reliance is recorded only in the relying skeleton; the owner's skeleton gets no list of the segments that rely on it.

- **One entry per decision.** However many call sites use a decision, it gets one entry.
- **Inferred until confirmed.** Mark each entry `[inferred]`. At the skeleton's STOP, ask the user to confirm each entry on its own, never all at once. Remove the marker from an entry the user confirms. Delete an entry the user rejects, together with any `[inferred]` decision you added to another skeleton only for it. Keep the marker on entries the user leaves unanswered.
- **Point to a stated decision.** Where the other segment's skeleton does not state the decision an entry relies on, add the decision there under its own heading, marked `[inferred]` unless a comment, doc, or commit message states it plainly, and name that addition at the relying skeleton's STOP. If the other skeleton is not drafted yet, state the decision when you draft it.
- **Pinned or unpinned.** Where the sweep found an existing test in the relying segment that pins the reliance (one that checks this segment against what the other segment's decision produces), name it in the entry; otherwise say the reliance is unpinned. Write no tests at any point in a mapping run, and leave existing test files unchanged.
- **Internals are Open Questions.** A dependency on the other segment's internals (code it keeps to itself, such as a private module, its storage, or its file layout) rather than on anything its design would state is not a `## Relies on` entry. List it under the relying skeleton's Open Questions.

## Phase 6 — Terminal Verification & Flesh-out Prompt

Before completing:

- **Ensure the project's instruction file is configured** (`AGENTS.md`, with `CLAUDE.md` as its alias). Invoke the `/update-lid` behavior (equivalent to running the `update-lid` skill), passing the mode that was determined from the invocation-time scope question. `update-lid` honors caller-provided mode and does not re-prompt. Result: LID directives block present, the `## LID` block's `- Mode:` bullet set to the determined mode, arrow-navigation rows included (since the overlay is now installed), and a `## LID Tooling` section scaffolded if a coherence script is to be declared. `update-lid` runs exactly once per `/map-codebase` invocation — at terminal verification, not during artifact generation.

- **Issue the flesh-out prompt.** Direct the user to move into the `linked-intent-dev` workflow segment-by-segment to populate the skeleton LLDs and EARS specs. Without this prompt the user may leave reconstruction incomplete — and partial arrows propagate incoherence into future sessions. **The flesh-out prompt is the terminal step; do not exit without issuing it.**

## Reference files

- [brownfield-bootstrap.md](references/brownfield-bootstrap.md) — full detailed workflow guidance.
- [subagent-sweep-prompt.md](references/subagent-sweep-prompt.md) — prompt template for parallel sweep workers.
- [reconciliation-template.md](references/reconciliation-template.md) — presentation format for Phase 2/3 user reconciliation.
- [skeleton-hld-template.md](references/skeleton-hld-template.md) — pointer to the standard HLD template.
