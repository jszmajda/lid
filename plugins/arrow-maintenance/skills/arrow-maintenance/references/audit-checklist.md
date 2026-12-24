# Audit Checklist

Run these checks every time you audit — whether as part of a `/arrow-maintenance` command run or when the ambient skill notices something worth surfacing. When a project-local coherence script is declared under `## LID Tooling` in `CLAUDE.md`, invoke it for the deterministic checks and treat its output as authoritative; otherwise perform in-prompt.

**Incremental mode.** When `audited_sha` is populated for a segment and git history is available, the discovery step (which segments need re-auditing this run) is *project-wide*: `git diff --name-only {the oldest audited_sha among the segments} HEAD` → map each changed file to its segment via arrow docs' References — only audit those segments. The reliance check (7) also covers every `## Relies on` entry that points into a changed segment, whichever segment holds it, and its search for undeclared reliance covers every use of a changed segment from elsewhere. The per-check scoping below applies *within* each segment selected for audit; it does not replace the top-level incremental discovery.

## 1. Reference coherence

For each per-segment arrow doc, verify:

- Every file path in `## References` (HLD section, LLD, EARS spec file, tests, code) resolves to an existing file.
- Every EARS spec ID cited in the arrow doc exists in the referenced spec file.
- Every LLD section heading referenced in the arrow doc appears in the LLD.

**Finding format**: `{segment}: reference rot — {path} (cited in {arrow-doc-line}) no longer exists`.

## 2. Coverage

For each EARS spec marked implemented (`[x]`), verify at least one test cites the spec ID in an `@spec` annotation.

**Finding format**: `{segment}: spec {ID} is implemented but no test cites it`.

Where the spec states something no test can reach (a process step, or prose a person reads), say so in the finding rather than proposing a test. Inside LID's own repository, a skill's tests are its eval assertions, which cite specs by `spec_ids` (see the *Inside LID's own repository* bullet under the SKILL's *Authoritative sources*).

## 3. Staleness

For each segment with `status` in `{MAPPED, PARTIAL, BROKEN}`:

- Compare `audited` date against today.
- When `audited_sha` is populated and git history is available, list files modified since `audited_sha` in the segment's territory.

**Finding format**: `{segment}: last audited {date} ({N} days ago), {M} files modified since audit`.

Scope: not a failure — a signal. `OK` and `OBSOLETE` segments are not flagged for staleness.

## 4. Drift signals

Scan across the project:

- Code files modified since `audited_sha` in segments not marked `OK` and not currently in active work (no pending PR / uncommitted changes).
- EARS specs whose text was revised but whose cited tests have not been touched in the same commit range.
- Tests that pass but have no `@spec` annotation, suggesting the behavior is tested but unlinked to intent.
- **Reverse orphans** — `@spec` annotations in code or tests that reference spec IDs not present in any spec file. These are *asks*, not fixes: surface for user decision (create the spec, delete the annotation, or treat as alias of an existing spec). Do not auto-resolve.

**Finding format**: `{segment}: drift signal — {description} ({location})`.

## 5. Orphan artifacts

Enumerate:

- LLD files in `docs/intent/` not listed as `detail` or referenced from any arrow doc's `## References`.
- `*-specs.md` files in the `docs/intent/` tree not referenced from any arrow doc.
- Code files containing `@spec` annotations but not in any arrow doc's `## References`.
- Entries in `index.yaml`'s `unmapped.docs` list — these are the trackable orphans; bulk-assign where clear, flag where ambiguous.

**Finding format**: `orphan: {path} — not referenced from any arrow segment`.

## 6. Misplaced EARS

Scan every `-design.md` in the intent tree (sub-HLDs and the root HLD included) for EARS-labeled intent the design doc *defines* rather than references:

- **Mechanical screen** (scriptable): requirement lines inside a `-design.md` — status marker + bold spec ID + requirement text (`- [x|[ ]|[D]] **ID**: …`).
- **Judgment pass**: marker-less spec-ID-labeled statements that introduce or extend normative content in place. The test is definition versus reference — a reference adds no normative content beyond what the cited specs-file line carries; a definition does.
- Do **not** flag bare spec-ID mentions, within or across segments — those are navigation, not ownership.
- Do **not** flag requirement lines in a section of `docs/high-level-design.md` marked `<!-- node: …, prefix: … -->`. That section is an area with no folder yet, so it is that node's design doc and spec file in one. Read it as a spec file in every check on this list. Between two such sections, a cited spec ID declares the reliance, with no `## Relies on` entry (check 7).

**Finding format**: `{segment}: misplaced EARS — {ID} defined in {design-doc} ({location}); suggest extracting to {node}-specs.md`. Surface only; never auto-move.

## 7. Reliance

For each `## Relies on` entry in the design docs (the HLD and sub-HLDs included, and entries still marked `[inferred]`):

- **Pointer**: the owner's design doc has the heading the entry names, and every spec ID it names exists: in the owner's spec file, or, when the owner is a grouping node, in the spec file of one of its descendants. When either fails, look for where the decision went — a renamed or moved heading, a renumbered spec, a decision moved to another node or up to an ancestor. Found elsewhere: settled. Gone: open.
- **Still relied on**: something in the node — its design, specs, tests, or code — still uses the decision.
- **Pin** (projects with tests): an entry whose reliance shapes behaviour names a test that exists, carries a `@spec` annotation for the relying node's own spec, and drives the owner through what the owner states, so that it fails on a change to the decision the node does not absorb, wherever the node uses it. Or the entry says the reliance is unpinned, and no test could reach it. Reliance on another node's test helpers is pinned by the tests that call them. For a rule an ancestor states whose content another node owns, each node the rule binds whose behaviour depends on that content has a test that pins that content and names the rule; the stating node's own entry says it is unpinned there, since it has no tests, and an entry that says so is not a finding.

Then search the code and docs between segments:

- **Undeclared reliance**: imports and calls across segments, reads of another segment's files or output, uses of its test helpers, spec lines or prose shaped by another node's decision — with no entry declaring them and no ancestor's rule carrying them.
- **Reliance on internals**: imports from another node's internal paths, its private storage, or its file layout — anything its design doc and specs do not state.

One finding per relying node and decision, however many call sites or files it spans.

**Settled or open.** A pointer whose decision now lives elsewhere, an entry no longer relied on, an entry neither pinned nor marked unpinned, a named test that does not pin it, an unpinned note where a test could reach the reliance, and undeclared reliance on a decision the owner states are settled: the repair re-points, removes, or writes the entry, or writes or rewrites the pin. A pointer whose decision is gone and reliance on internals are open, as is any finding where it is unclear whether the design docs settle it.

**Finding formats**:
- `{segment}: reliance entry "{entry}" ({design-doc}:{line}) — {pointer does not resolve | no longer relied on | neither pinned nor marked unpinned | named test {path} does not pin it | marked unpinned, but a test could reach it} — {settled | open}`.
- `{segment}: undeclared reliance on {owner} § {heading} ({spec IDs}) at {locations} — {settled | open}`.
- `{segment}: reliance on {owner}'s internals — {what} at {locations} — open; the owner states it as a decision, or the dependent stops depending on it`.

**Work ordering.** Regenerate every segment's `blocks` / `blockedBy` from the entries (see *Work ordering* in `SKILL.md`). An entry relying on a grouping node's decision takes its edges from the descendant specs it cites; one that cites none adds no edge and is reported: `{segment}: relies on {grouping node} § {heading} with no spec carrying it out cited — settled (cite {ID}) | open (unrealized)`. For each edge no declared reliance implies, keep it and ask the user, one question per edge, whether it is reliance to declare. For each reliance cycle, leave one edge out of both the relying segment's `blockedBy` and the owner's `blocks`, name it in the `drift` of the segment it would have blocked, and report: `cycle: {segment} → {segment} → … → {segment}; edge kept out of the lists: {relying segment} → {owning segment} — open`.

## 8. Arrow structure

Replay version-control history (skip when the project has none):

1. List the changes, newest first: merged pull requests where the project merges through them, otherwise commits.
2. For each change, find the segments it touches: their design docs, spec files, or files carrying their `@spec` annotations. Edits that only declare reliance do not count. Leave out changes touching four or more segments.
3. For each pair of segments some change touched together, take the five most recent changes touching either segment since either segment's boundary last moved. Fewer than five: skip the pair. At least three touching both: the pair meets the signal. Earlier history does not count.
4. For each pair that meets it, recommend moving a boundary, merging or splitting the segments, moving a decision to the node that should own it, or, where the pair changes together for a reason its boundary should keep, keeping the boundary.

**Finding format**: `{segment} + {segment}: changed together in {n} of the last 5 changes ({change IDs}) — recommend {the move, or keeping the boundary because {reason}}; cost: {spec IDs and annotations rewritten} — open`.

## After the checks

In command mode (`/arrow-maintenance`):

1. Apply unambiguous fixes to the overlay in place (regenerate coverage tables and `blocks` / `blockedBy`, refresh `audited`/`audited_sha`, clean assignable `unmapped.docs` entries, update status transitions where clear). Write nothing outside `docs/arrows/`. These are resolved in place.
2. Mark every other finding settled (the design docs plainly settle the repair) or open (they leave it open, or it is unclear whether they settle it).
3. Surface the open findings for the user's decision, asking one question per edge no declared reliance implies.
4. Produce a structured report listing each finding with its location, grouped as resolved in place, settled, or open, and naming each check that found nothing.
5. Last, offer to carry the repair of every settled finding, with any declaration the user confirms for an undeclared edge, straight away as one change through `linked-intent-dev` with its phase stops. Make the offer only when it has something to carry.

In ambient mode: surface findings as a report, each marked settled or open, and do not modify files (except opportunistically in changes the surrounding conversation is already performing; a `linked-intent-dev` change in progress repairs the settled ones).
