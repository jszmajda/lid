# Linked-Intent Development

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Stars](https://img.shields.io/github/stars/jszmajda/lid?logo=github&label=stars)](https://github.com/jszmajda/lid/stargazers)
[![Works with Claude Code](https://img.shields.io/badge/works%20with-Claude%20Code-d97757?logo=anthropic&logoColor=white)](#quickstart)
[![Website](https://img.shields.io/badge/site-linked--intent.dev-1f6feb)](https://linked-intent.dev)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Built with LID](https://img.shields.io/badge/built%20with-LID-8957e5)](docs/high-level-design.md)

LID (Linked-Intent Development) is a way of working with coding agents so that what gets built is what you meant, including what you hadn't thought to say. The agent asks about what matters before building on it, and writes your answers into a design kept in the project. Specs, tests, and code are built from that design and checked against it, and when something new disagrees with it, the agent works out with you which is right.

Works with any coding agent that reads per-project instructions.

## Quickstart

**Using Claude Code?** Install the plugins — richest integration, auto-invoking skills, slash commands:

```
/plugin marketplace add jszmajda/lid
/plugin install linked-intent-dev@jszmajda-lid
/plugin install arrow-maintenance@jszmajda-lid
/linked-intent-dev
```

**Optional:** the `lid-experimental` plugin adds opt-in skills that aren't part of the core workflow but layer on top of it. It currently holds `bidirectional-differential`, for auditing EARS↔code coherence on a chosen scope, and `review-depth`, for having fewer review stops below a level you choose. See [`plugins/lid-experimental/README.md`](plugins/lid-experimental/README.md) for what's in it and how to use it. Install separately:

```
/plugin install lid-experimental@jszmajda-lid
```

**Using Cursor?** It runs the same plugins: see [the Cursor section of `docs/setup.md`](docs/setup.md#cursor).

**Using Windsurf, GitHub Copilot, Aider, Continue, Junie, Codex, Zed, or other tools?** Put an `AGENTS.md` in your project. Many tools read it as it is, and the rest need a small rule file that points the agent at it. Copy-paste snippets for each tool are in [`docs/setup.md`](docs/setup.md).

Then just describe what you want to build. The methodology handles the rest. For existing codebases, see [Getting Started: Brownfield Project](#getting-started-brownfield-project).

> **LID uses LID on itself.** This repo is the canonical mature-project example — its own HLD, LLDs, EARS specs, and evals are in `docs/` and `plugins/*/skills/*/evals/`. If you want to see what LID-at-rest looks like on a real codebase, read the docs here. For a small, intent-only demo (HLD + LLDs + specs, no code — meant to be given to an agent to regenerate), see [`examples/urlshort/`](examples/urlshort/).

**Built on LID.** Editor plugins, CLIs, CI checkers, and more come from a growing third-party ecosystem — the minimal core leaves that tooling to others. Browse what people have built in [`EXTENSIONS.md`](EXTENSIONS.md) or via the [`linked-intent-development`](https://github.com/topics/linked-intent-development) topic; built something? [Add it.](EXTENSIONS.md)

## The Problem

Modern AI coding agents don't really write bugs anymore. What they write are *intent gaps* — places where the agent assumed you meant something different than you did. The biggest challenge in agentic development isn't getting code to work; it's making sure the agent builds the right thing.

This gets worse as systems grow. Every new session starts a capable but amnesiac programmer from scratch. Context windows help, but there's always a gap between what's in your head and what's in the agent's context. That gap is where intent drifts, and intent drift is where projects go sideways.

## What LID Is For

LID's job is to make sure that what gets built is what you meant, including what you hadn't thought to say, and that it stays true and coherent as the system grows.

Code says what a system does. It can't say what the system is for, whom it serves, what was ruled out, or what would count as failure with every test passing. You know those things, but you won't hand all of them over: some seem too obvious to mention, and some you only notice when you see the wrong thing built. Bringing them out takes a process, and the work comes down to three jobs:

- **Draw intent out.** The agent asks about concrete cases ("Suppose overdue returns fall by half, but some families stop borrowing. Is the late fee a success?"), and asks before it settles a choice you'd care about. When several requests share a reason, it offers that reason back as a tenet, a line that can settle choices nobody has met yet. When you leave a choice to it, the design marks that choice `[inferred]` until you confirm it. A section nobody has worked through says "not yet specified".
- **Keep it true.** A change in one place is carried into everything that relies on it. When you ask for something that contradicts what's written, the agent shows you both sides and asks which is right.
- **See it realized.** What's built should be what you meant, with nothing you didn't mean and nothing you meant left out. Tests and code trace back to the design, so you can check them against it.

No check can show that everything you meant has been written down. So the agent keeps asking, a little at a time, as you work.

## The Arrow of Intent

The solution is to make intent explicit and traceable. There's a chain of documents that translates what you want into working software:

```
HLD → LLDs → EARS → Tests → Code
```

Each level translates the previous into more specific terms. They aren't independent documents — they're a single expression of intent at different levels of specificity. When you change your mind about something, the change flows *downstream* through the chain: update the design, then the specs, then the tests, then the code. Never the reverse.

This is the "arrow of intent." It means you don't ask the agent to "fix the bug" — you ask it to "update the arrow so this behavior is clearly specified, tested, and implemented." The documentation becomes the source of truth, not the code. Code is output. Intent is the artifact you maintain.

The linkage that holds the arrow together pays off twice. It's **navigation**: an agent walks from any behavior to the intent behind it in one `grep` per hop, without loading the whole project. And it's **attestation**: because every behavior cites a spec ID, one search puts the requirement beside the tests and code that claim to meet it, so you, an audit pass, or a fresh agent with no context can check them against each other. As agents write more of your code, review shifts from reading every line to verifying that what landed traces to what you meant. The linkage is what makes that check cheap.

For more background, see [The Arrow of Intent](https://loki.ws/code/2026/01/25/the-arrow-of-intent.html).

## How LID Differs from Other SDD Systems

Several spec-driven development (SDD) systems exist for agentic coding. They all share the insight that you should specify before you code. Where LID differs is in what happens *after*.

Most SDD systems are optimized for **the next change**: generate specs, plan tasks, implement, ship. The artifacts are scaffolding for delivery. Some have extensions for detecting drift or updating specs post-implementation, but the core workflow is a pipeline that ends at "done."

LID is optimized for **the project over time**. The design documents aren't scaffolding — they're the system's source of truth. Done well, you should be able to delete all tests and code and regenerate them from the HLD, LLDs, and EARS specs alone. That's the bar. If you can't, there's an intent gap somewhere, and closing it is the work.

| | Typical SDD | LID |
|---|---|---|
| **Primary goal** | Clear intent for the next change | What gets built is what you meant, and stays that way as the project grows |
| **Design docs after implementation** | Reference material, may drift | The living source of truth, updated with every change and questioned when something contradicts it |
| **When specs and code disagree** | Sync them up (which direction?) | Specs win. Fix the code, or fix the spec and cascade. Where the spec is still the agent's guess (`[inferred]`), it asks you. |
| **Tests and code** | The artifact you maintain | Output. Regenerable from intent. |
| **Scope** | Per-feature or per-change | Per-project, tracked across all components |

LID is also intentionally much simpler than other SDD systems. Where others reach for specialized agents, adversarial security reviews, multi-phase orchestration, CI guards, or reconciliation workflows, LID has two core plugins and a handful of markdown templates. The complexity lives in Claude, not in the tooling — we rely on the model's judgment as much as possible and focus the system on creating durable context that survives across sessions, compactions, and even model changes.

This comes from building products at AWS, where systems live for years and the biggest cost isn't building the wrong thing once — it's *maintaining* a system where nobody can explain why it does what it does. LID treats your coding agent as an English compiler: your design documents are the source, and everything downstream is compiled output.

The tradeoff is that LID requires discipline. You answer the agent's questions carefully, and review HLDs and LLDs carefully unless you've chosen to work without the reviews. You run `/lid-coach` and `/arrow-maintenance` from time to time, to find what no single change shows. You don't skip the design phases because you "already know what to build." But when used consistently, it produces systems that are more coherent, more maintainable, and self-documenting — because the documentation *is* the system, and the code just happens to implement it.

## What's in here

**Two core plugins** for Claude Code and Cursor, plus rule-file adapters for other agentic coding tools (see [`docs/setup.md`](docs/setup.md)):

| Plugin | What it does | When to use it |
|--------|-------------|----------------|
| **linked-intent-dev** | Draws out what you mean into a written design, builds from it, and keeps both true as the project changes: HLD → LLDs → EARS specs → Tests → Code | Every project. Consult for all code changes. |
| **arrow-maintenance** | Tracks spec-to-code coherence across large projects via `docs/arrows/` index | Projects too large to hold in one context window |

**One opt-in experimental plugin** with skills that are still being tried out. Each can be promoted into the core workflow or retired, as real-world usage tells us where it belongs:

| Plugin | What it does | When to use it |
|--------|-------------|----------------|
| **[lid-experimental](plugins/lid-experimental/README.md)** | `bidirectional-differential` runs two parallel fresh Claude sessions on a chosen EARS+code pair (one reconstructs code from the EARS, the other reconstructs the EARS from stripped code) to surface intent the EARS doesn't state and unstated invariants the code encodes. `review-depth` lets you declare how far down you want to review, and gathers the stops below that into one | When you want a deeper coherence check than `arrow-maintenance` provides, on a scoped slice of your specs (this needs the `arrow-maintenance` overlay), or fewer review stops without giving them all up |

See the experimental [plugin README](plugins/lid-experimental/README.md) for an end-user walkthrough; lifecycle and design rationale live in [`docs/intent/lid-experimental/lid-experimental-design.md`](docs/intent/lid-experimental/lid-experimental-design.md). Users on other agentic coding tools follow the same workflow by pointing their tool's rule-file system at an `AGENTS.md` in their project. The plugins automate phase gates and skill invocation; other tools rely on the agent reading the instructions on every turn. `bidirectional-differential` runs only under Claude Code.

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

If you want the experimental skills, install that plugin too — it's separate from the core install on purpose. The [experimental plugin README](plugins/lid-experimental/README.md) walks through what's in it and when to reach for it.

```
/plugin install lid-experimental@jszmajda-lid
```

After installing, run the setup skill to configure your project:

```
/linked-intent-dev
```

This creates your `docs/` directory structure and adds the required directives to your project's `AGENTS.md`, with `CLAUDE.md` as an alias of it. If you already have an instruction file, it adds them there. [`docs/setup.md`](docs/setup.md) covers other agentic coding tools.

## Getting Started: Greenfield Project

You're starting something new. Here's the workflow:

### 1. Run setup

```
/linked-intent-dev
```

The agent first asks what the project is for, unless your description already says what a good or bad result would be. Then it proposes one of three modes, and sets the project up once you agree:

| Mode | Suits | Where the design lives | Review |
|---|---|---|---|
| **Full** (default) | A whole project whose ideas need room | `docs/high-level-design.md` and `docs/intent/` (one folder per design node, specs beside each design doc) | The agent stops for you after each phase |
| **Lite** | A whole project that's simple to explain, however many rules it has | One file, `docs/design.md` | No review stops; the agent still asks about anything you'd care about and haven't settled |
| **Scoped** | One bounded piece of a larger project, declared with glob patterns | As in Full, for the piece in scope | As in Full |

You choose Lite when you set LID up. When the project's intent outgrows one file, `/update-lid` moves it to Full without changing a spec ID. The [HLD](docs/high-level-design.md#adoption-modes) has more on the modes.

### 2. Design before you code

Start by telling your agent what you want to build. On Claude Code the linked-intent-dev skill activates automatically; on other tools the agent follows the workflow by reading your project's `AGENTS.md`. Either way, the phases are the same, and in Claude Code the skill **stops for your review after each one**, unless the project is in Lite mode or you've said you don't want the stops:

**Phase 1 — HLD check.** For new projects or architectural changes, the agent sketches 2–3 competing trade-off options and asks you to pick. Then it drafts the HLD from what you've told it, and marks what nobody has worked through yet "not yet specified". You review and approve before moving on.

**Phase 2 — LLD check or draft.** For each component, the agent writes (or updates) a detailed LLD covering data models, error handling, decisions, and open questions. After drafting, it runs an **LLD-level edge-case probe** — "what happens when..." questions targeting gaps inside this LLD. You triage which gaps to fix. It works an example through from start to finish, so you can see what the design would do before you approve it. It also lists what else in the project relies on the decisions being changed. You review.

**Phase 3 — EARS specifications.** The agent generates testable requirements with semantic IDs like `AUTH-UI-001`. Each spec is something you can point at and say "is this implemented?" After drafting, it runs **post-draft consistency verification** — coverage (behaviors without specs?), contradiction, implicit scoping. You review.

**Phase 4 — Intent-narrowing edge audit.** Distinct from Phase 2: this looks *across* the whole specification for places where the agent's interpretation could diverge from what you meant — cross-segment interactions, namespace ambiguity, composition of specs. Where nothing you've said or written settles which reading you meant, it asks you.

**Phase 5 — Tests first.** Tests are written *before* code, per the HLD's intent-preloading rationale. Tests carry `@spec` annotations citing the EARS IDs they verify. No code until tests exist and fail in the expected way.

**Phase 6 — Code.** Implementation follows. Code carries `@spec` annotations at the *entry point of the behavior's implementation graph* — the topmost function or module that owns the behavior, not every helper. On completion, coherence verification runs (tests pass, annotations resolve to real specs, LLD matches HLD). The change's rules are broken on purpose, by a separate reader where your tool can start one, to see whether a test fails. Then the agent checks what it built against your tenets and against what you asked for.

**Working without the stops.** You can tell the agent not to stop, for one phase, for one change, or for every change. Every phase still runs in order, with its own checks. The agent still stops to ask about anything you'd care about that your words, the design, or a tenet doesn't settle. It gets your approval before it moves, overwrites, or deletes data, and finishes with a short report that shows the choices you left to it. The cost is that it can miss a choice you would have caught by reading the design before anything was built on it. You can have the stops back by asking.

### 3. Build with traceability

Code gets `@spec` annotations linking back to requirements:

```typescript
// @spec AUTH-UI-001, AUTH-UI-002
export function LoginForm({ ... }) { ... }
```

Tests reference specs too. This creates a traceable chain from requirements to code to tests, walkable in one `grep` per hop. It also shows you where to check the agent's work: one search on a spec ID returns the requirement, the tests that cite it, and the code that cites it. A citation is a claim, so the test, or you reading the two together, is what confirms it.

### 4. Keep it coherent

When requirements change (they always do), the workflow cascades changes downward: update the HLD → review LLDs → review specs → review tests → review code. Within one arrow segment (an LLD and its downstream), cascade runs freely. It also follows reliance across segments: the agent searches for whatever relies on what changed, including the `## Relies on` entries in other design docs, and adjusts those parts as part of the same change. It pauses to ask only when how a part should adjust is unclear, or before deciding something new for another part of the design (Lite mode leaves that second question out) — real LLDs are uneven, and a new decision pushed across a boundary spreads incoherence. (On Claude Code the skill enforces the pause; elsewhere the agent honors it by reading `AGENTS.md`.)

Docs always reflect *current* intent, not history. Delete obsolete specs rather than marking them; git preserves history.

Some problems only show when you look at the whole project. `/update-lid`, `/lid-coach`, and `/arrow-maintenance` do that, and when one hasn't run for more than a month, the agent may suggest it at the end of a change. Tell it to stop and it won't suggest them again.

### 5. Fix bugs by walking the arrow

Bugs aren't a special case. Find where behavior diverged from intent, decide whether intent needs to change / is wrong / was never expressed, and cascade from there. Fixing code without walking the arrow is a bypass — Claude Code's skill warns but doesn't block; other tools rely on you noticing.

## Getting Started: Brownfield Project

You have an existing codebase and want to bring structure to it. This works bottom-up — understanding what exists before documenting it.

### 1. Install and set up

Brownfield bootstrap is a Claude-Code-only flow today — `arrow-maintenance`'s `/map-codebase` skill orchestrates multi-phase codebase reading that other tools' rule systems can't drive. A small codebase you know well doesn't need it: run `/linked-intent-dev` with the first change you want to make, and the designs grow from there. Otherwise, install both plugins. The mapping sets LID up as it finishes, so there's nothing to run before it:

```
/plugin install linked-intent-dev@jszmajda-lid
/plugin install arrow-maintenance@jszmajda-lid
```

Once the mapping is done, the resulting `docs/` tree and `AGENTS.md` work in any agentic coding tool — you're back on the tool-agnostic path.

### 2. Map the codebase

```
/arrow-maintenance:map-codebase
```

**Token-intensive by design.** Accurate mapping means reading actual code, not guessing from filenames. Worth warning you upfront. The command asks whether to map the whole project (Full LID) or specific parts (Scoped LID) at invocation, then walks through six phases, stopping at each for your review. (If the project looks simple enough for Lite mode, it says so first, because Lite needs no mapping.)

**Phase 1 — Sweep (reconnaissance).** Claude (or parallel subagents if you enable them) reads *every file* in the declared scope and produces a structured per-file summary: purpose, exports, dependencies, data shapes, side effects, role, observations. No segmentation attempted at this stage.

**Phase 2 — Purpose and lens selection.** Claude asks one question about what the project is for, which code can't show. Then it proposes 3–5 *fundamentally different* clusterings of your code, each using a distinct lens (data flow, user-facing capability, domain concept, behavioral boundary, or an unconventional one). Anti-pattern lenses (frontend/backend split, files-that-deploy-together, team ownership, generic utils) are explicitly excluded — they produce clusters that track artifacts, not intent. You pick a lens.

**Phase 3 — Slicing granularity.** Within your chosen lens, Claude proposes 2–3 slicing variations — coarse (3–4 segments), medium (6–8), or fine (10+). Fewer segments = fewer LLDs to maintain; more segments = precise scoped tracking. You pick.

**Phase 4 — User reconciliation.** Claude presents the final clustering. You approve, modify segment boundaries, or combine/split. This is where your latent intent meets the agent's interpretation — the most valuable step in the whole flow.

**Phase 5 — Artifact generation.** For each approved segment, Claude drafts a skeleton LLD, an EARS spec file, an arrow doc, and an `index.yaml` entry — with a STOP after each sub-step. Brownfield LLDs use the *standard* LLD template (no separate brownfield format); the decisions and specs read out of the code carry `[inferred]` markers, because code shows what happens and not whether anyone wanted it, and Open Questions holds observed-but-unexplained behaviors. Claude asks you about the few readings in each segment that matter most. As you confirm or refute inferences, the markers come out.

**Phase 6 — Terminal verification.** Claude runs `/update-lid` to configure the project's instruction file, then issues a flesh-out prompt directing you to deepen the LLDs and confirm or correct the EARS specs segment-by-segment via the `linked-intent-dev` workflow. Partial arrows propagate incoherence, so this prompt isn't optional.

### 3. Work with arrows

After mapping, you have a navigable index of your codebase. At the start of any work session, the agent reads `docs/arrows/index.yaml` first to find unblocked work. Per-segment arrow docs point at their LLD, EARS specs, tests, and code — you don't load the whole project to orient.

Arrow segment statuses:

| Status | Meaning |
|--------|---------|
| UNMAPPED | Not yet explored |
| MAPPED | Structure known, specs not verified against code |
| AUDITED | Specs verified — implementation status understood |
| OK | No known drift, and all specs implemented |
| PARTIAL / BROKEN / STALE / OBSOLETE / MERGED | Other states; see arrow-maintenance skill |

Run `/arrow-maintenance` anytime to audit the overlay: it detects reference rot, spec-to-code drift, uncovered behavioral specs, stale segments, orphan files, and *reverse orphans* (`@spec` annotations pointing to spec IDs that don't exist). It puts its own index and arrow docs right, offers to fix what the designs settle, and brings you the rest to decide.

For large projects, declare a coherence-check script in `AGENTS.md`'s `## LID Tooling` section — arrow-maintenance delegates deterministic checks to it for speed. A reference Node implementation ships with the plugin; Python/bash/any-language equivalents work identically.

## Quick Reference (Claude Code slash commands)

| You want to... | Run... |
|----------------|--------|
| Start a new project (greenfield) | `/linked-intent-dev` + description of what to build; the workflow bootstraps LID as part of Phase 1 |
| Update LID config, reconcile drift, or change mode | `/linked-intent-dev:update-lid` |
| Review how well your project applies LID's principles (advisory: it leaves your design, specs, tests, and code alone) | `/linked-intent-dev:lid-coach` |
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
