# LID — Common adoption patterns and questions

A load-on-demand knowledge layer for the `lid-coach` skill. When the user asks how to use LID for a specific situation, draw on these framings and answer in your own voice — don't lecture from the file. The aim is to give the user the *shape* of a good answer; specific tools and filesystem layouts are theirs to decide.

The patterns below are the ones that have come up most often. If a question doesn't fit any of them, reason from LID's principles (in the SKILL.md body) and from the project under discussion. When you're genuinely unsure, say so and think through the specifics with the user.

---

## Which command do I run? `/linked-intent-dev` vs `/map-codebase` vs `/update-lid`

**The question.** "I'm starting LID on a new project / on an existing codebase / on a brownfield mess. Which command do I run?"

**The shape that works.** Three commands, three situations:

- **Greenfield** (fresh project, you want to start building something): run **`/linked-intent-dev`** with a description of what you want to build. The workflow's Phase 1 bootstraps LID configuration as a sub-step (asks what the project is for, proposes a mode, creates the design files, adds the directives to the instruction file) and then walks the change forward through HLD → LLD → EARS → Tests → Code. The user invokes the workflow; setup happens as part of getting to Phase 1.

- **Brownfield, small or familiar**: run **`/linked-intent-dev`** and describe the first feature/change you want to make on the existing code. The workflow handles bootstrap as part of Phase 1 the same way, and you author the HLD and LLDs by hand as you go. Lower token cost than `/map-codebase`, and your familiarity with the system usually beats the agent's reverse-engineering — the rationale-and-intent layer lives in your head, and no reconnaissance pass will recover it.

- **Brownfield, large or unfamiliar**: run **`/map-codebase`**. The agent does the inventory and lens-based clustering, walks you through reconciliation, and produces skeleton HLD/LLDs/EARS that you flesh out. This is the right tool when the codebase is too big to hold in your head or when you've inherited code without inheriting the intent. `/map-codebase` calls `/update-lid`'s bootstrap branch at its terminal step, so LID configuration is handled.

- **Brownfield, you want skeleton docs to start from even though you know the system**: `/map-codebase` is still a legitimate choice. It costs tokens but gives you a starting point that's faster than writing from scratch. Treat the skeletons as drafts.

- **Already LID-configured and needing reconciliation**: run **`/update-lid`** to fix drift, refresh the instruction file's directives, change modes, or migrate scope. The skill state-dispatches; on a configured project it reconciles. (On an unconfigured one it bootstraps — same command — but greenfield users typically reach for `/linked-intent-dev` because they want the workflow, not just the directories.)

**Other commands on an already-LID-configured project:** **`/arrow-maintenance`** for structural drift (orphans, reverse orphans, adjacent-level coherence) and **`/lid-coach`** for principle-level review. `/map-codebase` is rarely the right tool on an already-configured project unless a large new chunk of un-mapped code has appeared.

**The minimum question to ask the user.** "Are you starting a code change, mapping existing code, or just updating LID config?" The answer points at one of the three commands above.

---

## Multi-repo projects with shared intent

**The question.** "My project lives in several separate git repos that share intent — a frontend, a backend, a shared library, maybe infra. How should I organize LID across them?"

**The shape that works.** A **container repo** holds the cross-repo intent (system-level HLD, per-component LLDs at the system level, maybe shared scripts). The sub-repos are cloned as children of the container directory and gitignored from it. Each sub-repo remains a normal independent git repo with its own complete arrow inside it. Sketch:

```
my-system/                              # container repo: holds cross-repo intent
├── CLAUDE.md                           # LID directives for the system
├── docs/
│   ├── high-level-design.md            # system-level HLD
│   └── intent/{frontend,backend,…}/      # one folder each: how that sub-repo fits the system
├── bin/setup                           # convenience: clones the sub-repos
├── .gitignore                          # ignores frontend/ backend/ shared/
└── (sub-repos cloned here, and gitignored)
    frontend/                           # its own git repo with its own arrow
    backend/
    shared/
```

Each sub-repo's HLD carries a one-line upstream pointer back to the container's HLD ("this is the frontend of *my-system*; see ../docs/high-level-design.md"). The container's LLDs describe how each sub-repo fits the larger system; the sub-repo's own arrow handles the component's internals. The agent works from the container directory and reads/writes files across sub-repos as ordinary subdirectories. Commits happen per-repo as normal.

**Why not git submodules.** Submodules pin a sub-repo at a specific commit SHA in the superproject, which creates three failure modes that hurt LID specifically: (1) detached-HEAD by default — easy to commit to nothing and lose work; (2) two-step commit dance — update a submodule, then commit the pointer-SHA bump in the superproject, and forgetting the second step silently rots the superproject's view of the submodule; (3) `.gitmodules`, the superproject's pointer SHA, and the submodule's actual HEAD all drift independently. From a LID perspective the superproject pointer SHA is *exactly* the historical-narration pattern *docs carry current intent* flags — every superproject commit captures "submodule X was at SHA Y on this date," which is history pinned in the doc tree rather than in each repo's own log.

**Tooling.** Plenty of multi-repo orchestration tools exist if a hand-written `bin/setup` (a list of repos plus a clone loop) gets unwieldy. LID has no opinion on which to use; pick whatever fits the team. The pattern doesn't depend on tooling — it's a shape, not a tool stack.

**When to consider monorepo migration instead.** If the team owns all the repos, releases them together, and reviews them as a unit, a true monorepo (one repo with subdirectories) often beats the container pattern — LID then runs as in any single-repo project. Multi-repo earns its complexity when teams, release cadences, or access controls actually differ across the components.

---

## PRDs and product-requirement docs

**The question.** "Where do product requirements fit in LID? My PM writes PRDs (or PRFAQs), and I want them to be part of the arrow somehow."

**The shape that works.** The HLD is the root of truth for what a project is, as LID's own HLD (*Product documents and the HLD*) puts it. Many projects have no product document at all, often because one person leads the product and the engineering. When a PRD exists, it often comes first and is an input to the HLD: its problem, users, and measures of success feed the HLD's Problem, Target Users, and Goals sections, written for the project at hand. Most of what the PRD set out to say ends up in the HLD, in a form the agent can build from directly. Once the HLD exists, the project's intent flows down from it.

**Keeping the PRD as its own layer.** Where ownership makes it worth keeping the PRD separate, for example when a product team owns it and the HLD answers to it, store it in the project as a layer of intent above the HLD: `PRD → HLD → LLDs → EARS → Tests → Code`. HLD decisions then trace back to PRD goals. The HLD stays the root of the design tree either way. This layer is an option, not the default, so don't recommend it for a project where one person owns both the product and the design.

**Location.** LID doesn't prescribe one. A single `docs/product/` doc, per-feature PRDs each referenced from the HLD, a `PRD.md` at the root: all fine. The instruction file (AGENTS.md or CLAUDE.md) should say where they live, so the agent reads them.

**Working with the PM.** Where a separate product person writes the PRD, the most useful adoption pattern is to **pair the engineering lead and the PM on both the PRD and the HLD**. Pair-writing is faster than passing drafts back and forth, and it keeps the two documents coherent.

**Coach behavior.** When the project keeps a PRD as its own layer, the coach treats it as the upstream-most layer for intent-tree alignment: a PRD claim that doesn't flow into the HLD is an intent gap at the top of the arrow, worth surfacing as a finding. When there's no PRD, the HLD is the top, and the coach doesn't suggest adding one.

---

## Mode fit — when to change modes

**The question.** "I started in Scoped mode and the LID-covered area has grown — should I switch to Full?" / "I'm in Full mode but only one subsystem is really active in LID — should I scope down?" / "My design is all in one file. When is that no longer enough?" / "Full is more than my project needs. Can I use Lite?"

**The shape that works.** **Full** suits a whole project whose intent needs room to explain. **Lite** suits a whole project whose intent is simple to explain, however many rules it has: the design is one file, and the phases run without review stops. **Scoped** suits part of a larger project.

A Lite project should consider Full when its intent has outgrown the file: an idea shapes several components and has no home, groups of people want different things, or a component needs more explaining than a few paragraphs can give (the `linked-intent-dev` skill's `references/lite-mode.md` § When a project has outgrown Lite). The file's length isn't a cue. A user who only wants the review stops can have them by asking, and stay in Lite.

Cues that a Scoped project should consider Full:

- The scope list in `## LID Scope` covers most of the repo.
- Out-of-scope areas are accumulating arrow artifacts anyway (LLDs, specs) without being declared in scope.
- The team is doing LID-style cascade across the whole repo regardless of the marker.

Cues that a Full project should consider Scoped:

- Most LLDs and specs are concentrated in one subsystem; the rest of the repo is visibly non-LID.
- The Full-mode rigor is producing nag-level friction for areas no one actually treats as LID.
- A new contributor would be confused by the gap between the directives and what the repo actually does.

**Mechanics.** `/update-lid` handles three moves. Lite → Full turns the file's opening into the HLD and each section into a folder, all at once, with no spec ID changed; deepening the design can wait. Scoped → Full migrates arrow artifacts from scope-local paths to the standard Full positions (the skill walks overlaps with the user). Full → Scoped is a mode-marker change plus an explicit scope declaration; arrows stay where they are. No path is defined into Lite, or from Lite to Scoped: a project chooses Lite when LID is set up in it. Changing the bullet by hand would only have every LID skill look for the design where it isn't.

**Coach behavior.** Mode-fit is a review dimension. The coach surfaces a recommendation when the cues above point one way clearly, but treats the declared mode as authoritative unless the gap is significant.

---

## Upstream ownership — "this feels uncomfortable"

**The question.** "Adopting LID feels like letting go of the code. I used to know my system because I'd written every line; now the agent writes most of it and I feel less in control."

**The shape of a useful answer.** The discomfort is the cue that **ownership is moving upstream**. In pre-agentic coding, developers implicitly tracked intent in the code itself — the code was both the artifact of attention and the artifact of work. With agentic coding, the agent produces the code, and the developer's attention has to attach somewhere — the natural place is upstream, in the designs and the specs that carry them. LID is the scaffolding that makes the new location legible.

What this means in practice: the developer's job is to say what they mean, answer the agent's questions, and check that the design and the specs say it. The agent drafts them and carries each change down. The code is compiled output of the specs — important, reviewable, but no longer the artifact where intent lives. The discomfort that comes from "letting go of code details" is usually a misread of what's happening: you're not losing track of your system, you're moving where the system is *expressed*. Once that shift settles, the discomfort tends to subside — developers find they can reason about more of the system at a higher level than they ever could when intent lived only in the code.

This isn't a behavior to enforce; it's a reframe to offer when the discomfort comes up. The coach can name it; the user adopts (or doesn't) at their own pace.

---

## Splitting an arrow segment that grew too large

**The question.** "One of my LLDs has become a sprawl — it covers too much, the specs under it have lost focus, and I'm not sure how to break it up."

**The shape that works.** First ask whether the parts share design (a schema, a contract, a model). If they do, **promote** the LLD: it becomes a sub-HLD that keeps the shared design and parents a leaf LLD for each part, with the specs re-homed under the deeper paths. If they don't, split it into siblings as below. In a Lite project, a section that needs parts of its own is a sign that the project has outgrown the file (*Mode fit*).

Splitting an arrow segment is a **lifecycle event** (the same family as merging or renaming). The mechanics:

1. **Identify the natural seam.** A segment that's too big almost always contains two intent components that share a prefix by accident. Find where the seam is — what behaviors group together naturally, what specs cluster around different surfaces.
2. **Create the new LLD.** Move the relevant content from the original to the new file. Update Decisions & Alternatives and Open Questions per-segment.
3. **Move or re-prefix specs.** Specs that move to the new segment get a new `{FEATURE}` prefix. **IDs do not move** — when you re-prefix, the old IDs are deleted and new IDs are issued for the new segment. (Spec ID stability is per-segment; renaming the prefix is a write of a different spec.) Walk references across code, tests, and other docs.
4. **Update cross-references.** The original LLD references the new one for the split-out behaviors; the new LLD references the original for the parent context.
5. **If the project uses arrow-maintenance,** record the split in `index.yaml` (the new segment gets its own entry; both segments reference each other in their detail docs).

**When to defer.** If the segment is in the middle of an active change, don't split mid-edit. Get to a clean cascade boundary first, then split. Splits done during ongoing work tend to leave half-migrated specs and broken references.

**Coach behavior.** A finding that an LLD has grown to cover multiple intent components is a granularity-dimension finding — surface the seam you notice and recommend a split or a promotion rather than attempting it inside the coach run (the coach is advisory; lifecycle events are user-driven).

---

## Validating a cascade with a cold-read subagent

**The question.** "I just made a cascading change — renamed a skill, restructured a section, updated several specs and their downstream artifacts. How do I know I haven't missed anything? Stale references, leftover terminology, broken cross-references?"

**The shape that works.** **Spawn a context-free subagent and have it review the cascade.** The agent that made the changes has the conversation context — it knows what the new design is *supposed* to look like, which is exactly what makes it bad at spotting where the new design didn't land. A subagent invoked fresh, with no chat history, reads the files as they actually are and is well-positioned to catch leftovers a future session would also have stumbled over.

This is the same principle as the coach's cold-read pass (*docs carry current intent, written to be read cold*), applied to the implementation layer rather than the doc-review layer. The subagent IS the future session that has to read the cascade cold, so wherever it gets confused, the cascade needs work. A clean read means it found nothing, which doesn't prove that nothing was missed.

**How to brief the subagent.** This is a search for what a change you've just made left behind. It's separate from the review of the whole design that the workflow runs when a design changes, whose reader isn't told what changed.

- **Tell it what changed.** Give it a summary of the cascade: what was renamed, what was added, what was removed. The subagent needs enough context to know *what to look for* without inheriting your conversation context. Be explicit about which old-name mentions are intentional retrospective callouts (in Decisions tables, or tests checking that a retired name is no longer accepted) so it doesn't flag them.
- **Ask it to look broadly.** Beyond the specific changes, ask it to flag *anything* that smells vestigial or inconsistent. The subagent often catches things you didn't anticipate — that's the value of a fresh context.
- **Scope it.** Name the directories to audit and the directories to skip (e.g., generated output, historical snapshots, legacy `docs/planning/` if present).
- **Structured report, no fixes.** Ask for everything it finds, briefly, grouped by category (rename leftovers, terminology stragglers, broken cross-references, LLD/code misalignments, spec-coverage mismatches, other) with file paths and line numbers. Do not let the subagent edit — its job is to find, and yours is to check what it found against the files, and show the person what needs them.

**When to reach for this.**

- After a multi-file rename or refactor where ≥3 files are affected.
- After a cascade that propagates an HLD change downward through LLD → specs → tests → code → arrow docs.
- Before declaring substantial work "complete" — equivalent to asking a colleague to look at your PR before merging.
- When you notice a single straggler and suspect there might be others — finding one inconsistency often means there's a cluster.

**Cost note.** Subagents consume tokens; this isn't a routine move for every small change. Reserve it for substantive cascades where the cost of a missed straggler is high — when the cascade touches user-facing names, public command names, or load-bearing terminology.
