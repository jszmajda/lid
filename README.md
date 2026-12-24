# Linked-Intent Development

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Stars](https://img.shields.io/github/stars/jszmajda/lid?logo=github&label=stars)](https://github.com/jszmajda/lid/stargazers)
[![Works with Claude Code](https://img.shields.io/badge/works%20with-Claude%20Code-d97757?logo=anthropic&logoColor=white)](#quickstart)
[![Website](https://img.shields.io/badge/site-linked--intent.dev-1f6feb)](https://linked-intent.dev)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Built with LID](https://img.shields.io/badge/built%20with-LID-8957e5)](docs/high-level-design.md)

A structured design-before-code methodology for agentic coding. Stop building the wrong thing — get alignment on *what* before writing *how*. Works with any coding agent that reads per-project instructions.

## Quickstart

**Using Claude Code?** Install the plugins — richest integration, auto-invoking skills, slash commands:

```
/plugin marketplace add jszmajda/lid
/plugin install linked-intent-dev@jszmajda-lid
/plugin install arrow-maintenance@jszmajda-lid
/linked-intent-dev
```

**Optional:** the `lid-experimental` plugin adds opt-in skills that aren't part of the core workflow but layer on top of it. Currently includes `bidirectional-differential` for auditing EARS↔code coherence on a chosen scope. See [`plugins/lid-experimental/README.md`](plugins/lid-experimental/README.md) for what's in it and how to use it. Install separately:

```
/plugin install lid-experimental@jszmajda-lid
```

**Using Cursor, Windsurf, GitHub Copilot, Aider, Continue, Junie, Codex, Zed, or other tools?** Drop a small rule file into your project that points the agent at an `AGENTS.md`. Copy-paste snippets for each tool are in [`docs/setup.md`](docs/setup.md).

Then just describe what you want to build. The methodology handles the rest. For existing codebases, see [Getting Started: Brownfield Project](#getting-started-brownfield-project).

> **LID uses LID on itself.** This repo is the canonical mature-project example — its own HLD, LLDs, EARS specs, and evals are in `docs/` and `plugins/*/skills/*/evals/`. If you want to see what LID-at-rest looks like on a real codebase, read the docs here. For a small, intent-only demo (HLD + LLDs + specs, no code — meant to be given to an agent to regenerate), see [`examples/urlshort/`](examples/urlshort/).

**Built on LID.** Editor plugins, CLIs, CI checkers, and more come from a growing third-party ecosystem — the minimal core leaves that tooling to others. Browse what people have built in [`EXTENSIONS.md`](EXTENSIONS.md) or via the [`linked-intent-development`](https://github.com/topics/linked-intent-development) topic; built something? [Add it.](EXTENSIONS.md)

## The Problem

Modern AI coding agents don't really write bugs anymore. What they write are *intent gaps* — places where the agent assumed you meant something different than you did. The biggest challenge in agentic development isn't getting code to work; it's making sure the agent builds the right thing.

This gets worse as systems grow. Every new session starts a capable but amnesiac programmer from scratch. Context windows help, but there's always a gap between what's in your head and what's in the agent's context. That gap is where intent drifts, and intent drift is where projects go sideways.

## The Arrow of Intent

The solution is to make intent explicit and traceable. There's a chain of documents that translates what you want into working software:

```
HLD → LLDs → EARS → Tests → Code
```

Each level translates the previous into more specific terms. They aren't independent documents — they're a single expression of intent at different levels of specificity. When you change your mind about something, the change flows *downstream* through the chain: update the design, then the specs, then the tests, then the code. Never the reverse.

This is the "arrow of intent." It means you don't ask the agent to "fix the bug" — you ask it to "update the arrow so this behavior is clearly specified, tested, and implemented." The documentation becomes the source of truth, not the code. Code is output. Intent is the artifact you maintain.

The linkage that holds the arrow together pays off twice. It's **navigation**: an agent walks from any behavior to the intent behind it in one `grep` per hop, without loading the whole project. And it's **attestation**: because every behavior cites a spec ID, "the code does what the design says" isn't something you take on faith — you, an audit pass, or a fresh agent with no context can check it mechanically. As agents write more of your code, review shifts from reading every line to verifying that what landed traces to what you meant. The linkage is what makes that check cheap.

For more background, see [The Arrow of Intent](https://loki.ws/code/2026/01/25/the-arrow-of-intent.html).

## How LID Differs from Other SDD Systems

Several spec-driven development (SDD) systems exist for agentic coding. They all share the insight that you should specify before you code. Where LID differs is in what happens *after*.

Most SDD systems are optimized for **the next change**: generate specs, plan tasks, implement, ship. The artifacts are scaffolding for delivery. Some have extensions for detecting drift or updating specs post-implementation, but the core workflow is a pipeline that ends at "done."

LID is optimized for **the project over time**. The design documents aren't scaffolding — they're the system's source of truth. Done well, you should be able to delete all tests and code and regenerate them from the HLD, LLDs, and EARS specs alone. That's the bar. If you can't, there's an intent gap somewhere, and closing it is the work.

| | Typical SDD | LID |
|---|---|---|
| **Primary goal** | Clear intent for the next change | Continuous truth for the whole project |
| **Design docs after implementation** | Reference material, may drift | The living source of truth — always current |
| **When specs and code disagree** | Sync them up (which direction?) | Specs win. Fix the code, or fix the spec and cascade. |
| **Tests and code** | The artifact you maintain | Output. Regenerable from intent. |
| **Scope** | Per-feature or per-change | Per-project, tracked across all components |

LID is also intentionally much simpler than other SDD systems. Where others reach for specialized agents, adversarial security reviews, multi-phase orchestration, CI guards, or reconciliation workflows, LID has two core plugins and a handful of markdown templates. The complexity lives in Claude, not in the tooling — we rely on the model's judgment as much as possible and focus the system on creating durable context that survives across sessions, compactions, and even model changes.

This comes from building products at AWS, where systems live for years and the biggest cost isn't building the wrong thing once — it's *maintaining* a system where nobody can explain why it does what it does. LID treats your coding agent as an English compiler: your design documents are the source, and everything downstream is compiled output.

The tradeoff is that LID requires discipline. You review HLDs and LLDs carefully. You close intent gaps through progressive application of arrow-maintenance. You don't skip the design phases because you "already know what to build." But when used consistently, it produces systems that are more coherent, more maintainable, and self-documenting — because the documentation *is* the system, and the code just happens to implement it.

## What's in here

**Two core Claude Code plugins** for linked-intent development, plus rule-file adapters for other agentic coding tools (see [`docs/setup.md`](docs/setup.md)):

| Plugin | What it does | When to use it |
|--------|-------------|----------------|
| **linked-intent-dev** | Structured design-before-code workflow: HLD → LLDs → EARS specs → Tests → Code | Every project. Consult for all code changes. |
| **arrow-maintenance** | Tracks spec-to-code coherence across large projects via `docs/arrows/` index | Projects too large to hold in one context window |

**One opt-in experimental plugin** with skills that have earned their place but aren't yet promoted into the core workflow. Experimental skills can be retired or promoted as real-world usage tells us where they belong:

| Plugin | What it does | When to use it |
|--------|-------------|----------------|
| **[lid-experimental](plugins/lid-experimental/README.md)** | Currently bundles `bidirectional-differential` — runs two parallel fresh Claude sessions on a chosen EARS+code pair (one reconstructs code from the EARS, the other reconstructs the EARS from stripped code) to surface intent the EARS doesn't state and unstated invariants the code encodes | When you want a deeper coherence check than `arrow-maintenance` provides, on a scoped slice of your specs. Requires `arrow-maintenance` overlay. |

See the experimental [plugin README](plugins/lid-experimental/README.md) for an end-user walkthrough; lifecycle and design rationale live in [`docs/intent/lid-experimental/lid-experimental-design.md`](docs/intent/lid-experimental/lid-experimental-design.md). Users on other agentic coding tools follow the same workflow by pointing their tool's rule-file system at an `AGENTS.md` in their project. The plugins automate phase gates and skill invocation; other tools rely on the agent reading the instructions on every turn. Experimental skills are Claude-Code-only in their first iteration.

## Installation (Claude Code)

For other tools, see [`docs/setup.md`](docs/setup.md).

Inside Claude Code:

```
/plugin marketplace add jszmajda/lid
```

Then install the plugins you need. Choose "project" scope to share with your team:

```
/plugin install linked-intent-dev@jszmajda-lid
/plugin install arrow-maintenance@jszmajda-lid
```

If you want the experimental skills (currently `bidirectional-differential`), install that plugin too — it's separate from the core install on purpose. The [experimental plugin README](plugins/lid-experimental/README.md) walks through what's in it and when to reach for it.

```
/plugin install lid-experimental@jszmajda-lid
```

After installing, run the setup skill to configure your project:

```
/linked-intent-dev
```

This creates your `docs/` directory structure and adds the required directives to your project's `CLAUDE.md`. If you want `AGENTS.md` as an alias for other agentic coding tools, see [`docs/setup.md`](docs/setup.md) — a symlink or one-line import is all it takes.

## Getting Started: Greenfield Project

You're starting something new. Here's the workflow:

### 1. Run setup

```
/linked-intent-dev
```

This creates `docs/high-level-design.md` and `docs/intent/` (one folder per design node, specs beside each design doc) and appends LID directives to your project's `CLAUDE.md` (which Claude Code reads). If you also use Cursor, Windsurf, Codex, or another AGENTS.md-honoring tool, [`docs/setup.md`](docs/setup.md) shows how to alias `AGENTS.md` to the same content. It asks which mode you want — **Full LID** (whole project) or **Scoped LID** (a bounded piece of a larger project, with glob patterns declaring what's in scope). For a very small project it also offers to keep the whole design in `docs/high-level-design.md`, with no folders and no stop at each phase. An area gets its own folder when the project outgrows the file.

### 2. Design before you code

Start by telling your agent what you want to build. On Claude Code the linked-intent-dev skill activates automatically; on other tools the agent follows the workflow by reading your project's `AGENTS.md`. Either way, the phases are the same, and in Claude Code the skill **stops for your review after each one**:

**Phase 1 — HLD check.** For new projects or architectural changes, the agent sketches 2–3 competing trade-off options and asks you to pick. Then drafts the full HLD. You review and approve before moving on.

**Phase 2 — LLD check or draft.** For each component, the agent writes (or updates) a detailed LLD covering data models, error handling, decisions, and open questions. After drafting, it runs an **LLD-level edge-case probe** — "what happens when..." questions targeting gaps inside this LLD. You triage which gaps to fix. You review.

**Phase 3 — EARS specifications.** The agent generates testable requirements with semantic IDs like `AUTH-UI-001`. Each spec is something you can point at and say "is this implemented?" After drafting, it runs **post-draft consistency verification** — coverage (behaviors without specs?), contradiction, implicit scoping. You review.

**Phase 4 — Intent-narrowing edge audit.** Distinct from Phase 2: this looks *across* the whole specification for places where the agent's interpretation could diverge from what you meant — cross-segment interactions, namespace ambiguity, composition of specs. This is the edge where LID's value lives.

**Phase 5 — Tests first.** Tests are written *before* code, per the HLD's intent-preloading rationale. Tests carry `@spec` annotations citing the EARS IDs they verify. No code until tests exist and fail in the expected way.

**Phase 6 — Code.** Implementation follows. Code carries `@spec` annotations at the *entry point of the behavior's implementation graph* — the topmost function or module that owns the behavior, not every helper. On completion, coherence verification runs (tests pass, annotations resolve to real specs, LLD matches HLD).

### 3. Build with traceability

Code gets `@spec` annotations linking back to requirements:

```typescript
// @spec AUTH-UI-001, AUTH-UI-002
export function LoginForm({ ... }) { ... }
```

Tests reference specs too. This creates a traceable chain from requirements to code to tests, walkable in one `grep` per hop — and checkable the same way: one search on a spec ID returns everything that cites it, which is how you verify the agent's work instead of re-reading it.

### 4. Keep it coherent

When requirements change (they always do), the workflow cascades changes downward: update the HLD → review LLDs → review specs → review tests → review code. Within one arrow segment (an LLD and its downstream), cascade runs freely. It also follows reliance across segments: the agent searches for whatever relies on what changed, including the `## Relies on` entries in other design docs, and adjusts those parts as part of the same change. It pauses to ask only when how a part should adjust is unclear, or before deciding something new for another part of the design — real LLDs are uneven, and a new decision pushed across a boundary spreads incoherence. (On Claude Code the skill enforces the pause; elsewhere the agent honors it by reading `AGENTS.md`.)

Docs always reflect *current* intent, not history. Delete obsolete specs rather than marking them; git preserves history.

### 5. Fix bugs by walking the arrow

Bugs aren't a special case. Find where behavior diverged from intent, decide whether intent needs to change / is wrong / was never expressed, and cascade from there. Fixing code without walking the arrow is a bypass — Claude Code's skill warns but doesn't block; other tools rely on you noticing.

## Getting Started: Brownfield Project

You have an existing codebase and want to bring structure to it. This works bottom-up — understanding what exists before documenting it.

### 1. Install and set up

Brownfield bootstrap is a Claude-Code-only flow today — `arrow-maintenance`'s `/map-codebase` skill orchestrates multi-phase codebase reading that other tools' rule systems can't drive. Install both plugins, then run setup:

```
/plugin install linked-intent-dev@jszmajda-lid
/plugin install arrow-maintenance@jszmajda-lid
/linked-intent-dev
```

Once the mapping is done, the resulting `docs/` tree and `AGENTS.md` work in any agentic coding tool — you're back on the tool-agnostic path.

### 2. Map the codebase

```
/arrow-maintenance:map-codebase
```

**Token-intensive by design.** Accurate mapping means reading actual code, not guessing from filenames. Worth warning you upfront. The command asks whether to map the whole project (Full LID) or specific parts (Scoped LID) at invocation, then walks through six phases, stopping at each for your review:

**Phase 1 — Sweep (reconnaissance).** Claude (or parallel subagents if you enable them) reads *every file* in the declared scope and produces a structured per-file summary: purpose, exports, dependencies, data shapes, side effects, role, observations. No segmentation attempted at this stage.

**Phase 2 — Lens selection.** Claude proposes 3–5 *fundamentally different* clusterings of your code, each using a distinct lens (data flow, user-facing capability, domain concept, behavioral boundary, or an unconventional one). Anti-pattern lenses (frontend/backend split, files-that-deploy-together, team ownership, generic utils) are explicitly excluded — they produce clusters that track artifacts, not intent. You pick a lens.

**Phase 3 — Slicing granularity.** Within your chosen lens, Claude proposes 2–3 slicing variations — coarse (3–4 segments), medium (6–8), or fine (10+). Fewer segments = fewer LLDs to maintain; more segments = precise scoped tracking. You pick.

**Phase 4 — User reconciliation.** Claude presents the final clustering. You approve, modify segment boundaries, or combine/split. This is where your latent intent meets the agent's interpretation — the most valuable step in the whole flow.

**Phase 5 — Artifact generation.** For each approved segment, Claude drafts a skeleton LLD, an EARS spec file, an arrow doc, and an `index.yaml` entry — with a STOP after each sub-step. Brownfield LLDs use the *standard* LLD template (no separate brownfield format); content carries `[inferred]` markers in the Decisions table and Open Questions for observed-but-unexplained behaviors. As you confirm or refute inferences, the markers come out.

**Phase 6 — Terminal verification.** Claude runs `/update-lid` to configure the project's `CLAUDE.md`, then issues a flesh-out prompt directing you to fill in skeleton LLDs and EARS specs segment-by-segment via the `linked-intent-dev` workflow. Partial arrows propagate incoherence, so this prompt isn't optional.

### 3. Work with arrows

After mapping, you have a navigable index of your codebase. At the start of any work session, the agent reads `docs/arrows/index.yaml` first to find unblocked work. Per-segment arrow docs point at their LLD, EARS specs, tests, and code — you don't load the whole project to orient.

Arrow segment statuses:

| Status | Meaning |
|--------|---------|
| UNMAPPED | Not yet explored |
| MAPPED | Structure known, specs not verified against code |
| AUDITED | Specs verified — implementation status understood |
| OK | Fully coherent |
| PARTIAL / BROKEN / STALE / OBSOLETE / MERGED | Other states; see arrow-maintenance skill |

Run `/arrow-maintenance` anytime to audit the overlay: it detects reference rot, spec-to-code drift, uncovered behavioral specs, stale segments, orphan files, and *reverse orphans* (`@spec` annotations pointing to spec IDs that don't exist). Unambiguous findings are fixed in place; ambiguous ones are surfaced for you to decide.

For large projects, declare a coherence-check script in `AGENTS.md`'s `## LID Tooling` section — arrow-maintenance delegates deterministic checks to it for speed. A reference Node implementation ships with the plugin; Python/bash/any-language equivalents work identically.

## Quick Reference (Claude Code slash commands)

| You want to... | Run... |
|----------------|--------|
| Start a new project (greenfield) | `/linked-intent-dev` + description of what to build; the workflow bootstraps LID as part of Phase 1 |
| Update LID config, reconcile drift, or change mode | `/linked-intent-dev:update-lid` |
| Review how well your project applies LID's principles (advisory, edits nothing) | `/linked-intent-dev:lid-coach` |
| Map an existing codebase | `/arrow-maintenance:map-codebase` |
| Audit the arrow overlay for drift | `/arrow-maintenance:arrow-maintenance` |
| Start a new feature | Just describe it — linked-intent-dev activates automatically |
| Fix a bug | Just describe it — the agent walks the arrow to find where intent diverged |
| Run a bidirectional differential audit on EARS↔code (opt-in, requires `lid-experimental` plugin) | `/lid-experimental:differential-audit` |

On other tools, the setup step is one-time (copy the adapter file from [`docs/setup.md`](docs/setup.md) into your project); the rest happens in normal prompting.

## Reference implementations and validation

- **LID-on-LID**: this repo applies LID to itself. Read `docs/high-level-design.md`, `docs/intent/linked-intent-dev/linked-intent-dev-design.md`, and `docs/intent/arrow-maintenance/arrow-maintenance-design.md` to see the intent tree. EARS specs live beside each design doc as `{node}-specs.md` under `docs/intent/`.
- **Eval suite**: each behavioral skill has a test harness at `plugins/*/skills/*/evals/evals.json` with spec_id-tagged assertions. Iteration 1 results in `plugins/*/skills/*-workspace/iteration-1/benchmark.md` — with-skill runs at 100%, delta of +36% to +56% over unguided baseline.
- **Example project**: [`examples/urlshort/`](examples/urlshort/) — a URL shortener specified as HLD + LLDs + EARS specs with no code. Clone the directory, install the plugins, and ask Claude to generate an implementation that satisfies the specs. Run the same prompt twice and you should get two working implementations — possibly in different languages. Demonstrates code plasticity.
- **Complete exemplar**: [portfolio-tracker](https://github.com/jszmajda/portfolio-tracker) — a real, public project built with LID end-to-end: a design tree, 350 EARS specs, `@spec`-cited tests and code, and a CI gate that fails the build unless every spec is cited by at least one test and every citation resolves to a defined spec. Its README opens with a five-file guided tour down one arrow segment.

## License

MIT — See [LICENSE](LICENSE)
