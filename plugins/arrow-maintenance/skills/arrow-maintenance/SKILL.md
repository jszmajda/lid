---
name: arrow-maintenance
description: "Navigation and audit overlay for linked-intent development. Use when working with docs/arrows/ — orienting via index.yaml, auditing spec-to-code coherence, detecting reverse orphans and drift, splitting/merging/renaming/re-parenting segments. Dual-mode: ambient guidance when the overlay is present (catch-and-recommend), or explicit /arrow-maintenance command for a directed audit-and-update pass."
---

# Arrow Maintenance

The arrow-maintenance overlay maps a project's arrows under `docs/arrows/`, for projects too large to hold in one context window. This skill keeps the map, and audits the project against it.

## Two modes

**Ambient mode.** You're working on something arrow-related and `docs/arrows/` exists. *Catch and recommend*: mention what you notice, and edit only as the conversation authorizes, such as a segment's arrow doc alongside a `linked-intent-dev` change to that segment. Record lifecycle events rather than erasing them. Don't start an audit.

**Command mode.** The user ran `/arrow-maintenance`. Fix what's unambiguous in the overlay, bring the rest to the user, and last, offer to repair the drift the design docs settle as one `linked-intent-dev` change. It's a single pass: ask what you need to ask in the report at its end, rather than stopping between steps.

## When `/arrow-maintenance` is invoked

**Settle a missing mode first.** The project's mode is the `- Mode:` bullet in the `## LID` block of its instruction file (`AGENTS.md`, or `CLAUDE.md` where there is no `AGENTS.md`). If no mode is recorded there, `docs/design.md` holds a `<!-- node: … -->` marker, and there is no `docs/high-level-design.md`, ask whether the project is meant to be in Lite mode, and wait: the answer says where the design is. Write it into the block (Lite on a yes, otherwise the mode they name, or Full), say so, and go on from there. When the mode isn't Lite, the design isn't where that mode keeps it: say so, point them to `/update-lid`, and stop.

Then go by what the project has:

- **Lite mode** → audit it without an overlay, as *Auditing a Lite project* below says.
- **`docs/arrows/`** → run the audit-and-update pass below.
- **LID docs (an HLD and at least one LLD) but no `docs/arrows/`** → create the overlay from them:
  - `index.yaml` gets one `arrows:` entry for each leaf LLD and each sub-HLD, nested through `parent`/`children`, each with status `MAPPED`, `sampled: {today}`, and `audited_sha: null`.
  - Each leaf LLD gets an arrow doc at the path that mirrors it (`docs/arrows/<path>/<leaf>.md`), pointing to the LLD and any known tests and code. A sub-HLD gets none: its entry's `detail` is its design doc (`../intent/<path>/<name>-design.md`).
  - Write no HLD, LLD, or EARS. Those exist.
- **No LID docs** (a Lite project's `docs/design.md` counts as LID docs) → don't run the audit. Say what you found, and offer both routes: "I see no LID installation here. If this is a new project, `/linked-intent-dev` sets LID up as part of its first phase — give me a description of what you want to build and I'll start it now. If you're bringing LID to an existing codebase, run `/map-codebase` yourself: it reads every file in scope and is token-intensive, so it only starts when you invoke it." If they pick `/linked-intent-dev`, go into it on their answer, without asking them to invoke it. Never start `/map-codebase` yourself, by any route, including reading its `SKILL.md` and following it.

## Audit-and-update pass (command mode)

Every `/arrow-maintenance` run, in order:

1. **Repair broken overlay state:** a malformed `index.yaml`, arrow docs the index names that don't exist, an old schema version.

2. **Run the audit checks.** `references/audit-checklist.md` says how to make each one and how to word its findings:
   - **Reference coherence**: do the arrow docs' pointers to files, headings, and specs resolve?
   - **Coverage**: does every implemented (`[x]`) spec have a test whose `@spec` annotation cites it? List two kinds of untested spec apart from the others: those marked `[inferred]`, and those a design's Open Questions list as confirmed and not yet tested.
   - **Staleness**: which segments' files changed since their last audit (`audited`, `audited_sha`)?
   - **Drift signals**: code, tests, or specs that differ from the design docs, code modified since `audited_sha`, specs changed without their tests, passing tests with no `@spec`, and `@spec` annotations that name a spec that doesn't exist (*reverse orphans*).
   - **Orphan artifacts**: LLDs, specs, or code files in no arrow doc's References.
   - **Misplaced EARS**: requirements that a `-design.md` *defines* rather than references. A bare mention of a spec ID is navigation, so don't flag it.
   - **Reliance**: see *Reliance* below.
   - **Arrow structure**: see *Arrow structure* below.

   Leave `docs/arrows/_experiments/` (owned by `lid-experimental`) and `docs/arrows/_map-codebase/` (`/map-codebase`'s working files) out of every check, and don't clean up or regenerate anything there.

   When the instruction file declares a coherence script under `## LID Tooling` (as `Coherence check: {path}`), run it, take its output as authoritative for the deterministic checks it performs, and do the rest yourself. With no declaration, or no file at that path, do every check yourself. A script is never required. `references/coherence-check.mjs` is one in Node, which also reads Lite's one file, for users to copy and declare.

3. **Apply unambiguous fixes to the overlay in place:**
   - First `index.yaml`, the source of truth for segment state:
     - Update `status` / `next` / `drift` where the new state is clear.
     - Regenerate every segment's `blocks` / `blockedBy` (see *Work ordering* below).
     - Assign the entries in `unmapped.docs` to segments where that's unambiguous. Leave the rest in the list, and flag them for the user.
     - Set `audited: {today}` and `audited_sha: {current git HEAD}` on each audited segment.
   - Then the affected arrow docs' `## Spec Coverage` and `## References`, from `index.yaml` and a fresh scan of the source (search for `@spec`, check that paths exist), never from what they say already. In References, keep a listed file that still exists and carries no `@spec`, as in a segment `/map-codebase` drafted.

   Steps 1 and 3 stay within `docs/arrows/`: the audit edits no design doc, spec, test, or code. The one thing it writes elsewhere is its own date (step 6).

4. **Mark each finding settled or open.** What step 3 fixed is neither.

   A finding is *settled* when the design docs plainly settle what the artifact should be:
   - a spec, test, or code that differs from intent they state;
   - an implemented spec that no test cites, where a test could reach it (the two kinds that coverage lists apart are neither settled nor open, apart from the case `audit-checklist.md` § Coverage names);
   - a `## Relies on` entry whose decision now lives elsewhere (the repair re-points it), or that the node no longer relies on (the repair removes it);
   - an entry with no pin, a named test that's gone or doesn't pin it (one that copies today's value, say), or an unpinned note where a test can reach the reliance, and a node bound by an ancestor's rule with no test that pins it (the repair writes or rewrites the pin);
   - reliance on a stated decision that no entry declares (the repair writes the entry).

   It is *open* when they leave it open, or when it is unclear whether they settle it:
   - design docs that disagree with each other, a move between modes left part-way, a spec that says more than its design doc, scoped arrows that overlap, or tests or code doing something the user would care about that no intent covers;
   - code, a test, or a spec that differs from a decision or spec marked `[inferred]`: nobody has confirmed that reading, so ask which is right, and don't offer to repair toward it;
   - code that differs from an unmarked decision, where a commit message, a comment, or a changed test shows that somebody chose what it does after the decision was written;
   - a decision that no longer exists, or reliance on another node's internals;
   - a repair that is hard to undo;
   - reverse orphans, misplaced EARS, ambiguous segment assignments, orphan artifacts, and candidate splits, merges, renames, and re-parents, always.

5. **Bring the open findings to the user,** and resolve none of them yourself. What to ask or suggest for some of them:
   - Reverse orphans: create the missing spec, delete the annotation, or treat it as an alias of an existing spec?
   - Misplaced EARS: suggest moving the requirement to the sibling `{node}-specs.md` and leaving a reference behind.
   - Reliance on another node's internals: the owner states it as a decision, or the dependent stops depending on it.
   - Orphan artifacts and unassigned docs: suggest the segment each seems to belong to, or a new segment for a leaf LLD that has none.
   - Edges no declared reliance implies, one question per edge, and reliance cycles (see *Work ordering*).
   - Candidate splits and merges that the drift signals suggest (one segment's code covering two separate concerns, say), and arrow-structure recommendations: each to accept or decline.

6. **Record the run,** also when it found nothing. Write today's date as the `arrow-maintenance` date in the `- Upkeep:` bullet of the project's `## LID` block, and leave the other dates as they are:

   ```markdown
   - Upkeep: update-lid 2026-12-01, lid-coach never, arrow-maintenance 2026-12-28, suggested 2026-12-01
   ```

   Where the block has no such bullet, add it, with `never` for every date nobody has recorded. Say in your reply what you are about to write, and don't ask first. Change only that bullet, and leave any uncommitted edits in the file as they are. If the bullet itself has some, leave it and say so. Write nothing where the project has no `## LID` block or the bullet reads `off`.

7. **Report.** List every finding with its location (segment, file, line where applicable), grouped as resolved in place, settled (carried by the change offered next), or open (for the user's decision). Name each check that found nothing, so the user sees what was looked at. For each segment audited, say how many of its decisions and how many of its specs are still marked `[inferred]`, zeros included, since later work is being built on them.

8. **Offer one change for the settled findings, last.** Offer to carry the repair of every settled finding, together with any declaration the user confirms for an undeclared edge (see *Work ordering*), straight away as one change through the `linked-intent-dev` workflow, with the phase stops that workflow has in this project, and go into it on the user's yes. Name those stops in the offer. Make the offer only when it has one of these to carry. Do not repair settled findings within the audit pass, and do not leave them as a list for the user to fix later.

## Auditing a Lite project

A Lite project's whole design is one file, `docs/design.md`, which needs no map. Create no `docs/arrows/` and write no arrow docs. Run the pass above over every section of the file, with these differences:

- **A marked section is its component's design doc and spec file in one.** The marker, such as `<!-- node: loans, prefix: LOAN -->`, sits under the section's heading. Every check that reads design docs or spec files reads the section as both, so a requirement line there is where it belongs. One that sits outside every marked section is misplaced; suggest moving it into its component's section.
- **Code whose component has no section yet** isn't a finding where the file says it doesn't cover that part.
- **What changed since the last audit** is what changed since the `arrow-maintenance` date in the `- Upkeep:` bullet. When there's no date, leave out the check that needs one.
- **Leave out whatever reads the overlay:** steps 1 and 3, arrow-doc pointers, staleness and changes since `audited_sha`, orphan artifacts, and work ordering. Leave out *Arrow structure* too: moving a boundary inside one file costs almost nothing. One line in the report says that these don't apply in Lite.
- **A spec ID cited from another section declares that reliance,** so don't look for `## Relies on` entries, and where reliance is undeclared, the repair cites the ID. Check that the ID exists and that the citing section still relies on it. Look for the pin among the citing section's tests, or for "(unpinned)" after the citation where no test can reach it.
- **The date in step 6 is the only thing you write.**

## Reliance

A design doc declares the decisions it relies on from other nodes in a `## Relies on` section, in the format the `linked-intent-dev` workflow defines. Each entry names the owning node, points to the decision by its heading in the owner's design doc and the IDs of the specs that carry it out (the owner's, or for a grouping node its descendants'), says what the node does with it, and names the test that pins it or says it is unpinned. A rule an ancestor states for some of its descendants reaches them through the tree, and the ancestor's own entry declares the rule's reliance on whoever owns its content.

Check every entry, in the HLD and sub-HLDs too, and those still marked `[inferred]`:

- **Pointer.** The heading exists in the owner's design doc, and so does every spec ID the entry names. When one no longer resolves, look for where the decision went: a renamed or moved heading, a renumbered spec, another node, an ancestor. If it lives elsewhere now, the finding is settled: the repair points the entry there, or moves it to the node's References when the decision now reaches the node from an ancestor. If it's gone, the finding is open.
- **Still relied on.** Something in the node (its design, specs, tests, or code) still uses the decision. Report an entry whose node no longer does.
- **Pin.** Where the project has tests, an entry whose reliance shapes behaviour names a test in the relying node's segment that still exists and still pins the reliance, or, where no test can reach it (prose shaped by another node's intent, an external owner with no test double), says it is unpinned. Report each entry that does neither, including one that says it is unpinned where a test could reach it.
  - A test pins a reliance when it carries a `@spec` annotation for the relying node's own spec and would fail on a change to the decision that the node doesn't absorb, wherever the node uses it: it drives the owner through what the owner states and checks that the node still agrees, rather than asserting the node's own copy of today's value. Reliance on another node's test helpers is pinned by the tests that call them.
  - For a rule an ancestor states whose content another node owns, check that each node the rule binds whose behaviour depends on that content has a test that pins it and names the rule, and report each that has none. The stating node's own entry says it is unpinned there, since that node has no tests, and that isn't a finding.
- **Undeclared reliance.** Search the code and docs between segments for anything in a node that computes with, calls, reads, shows, or conforms to what another node decides, with no entry declaring it, and for reliance on what the owner's design doc and specs don't state (its internal functions, private storage, or file layout). Reliance a node inherits through an ancestor's rule is declared there. Report one finding per relying node and decision, however many places it shows up in.

## Work ordering

`blocks` and `blockedBy` order work by reliance: a segment's work waits on the work of the segments whose decisions it relies on.

- **Derived.** A segment's `blockedBy` lists the other segments its design doc's `## Relies on` entries point to, and those an ancestor's entry points to for a rule that binds the segment. Entries still marked `[inferred]` count like any other. `blocks` is the inverse. Ancestors and owners outside the repository never appear. Every audit, incremental or not, regenerates both lists from every design doc's `## Relies on`. Never edit them by hand.
- **Decisions of a grouping node.** A grouping node owns no specs, so an entry relying on one of its decisions gets its edges from the segments whose specs the entry cites as carrying the decision out, never from the grouping node itself. An entry that cites none adds no edge and is a finding: settled when a descendant's spec already carries the decision out (the repair adds its ID to the entry), open when none does (the decision is unrealized; name it in the relying segment's `drift`).
- **Finished work keeps its edge.** An edge goes only when the reliance does.
- **An edge no declared reliance implies.** Keep it until the user answers, and ask, one question per edge, whether it is reliance the design docs should declare, saying what the search found behind it. If yes, the edge stays, and the declaration, in the relying node's design doc, joins the change offered for the settled findings, or is a change of its own when there is none. The audit does not write it: show the entry, and offer the change that would add it. If no, drop the edge.
- **Cycles.** When declared reliance forms a cycle, leave one of its edges out of both lists (the relying segment's `blockedBy` and the owner's `blocks`) so its segments can still become ready, name the left-out edge in the `drift` of the segment it would have blocked, and report the cycle for the user to resolve, usually by moving a decision to the node that should own it. Do not break the cycle by editing a `## Relies on` entry.
- **Ready for active work.** A segment is ready when its status is not `OK`, `OBSOLETE`, or `MERGED`, it has no `children`, and every segment in its `blockedBy` is `OK` or `AUDITED`.

## Arrow structure

Replay the project's history for pairs of segments that keep changing together, by the `linked-intent-dev` workflow's co-change signal:

- **The signal:** of the five most recent changes touching either segment of a pair, at least three touched both. `references/audit-checklist.md` § Arrow structure says what counts as a change, and which pairs to skip. A dependency between segments is no evidence on its own.
- **Recommendations.** For each pair that meets the signal, recommend a structural improvement (move a boundary, merge or split segments, or move a decision to the node that should own it), with the changes as evidence and the cost of the move (the spec IDs and annotations rewritten). Where the pair changes together for a reason its boundary should keep (a feature and its settings screen, say), recommend keeping the boundary and give that reason. An accepted move walks the arrow through `linked-intent-dev` like any change, handing its lifecycle events to this skill.

This also finds a pair that a change deferred to a maintenance run, for as long as the pair still meets the signal. No record of the deferral is kept.

## Incremental audit

When `audited_sha` is populated and git history is available, inspect only the segments whose files changed since then. The reliance check also covers every `## Relies on` entry that points into a changed segment, whichever segment holds it, and the search for undeclared reliance covers every use of a changed segment from elsewhere. Audit a segment that has no `audited_sha` in full, and every segment when there's no git history.

## Ambient mode behavior

- **Start from `index.yaml`,** before any arrow doc. Query it for segments ready for active work (see *Work ordering*).
- **Load detail on demand.** Open a segment's arrow doc once the work points to that segment, and follow its `## References` as needed.
- **Mention drift; don't silently repair it.** When you notice a reference mismatch, reverse orphan, stale segment, or reliance finding during other work, check it as `references/audit-checklist.md` says and mention it, marked settled or open. When a `linked-intent-dev` change is in progress, that change repairs what the design docs settle and shows it as the core workflow does. Otherwise the fix is the user's or `linked-intent-dev`'s to drive.
- **Join writes that are already happening.** When `linked-intent-dev` is editing a segment, update that segment's arrow doc and `index.yaml` entry in the same cascade, and regenerate `blocks` / `blockedBy` when the change edits a `## Relies on` section.

## Authoritative sources

- **Segment state** (`status`, `sampled`, `audited`, `audited_sha`, `next`, `drift`, `merged_into`) lives in `index.yaml`, whose schema `references/index-schema.md` gives.
- **Reliance between nodes** lives in the design docs' `## Relies on` sections, and `blocks` / `blockedBy` are derived from it.
- **An arrow doc's References and Spec Coverage** are derived from the source. Don't hand-edit them to contradict it.
- **Inside LID's own repository**, skill files carry no `@spec`. Each spec file's header names its implementing artifacts, and a skill's tests are its eval assertions, which cite specs by `spec_ids` (`docs/intent/project-structure/project-structure-design.md` § Spec-file headers, § Eval suites). There, read references from those headers and coverage from those assertions. This applies only inside the LID repo.
- **Where `@spec` goes** is defined in the `linked-intent-dev` skill.

## Arrow doc format

A segment is the territory of one **leaf** LLD, the node that owns EARS specs, and its boundary is that leaf's prefix in the spec IDs (`grep BILLING-INV` gathers the segment). Each has one arrow doc under `docs/arrows/`, at the path mirroring its design doc (`docs/arrows/billing/invoicing.md` for `docs/intent/billing/invoicing/invoicing-design.md`, and `docs/arrows/auth.md` for `docs/intent/auth/auth-design.md`). A sub-HLD owns no EARS and has no arrow doc. Write each from `references/arrow-doc-template.md`, as an *orientation page*: pointers and a coverage table, with no design content copied in.

## Status enum

| Status | Meaning |
|---|---|
| UNMAPPED | Not yet explored |
| MAPPED | Structure known, specs not verified against code |
| AUDITED | Specs verified — implementation status understood |
| OK | No known drift, and all specs implemented |
| PARTIAL | Some specs missing or partial |
| BROKEN | Code and docs have diverged significantly |
| STALE | Docs exist but outdated |
| OBSOLETE | Superseded, kept for historical reference |
| MERGED | Combined into another arrow (use `merged_into` field) |

Normal progression: `UNMAPPED → MAPPED → AUDITED → OK`, with detours as needed. `sampled`, `audited`, and `audited_sha` record when each happened.

## Lifecycle events

There are five: split, merge, rename, re-parent, and the status transitions above. This skill carries out the first four on an existing overlay; `linked-intent-dev` recognizes one mid-change and hands off here.

**Before you split, merge, rename, or re-parent a segment, read `references/lifecycle-events.md`.** It says what each one moves and rewrites. Each updates every reference to the segments it changes in the same pass, and lands whole or not at all. Spec IDs change only under a deliberate rename or re-parent.

If you detect a split mid-change, ask whether to split now or defer; deferring is preferred. Split at clean breaks, not mid-edit.

## Coordination with linked-intent-dev

| Concern | Owner |
|---|---|
| A change's HLD, LLD, EARS, tests, and code, and its cascade | linked-intent-dev |
| Arrow doc + `index.yaml` updates *during* a change | linked-intent-dev (has segment in context) |
| `unmapped.docs` cleanup | arrow-maintenance during audit; linked-intent-dev when it notices an unmapped doc it can assign in passing |
| Audit across segments, and drift between sessions | arrow-maintenance |
| Brownfield mapping | arrow-maintenance (`/map-codebase`) |
| Creating the overlay on an existing LID project | arrow-maintenance (`/arrow-maintenance` command mode) |
| Status changes | Either |
| Split, merge, rename, re-parent | arrow-maintenance; linked-intent-dev hands off when a change needs one |

## No prescribed audit cadence

Don't prescribe how often to audit. Mention staleness when you're consulted, and let the user choose. The `linked-intent-dev` workflow mentions an overdue audit when a change is finished, from the date step 6 records.

## Reference files

- `references/index-schema.md` — full `index.yaml` schema.
- `references/arrow-doc-template.md` — per-segment arrow doc template.
- `references/audit-checklist.md` — how to make each audit check.
- `references/lifecycle-events.md` — how to split, merge, rename, and re-parent a segment.
- `references/coherence-check.mjs` — a coherence script in Node. Optional; an equivalent in any language works.
- `references/README-template.md` — template for the `docs/arrows/README.md` that projects install alongside their overlay.
