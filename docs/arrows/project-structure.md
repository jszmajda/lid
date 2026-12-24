# Arrow: project-structure

The repo-meta segment — owns the artifacts that describe the project itself rather than any one piece of it: contributor onboarding (`CONTRIBUTING.md`), agent bootstrap (`AGENTS.md` + `CLAUDE.md` symlink), per-tool integration setup (`docs/setup.md`), the Claude Code and Cursor marketplace manifests, `CHANGELOG.md`, `.gitignore`, `LICENSE`, the community-health files (`CODE_OF_CONDUCT.md`, `SECURITY.md`, `CITATION.cff`, `.github/` contribution templates), and the `README`/`EXTENSIONS` ownership pointers.

## Status

**AUDITED** — last audited 2026-06-07 (git SHA `65a143750760`). 104 of 107 active specs implemented; 3 `[ ]`, the eval-suite conventions not every suite meets yet (`095`–`097`: the patch a follow-up assertion names, an assertion citing every behavioral spec, and `tested_with` entries). Implemented specs include the pull-request description and template asking for the dependents a change reached and any pause where new intent crossed a segment boundary (`PROJ-STRUCT-018`, `-053`). Four specs are `[D]`, superseded: the build-time checks `039`–`041` by the `packaging-checks` segment (`PKG-CHECK-018`–`020`), which now verifies this segment's rules, and `061` by the shared-version rule (`045`, `077`). `CONTRIBUTING.md`'s "Share a project you built" and the example pull-request template sit beside the default template (`087`–`089`); the template's contents belong to `examples-showcase`.

## References

### HLD
- `docs/high-level-design.md` § Goal 2 (minimum-system); § Goal 4 (dogfooding); § Architecture / Methodology; § Architecture / Distribution; § Key Design Decisions / *The arrow for LID itself*, *Linkage without prompt pollution*, *Repository conventions every node follows* (binds this segment's spec-file headers, skill size and line limits, and eval-suite conventions to every node); § Key Design Decisions / *Minimum-system discipline — the why*

### LLD
- `docs/intent/project-structure/project-structure-design.md`

### EARS
- `docs/intent/project-structure/project-structure-specs.md` (111 specs, prefix `PROJ-STRUCT-*`: 107 active, 4 `[D]` superseded (`-039`–`-041`, `-061`); `-014` retired)

### Tests / Build checks
- The `packaging-checks` segment's tool (`tools/packaging-checks/`) verifies this segment's rules before every merge: skill and command files, frontmatter, the shared version and CHANGELOG, the workflow doc, links in `CONTRIBUTING.md` and `docs/setup.md`, marketplace manifests, and the `CLAUDE.md` symlink.
- No skill-creator evals (content artifact, not a skill).

### Code (owned artifacts)
- `CONTRIBUTING.md` — contributor onboarding
- `AGENTS.md` — agent bootstrap (canonical)
- `CLAUDE.md` — symlink to `AGENTS.md`
- `docs/setup.md` — per-tool adapter + first-class plugin-host setup (Claude Code, Cursor) + skills host (opencode)
- `.claude-plugin/marketplace.json` + per-plugin `.claude-plugin/plugin.json` — Claude Code manifests (the shared version lives only in each `plugin.json`)
- `.cursor-plugin/marketplace.json` + per-plugin `.cursor-plugin/plugin.json` — Cursor manifests (no `version`)
- `CHANGELOG.md` — release history (canonical in `plugins/linked-intent-dev/`, root symlink)
- `.gitignore` — excludes regenerable eval run-output trees
- `CODE_OF_CONDUCT.md`, `SECURITY.md`, `CITATION.cff` — community-health artifacts
- `.claude/settings.json` — shared Claude Code settings (allows the alternate-model eval runner's entry point)
- `.github/ISSUE_TEMPLATE/` + `.github/PULL_REQUEST_TEMPLATE.md` — contribution templates
- `LICENSE` — MIT license
- (pointers only, owned elsewhere: `README.md` → marketing-site; `EXTENSIONS.md` → extensions)

## Architecture

**Purpose:** Give the repository's meta-artifacts a single arrow-of-intent owner so the contributor surface, the agent bootstrap, the per-tool integration story, and the distribution manifest stay coherent with the HLD they cascade from. Until this segment was created, none of these had an upstream LLD — `CONTRIBUTING.md` in particular was load-bearing for codifying the minimum-surface gate and the out-of-scope categories, with no place for those statements to trace to.

**Key Components:**
1. **`CONTRIBUTING.md`** — human preamble + agent-facing body. Covers the bar, trivial-change carve-out, out-of-scope principle and concrete declined categories, arrow-variant decision tree by change type, the minimum-surface gate (quoted from HLD), and PR mechanics including the atomic-improvement framing.
2. **`AGENTS.md` (canonical) + `CLAUDE.md` (symlink)** — per-repo invocation of the LID workflow. Describes the methodology, the LID Mode declaration, and provides a navigation table to canonical doc locations. Symlink resolves identically for tools that read either filename.
3. **`docs/setup.md`** — two-layer per-tool guide: a table of tools that honor a repo-root `AGENTS.md` natively, and per-tool sections with adapter snippets for tools that need them. Repo does not ship adapter files itself.
4. **`.claude-plugin/marketplace.json`** — declares the three first-party plugins (`linked-intent-dev`, `arrow-maintenance`, `lid-experimental`) with `source` paths matching directories under `plugins/`.
5. **`LICENSE`** — MIT license at repo root.
6. **Repository conventions every node follows** — the spec-file header (`090`, `091`), skill size and line limits (`092`), and eval suites (`093`–`097`). The HLD binds them to every node; this segment owns what each says. Beside them sits the rule for what a capability-flag evidence run strips from the skills it gives the model (`098`), whatever harness runs it.

## Spec Coverage

| Category (per LLD groupings) | Implemented | Active gap | Deferred |
|---|---|---|---|
| CONTRIBUTING.md (audience, trivial, out-of-scope, variants, gate, mechanics incl. PR-description shape `-018`, packaging checks `-070`, showcase entries `-087`–`-088`) | 20 `[x]` | 0 | 0 |
| AGENTS.md / CLAUDE.md (incl. `tools/` `-068`, editing guidelines `-071`) | 7 `[x]` | 0 | 0 |
| docs/setup.md (incl. plugin hosts `-062`, opencode skills host `-072`, tour page link `-086`) | 7 `[x]` | 0 | 0 |
| .claude-plugin/marketplace.json (no `version`, `-030`) | 3 `[x]` | 0 | 0 |
| .cursor-plugin manifests (`-056`–`-058`, `-060`) | 4 `[x]` | 0 | 0 |
| Repo-root file pointers | 3 `[x]` | 0 | 0 |
| .gitignore / .claude/settings.json | 5 `[x]` | 0 | 0 |
| LICENSE, CODE_OF_CONDUCT, SECURITY, CITATION | 5 `[x]` | 0 | 0 |
| .github/ contribution templates (PR template `-053`; default template stays default `-089`) | 4 `[x]` | 0 | 0 |
| Skill and command files (`-073`–`-076`, `-084`, size and line limits `-092`, shipped text `-099`) | 7 `[x]` | 0 | 0 |
| Spec-file headers (`-090`, `-091`) | 2 `[x]` | 0 | 0 |
| Eval suites (`-093`–`-098`, evidence runs `-098`, capture scenarios `-110`–`-116`, relative dates `-117`, upkeep scenarios `-118`) | 12 `[x]` | 3 (`-095`–`-097`) | 0 |
| CHANGELOG, versions, releases (`-043`–`-046`, `-054`, `-063`, `-077`–`-081`) | 11 `[x]` | 0 | 0 |
| Cascade obligations (incl. `-082`, `-083`, `-085`) | 9 `[x]` | 0 | 0 |
| Arrow registration | 1 `[x]` | 0 | 0 |
| Superseded (`-039`–`-041`, `-061`) | 0 | 0 | 4 `[D]` |
| **Total** (recounted from the spec file) | **100** | **3** | **4** |

**Summary:** 104 of 107 active specs implemented; 3 `[ ]` (`095`–`097`); 4 `[D]` superseded. The repository conventions every node follows live here: the spec-file header (`090`, `091`), skill size and line limits (`092`), and eval suites (`093`–`097`, and `110`–`116` for scenarios that test how well an agent draws intent out, and `119`–`122` for how many runs make a pass), with the rule for what a capability-flag evidence run strips from the skills it gives the model (`098`). The rules for skill and command files (`073`–`076`, `084`, and `099`: shipped text names no file of this repository, so it works in the user's project), the shared version and the release step that travels with each change (`046`, `077`–`081`), the opencode skills host (`072`, `085`), and the pull-request record (`018`, `053`, `070`) are in effect; the build-time-check specs `039`–`041` are now `PKG-CHECK-018`–`020`.

## Key Findings

1. **Work ordering.** The HLD binds this segment's repository conventions to every node, so every other segment's `blockedBy` holds `project-structure` and `blocks` lists them all. This segment's own `## Relies on` points to `core`, `update-lid`, and `lid-coach` (the `linked-intent-dev` sub-HLD's mode detection, carried out by LID-CORE-147, LID-UPDATE-023, 046, and LID-COACH-008), `packaging-checks` (the check command and result line), `alt-model-evals` (the runner's entry point and the patches follow-up evals are graded on), `marketing-site` (the site's address and Tour page), `tour` (the setup guide's tour link), and `lid-coach` and `map-codebase` (named among the skills a guard-ignoring host leaves model-invocable). Each of those segments relies on this one through the HLD's rule, so each edge closes a cycle: all eight are left out of the lists, `blockedBy` is empty, and the cycles are open for the user to resolve.
2. **README ownership stays with `marketing-site`.** Each decision has one owner (HLD tenet *One owner per decision; dependents declare what they rely on*): `project-structure` references `README.md`'s existence (PROJ-STRUCT-031) but does not claim or duplicate its content, and the marketing-site LLD remains the single owner.
3. **`CLAUDE.md` symlink is the zero-drift implementation of the cross-tool filename convention.** `AGENTS.md` is canonical (the cross-tool spec); `CLAUDE.md` resolves to it via symlink. The reverse-direction alternative (content in `CLAUDE.md`, `AGENTS.md` as `@CLAUDE.md` import) is documented in `docs/setup.md` for users whose Claude-Code-first projects prefer it, but is not used in this repo.
4. **All cascade specs (PROJ-STRUCT-034 through 038) are review-discipline obligations.** They name the maintainer's responsibility to review owned artifacts when specific upstream sources change. They are marked `[x]` because the obligation is in effect once stated; their effectiveness is verified by the next dogfooding pass after each upstream change.
5. **The rules live here; the checks live in `packaging-checks`.** Skill and command layout, frontmatter form, the shared version, the CHANGELOG, and the manifests are this segment's intent; the tool that verifies them before each merge is its own segment.

## Work Required

### Must Fix
*(none)*

### Should Fix
1. Close `PROJ-STRUCT-095`–`097` by bringing every skill's eval suite to the eval-suite conventions. Entries from 2026-08-08 give their effort as unrecorded, and several suites have behavioral specs no assertion cites.

### Nice to Have
*(none yet)* — open questions in the LLD list CODE_OF_CONDUCT, governance, and contributor-licensing as future work that would fold into this segment, but only if a concrete need arises.
