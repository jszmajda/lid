# Brownfield Bootstrap — Detailed Workflow Reference

This reference expands on each phase of the `/map-codebase` workflow. [SKILL.md](../SKILL.md) holds the canonical flow, its STOPs, and the Five Critical Rules; consult this file for detail on carrying out a phase.

## Before Starting

Warn the user:

> "Mapping this codebase will be very token-intensive. I need to read every file to build an accurate picture — guessing from filenames leads to incorrect arrows. This is the right approach, but I want you to know upfront that it will consume significant resources. Ready to proceed?"

Check prerequisites:
- Is the linked-intent-dev plugin installed? (Needed for LLD templates and EARS syntax)
- Does `docs/` exist? If not, it will be created during the process.
- Is there an existing `docs/arrows/`? If so, this is an incremental mapping, not a fresh bootstrap — adjust accordingly.

---

## Phase 1: Sweep (Reconnaissance)

### Goal
Build a complete, accurate inventory of every file in the declared scope. No assumptions. No shortcuts.

### How to Execute

**When the user chose subagent parallelism, split the scope among subagents.** Assign each subagent a directory group; each reads every file in its group and writes structured findings to its own sweep file (see [subagent-sweep-prompt.md](subagent-sweep-prompt.md)). A good split depends on the project, but as a starting point:
- One subagent per top-level directory
- For very large directories (100+ files), split further by subdirectory
- Don't skip test files, config files, scripts, or infrastructure code — these reveal critical architectural decisions

A single-agent sweep reads the same files and records the same fields.

**What to record per file:**

| Field | What to capture |
|-------|----------------|
| **Purpose** | What does this file do? One sentence. |
| **Exports/Interfaces** | What does it expose to other code? Functions, classes, types, endpoints. |
| **Dependencies** | What does it import or depend on? Both internal (other project files, naming the symbols used) and external (libraries). |
| **Data shapes** | What data structures does it create, consume, or transform? |
| **Side effects** | Does it write to disk, call external services, modify global state, send messages? |
| **Role** | Where does it fit? Entry point, middleware, utility, model, view, controller, config, test, script, etc. |
| **Observations** | Anything noteworthy: dead code, TODOs, hacks, unusual patterns, clever solutions. |

**Anti-patterns to avoid:**
- DO NOT skip files because they "look like" boilerplate. Read them. Boilerplate files often contain project-specific configuration that reveals architectural decisions.
- DO NOT summarize entire directories as "standard React components" or "typical Express routes." Read each file and report its specific purpose.
- DO NOT assume a file's role from its directory name. A file in `utils/` might be a critical business logic component. A file in `models/` might be a utility.

### Output Format

Compile findings into a structured inventory, organized by directory. This becomes the foundation for seam identification.

```markdown
## /src/auth/
- `login.ts` — Handles user login via OAuth2 flow. Exports `loginHandler`. Depends on `oauth-client`, `user-store`. Writes session to Redis.
- `permissions.ts` — Role-based access control check. Exports `checkPermission(user, resource)`. Pure function, no side effects.
- ...

## /src/api/
- ...
```

---

## Phases 2–4: Seam Identification and Reconciliation

### Goal
Help the user see their codebase as a collection of independent functional systems, then choose the decomposition that best captures how the system actually works.

### What Makes a Good Component

An arrow tracks the intent chain (HLD → LLD → EARS → Tests → Code) for one component. For that to be meaningful, each component must be an **independent system that achieves an independent purpose**.

**Good components** look like:
- An authentication system
- A payment processing pipeline
- A notification engine
- A search and indexing service
- A reporting/analytics module
- A user profile management system
- A data transformation pipeline

**Bad components** look like:
- "The frontend" (too broad — what independent systems exist within it?)
- "Things that deploy together" (that's a build artifact, not a functional system)
- "Files the backend team owns" (that's organizational structure)
- "Stuff that changes often" (that's a change pattern, not a purpose)
- "The utils directory" (that's a file location, not a system)
- "Settings reset utility" (too thin — a single script isn't a system)

The test: **can you explain what this component does to a non-technical person in one sentence?** "It's the part that handles user authentication" works. "It's the stuff that gets flashed to the left half" doesn't — that describes a deployment target, not a purpose.

It's not about how much code is in a component. A component with 3 files that implements an independent system (e.g., a scoring algorithm) is a better arrow than a component with 50 files that's just "everything in the /lib directory."

### Phase 2: Lens selection

**Present 3-5 fundamentally different groupings.** These are NOT variations on one theme. Each grouping represents a different mental model for decomposing the system. Only propose groupings where each cluster represents an independent functional system.

Good lenses for clustering:

| Grouping | Lens | Example clusters |
|----------|------|-----------------|
| **Data flow** | What independent data pipelines exist | "Ingestion pipeline", "Processing engine", "Storage layer", "API surface" |
| **User-facing capability** | What distinct things can users do | "Account management", "Search & discovery", "Checkout & payment", "Notifications" |
| **Domain concept** | What business problems does each part solve | "Users & auth", "Orders & payments", "Inventory", "Reporting" |
| **Behavioral boundary** | What independent sets of rules govern behavior | "Pricing engine", "Access control", "Workflow state machine", "Data validation layer" |

Avoid these lenses — they produce clusters that track artifacts rather than intent:

| Avoid | Why |
|-------|-----|
| Deployment boundary (what ships together) | Groups by build output, not function. A single system may span multiple deployments. |
| Hardware boundary (what runs on which device) | Groups by physical target, not purpose. The same functional system may run on multiple devices. |
| Team ownership (who maintains it) | Groups by org chart, not architecture. Teams change; functional boundaries shouldn't. |
| File proximity (what's in the same directory) | Groups by filesystem layout, not design. Directory structure often reflects history, not intent. |

For each grouping, present:
- **Name and lens**: What mental model does this use?
- **Proposed clusters**: List each cluster with the files/directories it contains
- **Pros**: When is this grouping useful? What does it make clear?
- **Cons**: What does it obscure? What awkward splits does it create?
- **Best for**: What kind of reasoning does this grouping support well?

**Be creative.** Think about the *functional systems* in this codebase, not its file structure. A codebase might have a "rules engine" that's scattered across 5 directories, or a "notification system" that's only 2 files but functionally independent. The goal is to surface the real architecture, which may not match the directory tree.

**STOP. Present all groupings. User picks one.**

### Phase 3: Slicing granularity

Once the user picks a grouping approach (e.g., "domain concept"), offer 2-3 granularities:

- **Coarse**: 3-4 large clusters (e.g., "Users", "Commerce", "Platform")
- **Medium**: 6-8 clusters (e.g., "Auth", "Profiles", "Orders", "Payments", "Inventory", "Notifications", "Search", "Admin")
- **Fine**: 10+ clusters (splitting further where there's natural separation)

For each slicing, show what files land where and flag any awkward boundary cases (files that could belong to multiple clusters).

**STOP. User picks a slicing.**

### Phase 4: Reconciliation

Present the final clustering as [reconciliation-template.md](reconciliation-template.md) shows, with subagent conflicts and anti-pattern-shaped segments called out. **STOP. User approves before any artifact is written.**

---

## Phase 5: Artifact Generation

For each approved leaf segment, in order: arrow doc, skeleton LLD, spec file, with a STOP after each. Once every segment has all three: the `index.yaml` entries, then the skeleton HLD if none exists, with a STOP after the HLD.

### Arrow docs

For each leaf segment, create an arrow doc at its **tree-mirrored path** under `docs/arrows/` — the path mirrors the segment's position in the design tree under `docs/intent/`. At depth-2 (the common flat case) this is `docs/arrows/{segment-name}.md`; a leaf nested under a grouping node lives at `docs/arrows/{group}/{leaf}.md`. Grouping (sub-HLD) nodes are directories, not arrow docs. Use the arrow-doc-template from the arrow-maintenance skill, with status `MAPPED`. Populate:
- References: the segment's code and test files, and the paths its LLD and spec file take
- Spec Coverage table: once the spec file exists
- Key Findings: the most important things discovered during mapping
- Work Required: technical debt and gaps the sweep found

### Skeleton LLDs

**Before writing the first skeleton**, read the LLD template from the linked-intent-dev skill. Either invoke `/linked-intent-dev:linked-intent-dev` to load the skill into context, or directly read `references/lld-templates.md` from the linked-intent-dev plugin. A skeleton uses that template's frontmatter and sections; brownfield state lives in the content:

- **Context and Design Philosophy, and the major sections** describe how the segment works today, as current reality, each claim traced to the code that shows it. A design decision whose rationale you inferred is marked `[inferred]`, and a body is left empty where the sweep supports nothing. Where current behavior looks unintended, say so rather than presenting it as design.
- **Decisions & Alternatives** records decisions observed in the code, each with the evidence that shows it, and `[inferred]` in the Rationale column unless a comment, doc, or commit message states the decision's intent plainly.
- **Open Questions & Future Decisions** holds technical debt, inconsistencies, behavioral quirks that look intentional but are undocumented, things the code alone cannot explain, and dependencies on other segments' internals.
- **`## Relies on`** holds the segment's reliance on decisions other segments' skeletons state, as SKILL.md's *Reliance between segments* sets out.
- **References** lists the files in the segment and the external libraries and services it uses.

Key principles:
- **Describe what IS, not what SHOULD BE.** If the code is messy, say so. Don't clean it up in the document.
- **Use file:line references.** Every claim about the code should be traceable to a specific location.
- **Flag uncertainty.** If you're not sure why something was done a certain way, say "appears to" or "likely because" — don't state inferences as facts.
- **Be thorough.** Each LLD should be complete enough that someone unfamiliar with the code could understand how this subsystem works by reading only the LLD and the referenced files.

**STOP after each LLD. User reviews. Incorporate feedback before proceeding.**

### EARS spec files

For each segment, create a `{segment-name}-specs.md` beside the segment's design doc in its node folder under `docs/intent/`. **Before writing the first spec file**, read the EARS syntax reference from the linked-intent-dev skill (`references/ears-syntax.md` in the linked-intent-dev plugin).

Brownfield-specific guidance:
- Most specs will be `[x]` (implemented) — the code already exists
- Mark things that are broken or incomplete as `[ ]` (active gap)
- Mark things the team explicitly doesn't want yet as `[D]` (deferred)
- Use the segment's **root-to-leaf path** as the spec ID prefix (path-concatenated IDs). At depth-2 this is just the segment name (e.g., `AUTH-001`); a leaf nested under a grouping node concatenates the path (e.g., a `runner` leaf under `prompt-eval` → `PEVAL-RUN-001`). The prefix *is* the segment's position in the design tree.
- Write specs that describe what the code DOES, not what it SHOULD do

**STOP after each spec file.**

### `docs/arrows/index.yaml`

Once every segment's skeleton LLD and spec file exists, create `docs/arrows/index.yaml` following the schema in [index-schema.md](../../arrow-maintenance/references/index-schema.md). Each leaf segment gets an entry carrying status `MAPPED`, `parent` (its grouping node, or null at the root level), `sampled`, `blocks`/`blockedBy`, and `detail` pointing at its tree-mirrored arrow-doc path; it has not been audited yet. Each grouping (sub-HLD) node gets an entry carrying its `children` list and no `detail`, since mapping writes no design doc for it; the schema gives it a `detail` once its design doc is written. `taxonomy` records the clusters agreed at reconciliation.

`blocks` and `blockedBy` come from the skeletons' `## Relies on` entries and nothing else: a segment's `blockedBy` lists the segments its entries point to, and its `blocks` lists the segments whose entries point to it. Where the entries form a cycle, leave one of its edges out of both lists, name it in the `drift` of the segment it would have blocked, and report the cycle to the user.

```yaml
schema_version: 2
last_updated: YYYY-MM-DD

taxonomy:
  cluster-name:
    - segment-a
    - segment-b

arrows:
  segment-a:                  # a root-level leaf
    status: MAPPED
    parent: null              # null/omitted at the root level
    sampled: YYYY-MM-DD
    audited: null
    audited_sha: null
    blocks: [segment-b]       # segment-b's skeleton has a `## Relies on` entry pointing here
    blockedBy: []
    detail: segment-a.md      # tree-mirrored arrow-doc path
    next: "flesh out the skeleton LLD and specs through linked-intent-dev"
    drift: null
  segment-b:
    status: MAPPED
    parent: null
    sampled: YYYY-MM-DD
    audited: null
    audited_sha: null
    blocks: []
    blockedBy: [segment-a]
    detail: segment-b.md
    next: "flesh out the skeleton LLD and specs through linked-intent-dev"
    drift: null

  # Only when a fine slicing nests leaves under a grouping node:
  group-name:                  # a sub-HLD node — groups children, owns no segment
    status: MAPPED
    parent: null
    children: [leaf-a, leaf-b]
  leaf-a:
    status: MAPPED
    parent: group-name
    sampled: YYYY-MM-DD
    audited: null
    audited_sha: null
    blocks: []
    blockedBy: []
    detail: group-name/leaf-a.md   # tree-mirrored path under the group directory
    next: "flesh out the skeleton LLD and specs through linked-intent-dev"
    drift: null
```

### Skeleton HLD

If `docs/high-level-design.md` does not exist, draft it as [skeleton-hld-template.md](skeleton-hld-template.md) describes, after every segment's artifacts. **STOP. User reviews.**

---

## Phase 6: Terminal Verification

Before the flesh-out prompt, read `docs/arrows/index.yaml` back and spot-check a few arrow docs against it. Then finish as SKILL.md's Phase 6 sets out: `update-lid` runs once, with the mode the scope question set, and the flesh-out prompt comes last.
