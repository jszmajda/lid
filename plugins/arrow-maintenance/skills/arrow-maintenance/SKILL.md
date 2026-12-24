---
name: arrow-maintenance
description: "Navigation and audit overlay for linked-intent development. Use when working with docs/arrows/ — orienting via index.yaml, auditing spec-to-code coherence, detecting reverse orphans and drift, splitting/merging/renaming/re-parenting segments. Dual-mode: ambient guidance when the overlay is present (catch-and-recommend), or explicit /arrow-maintenance command for a directed audit-and-update pass."
---

# Arrow Maintenance

The arrow-maintenance overlay scales linked-intent-dev for projects too large to hold in one context window. It provides a navigation index, systematic audit, and brownfield bootstrap.

This skill operates in **two modes**. Detect which mode applies before acting.

## Two modes

**Ambient mode.** Auto-triggered on arrow-adjacent prompts when `docs/arrows/` exists. Posture is *catch and recommend* — notice relevant work, surface findings, edit only as the surrounding conversation authorizes. File writes happen opportunistically (e.g., updating an arrow doc's coverage table alongside a linked-intent-dev edit on the same segment). Record arrow lifecycle events (split, merge, rename, re-parent, status transitions) rather than erasing them. Do not initiate a systematic audit-and-update pass in ambient mode.

**Command mode.** Invoked explicitly as `/arrow-maintenance`. Posture is *directed action* — the user has asked for the pass. Run an audit-and-update pass: apply unambiguous fixes to the overlay in place, surface the rest for user decision, and finally offer to repair drift the design docs settle as one `linked-intent-dev` change. Does not pause at synthetic phase boundaries — it is a single directed pass.

## When `/arrow-maintenance` is invoked

Inspect the project and dispatch on state:

- **Overlay present (`docs/arrows/` exists)** → run the audit-and-update pass (below).
- **LID docs present (HLD + at least one LLD) but no `docs/arrows/`** → generate the overlay from existing LID docs: populate `index.yaml` with one `arrows:` entry per design-tree node — one leaf entry per leaf LLD (the EARS-owning nodes) and one grouping entry per sub-HLD node — recording the tree's nesting via `parent`/`children` links, status `MAPPED`, `sampled: {today}`, `audited_sha: null`; create one per-segment arrow doc per leaf LLD at its tree-mirrored path (`docs/arrows/<path>/<leaf>.md`), referencing the existing LLD and any known tests/code. Sub-HLD nodes are directories, not arrow docs — their `index.yaml` entry sets `detail` to the sub-HLD's design doc (`../intent/<path>/<name>-design.md`) instead. Do not generate new HLD, LLD, or EARS skeletons (those exist).
- **Neither LID docs nor overlay** → the user typed `/arrow-maintenance` on a project that isn't ready for it. Don't just print a redirect — describe what you found and offer both routes: "I see no LID installation here. If this is a new project, `/linked-intent-dev` sets LID up as part of its first phase — give me a description of what you want to build and I'll start it now. If you're bringing LID to an existing codebase, run `/map-codebase` yourself: it reads every file in scope and is token-intensive, so it only starts when you invoke it." If the user picks `/linked-intent-dev`, proceed into it on their answer without asking them to re-invoke. Never start `/map-codebase` yourself, by any route — including reading its `SKILL.md` and following it.

## Audit-and-update pass (command mode)

Every `/arrow-maintenance` run, in order:

1. **Repair broken overlay state.** Malformed `index.yaml`, missing per-segment docs referenced by the index, stale schema versions — these are this skill's domain, so fix them first.

2. **Run the audit checks** (see `references/audit-checklist.md`):
   - **Reference coherence**: do arrow-doc pointers resolve? Are cited EARS specs present? Are LLD section headings as referenced?
   - **Coverage**: does every implemented (`[x]`) spec have at least one test whose `@spec` annotation cites it?
   - **Staleness**: compare `audited` and `audited_sha` against current state to find segments whose files changed since last audit.
   - **Drift signals**: modified code since `audited_sha`, specs changed without test updates, tests passing but missing `@spec` annotations, `@spec` annotations pointing to missing spec IDs (*reverse orphans*).
   - **Orphan artifacts**: LLDs, specs, or code files not listed in any arrow doc's References section.
   - **Misplaced EARS**: EARS-labeled intent that a `-design.md` *defines* rather than references — requirement lines with status markers (mechanical screen), or marker-less spec-ID-labeled statements introducing normative content in place (judgment pass). Bare spec-ID mentions are navigation; do not flag them. Nor are requirement lines misplaced in a section of `docs/high-level-design.md` marked with a node and prefix: it is that node's spec file.
   - **Reliance**: do the design docs' `## Relies on` entries still resolve and still hold, is each pinned or marked unpinned, and is there reliance between segments that no entry declares or that rests on another node's internals? See *Reliance* below.
   - **Arrow structure**: which pairs of segments does the project's history show changing together? See *Arrow structure* below.

   Exclude the reserved underscore subtrees under `docs/arrows/` from every check — `_experiments/` (owned by `lid-experimental`) and `_map-codebase/` (the brownfield bootstrap's transient sweep files). Neither is audited, cleaned up, or regenerated here.

   When a project-local coherence script is declared under `## LID Tooling` in `CLAUDE.md` (as `Coherence check: {path}`), invoke that script and treat its output as authoritative for the deterministic checks it performs. Languages and paths vary by project — trust the declaration. If the declaration is missing or the declared path does not exist, perform the checks in-prompt. A reference Node implementation is bundled at `references/coherence-check.mjs` that users may copy to their project and declare in CLAUDE.md.

3. **Apply unambiguous fixes to the overlay in place:**
   - Regenerate `## Spec Coverage` tables in affected arrow docs from source scans.
   - Regenerate `## References` sections from source scans (grep for `@spec`, check file paths exist).
   - Regenerate every segment's `blocks` / `blockedBy` from declared reliance (see *Work ordering* below).
   - Update `status` / `next` / `drift` fields in `index.yaml` where the new state is clear.
   - Clean up `unmapped.docs`: assign entries to segments where the assignment is unambiguous; flag the rest for user assignment.
   - Refresh `audited: {today}` and `audited_sha: {current git HEAD}` on each audited segment.

   Like the repairs in step 1, these stay within `docs/arrows/`: the pass edits no design doc, spec, test, or code.

4. **Mark each finding settled or open.** A finding is *settled* when the design docs plainly settle what the artifact should be: a spec, test, or code that differs from intent they state, or a `## Relies on` entry whose decision now lives elsewhere. Settled as well: reliance on a stated decision that no entry declares (the repair writes the entry); an entry with no pin, a pin that copies today's value, or an unpinned note where a test can reach the reliance (the repair writes or rewrites the pin); an entry the node no longer relies on (the repair removes it). It is *open* when they leave it open — design docs that disagree with each other, a spec that says more than its design doc, tests or code doing something no intent covers, a decision that no longer exists, reliance on another node's internals — or when it is unclear whether they settle it. A repair that is hard to undo is open too. Reverse orphans, misplaced EARS, ambiguous segment assignments, orphan artifacts, and candidate lifecycle events are open by nature. The overlay fixes in step 3 are neither: they are resolved in place.

5. **Surface the open findings for user decision:**
   - Reverse orphans — ask whether to create the missing spec, delete the annotation, or treat as an alias of an existing spec. Do not auto-resolve.
   - Misplaced EARS — requirement content defined in a `-design.md`; suggest extracting to the sibling `{node}-specs.md` and leaving a reference behind. Definition versus reference is a judgment; do not auto-move.
   - Ambiguous segment assignments for `unmapped.docs` entries.
   - Candidate lifecycle events (splits, merges) detected from drift signals.
   - Reliance on another node's internals — the owner states it as a decision, or the dependent stops depending on it; the user chooses.
   - Edges no declared reliance implies, one question per edge, and reliance cycles (see *Work ordering*).
   - Arrow-structure recommendations, each for the user to accept or decline.
   - Any other finding where the right fix depends on intent.

6. **Produce a structured report:** list every finding with its location (segment, file, line where applicable), grouped as resolved in place, settled (carried by the change offered next), or open (for the user's decision). Name each check that found nothing, so the user sees what was looked at.

7. **Offer one change for the settled findings, last.** Offer to carry the repair of every settled finding, together with any declaration the user confirms for an undeclared edge (see *Work ordering*), straight away as one change through the `linked-intent-dev` workflow with its phase stops, and proceed into it on the user's yes. Make the offer only when it has something to carry: a settled finding, or a declaration the user confirms for an undeclared edge. Do not repair settled findings within the audit pass, and do not leave them as a list for the user to fix later.

## Reliance

A design doc declares the decisions it relies on from other nodes in a `## Relies on` section, in the format the `linked-intent-dev` workflow defines: each entry names the owning node, points to the decision by its heading in the owner's design doc plus the IDs of the specs that carry it out (the owner's, or for a grouping node its descendants'), says what the node does with it, and names the test that pins it or says it is unpinned. A rule an ancestor states for some of its descendants reaches them through the tree, and the ancestor's own entry declares the rule's reliance on whoever owns its content. The audit checks each entry, the HLD's and sub-HLDs' included:

- **Pointer.** The heading exists in the owner's design doc, and every spec ID the entry names exists. When a pointer no longer resolves, look for where the decision went. If it now lives elsewhere, the finding is settled: the repair points the entry there, or moves it to the node's References when the decision now reaches the node from an ancestor. If it no longer exists anywhere, the finding is open.
- **Still relied on.** Report an entry whose node no longer relies on the decision.
- **Pin.** Where the project has tests, an entry whose reliance shapes behaviour names a test in the relying node's segment that still exists and still pins the reliance, or, where no test can reach it (prose shaped by another node's intent, an external owner with no test double), says it is unpinned. A test pins a reliance when a change to the decision that the node does not absorb would make it fail: it drives the owner through what the owner states and checks that the node still agrees, rather than asserting the node's own copy of today's value. Reliance on another node's test helpers is pinned by the tests that call them. Report each entry that does neither, including one that says it is unpinned where a test could reach the reliance. For a rule an ancestor states whose content another node owns, check that each node the rule binds whose behaviour depends on that content has a test that pins that content and names the rule, and report each that has none; the stating node's own entry says it is unpinned there, since that node has no tests, and an entry that says so is not a finding.
- **Undeclared reliance.** Search the code and docs between segments for reliance no entry declares — anything in a node that computes with, calls, reads, shows, or conforms to what another node decides — and for reliance on something the owner's design doc and specs do not state (its internal functions, private storage, or file layout). Reliance a node inherits through an ancestor's rule is declared there. Report one finding per relying node and decision, however many call sites or files it spans.

An entry still marked `[inferred]` (as `/map-codebase` leaves entries the user has not confirmed) counts for work ordering and is checked like any other.

## Work ordering

`blocks` and `blockedBy` order work by reliance: a segment's work waits on the work of the segments whose decisions it relies on.

- **Derived.** A segment's `blockedBy` lists the other segments it relies on: those its design doc's `## Relies on` entries point to, and those an ancestor's entry points to for a rule that binds the segment. `blocks` is the inverse. Ancestors and owners outside the repository never appear. Every audit, incremental or not, regenerates both lists from every design doc's `## Relies on`, and they are never edited any other way.
- **Decisions of a grouping node.** A grouping node owns no specs, so an entry relying on one of its decisions gets its edges from the segments whose specs the entry cites as carrying the decision out, never from the grouping node itself. An entry that cites none adds no edge and is a finding: settled when a descendant's spec already carries the decision out (the repair adds its ID to the entry), open when none does (the decision is unrealized; name it in the relying segment's `drift`).
- **Finished work keeps its edge.** An edge stays when the work it orders is done, and goes only when the reliance does.
- **An edge no declared reliance implies.** Keep it until the user answers, and ask, one question per edge, whether it is reliance the design docs should declare, saying what the search found behind it. If yes, the edge stays and the declaration, in the relying node's design doc, joins the change offered for the settled findings; the audit does not write it. If no, drop the edge.
- **Cycles.** When declared reliance forms a cycle, leave one of its edges out of both lists (the relying segment's `blockedBy` and the owner's `blocks`) so its segments can still become ready, name the left-out edge in the `drift` of the segment it would have blocked, and report the cycle for the user to resolve, usually by moving a decision to the node that should own it. Do not break the cycle by editing a `## Relies on` entry.
- **Ready for active work.** A segment is ready when its status is not `OK`, `OBSOLETE`, or `MERGED`, it has no `children`, and every segment in its `blockedBy` is `OK` or `AUDITED`.

## Arrow structure

The audit replays the project's history for pairs of segments that keep changing together, using the `linked-intent-dev` workflow's co-change signal:

- **Changes.** A change is a merged pull request where the project merges through them, otherwise a commit. It touches a segment when it alters the segment's design doc or spec file, or a file carrying one of its `@spec` annotations; an edit that only declares reliance does not count. A change touching two or three segments counts for each pair among them; one touching four or more is left out, as if it were not a change.
- **The signal.** A pair meets it when at least three of the five most recent changes touching either segment touched both. Judge each pair on those five changes only, never on an earlier stretch of its history. Skip a pair when fewer than five changes have touched its segments since either segment's boundary last moved, and skip the replay when the project has no version control. A dependency between segments is no evidence on its own.
- **Recommendations.** For each pair that meets the signal, recommend a structural improvement — move a boundary, merge or split segments, or move a decision to the node that should own it — with the changes as evidence and the cost of the move (the spec IDs and annotations rewritten), for the user to accept or decline. Where the pair changes together for a reason its boundary should keep (a feature and its settings screen, say), recommend keeping the boundary and give that reason. An accepted move walks the arrow through `linked-intent-dev` like any change, handing its lifecycle events to this skill.

The replay finds a pair that a change deferred to a maintenance run for as long as the pair still meets the signal; no record of the deferral is kept.

## Incremental audit

When `audited_sha` is populated and git history is available, run the audit in incremental mode — inspect only segments whose files changed since `audited_sha`. The reliance check also covers every `## Relies on` entry that points into a changed segment, whichever segment holds it, and the search for undeclared reliance covers every use of a changed segment from elsewhere. This is a large performance win on big projects. When `audited_sha` is null (never audited) or git history is unavailable, audit every segment.

## Ambient mode behavior

When the skill is consulted ambiently (not via `/arrow-maintenance`), bias the agent's work on arrow-adjacent tasks:

- **Start from `index.yaml`.** Load it first, before any per-segment doc. Query for segments ready for active work (see *Work ordering*).
- **Load detail on demand.** Only load the per-segment arrow doc once a specific segment is implied. Follow its `## References` into LLDs, spec files, tests, or code as needed.
- **Surface drift rather than silently repair.** When you notice a reference mismatch, reverse orphan, stale segment, or reliance finding during other work, mention it, marked settled or open. When a `linked-intent-dev` change is in progress, that change repairs what the design docs settle and shows it at its phase stops, as the core workflow does; otherwise let the user or `linked-intent-dev` drive the fix.
- **Participate in writes the conversation is already doing.** When `linked-intent-dev` is editing a segment, update that segment's arrow doc and `index.yaml` entry in the same cascade, and regenerate `blocks` / `blockedBy` when the change edits a `## Relies on` section — this is opportunistic, not initiated by you.

## Authoritative sources

When information appears in multiple places, this is the authority rule:

- **Segment state fields** (`status`, `sampled`, `audited`, `audited_sha`, `next`, `drift`, `merged_into`) live authoritatively in `index.yaml`.
- **Reliance between nodes** lives in the design docs' `## Relies on` sections. The `blocks` / `blockedBy` work ordering in `index.yaml` is derived from them; never hand-edit it.
- **Per-segment arrow doc's References and Spec Coverage** are *derived views* — regenerated from source scans during audit. Do not hand-edit them to contradict source.
- **The `index.yaml` schema** is the one `references/index-schema.md` gives.
- **Inside LID's own repository** (the LID-on-LID inversion), skill files carry no `@spec`. Each spec file's header names its implementing artifacts, and a skill's tests are its eval assertions, which cite specs by `spec_ids` (`docs/intent/project-structure/project-structure-design.md` § Spec-file headers, § Eval suites). There, read references from those headers and coverage from those assertions. This applies only inside the LID repo.
- **`@spec` placement rule** (entry point of behavior's implementation graph) is defined in the `linked-intent-dev` skill.

## Arrow doc format

An arrow segment is the territory owned by one **leaf** LLD — the node that owns EARS specs — and its boundary is that leaf's prefix in the path-concatenated EARS IDs (e.g., `grep BILLING-INV` gathers the segment). Each leaf segment has one markdown file under `docs/arrows/` at the path mirroring its design doc under `docs/intent/` (e.g., `docs/arrows/billing/invoicing.md` mirrors `docs/intent/billing/invoicing/invoicing-design.md`); at depth-2 this is a flat set of `{segment-name}.md` files. Sub-HLD (grouping) nodes own no EARS and no segment — they are directories, not arrow docs. See `references/arrow-doc-template.md` for the template. The arrow doc is an *orientation page*, not a design doc — pointers + coverage table, no duplicated design content.

## Status enum

| Status | Meaning |
|---|---|
| UNMAPPED | Not yet explored |
| MAPPED | Structure known, specs not verified against code |
| AUDITED | Specs verified — implementation status understood |
| OK | Fully coherent — all specs implemented |
| PARTIAL | Some specs missing or partial |
| BROKEN | Code and docs have diverged significantly |
| STALE | Docs exist but outdated |
| OBSOLETE | Superseded, kept for historical reference |
| MERGED | Combined into another arrow (use `merged_into` field) |

Normal progression: `UNMAPPED → MAPPED → AUDITED → OK`.

## Lifecycle events

Segments evolve. Five first-class events. This skill is the owner that executes them on an existing overlay; `linked-intent-dev` recognizes one mid-change and hands off here.

- **Split**: one segment → two. Create the new segment's arrow doc, move relevant references, update both docs to reference each other, record in `index.yaml`. If detected mid-change, ask whether to split now or defer — deferring is preferred. Split at clean breaks, not mid-edit.
- **Merge**: two segments → one. Pick primary, move references, mark secondary as `MERGED` with `merged_into: {primary-name}`. Tombstone or delete the secondary's arrow doc.
- **Rename**: a leaf segment's name changes (e.g., `auth` → `identity`). Because that name is the leaf prefix of the segment's path-concatenated EARS IDs, the rename rewrites every spec ID under it (`AUTH-UI-001` → `IDENTITY-UI-001`) across the spec files **and** every `@spec` annotation in code and tests that cites those IDs. In the same pass, walk *all* other cross-references: the arrow-doc filename, the `index.yaml` entry key, `parent`/`children` links, `merged_into`, `taxonomy` membership, every other arrow doc's References section, and the `## Relies on` entries and citing spec lines that name the segment or its IDs (below). Rename is not rename-and-hope — spec files, docs, `index.yaml`, and code annotations land together or not at all.
- **Re-parent**: a subtree moves to a new parent in the design tree (e.g., the `runner` leaf moves from under `prompt-eval` to under `orchestration`). Because an EARS ID *is* the root-to-leaf path, re-parenting rewrites the path-concatenated IDs of every spec in the moved subtree (`PEVAL-RUN-014` → `ORCH-RUN-014`) and every `@spec` annotation citing them across code, tests, and docs, plus the `parent`/`children` links in `index.yaml` for the moved node and both the old and new parents. Like rename, this happens atomically in one session.
- **Status transition**: `UNMAPPED → MAPPED → AUDITED → OK` with detours as needed. Timestamps (`sampled`, `audited`, `audited_sha`) record when each transition happened.

Split, merge, rename, and re-parent each walk every cross-reference to the segments they change — `parent`/`children` links, `merged_into`, `taxonomy` membership, and other arrow docs' References sections — and update it in the same pass. Each also moves or renames decisions other nodes rely on. In the same pass, rewrite the owning node's name, the heading, and the spec IDs in every `## Relies on` entry and every spec line that cites them, across the design docs and spec files, so each points to where its decision now lives. Then regenerate `blocks` / `blockedBy` from the entries (see *Work ordering*); do not edit the lists directly.

Rename and re-parent are the **tooled, atomic restructuring operation** this plugin owns: path-concatenated EARS IDs are stable under ordinary growth and change *only* under a deliberate rename or re-parent. A partial application — IDs rewritten in the spec file but not in code — is exactly the cross-reference rot the atomicity requirement exists to prevent.

## Coordination with linked-intent-dev

| Concern | Owner |
|---|---|
| Per-change HLD/LLD/EARS/test/code work | linked-intent-dev |
| Cascade at change time | linked-intent-dev |
| Arrow doc + `index.yaml` updates *during* a change | linked-intent-dev (has segment in context) |
| `unmapped.docs` cleanup | arrow-maintenance during audit; linked-intent-dev when it notices an unmapped doc it can assign in passing |
| Systematic audit across segments | arrow-maintenance |
| Drift detection between sessions | arrow-maintenance |
| Brownfield mapping | arrow-maintenance (`/map-codebase`) |
| Overlay bootstrap on existing LID projects | arrow-maintenance (`/arrow-maintenance` command mode) |
| Lifecycle events (split, merge, rename, re-parent, status) | Either skill; arrow-maintenance has richer guidance for multi-segment events and owns the atomic rename/re-parent operation that rewrites path-concatenated EARS IDs and their `@spec` annotations across docs and code |

## No prescribed audit cadence

The skill does not prescribe "run audit every N commits" or "run weekly." Surface staleness signals when consulted; let the user choose the rhythm.

## Reference files

- `references/index-schema.md` — full `index.yaml` schema.
- `references/arrow-doc-template.md` — per-segment arrow doc template.
- `references/audit-checklist.md` — the audit checks in actionable form.
- `references/coherence-check.mjs` — reference Node implementation of deterministic checks. Optional; any equivalent in any language works.
- `references/README-template.md` — template for the `docs/arrows/README.md` that projects install alongside their overlay.
