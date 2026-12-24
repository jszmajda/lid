# Lifecycle events

How to split, merge, rename, or re-parent a segment on an existing overlay.

## Each event

- **Split**: one segment → two. Create the new segment's arrow doc, move the references that belong to it, have the two docs reference each other, and record the split in `index.yaml`.
- **Merge**: two segments → one. Pick the primary, move the other's references into it, and mark the other `MERGED` with `merged_into: {primary-name}`. Tombstone or delete its arrow doc.
- **Rename**: a leaf segment's name changes (`auth` → `identity`). The name is the leaf prefix of its spec IDs, so rewrite every one of them (`AUTH-UI-001` → `IDENTITY-UI-001`). Rename the arrow doc and the `index.yaml` entry key too.
- **Re-parent**: a subtree moves to a new parent in the design tree (the `runner` leaf moves from `prompt-eval` to `orchestration`). A spec ID is the path from root to leaf, so rewrite the ID of every spec in the subtree (`PEVAL-RUN-014` → `ORCH-RUN-014`). Update `parent`/`children` in `index.yaml` for the moved node and for both the old and the new parent.

## What every event rewrites

Update every reference to the changed segments in the same pass:

- in `index.yaml`: `parent`/`children`, `merged_into`, and `taxonomy`;
- the References sections of other segments' arrow docs;
- every `## Relies on` entry and every spec line, across the design docs and spec files, that cites a decision the event moved or renamed: the owning node's name, the heading, and the spec IDs, so that each points to where the decision now lives;
- where spec IDs changed, every place that cites them: spec files, docs, and each `@spec` annotation in code and tests.

Then regenerate `blocks` / `blockedBy` from the entries (see *Work ordering* in `SKILL.md`), rather than editing the lists.

All of it lands together or not at all. IDs rewritten in the spec file and not in the code leave annotations that point to nothing.
