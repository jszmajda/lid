# `docs/arrows/` — Arrow of Intent Tracking

This directory tracks the arrow of intent across the project — the chain from high-level design through to realized code:

```
HLD → LLDs → EARS → Tests → Code
```

Copy this template into your project's `docs/arrows/README.md` when the overlay is installed (either via `/arrow-maintenance` or `/map-codebase`). Projects may edit it to reflect their own conventions.

---

## Files in this directory

- **`index.yaml`** — The design tree and its work ordering. Load this first to understand what's available, what's blocked, and what needs work. The `blocks` / `blockedBy` lists are derived from the design docs' `## Relies on` sections; don't edit them by hand. Where the tree nests, `parent`/`children` links let you walk a subtree rather than scanning the flat list. Schema in `plugins/arrow-maintenance/skills/arrow-maintenance/references/index-schema.md`.
- **`{segment-name}.md`** — One file per arrow segment (leaf node). Orientation page with References, Spec Coverage, and Key Findings. Template in `plugins/arrow-maintenance/skills/arrow-maintenance/references/arrow-doc-template.md`.

## Starting a session

1. Load `index.yaml`.
2. Query for segments ready for active work — status not `OK`, `OBSOLETE`, or `MERGED`, no `children`, and every `blockedBy` segment `OK` or `AUDITED`:

   ```bash
   yq '.arrows as $a
     | [$a | to_entries | .[] | select(.value.status == "OK" or .value.status == "AUDITED") | .key] as $done
     | $a | to_entries | .[]
     | select(.value.status != "OK" and .value.status != "OBSOLETE" and .value.status != "MERGED")
     | select((.value.children // []) | length == 0)
     | select(((.value.blockedBy // []) - $done) | length == 0)
     | .key' index.yaml
   ```

3. Load the relevant `{segment-name}.md`.
4. Follow its References to the LLD, spec file, tests, or code.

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
| MERGED | Combined into another arrow (see `merged_into`) |

Normal progression: `UNMAPPED → MAPPED → AUDITED → OK`. `AUDITED` means "we know the state"; `OK` means "it's fixed."

## Common workflows

### Auditing a segment

1. Read the segment's arrow doc references.
2. For each EARS spec, verify the implementing code with the cited `@spec` annotation.
3. Update arrow doc coverage table and any "Key Findings."
4. Refresh `status`, `audited`, `audited_sha`, `next`, and `drift` in `index.yaml`.

### Mapping a new segment

1. Explore the code and docs for the domain.
2. Create `docs/arrows/{name}.md` from the arrow-doc template.
3. Add an entry to `index.yaml` under `arrows:`.
4. Remove from `unmapped.docs` if listed.

### Splitting a segment

1. Create the new segment's arrow doc.
2. Move relevant references from the original to the new one.
3. Update both docs to reference each other.
4. Update `index.yaml` — add the new segment, adjust the original.
5. Walk every cross-reference to the original — `parent`/`children` links, `merged_into`, `taxonomy`, other arrow docs' References — and point each one that now belongs to the new segment at it, in the same session.
6. Re-point every `## Relies on` entry, and every spec line citing it, whose decision moved to the new segment; then regenerate `blocks` / `blockedBy` from the entries.

### Merging segments

1. Pick the primary.
2. Move references from secondary to primary.
3. Mark secondary in `index.yaml` with `status: MERGED` and `merged_into: {primary-name}`.
4. Tombstone the secondary's arrow doc (or delete if preferred).
5. Walk every cross-reference that names the secondary — `parent`/`children` links, `merged_into`, `taxonomy`, other arrow docs' References — and point it at the primary, in the same session.
6. Point every `## Relies on` entry, and every spec line citing it, that names the secondary at the decision's place in the primary; then regenerate `blocks` / `blockedBy` from the entries.

### Renaming a segment

A leaf segment's name is the leaf prefix of its path-concatenated EARS IDs, so a rename is a tooled, atomic operation — not just a file move.

1. Rewrite every EARS ID under the segment (e.g., `AUTH-UI-001` → `IDENTITY-UI-001`) in the spec files.
2. Rewrite every `@spec` annotation in code and tests that cites those IDs.
3. Rename the arrow-doc filename.
4. Update the `index.yaml` entry key.
5. Walk every cross-reference: `parent`/`children` links, `merged_into`, `taxonomy`, other arrow docs' References, and every `## Relies on` entry and spec line that names the segment or its IDs. Update all in the same session — all of the above land together or not at all.
6. Regenerate `blocks` / `blockedBy` from the `## Relies on` entries; don't edit those lists by hand.

### Re-parenting a subtree

Moving a node to a new parent changes the tree path, so it rewrites the moved subtree's path-concatenated IDs. Like rename, it is atomic.

1. Rewrite the path-concatenated EARS IDs of every spec in the moved subtree (e.g., `PEVAL-RUN-014` → `ORCH-RUN-014`) in the spec files.
2. Rewrite every `@spec` annotation in code and tests citing those IDs.
3. Update `parent`/`children` links in `index.yaml` for the moved node and both the old and new parents.
4. Update any cross-references (`taxonomy`, other docs' References, and the spec IDs in `## Relies on` entries and the spec lines citing them) in the same session.
5. Regenerate `blocks` / `blockedBy` from the `## Relies on` entries; don't edit those lists by hand.

## Optional: coherence-check script

A reference Node implementation lives at `plugins/arrow-maintenance/skills/arrow-maintenance/references/coherence-check.mjs`. To use it in a project:

1. Copy the script to a location of your choice (e.g., `bin/coherence-check.mjs`, `scripts/check-coherence.py`, or wherever fits your project's conventions).
2. Declare the path in the project's instruction file (`AGENTS.md` or `CLAUDE.md`) under `## LID Tooling`:

   ```markdown
   ## LID Tooling

   - **Coherence check**: `bin/coherence-check.mjs`
   ```

3. The `arrow-maintenance` skill reads the declaration during audit and invokes the declared script. Without a declaration (or with a declared path that does not resolve), the skill falls back to in-prompt audit.

Equivalent scripts in Python, bash, Ruby, Go, or any other language work identically — the script is an opt-in performance accelerator, not a dependency. The skill treats the script's output as authoritative for the deterministic checks it performs (such as reference coherence, reverse orphans, specs no test cites, and counts), and performs the rest itself.
