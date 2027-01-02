---
name: map-codebase
description: "Bootstrap LID in an existing (brownfield) codebase. Deep-reads every file in the declared scope, offers lens-based clustering options, generates skeleton LLDs/HLD/EARS bottom-up, then creates arrow docs and prompts the user to flesh out the skeletons. Token-intensive by design. Use when asked to map a codebase, bootstrap arrows, reverse-engineer the design, or start LID on an existing project."
disable-model-invocation: true
---

# Map Codebase (Brownfield Arrow Bootstrap)

This skill maps an existing codebase into the arrow of intent. It works bottom-up: read all the code in scope first, then propose lens-based clusterings for the user to choose among, then draft docs that describe what actually exists.

Code shows what a system does. It can't show what the system is for, or which of its behaviors anybody meant, and a bug written down as a requirement looks like any other requirement. So ask the user what the project is for, mark what you read out of the code `[inferred]` until they confirm it, and ask about the few readings that matter most while the evidence is fresh.

[brownfield-bootstrap.md](references/brownfield-bootstrap.md) has more detail on each phase.

## Five Critical Rules

These govern every phase. Apply consistently.

1. **Read actual code, don't guess.** Every claim in generated artifacts traces to file/line evidence. Speculation is flagged explicitly rather than presented as fact.
2. **Each STOP is mandatory.** The workflow has multiple stop points. None are optional. Rushing past a stop is how brownfield mapping produces bad LLDs that poison subsequent work.
3. **LLDs describe current reality, not aspirational design.** Output is what the code *is*, not what a greenfield version *would be*. Inferred design decisions, and the specs read out of the code, carry `[inferred]` markers; known technical debt and behavioral quirks go in Open Questions.
4. **Thoroughness and accuracy over speed.** Token budget is real but not dominant; skimming produces mappings that miss behaviors and lock in the wrong segmentation.
5. **Humble but guide.** The agent is not the expert on the user's system; the user is. But don't silently defer — when the user's framing conflicts with the evidence, surface the tension with evidence rather than just going along.

## At invocation

### Check the project's state

Look only at the instruction file (`AGENTS.md`, or `CLAUDE.md` where there is no `AGENTS.md`), the docs, the overlay, the README, and the list of files. Don't open source files yet.

**Settle a missing mode first.** If the instruction file's `## LID` block records no mode, `docs/design.md` holds a `<!-- node: … -->` marker, and there is no `docs/high-level-design.md`, ask whether the project is meant to be in Lite mode, before anything else, and wait: the answer says where the design is. Write it into the block (`- Mode: Lite` on a yes, otherwise the mode they name, or Full), say so, and go on from there. When the mode isn't Lite, the design isn't where that mode keeps it: say so, point them to `/update-lid`, and don't map a second tree beside it.

- **A Lite project** (`- Mode: Lite`). Don't map it, and change nothing. Say that a mapping would build a second design tree beside its one file, `docs/design.md`; that a component gets its section, read out of its code, when a change first touches it; and that `/update-lid` is the way to a full tree now, if they want one.
- **Partial LID docs exist** (HLD or some LLDs, but not complete). Ask the user: treat existing docs as authoritative (draft skeletons only for uncovered segments) or supersede them? Do not silently overwrite.
- **Full LID docs exist but no `docs/arrows/`.** Redirect the user to `/arrow-maintenance` — that command bootstraps the overlay from existing docs without the brownfield sweep. Do not proceed here.
- **No LID docs, no overlay.** Map it, as below. But if what you can see of the project suits Lite, say so in your first message and suggest setting it up with `/update-lid` instead: its whole design would be one file, where a mapping would give it an overlay and a tree of folders that it doesn't need. Lite suits a project with one purpose, one kind of user or a few who want the same thing, and components that need little said about them beyond their rules. The number of files or features isn't the test. Ask the questions below all the same, and go on with the mapping if the user prefers it.

### The first message

**Newcomer tour offer.** Unless the check above sends the person to `/arrow-maintenance`, check whether the memory your harness already placed in your context shows that this person has met LID before: a record of the LID tour, or other memories of them working with LID. If it doesn't, load the `linked-intent-dev` skill, read its `references/tour-offer.md`, and follow it as a setup route. That puts a card in your first turn, above the token-intensity warning and your first question. If the `linked-intent-dev` skill isn't installed, make no offer.

**Token-intensity warning.** Tell the user upfront this is token-intensive by design — reading every file, proposing multiple lenses, drafting skeletons for every segment, multi-step reconciliation. Not a lightweight operation. Give them the choice to reconsider, above all if they expected a quick one-shot map.

Then ask, before you read any of the source files, since the answer sets what the sweep reads:

- **Whole project, or specific parts?**
  - **Whole project** → implies Full LID mode. Scope is the entire project.
  - **Specific parts** → implies Scoped LID mode. Ask the user to name the parts (directories, file lists, or component names). The declared parts are both the sweep scope and the LID scope going forward.

  This one question sets scope *and* mode — the user is not asked a separate "Full or Scoped?" later at terminal verification. Default to Full (whole project) if the user is undecided.
- **Subagent parallelism?** Offer it as an option. Recommended for large codebases; single-agent works for smaller ones.

**Undo.** The user can stop the run at any STOP. If they give it up before Phase 5, delete `docs/arrows/_map-codebase/`, so that nothing is left that looks like an overlay. If they mean to go on later, keep it, since it holds the notes. LID does not ship a dedicated `/unmap-codebase` command; users roll back what was written through the agent harness's rewind or by reverting a git commit.

## Phase 1 — Sweep (Reconnaissance)

Read **every file** in the declared scope. Not a sample. Sampling risks missing behaviors that only surface in edge-case files and locks in segmentation based on incomplete view.

For each file, record a structured summary:

- **Purpose** — what this file appears to do.
- **Exports** — functions, classes, types, endpoints exposed to other parts of the system.
- **Dependencies** — what the file imports or calls, naming the symbols it uses.
- **Data shapes** — structures it produces or consumes.
- **Side effects** — filesystem, network, database, logs, messages sent, global state changed.
- **Role** — how this file fits into the larger system (UI component, API handler, background job, pure utility, etc.).
- **Observations** — anything unusual, deprecated-looking, or flagged by comments.

Output: a flat list of observed behaviors, with the dependencies and the entry points of each, all with file/line references. **No segmentation attempted here.**

**Capacity constraint handling.** If the declared scope exceeds the invocation's capacity (single-agent context window, or the chosen subagent budget), surface the constraint with concrete sizing evidence, warn the user that a sampled sweep produces lower-quality mapping, and recommend narrowing scope or enabling subagent parallelism. The user may override and proceed with sampling anyway. Under override, preserve state across truncation points via per-subagent files (`docs/arrows/_map-codebase/sweep-{N}.md`) or by incrementally writing arrow-doc partial drafts during reconnaissance — never silently discard information the orchestrator cannot hold. A single agent whose sweep is long writes its notes there too.

When subagents ran in parallel, each subagent writes its sweep to its own file; the orchestrator processes them in chunks during Phase 2. The `docs/arrows/_map-codebase/` working area is transient handoff state, not overlay content — remove it at terminal verification.

See [subagent-sweep-prompt.md](references/subagent-sweep-prompt.md) for the prompt template given to sweep workers.

## Phase 2 — Seam Identification: Lens Selection

**Start the message with one question about what the project is for,** above the clusterings. Build it on something the sweep found, where the code shows what happens and not whether that is a good result:

> "An overdue loan gets three reminders, and then nothing else happens. When a tool never comes back, is that a loss the library accepts, or should someone be chasing it?"

Ask only that one. Don't add a general question beside it, such as whom the project is for: a case like this gets the user talking about it. Don't ask it when the project's HLD already says what the project is for. Write the answer, in the user's own words, in `docs/arrows/_map-codebase/purpose.md` at once, because the HLD comes last and a long run can lose the conversation. If the user passes over the question, don't ask it again during the mapping.

Then propose **3–5 fundamentally different clusterings**, each using a distinct *lens*. Not variations on one theme — entirely different mental models.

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

Where parallel subagents disagreed on a segment assignment, pick one tentatively, and flag the conflict prominently here.

**Component quality check.** When reviewing, apply the working definition: a segment should be *an independent system achieving an independent purpose*. Flag proposed segments that match anti-patterns (team boundaries, deployment units, file locations, generic "utils") rather than accepting them silently.

Derive segment and component names from the codebase's existing vocabulary — its module and directory names, its domain terms — rather than imposing LID labels on the project (HLD tenet: *Speak the project's language*).

**STOP. User approves the final clustering before artifact generation begins.**

## Phase 5 — Artifact Generation

The design layer is a recursive tree. A leaf node owns EARS and an arrow doc; an intermediate (sub-HLD) node groups its children and owns neither. Where the chosen granularity produces nested structure — leaf segments gathered under a grouping node — that nesting is the design tree, and every artifact path mirrors it. A flat depth-2 mapping (the common case) has every segment at the root level, so the mirrored path collapses to a single folder name. `{segment-path}` below means the root-to-leaf path; at depth-2 it is just the segment name.

Work one segment at a time. For each approved leaf segment in turn, generate these three artifacts in order, with a **STOP after each one**, and finish all three before starting the next segment's arrow doc:

1. **Per-segment arrow doc** at the tree-mirrored path `docs/arrows/{segment-path}.md` (e.g. `docs/arrows/billing/invoicing.md` for an `invoicing` leaf under a `billing` group; `docs/arrows/auth.md` for a root-level `auth` leaf) — References pointing to actual files, initial `status: MAPPED`. Grouping (sub-HLD) nodes are directories, not arrow docs. See [arrow-doc template](../arrow-maintenance/references/arrow-doc-template.md). **STOP.**
2. **Skeleton LLD** at the tree-mirrored node folder `docs/intent/{segment-path}/{segment-name}-design.md` (node-as-folder; e.g. `docs/intent/billing/invoicing/invoicing-design.md`, or `docs/intent/auth/auth-design.md` at depth-2) — standard LLD template ([lld-templates](../../../linked-intent-dev/skills/linked-intent-dev/references/lld-templates.md)), no separate brownfield template. The content carries the brownfield state:
   - State what the code does plainly, as current reality, each claim traced to the code that shows it: name a file, function, or line in every paragraph, the opening Context too. Leave a body empty only where the sweep found nothing to say, and never fill one with a guess.
   - Record each design decision observed in the code on a Decisions & Alternatives row, with `[inferred]` in its Rationale unless a comment, doc, or commit message states the decision's intent plainly. In most brownfield code, most decisions are inferred.
   - Put observed-but-unexplained behaviors, behaviors that look like mistakes, and technical debt in Open Questions.
   - Put the segment's reliance on other segments in a `## Relies on` section (see *Reliance between segments* below).

   **STOP,** and ask as *At a skeleton LLD's stop* below says.
3. **EARS spec file** beside the segment's design doc at `docs/intent/<segment-path>/{segment-name}-specs.md` — reserved spec-ID prefix that is the segment's root-to-leaf path (path-concatenated: the leaf prefix is the full path from the root, e.g. a `runner` leaf under `prompt-eval` reserves `PEVAL-RUN`). Ask the user for a namespacing parent if the prefix collides with an existing one. Write a spec for every behavior the sweep observed in the segment, stating what the code does and ending with `[inferred]`:

   ```markdown
   - [x] **LOAN-004**: When a loan has been overdue for 21 days, the system SHALL stop sending reminders. [inferred]
   ```

   The status marker says whether the code does it. `[inferred]` says that nobody has confirmed it is wanted.
   - `[x]` — behavior is observed as working in current code.
   - `[ ]` — the code's own evidence (a failing test, a comment, an unfinished branch) shows the behavior is broken or partial, or the user has said it should be otherwise. State what the evidence or the user says is wanted, not what the code does.
   - `[D]` — explicit non-wants (intentional non-features); rare in brownfield.

   Leave `[inferred]` off only what the user has said or confirmed. **STOP,** and say what approving the file means: that it describes the code accurately, not that every behavior in it is wanted. So approval removes no marker (*When the user confirms or rejects something* below).

### At a skeleton LLD's stop

Ask these in one message, numbered in one run, so that "1 and 3 are right" is a full reply:

- **Up to three of the segment's `[inferred]` decisions,** the most consequential first, each with what the code does now and the other reasonable choice: "Reminders stop after 21 days, whether or not the tool is back. Is that what you want, or should they go on until it is?" Ask about the ones with more than one reasonable way to go, where the user would care which, or where a wrong guess would be hard to undo. When you're unsure of either half of that, count it in. Ask about none when none qualify.
- **Every `[inferred]` `## Relies on` entry,** a question for each one, never one question for all of them.

Name in the same message any decision you added to another segment's skeleton.

### When the user confirms or rejects something

- **A decision they confirm** loses its marker and gains their reason. The specs that state it lose their markers too.
- **A decision they reject** is corrected in the design, which says that the code does otherwise. Record the difference as a gap in the segment's specs: a `[ ]` spec that states what they want. Don't change the code.
- **A `## Relies on` entry they confirm** loses its marker. That confirms the reliance, and not the specs about what this segment does with it, which keep theirs. One they reject is deleted, together with any `[inferred]` decision you added to another skeleton only for it.
- **A spec they confirm** loses its marker. When they want to confirm a whole segment, follow the `linked-intent-dev` skill's `references/drawing-out-intent.md` § Confirming a component: accuracy comes before speed there, because the danger is confirming a bug.
- **Everything else keeps its marker,** including what they left unanswered when they approved the LLD or the spec file, or said "all fine" to several questions at once.

A mapping run writes no tests. So when a confirmed spec has no test that cites it, list it in the segment's Open Questions, on a line that starts "Confirmed and not yet tested:" and gives each ID. The first change that reaches it writes the test.

### After every segment

Once every segment has its three artifacts, generate:

4. **`index.yaml` entries** under `arrows:` with the taxonomy placement and the `parent`/`children` tree links chosen during reconciliation. A leaf segment carries `parent` (its grouping node, or null at the root level) and no `children`; each grouping (sub-HLD) node gets its own entry carrying its `children` list and no `detail`, since mapping writes no design doc for it (it gets one when its design doc is written). The `detail` of a leaf points at its tree-mirrored arrow-doc path. At depth-2 every segment sits at the root level with `parent: null` and no children. A segment's `blockedBy` lists the segments its skeleton's `## Relies on` entries point to, confirmed or still `[inferred]`, and its `blocks` lists the segments whose entries point to it. Derive both from those entries alone: a dependency recorded only under Open Questions, or seen only in the imports, adds no edge. Where the entries form a cycle, leave one of its edges out of both lists, name it in the `drift` of the segment it would have blocked, and report the cycle to the user. Follow the schema in [index-schema.md](../arrow-maintenance/references/index-schema.md).
5. **Skeleton HLD**, if no HLD exists, at `docs/high-level-design.md` — standard template ([hld-template](../../../linked-intent-dev/skills/linked-intent-dev/references/hld-template.md)). Write the sections on the problem, the users, and the goals from what the user said the project is for, in their own words, as far as that reaches. Mark every other body `*(not yet specified)*` rather than fill it with placeholder content. If they passed over the question, mark the problem section `*(not yet specified; asked at mapping)*`. **STOP.**

   If an HLD already exists, leave it as it is, with one exception: where it doesn't say what the project is for and the user has told you, add their answer in their own words, and show them the addition.

### Reliance between segments

Where the sweep recorded one segment depending on another (calling its functions, reading its values or formats, following its rules), the relying segment's skeleton LLD declares that reliance under `## Relies on`. Write each entry as the [linked-intent-dev skill](../../../linked-intent-dev/skills/linked-intent-dev/SKILL.md) writes `## Relies on` entries: the owning segment, the heading in its skeleton that states the decision (with its spec IDs, where they exist), and one line on what this segment does with it, pointing to the decision without restating it. The reliance is recorded only in the relying skeleton; the owner's skeleton gets no list of the segments that rely on it.

- **One entry per decision.** However many call sites use a decision, it gets one entry.
- **Inferred until confirmed.** Mark each entry `[inferred]`. The user rules on each one at the skeleton's STOP.
- **Point to a stated decision.** Where the other segment's skeleton does not state the decision an entry relies on, add the decision there under its own heading, marked `[inferred]` unless a comment, doc, or commit message states it plainly, and name that addition at the relying skeleton's STOP. If the other skeleton is not drafted yet, state the decision when you draft it.
- **Pinned or unpinned.** Where the sweep found an existing test in the relying segment that pins the reliance (one that checks this segment against what the other segment's decision produces), name it in the entry; otherwise say the reliance is unpinned. Write no tests at any point in a mapping run, and leave existing test files unchanged.
- **Internals are Open Questions.** A dependency on the other segment's internals (code it keeps to itself, such as a private module, its storage, or its file layout) rather than on anything its design would state is not a `## Relies on` entry. List it under the relying skeleton's Open Questions.

## Phase 6 — Terminal Verification & Flesh-out Prompt

Before completing:

- **Remove `docs/arrows/_map-codebase/`,** which held the run's own notes.

- **Ensure the project's instruction file is configured** (`AGENTS.md`, with `CLAUDE.md` as its alias). Invoke the `/update-lid` behavior (equivalent to running the `update-lid` skill), passing the mode that was determined from the invocation-time scope question. `update-lid` honors caller-provided mode and does not re-prompt. Result: LID directives block present, the `## LID` block's `- Mode:` bullet set to the determined mode, arrow-navigation rows included (since the overlay is now installed), and a `## LID Tooling` section scaffolded if a coherence script is to be declared. `update-lid` runs exactly once per `/map-codebase` invocation — at terminal verification, not during artifact generation.

- **Issue the flesh-out prompt.** Direct the user to move into the `linked-intent-dev` workflow segment by segment, to deepen the first-draft LLDs and to confirm or correct the specs, one by one or a segment at a time. Say:
  - how many decisions and how many specs in each segment are still `[inferred]`;
  - which HLD sections are still open;
  - which segment you would start with, and why: the one where the unconfirmed readings would matter most if they were wrong.

  Without this prompt the user may leave reconstruction incomplete — and partial arrows propagate incoherence into future sessions. **The flesh-out prompt is the terminal step; do not exit without issuing it.**

## Reference files

- [brownfield-bootstrap.md](references/brownfield-bootstrap.md) — full detailed workflow guidance.
- [subagent-sweep-prompt.md](references/subagent-sweep-prompt.md) — prompt template for parallel sweep workers.
- [reconciliation-template.md](references/reconciliation-template.md) — presentation format for Phase 2/3 user reconciliation.
- [skeleton-hld-template.md](references/skeleton-hld-template.md) — pointer to the standard HLD template.
