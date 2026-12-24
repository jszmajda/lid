# Instruction-File Template for LID Projects

What follows the line below goes into the project's instruction file: `AGENTS.md`, or `CLAUDE.md` where the project already uses that. Apply these rules as you write it, and leave every note in `*(…)*` out of the user's file.

- **`## LID`** is always there. Fill in the project's mode, and the `linked-intent-dev` version its docs conform to. `- Upkeep:` holds the dates the skill's *Recording the run* gives. `- Workflow doc: declined` goes in only when a user has declined the workflow doc. Never write it otherwise, and keep it where you find it.
- **`## LID Scope`** goes in only when the mode is Scoped, right after `## LID`, with the paths the user gave as gitignore-style patterns (`src/auth/**`, `**/*.test.ts`). Leave out the list of excluded paths when there are none. In Full and Lite, leave the whole section out, which means that the entire project is in scope.
- **`{Version}`** in the workflow doc's URL is the project's `- Version:`.
- **The "Arrow of intent overlay" row** goes in only when `docs/arrows/` exists in the project root.
- **`## LID Tooling`** goes in only when the project has a tool to declare, most often a coherence-check script. Without it, the skills make those checks themselves.
- **In Lite mode, two things differ.** This bullet follows *Bug fixes*:

  ```markdown
  - **Lite mode**: this project's whole design is one file, `docs/design.md`, and its phases run without review stops. If your harness doesn't provide the `linked-intent-dev` skill, read *Lite mode* in `docs/lid/workflow.md` before making changes.
  ```

  And the navigation table has these rows, with the overlay row where it applies:

  ```markdown
  | What you need | Where to look |
  |---|---|
  | The whole design: purpose, tenets, and each component's design, EARS specs, and decisions | `docs/design.md` |
  | Decision docs | `docs/decisions/` |
  ```

---

## LID
- Mode: {Full|Lite|Scoped}
- Version: {linked-intent-dev plugin version}
- Upkeep: update-lid {date}, lid-coach never, arrow-maintenance never, suggested {date}
- Workflow doc: declined *(only when a user declined the workflow doc; omit otherwise)*

## LID Scope

*(Only when the mode is Scoped.)*

The LID rules in this file apply to a change when any path it touches is in scope. A path that is also excluded is out of scope.

Paths in scope:
- `{pattern}`
- `{pattern}`

Paths explicitly excluded:
- `{pattern}`

## Linked-Intent Development (MANDATORY)

**Consult the `linked-intent-dev` skill for ALL code changes.** All changes flow through the arrow of intent in one direction:

```
HLD → LLDs → EARS → Tests → Code
```

- **All changes**: consult the `linked-intent-dev` skill if your harness provides it; otherwise read `docs/lid/workflow.md` before making changes, and if it is missing and `## LID` records no decline, offer the user once to add it from https://raw.githubusercontent.com/jszmajda/lid/v{Version}/plugins/linked-intent-dev/skills/update-lid/references/workflow-doc.md (on decline, add `- Workflow doc: declined` to `## LID`). The workflow in one line: HLD check → LLD → EARS specs → edge audit → failing tests first → code.
- **Bug fixes**: walk the arrow like any other change — find where behavior diverged from intent and cascade from there. No short-circuit.

Every phase runs in every mode. Each phase's output is inspected, by the user or an inspector they name, before the next begins, unless the project is in Lite mode or the user has said they don't want review stops. With or without the stops, ask the user as soon as you're in doubt about what they mean: a spec that can be read two ways is theirs to settle.

**Docs carry current intent, written to be read cold** — write each doc as if authored fresh today, from current intent alone: no narration of how it changed, no meaning that needs the conversation that produced it, no rebuttals to questions only a past discussion raised. Rationale, considered alternatives, and constraints a fresh author would independently write stay; record rejected alternatives and why in the component's Decisions & Alternatives table, not as asides in body prose.

**Memory vs. intent.** Before saving durable project knowledge to agent or tool memory, test whether it is project *intent* — would a fresh agent, in any tool, next session, need it to build this system correctly? If yes, record it in the arrow (HLD / LLD / EARS / decision doc), which travels and cascades — not in private, per-tool memory, where intent escapes the arrow. Knowledge about the user or how they like to work stays in memory.

### Navigation

| What you need | Where to look |
|---|---|
| High-level design | `docs/high-level-design.md` |
| Design tree (sub-HLDs, LLDs, their specs) | `docs/intent/` — one folder per node |
| EARS specs | beside each design doc as `{node}-specs.md` in the node's folder under `docs/intent/` |
| Decision docs | `docs/decisions/` (project-level) and `docs/intent/<segment>/decisions/` |
| Arrow of intent overlay | `docs/arrows/index.yaml` and per-segment docs in `docs/arrows/` |

### Terminology

- **HLD**: High-Level Design — what the project as a whole is for, and why. In Lite mode, the opening of `docs/design.md`.
- **LLD**: Low-Level Design — the design of one component. In Lite mode, the component's section of `docs/design.md`. The design layer is a recursive tree: the root is the HLD, leaf LLDs own EARS, and a component deep enough to outgrow one doc becomes a sub-HLD (HLD-shaped, owns no EARS) with children beneath it. "HLD" and "LLD" are roles by position; one HLD over flat leaf LLDs is the default.
- **EARS**: Easy Approach to Requirements Syntax — structured one-line requirements, kept with the design of the component they belong to. IDs are path-concatenated — the root-to-leaf path of the owning segment plus a number — so a prefix grep gathers a subtree. Markers: `[x]` implemented, `[ ]` active gap, `[D]` deferred. `[inferred]` on a spec or decision means that the user hasn't confirmed it.
- **Arrow**: the unidirectional chain from vision to code (HLD → LLDs → EARS → Tests → Code). Strictly a DAG of intent.
- **Arrow segment**: the territory owned by one leaf LLD — the LLD itself, its specs, and the tests and code whose `@spec` annotations name its EARS IDs. The boundary is the leaf prefix. Cascade runs free within a segment and into every segment that relies on what changed; a change that would decide something new for another segment pauses for the user, except in Lite mode.
- **Cascade**: propagating a change downstream through the arrow so adjacent levels stay coherent.

### Code annotations

Annotate code and tests with `@spec` comments citing EARS IDs:

```
// @spec AUTH-UI-001, AUTH-UI-002
```

Place the annotation at the *entry point of the behavior's implementation graph* — the topmost function or module owning the specified behavior, not every helper. When a behavior spans multiple subsystems (UI + API + database, for example), annotate at the entry point in each subsystem. Tests follow the same rule: annotate the test that directly exercises the spec, not every inner assertion.

## LID Tooling

Declare project-local helper scripts LID-related skills should invoke instead of their in-prompt fallbacks. When present, the listed scripts are authoritative for the deterministic checks they perform. When absent or empty, skills fall back to performing the checks in-prompt.

- **Coherence check**: `bin/coherence-check.mjs` — performs the audit checks described in `plugins/arrow-maintenance/skills/arrow-maintenance/references/audit-checklist.md`. A Node reference implementation is bundled at `plugins/arrow-maintenance/skills/arrow-maintenance/references/coherence-check.mjs` that users may copy, adapt, or replace with an equivalent in any language. Set this to your actual path (e.g., `scripts/check-coherence.py`, `bin/lid-audit`, etc.).
