# Setup for agentic coding tools

LID is a methodology, not a tool. It works with any agentic coding system that can read per-project instructions. Pick your tool below — in many cases, all you need is an `AGENTS.md` at your project root; a few tools need a small adapter file too.

Two concepts to keep straight:

- **Your LID project** — the codebase you're building. Its `docs/` tree holds your HLDs, LLDs, and EARS specs, all in one file where the project is in Lite mode. Its root has an `AGENTS.md` file that describes the workflow.
- **This repository** — distributes the methodology and the Claude Code plugins. You don't add tool adapters *here*; you add them *in your own project*.

The workflow is identical across tools (`HLD → LLDs → EARS → Tests → Code`). What differs is *how* the agent is reminded to follow it on each turn.

## Scaffolding your LID project

Every tool below assumes your project has:

1. An `AGENTS.md` at the root that describes the LID workflow for your project.
2. A `docs/` tree with `high-level-design.md` and `intent/` or, in Lite mode, one file, `docs/design.md`.

Claude Code users get both for free: `/linked-intent-dev` (the workflow skill) bootstraps them as part of Phase 1 on a fresh project — invoke it with a description of what you want to build. Non-Claude-Code users can start from the [instruction-file template](../plugins/linked-intent-dev/skills/update-lid/references/agents-md-template.md) (fill in the `## LID` block and the version in the workflow-doc URL, and drop the sections its header marks as conditional) plus a `docs/` layout like this repo's — your agent then offers the workflow doc on first use, per the note in the next section — or run Claude Code once just to scaffold; the artifacts themselves are tool-agnostic.

**Choose a mode.** It's the `- Mode:` line of the `## LID` block:

- **Full** (default) suits a whole project whose ideas need room.
- **Lite** suits a whole project that's simple to explain, however many rules it has. Its design stays in `docs/design.md`, and its phases run without review stops. The cost is that the agent can miss a choice you would have caught by reading the design before anything was built on it. To set it up by hand, use the Lite version of the instruction file that the template's header describes, and the file layout in [`lite-mode.md`](../plugins/linked-intent-dev/skills/linked-intent-dev/references/lite-mode.md).
- **Scoped** suits one bounded piece of a larger project. A `## LID Scope` section lists the paths.

The [HLD](high-level-design.md#adoption-modes) has more on choosing.

**Start with what the project is for.** Write down, or tell your agent, whom it serves, and what a good result and a bad one would look like. Code can't show an agent any of that. Where you haven't worked something out, write "not yet specified", so that the agent asks you instead of guessing.

**Choose whether to have review stops.** Outside Lite mode, the workflow stops after each phase for you to look at the result. If you'd rather it didn't, say so in `AGENTS.md`, in a sentence such as "Don't stop between phases. I read the finished change." The sentence holds for everyone who works in the project. Every phase still runs, and the agent still stops to ask about anything you'd care about that nothing written settles. The cost is that the agent can miss a choice you would have caught by reading the design before anything was built on it.

**In a Lite project, change the paths in the adapter files below.** Where one gives `docs/high-level-design.md` and `docs/intent/`, write `docs/design.md`.

---

## The simple path: just ship `AGENTS.md`

`AGENTS.md` is the [emerging cross-tool convention](https://agents.md/) for per-project agent instructions. Drop it at your repo root and many tools read it directly — no adapter needed. Tools that honor repo-root `AGENTS.md` natively:

| Tool | Notes |
|---|---|
| **OpenAI Codex CLI** | Hierarchical merge from project root down to cwd; `AGENTS.override.md` as escape hatch. [docs](https://developers.openai.com/codex/guides/agents-md) |
| **Amp** (Sourcegraph) | Walks cwd + parents up to `$HOME`; strongest hierarchical support. [docs](https://ampcode.com/manual) |
| **Jules** (Google) | "Automatically looks for `AGENTS.md` in the root of your repository." [docs](https://jules.google/docs) |
| **Pi** ([pi.dev](https://pi.dev/)) | Auto-loads `AGENTS.md` on every session. Search order: `~/.pi/agent/AGENTS.md` (global) → parent directories → cwd; all matches concatenated. `CLAUDE.md` honored as alias. Disable per-session with `--no-context-files`. [docs](https://github.com/badlogic/pi-mono/tree/main/packages/coding-agent) |
| **Zed** | Supported, but picks a single file from a 9-entry precedence list (`.rules`, `.cursorrules`, `.windsurfrules`, `.clinerules`, `.github/copilot-instructions.md`, `AGENT.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`) — first match wins. [docs](https://zed.dev/docs/ai/rules) |
| **Cline** | Supported as a cross-tool compatibility source; Cline's primary format is `.clinerules/`. [docs](https://docs.cline.bot/features/cline-rules) |
| **JetBrains Junie** | Reads repo-root `AGENTS.md` as a fallback. Lookup order: IDE custom path → `.junie/AGENTS.md` → `AGENTS.md` → legacy `.junie/guidelines.md`. [docs](https://junie.jetbrains.com/docs/guidelines-and-memory.html) |
| **GitHub Copilot** | `AGENTS.md` is read by VS Code Chat, Copilot CLI, and the Copilot coding agent (cloud) across its surfaces, as of [Aug 2025](https://github.blog/changelog/2025-08-28-copilot-coding-agent-now-supports-agents-md-custom-instructions/). IDE inline completions and GitHub.com Chat still need `.github/copilot-instructions.md` — see the [Copilot section below](#github-copilot). |
| **Windsurf** | Treated as an always-on rule by the Cascade rules engine. [docs](https://docs.windsurf.com/windsurf/cascade/memories) |
| **Cursor** | **First-class plugin host** — install the LID plugins from Cursor's marketplace for auto-invoking skills, the same as Claude Code. Cursor also honors repo-root `AGENTS.md` natively (with `.cursor/rules/` taking precedence on conflict). See the [Cursor section below](#cursor). |

**Claude Code is different** — it reads `CLAUDE.md`, not `AGENTS.md`. See the [Claude Code section below](#claude-code) for how to keep a single source of truth across both files.

Other tools that honor `AGENTS.md` per the [spec](https://agents.md/) and should work with just the root file: **Factory, goose, opencode, Warp, Devin, Gemini CLI, RooCode, Kilo Code, Augment Code**. opencode can also load the LID skills themselves — see the [opencode section below](#opencode).

Nearest-wins nesting is part of the spec; Codex and Amp implement hierarchical merge, while Zed and Cline pick a single file.

**The workflow doc.** An `AGENTS.md` alone carries only LID's compact core — the arrow mandate, the inspection invariant, and navigation. The full workflow ships as `docs/lid/workflow.md`, a generated file vendored only into projects a harness without plugins works in. Your `AGENTS.md` tells such a harness to offer it: when the doc is missing, the agent asks once and, on a yes, fetches it from the LID release matching your project's `- Version:`; a no is recorded as `- Workflow doc: declined` in the `## LID` block. Projects on plugin hosts don't need it, and skipping it keeps them on the plugin's upgrade path: a vendored doc stays at the release that wrote it until someone re-syncs it. **Adding it by hand:** copy `plugins/linked-intent-dev/skills/update-lid/references/workflow-doc.md` from the LID repository (a clone, or the file as published at the release tag) to `docs/lid/workflow.md`. Re-syncing after a LID upgrade is the same copy at the newer version, or `/update-lid` where a plugin host is available. Edit it upstream or in `AGENTS.md`, never in place. Your `AGENTS.md` points to it: harnesses with plugin support load the skill instead; everything else should read the doc before making changes. Two notes on making that pointer reliable:

- **Prose pointers are best-effort on most tools** — the model chooses whether to follow them. That is why the compact core in `AGENTS.md` carries the invariants that must survive an ignored pointer.
- **Use deterministic loading where your tool has it:** Amp users can `@`-mention the doc from `AGENTS.md` (guaranteed inclusion, globs supported); Aider users should commit a `.aider.conf.yml` with `read: AGENTS.md` (see the [Aider section](#aider)); Claude Code and Cursor need nothing extra — the plugins carry the workflow.

**New to LID?** The tour at [linked-intent.dev/tour](https://linked-intent.dev/tour) walks through what LID is and how it works, in a few minutes. It's the same introduction LID offers inside the agent on hosts with plugins.

**If you use only tools from this list, with an `AGENTS.md` at your root and the vendored workflow doc, you are done.** The sections below cover tools that need something extra, or that benefit from an explicit adapter.

---

## Claude Code

Richest integration. The plugins run the phases and their review stops, auto-invoke the workflow skill on code-change tasks, provide slash commands for setup and arrow audits, and ship an eval suite.

```
/plugin marketplace add jszmajda/lid
/plugin install linked-intent-dev@jszmajda-lid
/plugin install arrow-maintenance@jszmajda-lid
/linked-intent-dev
```

When invoking `/linked-intent-dev` on a fresh project, describe what you want to build. The workflow asks what the project is for, proposes a mode, and sets LID up as part of Phase 1, then walks the design forward. On an established LID project, `/update-lid` reconciles drift, refreshes conventions, or runs a mode transition.

**Claude Code reads `CLAUDE.md`, not `AGENTS.md` directly.** The bootstrap writes the content to `AGENTS.md` (the cross-tool convention) and makes `CLAUDE.md` a symlink to it, so Claude Code and every AGENTS.md-honoring tool see one file. Where symlinks are unavailable (for example Windows without Developer Mode), `CLAUDE.md` is instead a one-line file, `@AGENTS.md`, which Claude Code's import syntax resolves to the same content. Claude-Code-only projects can keep it that way; nothing else needs setting up.

Claude Code also reads `.claude/CLAUDE.local.md` (local, uncommitted overrides) and `~/.claude/CLAUDE.md` (user-global instructions) — both additive, both optional.

---

## Cursor

**First-class plugin host.** Cursor's plugin marketplace runs the same LID plugins as Claude Code — the same `SKILL.md` skills and `/`-commands, auto-invoked by the Agent. This is the richest Cursor integration and the recommended path.

Once LID is published to Cursor's reviewed marketplace, install it from the marketplace panel (or `/add-plugin`). Until then, install locally — clone this repo and place (copy or symlink) each plugin directory under `~/.cursor/plugins/local/`, which Cursor discovers on start:

```
git clone https://github.com/jszmajda/lid
ln -s "$PWD/lid/plugins/linked-intent-dev"  ~/.cursor/plugins/local/linked-intent-dev
ln -s "$PWD/lid/plugins/arrow-maintenance"  ~/.cursor/plugins/local/arrow-maintenance
ln -s "$PWD/lid/plugins/lid-experimental"   ~/.cursor/plugins/local/lid-experimental   # opt-in
```

Each plugin ships a `.cursor-plugin/plugin.json`; Cursor reads its skills and commands from the same source tree Claude Code uses. With the workflow skill installed, describe what you want to build and it scaffolds `AGENTS.md` + `docs/` and walks the design forward — the same bootstrap Claude Code users get. ([cursor.com/docs/plugins](https://cursor.com/docs/plugins))

**Cursor reads `AGENTS.md` natively**, so the `## LID` block and workflow live in one file across both hosts — a Cursor project needs no `CLAUDE.md`. When both `AGENTS.md` and `.cursor/rules/` are present, `.cursor/rules/` takes precedence on conflict, and nested `AGENTS.md` files merge with the more specific winning.

### Rule-file adapter (lighter alternative)

If you'd rather not install a plugin — or want an always-on reminder alongside it — add a Cursor rule that points at `AGENTS.md`:

**`.cursor/rules/lid.mdc`**
```markdown
---
description: Linked-Intent Development workflow — design before code
alwaysApply: true
---

Follow the Linked-Intent Development workflow for all code changes.

Intent flows downstream: HLD → LLDs → EARS → Tests → Code. Before writing
code, verify the arrow is coherent — the HLD names the problem, an LLD
names the component, EARS specs state testable claims, and tests exist
before implementation.

- New features: full workflow.
- Bug fixes: find where intent diverged, cascade from there.
- Mutation, not accumulation — delete obsolete specs; don't annotate history.

Navigation: `docs/high-level-design.md`, `docs/intent/`, and
any `docs/arrows/index.yaml` overlay. Code and tests carry
`@spec SPEC-ID` annotations linking back to EARS IDs.

See `AGENTS.md` at the repo root, and the workflow doc it names, if you need more depth.
```

For glob-scoped rules (e.g. a rule that fires only when editing spec files), create another `.mdc` file with `alwaysApply: false` and a `globs:` entry:

```markdown
---
description: EARS syntax reminder for spec files
alwaysApply: false
globs:
  - docs/intent/**/*-specs.md
---
```

Cursor supports four rule-application modes: **Always** (`alwaysApply: true`), **Auto Attached** (matched by `globs:`), **Agent Requested** (the model opts in based on `description`), and **Manual** (`@rule-name`). Keep rule files under ~500 lines (Cursor's guidance). Sources: [cursor.com/docs/context/rules](https://cursor.com/docs/context/rules).

---

## opencode

**Skills host.** opencode reads Agent Skills natively, so it loads the LID skills straight from a clone of this repository, with no plugin manifest or marketplace. Clone the repository, then list the core plugins' directories under `skills.paths` in your opencode config:

```
git clone https://github.com/jszmajda/lid
```

**`~/.config/opencode/opencode.json`**
```json
{
  "skills": {
    "paths": [
      "/path/to/lid/plugins/linked-intent-dev",
      "/path/to/lid/plugins/arrow-maintenance"
    ]
  }
}
```

- **Each entry is a plugin directory.** opencode searches it recursively for `SKILL.md` files, which sit at `skills/<name>/SKILL.md` inside each plugin.
- **Use absolute paths.** A leading `~/` expands to your home directory, but any other relative entry resolves against the directory opencode is started in, not against the config file. The global config above applies to every project. A project's own `opencode.json` works too, but it records a path on one machine.
- **Experiments are opt-in.** Add `/path/to/lid/plugins/lid-experimental` to the list only if you want them.
- **Updating.** Pull the clone (`git -C /path/to/lid pull`) and restart opencode.

opencode 2.x's config schema marks the `skills.paths` object as deprecated in favor of a plain list (`"skills": [...]`) but still reads it. opencode 1.x accepts only the `skills.paths` form, so the snippet above works on both.

With the skills loaded, the agent loads `linked-intent-dev` through opencode's skill tool when a task matches it, and opencode reads your project's `AGENTS.md` natively. Because the harness provides the skill, the project needs no vendored workflow doc.

**What opencode does not load from the plugin layer:**

- **Command aliases.** opencode loads skills, not the plugins' `commands/` files, so `lid-experimental`'s `/differential-audit` alias is not available there. The skill it names is `bidirectional-differential`.
- **The invocation guard, on opencode 1.x.** opencode 1.x ignores `disable-model-invocation`, so `lid-coach` and `map-codebase` are also model-invocable there. On the plugin hosts these two run only when you invoke them; on opencode 1.x the model may also load them on its own when a task matches their descriptions.

Sources: [opencode.ai/docs/skills](https://opencode.ai/docs/skills/), [opencode.ai/docs/config](https://opencode.ai/docs/config/), and the config schema at [opencode.ai/config.json](https://opencode.ai/config.json), which defines `skills.paths`.

---

## Windsurf

Windsurf's Cascade rules engine treats a root-level `AGENTS.md` as an always-on rule automatically — if your project has one, Windsurf is covered. A tool-specific adapter is only useful when you want glob-scoped rules or a Windsurf-scoped variant.

Optional:

**`.windsurf/rules/lid.md`**
```markdown
---
trigger: always_on
description: Linked-Intent Development workflow
---

Follow the Linked-Intent Development workflow in `AGENTS.md` for all code changes.

HLD → LLDs → EARS → Tests → Code. Before writing code, verify the arrow
is coherent. New features use the full workflow; bug fixes walk the
arrow to find where intent diverged. Docs reflect current intent, not
history. Navigation: `docs/high-level-design.md`, `docs/intent/`.
Code and tests carry `@spec SPEC-ID` annotations.
```

Valid `trigger:` values: `always_on`, `manual`, `model_decision`, `glob` (when `glob`, add a `globs:` key with the pattern; when `model_decision`, `description:` is what the model sees). Workspace rule files are capped at **12,000 characters** (global `global_rules.md` at 6,000). Legacy `.windsurfrules` at repo root still works as a single-file fallback. Sources: [docs.windsurf.com/windsurf/cascade/memories](https://docs.windsurf.com/windsurf/cascade/memories).

---

## GitHub Copilot

`AGENTS.md` at your repo root covers VS Code Chat, Copilot CLI, and the Copilot coding agent (the cloud agent used from GitHub.com, JetBrains, Eclipse, and Xcode) as of [August 2025](https://github.blog/changelog/2025-08-28-copilot-coding-agent-now-supports-agents-md-custom-instructions/). Nearest `AGENTS.md` wins.

For IDE inline completions and GitHub.com Chat, add a repository instructions file:

**`.github/copilot-instructions.md`**
```markdown
# Project instructions

This project uses Linked-Intent Development. See `AGENTS.md` for the full
methodology. The short version:

- Intent flows downstream: HLD → LLDs → EARS → Tests → Code.
- New features use the full workflow; bug fixes walk the arrow to find
  where intent diverged.
- Design docs are the source of truth. Code is the output.
- Tests come before code and carry `@spec SPEC-ID` annotations linking
  to EARS IDs in the `*-specs.md` files under `docs/intent/`.
- Mutation, not accumulation — delete obsolete specs rather than marking
  them historical.

Navigation: `docs/high-level-design.md`, `docs/intent/`.
```

This file is read by **VS Code, JetBrains, Visual Studio, Xcode, Eclipse, GitHub.com Chat, Copilot coding agent, Copilot code review, and Copilot CLI** ([support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support)).

For path-scoped rules, add files under `.github/instructions/*.instructions.md` with `applyTo:` frontmatter globs. Caveat: these path-scoped files are **not** honored by GitHub.com Chat or the Copilot coding agent (except via Eclipse Cloud Agent) — they primarily affect IDE surfaces.

Sources: [Copilot repository instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions), [support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support).

---

## Aider

Aider does **not** read `AGENTS.md` automatically — wire it in via `.aider.conf.yml`, which Aider auto-reads from the repo root. List `AGENTS.md` directly: `read:` takes any path, so no `CONVENTIONS.md` file or symlink is needed (that filename is only Aider's documentation convention).

**`.aider.conf.yml`**
```yaml
read:
  - AGENTS.md
  - docs/high-level-design.md
```

`read:` loads files as read-only context on every session (and caches them if prompt caching is on). The list takes explicit paths — no glob support. Do **not** add the vendored `docs/lid/workflow.md` here — it is the full workflow and `read:` would pay for it on every session; when the model asks to see it (following the `AGENTS.md` pointer), approve adding it for that session instead. Add specific LLDs when working in a particular arrow segment:

```yaml
read:
  - AGENTS.md
  - docs/high-level-design.md
  - docs/intent/auth/auth-design.md
  - docs/intent/auth/auth-specs.md
```

Note: there is no separate `read-only:` key — `read:` *is* the read-only entry. The sibling `file:` key adds editable files to a session. Aider looks for `.aider.conf.yml` in `$HOME`, git root, and cwd in that order; later files take priority. Sources: [aider.chat/docs/config/aider_conf.html](https://aider.chat/docs/config/aider_conf.html), [aider.chat/docs/usage/conventions.html](https://aider.chat/docs/usage/conventions.html).

---

## Continue.dev

Continue does **not** read `AGENTS.md` automatically. Inline the LID directives in a Continue rule:

**`.continue/rules/lid.md`**
```markdown
---
alwaysApply: true
description: Linked-Intent Development workflow
---

Follow the Linked-Intent Development workflow for all code changes.

Intent flows downstream: HLD → LLDs → EARS → Tests → Code. Before code
changes, verify the arrow is coherent — the HLD names the problem, an
LLD names the component, EARS specs state testable claims, and tests
exist before implementation.

- New features: full workflow.
- Bug fixes: walk the arrow to find where intent diverged; cascade.
- Stop after each phase for review, unless `AGENTS.md` says otherwise.
- Ask the user about anything they'd care about that nothing written
  settles, before building on it.
- Mutation, not accumulation — delete obsolete specs, don't annotate
  history.

Navigation: `docs/high-level-design.md`, `docs/intent/`.
Code and tests carry `@spec SPEC-ID` annotations linking to EARS IDs.
See `AGENTS.md` at repo root, and the workflow doc it names, for depth.
```

Supported frontmatter keys for Markdown rules: `alwaysApply` (true/false/undefined), `globs` (string or array), `regex`, `description`. (`name` is only required for the legacy YAML rule format — don't use it in Markdown rules. `trigger` is Windsurf/Cursor naming; Continue doesn't recognize it.) Rules are loaded in lexicographical filename order and apply to Agent, Chat, and Edit modes — **not** autocomplete. Sources: [docs.continue.dev/customize/deep-dives/rules](https://docs.continue.dev/customize/deep-dives/rules).

---

## JetBrains Junie

Junie reads your repo-root `AGENTS.md` automatically. If you already ship one, with the workflow doc it names, you're done.

If you want a Junie-specific variant (e.g. IDE-only notes that shouldn't go in the canonical `AGENTS.md`), use `.junie/AGENTS.md` — Junie's lookup order is IDE custom path → `.junie/AGENTS.md` → `AGENTS.md` → legacy `.junie/guidelines.md`:

**`.junie/AGENTS.md`**
```markdown
Follow the Linked-Intent Development workflow in `AGENTS.md` for all code changes.

Intent flows downstream: HLD → LLDs → EARS → Tests → Code. Tests precede
code. Code carries `@spec SPEC-ID` annotations linking to EARS IDs in
the `*-specs.md` files under `docs/intent/`. Mutation, not accumulation.

Full methodology in the repo-root `AGENTS.md`, the workflow doc it names, and `docs/`.
```

The file is plain Markdown, no frontmatter. Junie adds this context to every task it works on. Avoid `.junie/guidelines.md` — it still works but is legacy. Source: [junie.jetbrains.com/docs/guidelines-and-memory.html](https://junie.jetbrains.com/docs/guidelines-and-memory.html).

---

## JetBrains AI Assistant (distinct from Junie)

AI Assistant's chat mode does **not** read `AGENTS.md`. It uses its own project-rules system:

**`.aiassistant/rules/lid.md`**
```markdown
Follow the Linked-Intent Development workflow in `AGENTS.md` for all code changes.

HLD → LLDs → EARS → Tests → Code. Tests precede code. Code carries
`@spec SPEC-ID` annotations. Mutation, not accumulation. See `AGENTS.md`
for depth.
```

AI Assistant supports rule-scope modes (Always / Manually / By file patterns / etc.) configured inside the IDE — consult JetBrains' [configure project rules](https://www.jetbrains.com/help/ai-assistant/configure-project-rules.html) page for specifics. As of 2025.12, Junie is being integrated into the AI chat interface, so this Junie / AI Assistant distinction may blur in future releases.

---

## Any tool not listed

If the tool honors `AGENTS.md` (the [spec site](https://agents.md/) lists ~20 adopters), dropping the file at your repo root, with the workflow doc it names, is the whole setup. If the tool has its own rule system, either add a short adapter that points at `AGENTS.md` or inline the LID workflow directly. If the tool doesn't support per-project instructions at all, paste the LID workflow into your prompt at the start of each session:

> This project uses Linked-Intent Development. Before code changes, verify the arrow (HLD → LLDs → EARS → Tests → Code) is coherent. Design docs are the source of truth. Stop after each phase for my review, and ask me about anything I'd care about that nothing written settles before you build on it. See `AGENTS.md` and `docs/`.

---

## Maintenance

Adapters that **delegate to `AGENTS.md`** (Cursor, Windsurf, Junie, Copilot, Aider, AI Assistant) stay in sync automatically — you update `AGENTS.md` and they read the new content on next load.

Adapters that **inline the workflow** (Continue — which doesn't fetch `AGENTS.md`) need to be kept in sync manually. When you edit `AGENTS.md`, also revisit any inline rule files.
