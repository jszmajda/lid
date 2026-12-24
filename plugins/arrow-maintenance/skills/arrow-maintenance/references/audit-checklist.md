# Audit Checklist

How to make each check of the audit, and how to word its findings. `SKILL.md` says when to run them, what a Lite project leaves out, and what to do with the findings. Where a declared coherence script makes one of these checks, take its output for that check.

**Incremental mode.** When `audited_sha` is populated for a segment and git history is available, the discovery step (which segments need re-auditing this run) is *project-wide*: `git diff --name-only {the oldest audited_sha among the segments} HEAD` → map each changed file to its segment via arrow docs' References — only audit those segments. The reliance check reaches past them, as *Incremental audit* in `SKILL.md` says. The per-check scoping below applies *within* each segment selected for audit; it does not replace the top-level incremental discovery.

## 1. Reference coherence

For each per-segment arrow doc, verify:

- Every file path in `## References` (HLD section, LLD, EARS spec file, tests, code) resolves to an existing file.
- Every EARS spec ID cited in the arrow doc exists in the referenced spec file.
- Every LLD section heading referenced in the arrow doc appears in the LLD.

**Finding format**: `{segment}: reference rot — {path} (cited in {arrow-doc-line}) no longer exists`.

## 2. Coverage

For each EARS spec marked implemented (`[x]`), verify at least one test cites the spec ID in an `@spec` annotation. Report every one that has none, in three lists:

- **Marked `[inferred]`** at the end of its line. One that was read out of existing code waits: a test would defend behaviour nobody has confirmed. One that a change built should have its test already, so where the history shows that, say so beside it: that one is a settled finding, and the only one in these first two lists.
- **Confirmed and not yet tested,** as its design's Open Questions list it. The first change that alters or relies on it writes its test.
- **All the others.** Where the spec states something no test can reach (a process step, or prose a person reads), say so in the finding rather than proposing a test.

The first two lists wait for the change that reaches them. Give them by themselves in the report, marked neither settled nor open. Don't ask about them, and don't carry them in the change you offer.

**Finding formats**:
- `{segment}: spec {ID} is implemented but no test cites it`.
- `{segment}: not tested, still [inferred] — {IDs}`.
- `{segment}: confirmed and not yet tested — {IDs}`.

Inside LID's own repository, a skill's tests are its eval assertions, which cite specs by `spec_ids` (see the *Inside LID's own repository* bullet under the SKILL's *Authoritative sources*).

**Unconfirmed readings.** For each segment, count the Decisions & Alternatives rows whose Rationale carries `[inferred]`, with any other decision marked that way, and the spec lines that end with it. Report both numbers: `{segment}: {n} decisions and {m} specs still [inferred]`.

## 3. Staleness

For each segment that isn't `OBSOLETE` or `MERGED`:

- Compare `audited` date against today.
- When `audited_sha` is populated and git history is available, list files modified since `audited_sha` in the segment's territory.

**Finding format**: `{segment}: last audited {date} ({N} days ago), {M} files modified since audit`.

Staleness is a signal, not a failure. Flag a segment when its files have changed since its last audit, `OK` segments included, or when it has never been audited.

## 4. Drift signals

Scan across the project:

- Code files modified since `audited_sha` in segments not currently in active work (no pending PR / uncommitted changes).
- Code, tests, and specs that differ from the design docs. One that differs from something marked `[inferred]` is an open finding: ask which is right.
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

Scan every `-design.md` in the intent tree (sub-HLDs and the root HLD included) for EARS-labeled intent the design doc *defines* rather than references. In a Lite project, scan the parts of `docs/design.md` outside its marked sections.

- **Mechanical screen** (scriptable): requirement lines inside a `-design.md` — status marker + bold spec ID + requirement text (`- [x|[ ]|[D]] **ID**: …`).
- **Judgment pass**: marker-less spec-ID-labeled statements that introduce or extend normative content in place. The test is definition versus reference — a reference adds no normative content beyond what the cited specs-file line carries; a definition does.
- Do **not** flag bare spec-ID mentions, within or across segments — those are navigation, not ownership.

**Finding format**: `{segment}: misplaced EARS — {ID} defined in {design-doc} ({location}); suggest extracting to {node}-specs.md`. Surface only; never auto-move.

## 7. Reliance

Check each `## Relies on` entry as *Reliance* in `SKILL.md` says, in the HLD and sub-HLDs too, and entries still marked `[inferred]`. A spec ID an entry names is in the owner's spec file, or, when the owner is a grouping node, in the spec file of one of its descendants.

Then search the code and docs between segments:

- **Undeclared reliance**: imports and calls across segments, reads of another segment's files or output, uses of its test helpers, spec lines or prose shaped by another node's decision — with no entry declaring them and no ancestor's rule carrying them.
- **Reliance on internals**: imports from another node's internal paths, its private storage, or its file layout — anything its design doc and specs do not state.

**Finding formats**:
- `{segment}: reliance entry "{entry}" ({design-doc}:{line}) — {pointer does not resolve | no longer relied on | neither pinned nor marked unpinned | named test {path} does not pin it | marked unpinned, but a test could reach it} — {settled | open}`.
- `{segment}: undeclared reliance on {owner} § {heading} ({spec IDs}) at {locations} — {settled | open}`.
- `{segment}: reliance on {owner}'s internals — {what} at {locations} — open; the owner states it as a decision, or the dependent stops depending on it`.
- `{segment}: relies on {grouping node} § {heading} with no spec carrying it out cited — settled (cite {ID}) | open (unrealized)`.

**Work ordering.** Regenerate every segment's `blocks` / `blockedBy` from the entries, as *Work ordering* in `SKILL.md` says. Ask one question for each edge no declared reliance implies, and report each reliance cycle: `cycle: {segment} → {segment} → … → {segment}; edge kept out of the lists: {relying segment} → {owning segment} — open`.

## 8. Arrow structure

Replay version-control history (skip when the project has none):

1. List the changes, newest first. A change is a merged pull request where the project merges through them, otherwise a commit.
2. For each change, find the segments it touches: those whose design doc or spec file it alters, or a file carrying one of their `@spec` annotations. An edit that only declares reliance doesn't count. A change touching two or three segments counts for each pair among them. Leave out changes touching four or more, as if they weren't changes.
3. For each pair of segments some change touched together, take the five most recent changes touching either segment since either segment's boundary last moved. Fewer than five: skip the pair. At least three touching both: the pair meets the signal. Earlier history does not count.
4. For each pair that meets it, recommend moving a boundary, merging or splitting the segments, moving a decision to the node that should own it, or, where the pair changes together for a reason its boundary should keep, keeping the boundary.

**Finding format**: `{segment} + {segment}: changed together in {n} of the last 5 changes ({change IDs}) — recommend {the move, or keeping the boundary because {reason}}; cost: {spec IDs and annotations rewritten} — open`.
