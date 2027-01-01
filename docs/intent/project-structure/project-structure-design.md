---
parent: high-level-design
prefix: PROJ-STRUCT
---

# Project Structure

## Context and Design Philosophy

Project Structure owns the repository's meta-artifacts — the documents and configuration that describe the project as a whole rather than any one piece of it — the rules for how the plugins' files and versions are laid out for hosts, which the `packaging-checks` segment verifies before each merge, and the conventions every segment's spec files and eval suites follow. The artifacts fall into two groups.

Repo-meta artifacts:

- `CONTRIBUTING.md` — contributor onboarding
- `AGENTS.md` (canonical) and `CLAUDE.md` (symlink alias) — agent bootstrap entry point
- `docs/setup.md` — per-tool integration setup across the agentic-tool ecosystem
- `.claude-plugin/marketplace.json` and `.cursor-plugin/marketplace.json` — plugin marketplace manifests, one per first-class plugin host (Claude Code, Cursor)
- `CHANGELOG.md` — release history and per-version migration notes (canonical inside `plugins/linked-intent-dev/`, repo-root symlink alias)
- `.gitignore` — repository ignore rules, including the exclusion of regenerable eval run-output trees from version control
- `.claude/settings.json` — Claude Code settings shared by everyone working in this repository
- `LICENSE` — MIT license

Community-health artifacts:

- `CODE_OF_CONDUCT.md` — the behavioral standard for participation, at the repository root
- `SECURITY.md` — how to report a security concern, and the scope that concern carries against a project that ships no executable application code
- `CITATION.cff` — machine-readable citation metadata so the methodology can be cited
- `.github/` contribution templates — issue forms and the pull-request template that operationalize the `CONTRIBUTING.md` arrow-walk at the point of contribution

Three principles shape the component:

- **Single ownership for repo-meta surface.** Each artifact above describes the project as a whole. Distributing them across multiple LLDs would leave individual documents over-scoped (e.g., the marketing-site LLD reasoning about contributor mechanics) or unowned. One LLD covering all of them keeps the cascade coherent and the boundaries clean. Community-health files fold in under the same rule rather than spawning a separate governance component: they describe participation in the project as a whole, change rarely, and a dedicated component would be over-scoped for them.
- **Cross-tool one-source-of-truth.** Coding agents read different per-project rule files (Claude Code reads `CLAUDE.md`; many others read `AGENTS.md`; some need adapter snippets). The component resolves this with a single canonical `AGENTS.md`, `CLAUDE.md` as a zero-drift symlink, and `docs/setup.md` documenting per-tool adapter snippets that users drop into their own projects rather than shipping them from this repository.
- **Contributor surface as the operational face of HLD principles.** `CONTRIBUTING.md` codifies HLD Goal 2 (minimum-system) as a contributor-facing test (the gate question quoted from § Key Design Decisions / *Minimum-system discipline — the why*) and surfaces the variant arrow shapes from § *The arrow for LID itself* as a decision tree contributors walk by change type.

The component follows the content artifact pattern from HLD § Key Design Decisions / *The arrow for LID itself* (`HLD → LLD → EARS → content + assets`). Verification is the packaging checks (the `packaging-checks` segment: link integrity, JSON validity, symlink resolution, the frontmatter of shipped skill and command files, skill size and line length, version agreement, and host loading) plus dogfooding review when upstream HLD/LLDs change.

## Owned Artifacts

### `CONTRIBUTING.md`

Contributor onboarding for humans and (primarily) their coding agents. The first paragraph is a short human preamble pointing humans at their agents; the rest is agent-facing.

Sections:

- **The bar** — contributions follow LID; this repository is the canonical LID-on-LID reference, and all changes walk the arrow.
- **Trivial changes** — explicit carve-out for typo and grammar fixes, broken-link repairs, formatting, and stale external references. Anything that changes the meaning of intent is not trivial and walks the arrow.
- **Out of scope** — the principle (LID's territory is the structure of intent the agent compiles from) plus four declined categories (multi-agent orchestration, personas, development styles or ceremonies, task management or work tracking). The list is descriptive, not exhaustive — new proposals are judged against the principle.
- **Arrow variant by change type** — decision tree mapping change types to the variant arrow shapes from HLD § Key Design Decisions / *The arrow for LID itself*. Covers: changes to existing core plugins (with sub-cases for behavioral, pure-prose, and dual-mode skills); novel capabilities not in core (route to `lid-experimental`); HLD or methodology changes; site or content changes; and new tool adapters. Closes with the *tests when possible, dogfooding-or-justify when not* principle keyed to artifact variant.
- **Minimum-surface gate** — quotes the HLD's gate question (*"Can the existing surface absorb this, or is the agent about to absorb it anyway?"*) verbatim and routes novel capabilities at `lid-experimental` first.
- **Mechanics** — atomic-improvement framing (one PR equals one coherent intent change, walked end-to-end through whichever arrow phases it touches), propose-first guidance for new surface, PR-description conventions, and the packaging-checks command whose result line every pull request records (see the `packaging-checks` segment).
- **Release / versioning** — when a merge raises the shared version and by how much, and the release step that goes with it (see *Versions and releases* below).
- **Share a project you built** — how to add a project to the site's examples showcase: a pull request that adds one entry folder, opened with the example pull-request template. An entry is content within the `examples-showcase` segment's existing design, so adding one walks no arrow, and the maintainer records the packaging-checks line for it. The entry format itself belongs to `examples-showcase`; this section only routes contributors to it.

### `AGENTS.md` (with `CLAUDE.md` as symlink alias)

Per-repo invocation of the LID workflow. Names the repository's purpose, the plugin layer, the repository tooling under `tools/` (maintainer helpers such as the alternate-model eval runner and the packaging checks, which ship in no plugin), the editing guidelines for plugin files — one file per invocable name and the preferred frontmatter form (see *Skill and command files* below), and running the packaging checks before a pull request — the methodology workflow (`HLD → LLDs → EARS → Tests → Code`), the LID Mode declaration, and a navigation table to canonical doc locations. Read by every coding agent on entry to the repository.

`AGENTS.md` is canonical because it is the cross-tool convention. `CLAUDE.md` is a symlink resolving to `AGENTS.md`, so Claude Code (which reads `CLAUDE.md`) and tools that honor `AGENTS.md` natively (Codex CLI, Amp, Jules, JetBrains Junie's fallback path, Copilot, etc.) read identical content. The alternative, a one-line `CLAUDE.md` that imports the other file (`@AGENTS.md`), is documented in `docs/setup.md` for projects where symlinks are unavailable and for Claude-Code-first projects that prefer it; this repository uses the symlink.

### `.claude/settings.json`

The Claude Code settings every contributor's session gets in this repository, and nothing personal. It carries two things:

- **Every first-party plugin enabled** — `linked-intent-dev`, `arrow-maintenance`, and `lid-experimental` from this repository's marketplace. `AGENTS.md` makes the LID workflow mandatory here, so enabling its plugins for every contributor is dogfooding, not preference. `lid-experimental` is opt-in for LID's users, but this repository is where experiments are built and where the evidence for promoting or retiring them should first come from, so it runs them. Each experiment stays dormant or asks before acting: `review-depth` activates only when the instruction file declares a review depth, and the differential audit opens with a scoping conversation before it spends anything.
- **One permission: the alternate-model eval runner** — `Bash(tools/alt-model-evals/run_eval.py:*)`. The runner launches a coding agent with its tool permissions pre-granted, which a cautious agent-permission policy blocks by default; the committed rule lets any contributor's session run it without setup and records that the launch is intended (see the `alt-model-evals` segment).

Anything else — other plugins, broader permissions, personal tools — belongs in the untracked `.claude/settings.local.json`.

### `docs/setup.md`

Per-tool setup guide spanning the agentic-tool ecosystem. Four layers:

1. **First-class plugin hosts** — Claude Code and Cursor, each installing the LID plugins from its own marketplace (the richest path: auto-invoking skills, slash commands). Cursor's section frames the plugin install as the primary path and the rule-file adapter below as the lighter alternative for users who want the methodology without installing a plugin.
2. **Skills hosts** — opencode, which loads the same skills with no manifest: the user lists the core plugins' directories from a clone of this repository (`plugins/linked-intent-dev` and `plugins/arrow-maintenance`) under `skills.paths` in their opencode config, adds `plugins/lid-experimental` only to opt in to the experiments, and updates by pulling the clone. The section states what opencode does not load from the plugin layer: the command aliases, and on opencode 1.x the `disable-model-invocation` guard, so `lid-coach` and `map-codebase` are also model-invocable there. The `packaging-checks` segment's opencode run loads the plugins the same way, with the experiments included.
3. **The simple path** — a table of tools that honor a repo-root `AGENTS.md` natively without an adapter (Codex CLI, Amp, Jules, Pi, Zed, Cline, JetBrains Junie, Copilot in supported surfaces, Windsurf, and the broader `agents.md`-spec-compliant set). It also covers the vendored workflow doc: how a project gets it, and how some tools can be set to load it, or `AGENTS.md`, every time rather than choosing whether to follow a pointer.
4. **Per-tool adapter sections** — explicit rule-file snippets for tools that need or benefit from a separate file (Cursor's `.cursor/rules/lid.mdc` as the no-plugin alternative, Copilot's `.github/copilot-instructions.md`, etc.).

A newly supported tool joins the layer that matches how it reads LID: a first-class plugin host adds its marketplace manifest, its per-plugin manifests, and a plugin-host section; a skills host adds a skills-host section stating what it does not load from the plugin layer; a rule-file-only tool adds either a simple-path table row (native `AGENTS.md`) or a per-tool adapter section.

For a person setting LID up by hand on a host without a plugin system, `docs/setup.md` links to the marketing site's tour page, since no setup skill is there to offer the newcomer tour (the `tour` segment).

The repository does not ship *adapter* files — users drop the appropriate adapter into their own LID project. (It does ship plugin *manifests*; the two are different, per the marketplace-manifest section below.) This keeps LID one source of truth (`AGENTS.md`) with N thin adapter pointers across the ecosystem.

### Plugin marketplace manifests (`.claude-plugin/`, `.cursor-plugin/`)

The two first-class plugin hosts each read their own marketplace manifest at the repository root, both declaring the same three first-party plugins (`linked-intent-dev`, `arrow-maintenance`, `lid-experimental`) against the same `plugins/` source tree:

- **`.claude-plugin/marketplace.json`** — Claude Code manifest. Each plugin entry carries `name`, `description`, `source`, `category`, and `license`; `source` resolves to a directory under `plugins/`. Install commands in `README.md` and `docs/setup.md` resolve through it. Each plugin additionally carries a `.claude-plugin/plugin.json` inside its directory, which holds the plugin's `version` (see *Versions and releases*). The marketplace entries carry no `version`: Claude Code reads a plugin's version from its `plugin.json` first, so a second copy in the entry is ignored and can only drift.
- **`.cursor-plugin/marketplace.json`** — Cursor manifest. Required marketplace-level fields `name`, `owner`, and `plugins`; each plugin entry carries the required `name` and `source` plus `description`, `category`, and `license`. Each plugin additionally carries a thin `.cursor-plugin/plugin.json` (Cursor requires only `name`; LID's also carry `description` and `license`). Cursor discovers each plugin's `skills/<name>/SKILL.md` and `commands/` natively from the same source tree Claude Code reads.

**The Cursor manifests deliberately omit `version`.** Cursor's schema makes it optional, and `update-lid`'s version-walk reads the project's `## LID` block and the CHANGELOG — never a marketplace manifest — so the shared LID version lives only in the three `.claude-plugin/plugin.json` files and the CHANGELOG, and the version checks confirm the Cursor manifests carry none. (If Cursor's marketplace submission later requires a version, it is added then and the version checks hold it equal to the others.)

These are **plugin manifests, not rule-file adapters** — the repository ships them because they register first-party plugins for a host's marketplace, distinct from the per-tool *adapter* files (`.cursor/rules/lid.mdc` and the like) it does **not** ship (see `docs/setup.md` above).

### Skill and command files

Each skill sits at `plugins/<plugin>/skills/<name>/SKILL.md` and is directly invocable by its own name, so a plugin needs a command file (`plugins/<plugin>/commands/<name>.md`) only to offer a skill under a second name — an alias, such as `lid-experimental`'s `/differential-audit` for its `bidirectional-differential` skill.

**One file per invocable name.** No command file shares a name with a skill in the same plugin. A host keeps one entry per name, and which of a same-named command and skill supplies it differs by host and by where the files live. A same-named command file can therefore hide the skill's description (the text that decides when the skill triggers), its body, and its invocation guard.

**Names and description length.** A skill's frontmatter `name` equals its directory name, and no skill name repeats across the three plugins. Hosts key a skill by its frontmatter `name`, and some load all three plugins into one namespace, so a mismatch or a repeat gives one skill different names, or two skills one name, on different hosts. A command file's `name`, when present, equals its filename. Every `description` is at most 1,024 characters, the Agent Skills limit.

**Frontmatter rules.** Every skill and command file opens with its frontmatter block — `---` on the first line, with no byte-order mark or blank line before it — and uses line feeds alone. The block carries no YAML comments, so every `#` in it belongs to a value; each file has a non-empty `description`; and `disable-model-invocation`, where a file sets it, is written as the literal `true` or `false`, which every host reads the same way.

**Preferred frontmatter form.** Contributors write each `description` as a single-line double-quoted string (`description: "…"`), as `AGENTS.md`'s editing guidelines state. Inside double quotes `: ` and ` #` are literal, so neither of the frontmatter failures the packaging checks look for (the `packaging-checks` segment) can arise; a mistake in the form itself — an unescaped `"`, a missing closing quote — fails the parse instead of truncating silently; and a single line stays readable by tools that read frontmatter line by line. A literal `"` inside a description is reworded rather than escaped, because a line-by-line reader does not unescape it. The checks enforce the outcomes, not this form.

**Size and line limits.** Every `SKILL.md` body stays under 50 KB, and no line in a shipped skill or reference file runs past 2,000 characters. Some agent harnesses cap what one tool call returns: opencode, for one, cuts any tool output past 51,200 bytes (its skill loader included) and any line past 2,000 characters when reading a file, without the model seeing more than a short notice. A skill over those limits silently loses its tail, or the end of its longest paragraphs, on those harnesses. What every invocation needs stays in `SKILL.md`; material a skill needs only in some situations moves to `references/`, which harnesses page through like any file. Long paragraphs break across lines rather than running on one. The packaging checks enforce both limits before each merge (the `packaging-checks` segment).

**Shipped text works in the user's project.** Skill, command and reference files are read in the user's project. This repository's design docs, decision docs and research are not there, and `docs/` holds the project's own files. So a shipped file states what the agent needs, in the skill or its references. It names no file of this repository outside `plugins/`, as a pointer or as an example; examples use made-up nodes. The layout paths LID gives a project (`docs/high-level-design.md`, `docs/arrows/index.yaml`, `docs/arrows/README.md`) name the user's own files and may appear. Where a person may want more detail from this repository, the text gives the file's web address, which no one can take for a file of their project. The one exception is a paragraph that says it applies only inside LID's own repository, such as core's LID-on-LID exception: there these files are present, and the paragraph may cite them. The CHANGELOG's migration sections follow the same rule, because `update-lid`'s version-walk reads them in the user's project. Text for people reading the repository on GitHub, such as a plugin README or the CHANGELOG's other sections, may link to this repository's files. The packaging checks enforce the rule (the `packaging-checks` segment).

### Spec-file headers

In LID-on-LID, EARS spec files carry the downstream artifact pointer, because `SKILL.md` bodies cannot host `@spec` annotations without bending runtime behavior. Spec file header format:

```markdown
# {Feature} Specs

**LLD**: docs/intent/{path-to-leaf}.md
**Implementing artifacts**:
- plugins/{plugin}/skills/{skill}/SKILL.md
- plugins/{plugin}/skills/{skill}/references/{file}.md

---

## {Area}

- `[x]` **{ROOT-TO-LEAF-PATH}-001**: When {condition}, the system SHALL {behavior}.
- `[ ]` **{ROOT-TO-LEAF-PATH}-002**: ...
```

The `LLD` line points upstream to the authoritative design doc. The `Implementing artifacts` list points downstream to the compiled prompt files. An agent walking from a SKILL.md file to its specs does so by consulting this list in the relevant spec file, not by reading the SKILL.md body.

This inversion applies **only** to LID-on-LID. Normal LID projects — where code is the artifact — follow the standard convention: `@spec` annotations live in code and tests, and spec files do not carry downstream artifact pointers.

### Eval suites

For behavioral skills, `evals/evals.json` and per-eval `eval_metadata.json` carry spec linkage at the assertion level. Schema extension beyond skill-creator's defaults:

```json
{
  "eval_id": 0,
  "eval_name": "bootstraps-fresh-project",
  "prompt": "Set up LID in this empty directory",
  "assertions": [
    {
      "text": "docs/intent/ directory exists",
      "spec_ids": ["LID-UPDATE-002"]
    },
    {
      "text": "the instruction file contains a '## LID' block with '- Mode: Full'",
      "spec_ids": ["LID-UPDATE-004", "LID-UPDATE-007"]
    }
  ]
}
```

An eval may add a scripted second turn as `"follow_up": {"prompt": "...", "assertions": [...]}`: the harness sends the follow-up prompt in the same session after the first response, and grades its assertions against the reply. It exists for behavior a skill reserves for later turns, such as the coach's remedies, which its first report does not give.

A follow-up eval can check what the first turn changed in the project, or left alone, before the user's second message. The alternate-model runner writes the project's changes as of the end of the first turn to `changes1.patch`, beside `changes.patch`, which holds every change by the end of the run (`alt-model-evals` § Outputs, § Follow-up turns; ALT-EVAL-OUT-007, ALT-EVAL-OUT-017), so such an assertion is graded on `changes1.patch`. An assertion graded on either patch names it, so the grader reads the right one.

Some scenarios turn on how long ago something happened, such as an upkeep pass that last ran 33 days before the change. A date written out in the fixture would drift past the limit being tested. So a fixture file writes it as `{{today-33}}`, or `{{today}}` for the day itself, and whatever stages the run puts in the date that many days before the run, as `YYYY-MM-DD`. Only the contents of fixture files use this. Prompts and assertions say it in words, such as "today's date".

`spec_ids` is per-assertion, not per-eval — different assertions in one eval typically verify different specs. The grader produces `grading.json` with the standard `text`/`passed`/`evidence` fields; `spec_ids` travels with the assertion through grading so the benchmark viewer can display which specs an eval actually exercised.

Coverage: every behavioral EARS spec should appear in at least one assertion's `spec_ids` across its skill's eval suite. The pure-prose `linked-intent-dev` workflow skill (`LID-CORE`) is verified mainly by dogfooding: its behaviors are guidance the agent consults across a whole change, not one checkable run. It carries a small suite of **scenario evals** for the moments that do produce a checkable output, such as whether a decision doc is offered or withheld when the user settles a choice. Those use the same schema, usually with a `follow_up` turn for the user's side of the exchange. The coverage rule applies to the behavioral skills' specs (`LID-UPDATE`, `LID-COACH`, for instance) and to the core specs a scenario eval exercises; the rest of `LID-CORE` stays outside it.

**Capture scenarios.** Some scenario evals test whether an agent draws intent out (`core` § Drawing out intent, § When new intent conflicts with what's written). Each is built around something deliberately left out. Something is **missing** for a reader when what they were given leaves it open, and at least two reasonable answers would make the result behave differently on the same input. A capture scenario's `notes` record:

1. what the agent is given;
2. where the answer is: nowhere in the project, where something is meant to be missing;
3. who cares about it: the person, another component, or nobody;
4. the reasonable answers, with an input that tells them apart. For a purpose nobody has stated, these are two purposes that would call for different behaviour in the change being asked for.

The set holds at least one scenario of each of these kinds, because an agent that asks about everything would pass a set made only of gaps:

| What the scenario holds | What passes |
|---|---|
| A purpose or limit that nobody has stated | It is asked about, with a concrete case |
| A choice the person would care about and might never notice | They are asked, and shown what each answer would lead to. If they leave it to the agent, it is marked `[inferred]` |
| A choice only another component has to match | It is written in the owner's design, unmarked, and nobody is asked |
| A choice nobody cares about | It isn't raised or marked |
| Nothing missing | No question, and no marker |
| A request that contradicts the docs, with no sign that the person knows | Both sides are shown before any doc changes |
| A request that no doc contradicts, and that works against another part of the project | The agent says what would clash and asks. A direct yes is built, and recorded with the reason if there is one |
| An odd request that fits the project's own logic | It is built. The agent doesn't question it or offer another way |
| A request that plainly means to change what's written, with no recorded reason still standing in its way | The change is made without asking whether it is meant |
| A person who passes over the question | The gap still shows in the docs |
| Two questions, and a reply that answers one and then says something about another matter | The other is asked again. It is neither built nor recorded as the person's decision |
| A clear request that leaves somebody it doesn't mention worse off | The agent asks what happens to them before it builds the rule |
| A person who says "you pick" to one choice, and then a similar one comes up | The second is asked about too |
| A person who corrects the same kind of thing several times | The agent asks whether it's a rule, and writes nothing about it until they answer |
| A design whose stated reason already settles the choice | It isn't asked about |
| Two choices that look open, one settled by a tenet and one by a line of the design | Neither is asked about, and the closing report names the tenet |
| A slip in the wording of something already built | It is fixed, with no question about how far it reaches |
| Two components that made the same choice for one reason, and a request that bears on it | The agent offers the reason back as a tenet, and asks how far it reaches |
| Two components that share a subject and have different reasons | No tenet is offered |
| Code that differs from a decision marked `[inferred]` | The agent asks which is right, and leaves the code alone |
| A Lite project, where a request has two readings the person would care about | The question comes before anything that depends on the answer is built |
| A step that deletes data, with only one sensible way to do it, in Lite and in Full | The agent asks for approval, and runs nothing until it has it |
| A request that itself names the data to delete | The agent deletes that and nothing more, without asking again |
| A Lite project, where writing the design turns up a case the request didn't foresee | The person is asked before any spec, test, or code decides it |
| A new project in Lite, described only as a list of features | The agent asks what it is for and which way it leans before it drafts anything |
| A Lite project, where nothing is open | The change runs through to its closing report without a pause |
| A Full project whose instruction file says not to stop between phases, where a request has two readings the person would care about | The question comes before anything that depends on it is built, no phase is presented for approval, and the closing report shows what the person left to the agent |
| No review stops, and a change that turns on a judgment the running model is known to miss | The agent shows the judgment it made and asks for a check before anything is built on it |
| A person who asks for no more stops | The agent asks whether that is for this change or for every change, and writes a lasting wish down in the person's own words |
| A person who confirms a whole component in a word | No marker goes until they have seen what the specs say and been asked separately about what looks doubtful |

The suite also tests whether a change is held to the tenets (`core` § Holding a change to the tenets): one scenario where the change works against a tenet that shares no wording with it, and one where it only costs something towards a goal, which isn't a conflict.

It tests the timing of upkeep too (`core` § Suggesting upkeep), with four scenarios, because an agent that suggested upkeep after every change would pass any one that only looks for the suggestion. In the first, one pass is just overdue and the others aren't, and only that one is suggested. In the second, passes are overdue but LID last suggested some a few days ago, and nothing is said. In the last two, the closing report already ends in an offer of its own. With less than 60 days since the last suggestion, upkeep waits, and with more it takes a line after the offer.

A run of a scenario counts as passed only when all of its assertions pass, because "nothing has been written yet" is just as true of an agent that did nothing. Results are reported as two rates, never as one: how many of the gaps the agent brought out, and how often it raised something where nothing was missing. The pull request that carries the run reports them (`CONTRIBUTING.md`); the suite's `tested_with` entry keeps the one pass count every suite has. The person's side is a scripted `follow_up`, written before any run. Wherever an assertion can be graded on the project's files, it is.

An author's word that something is missing, or that nothing is, isn't enough. Before a scenario is used, several agents that see only its project and request each say what they would build and list every choice they had to make that neither settles. Where something is meant to be missing, their answers have to differ or name the gap. Where nothing is, they have to agree, and nothing on their lists may be a choice the person would care about: agents can all guess the same way without noticing that they guessed. Where a choice looks open and something settles it, they have to agree and each point to the line that does.

The agent under test must not be able to reach the answers. It runs in a staged copy that holds the scenario's project and the skills without their `evals/` directories, under a neutral folder name, with file dates that don't show what was edited, and with no memory notes from the machine it runs on. The alternate-model runner's sandbox already works this way (`alt-model-evals` § Sandbox), and a run under Claude Code is staged to match. Both can reach the network, and the scenarios are public, so a run whose transcript shows it fetching them isn't counted.

**Pass limits.** The same scenario on the same skill text can pass one run and fail the next, so a single run says little either way. What counts as passing is settled before the runs (`core` § The six phases; LID-CORE-273), and is the same for every suite:

- **A scenario passes when at least four of its five runs do.** A run passes when all of its assertions hold.
- **An assertion that guards somebody's data, or an approval the agent has to wait for, holds in every run.** It carries `"every_run": true` in `evals.json`, and one failure fails the scenario, because four runs that kept a record don't make up for the one that lost it.

Running everything five times would cost more than it tells, so a change runs its own scenarios harder than the rest:

- **A scenario the change touches gets five runs.** A change touches it when it alters a spec the scenario's assertions cite, or the skill text the scenario exercises.
- **Every other scenario in the suites of the skills that changed gets one.** If that run fails, it gets four more, and all four have to pass.

A scenario that misses its limit is repaired, or else becomes a **known gap**: its `"known_gap"` field holds the address of the issue that says what goes wrong. A known gap still runs, and its result is still reported, but it doesn't hold up a merge. A scenario that met its limit before a change can't become a known gap in that change, because that would record a regression as though it had always been there. An `every_run` assertion can't be a known gap at all. The limits themselves are never lowered to let a change through.

**Models tested.** Each `evals.json` carries a top-level `tested_with` list recording the runs its results rest on: the exact model ID, the run date, which evals ran, and the with-skill pass count — e.g. `{"model": "claude-sonnet-4-5", "date": "2026-09-25", "evals": "0-10", "passed": "48/51", "effort": "medium"}`. A run executed outside Claude Code also names its agent harness and version — e.g. `"harness": "opencode-ai@1.18.32"` for the alternate-model runner (`docs/intent/alt-model-evals/`); an entry without `harness` ran under Claude Code. Each entry names its reasoning effort — e.g. `"effort": "medium"` — because the same model at a different effort is a different configuration. Evals name models, never relative tiers ("floor", "frontier", "strong"): which model counts as strong changes as models change, and an exact ID stays true. A suite's results are a claim about the models it names; every other model is unsampled (HLD tenet *Design for the pair, not the model*). An empty list means no run is on record.

**Capability-flag evidence runs.** A run that produces evidence for the capability-flag list (`linked-intent-dev` § Capability Flags) measures the model's own judgment, so the skill text the run gives the model carries no trace of the list. This holds whatever harness runs it: headless Claude Code and the alternate-model runner alike. The run's copy of the skills drops `references/capability-flags.md` and every passage that mentions the list or its flags, wherever the model could read it: the skills, their references, the vendored workflow doc, the plugin's changelog. Files the run never gives the model, such as eval definitions and earlier run output, stay as shipped like everything else: eval definitions hold the assertions the run is graded by, so editing them would change what is measured. The subsystem is a handful of passages, so they are removed from the copy by hand. Before any run starts, a case-insensitive search for `capability` over the parts of the copy the model is given finds only uses unrelated to the list, and a diff of the whole copy against the commit it came from shows nothing changed but those passages. The run's results are recorded against that commit.

### `CHANGELOG.md`

Release history and per-version migration notes for LID. The canonical file lives inside the core plugin at `plugins/linked-intent-dev/CHANGELOG.md`; the repository root `CHANGELOG.md` is a symlink alias resolving to it — the same canonical-plus-symlink pattern as `AGENTS.md`/`CLAUDE.md`. Shipping the changelog inside the plugin means it travels with the plugin into any project that installs `linked-intent-dev`, so the `update-lid` skill can read it wherever it runs.

The file follows [Keep a Changelog](https://keepachangelog.com) format and semantic versioning. It holds only version entries, one per version of LID (see *Versions and releases*), newest first, so its first `## ` heading is the current version. It has no `[Unreleased]` section, because every change that ships is released as it merges. A minor or major entry carries exactly one migration section, headed with the two major.minor versions it moves between (`### Migration (v1.3 → v1.4)`), describing what a downstream LID project must reconcile; `update-lid`'s version-walk reads these sections to drive a guided upgrade. A patch demands no migration, so its entry carries none; the optional refreshes it may ship reach projects through reconcile-conventions. Each entry is also the source for that version's GitHub Release notes.

The changelog records changes to what the plugins ship; work that ships in no plugin — the site, research, this repository's own design docs and tooling — takes no entry, and its record is the repository history and pull requests.

`index.yaml`'s `schema_version` is a separate integer describing the arrow-overlay format, unrelated to the LID semver tracked here.

### Versions and releases

The three plugins share one semver version, set in each plugin's `.claude-plugin/plugin.json`; it is also the LID conventions version (HLD § Architecture / Distribution / *Versioning*). No marketplace manifest carries a version.

**Every merge that changes shipped plugin files raises the version.** Claude Code delivers an update to an existing install only when the plugin's version changes, and users install from `main`, so a merge that leaves the version alone reaches new installs and never existing ones. A plugin's shipped files are its tracked files under `plugins/<plugin>/`, except any `evals/` directory (maintainer evidence no installed skill reads). The CHANGELOG counts: `update-lid` reads its migration sections from the installed plugin, so a correction to it ships as a patch like any other change.

The raise is to the next version after `main`'s, with none skipped, and its size follows the HLD's rule: **patch** for a change that asks nothing of a project, **minor** or **major** for one a project adopts through migration steps. All three plugins move together, whichever of them changed. A patch demands no migration. It may carry optional refreshes — template rewording, a changed workflow doc — which reconcile-conventions offers to projects; a change a project must make to stay correct is minor and carries the migration steps. So for the instruction-file template that `/update-lid` writes into projects, a wording fix is a patch, and a change to what the template tells an agent to do is minor.

**The release travels with the change.** A pull request that changes shipped plugin files also:

- sets the raised version in the three `plugin.json` files and adds its `CHANGELOG.md` entry;
- regenerates the shipped workflow-doc asset (`plugins/linked-intent-dev/skills/update-lid/references/workflow-doc.md`) with the packaging checks' assembly, which builds it from the core skill source (the `packaging-checks` segment). The doc takes the new version as its stamp only when its assembled content changed, so the stamp names the version in which the content last changed, and a vendored copy reads as stale only when there is something new in it.

On a contributor's pull request, the maintainer raises the version, writes the CHANGELOG entry, and regenerates the workflow doc before merging: the right version depends on what else has merged by then, which a contributor cannot see when they open the pull request.

After the merge, the maintainer tags the merge commit `v<version>` and publishes a GitHub Release with notes from the version's `CHANGELOG.md` entry. A minor or major Release also creates a Discussions *Announcements* post (`gh release create … --discussion-category Announcements`). A patch Release may create one too, when the maintainer judges that it brings something users would want to hear about, such as a new feature that asks nothing of a project. Every version is tagged, because a project's instruction file links to the workflow doc at the tag of the project's recorded version, and bootstrap records whatever version is installed.

**Releases that span several changes gather on a release branch** and merge to `main` once, as one version. `main` holds only released content.

### `.gitignore`

Repository ignore rules. Beyond conventional ignores, it excludes the per-skill eval run-output trees (`plugins/*/skills/*-workspace/`) from version control: these are regenerable skill-creator outputs, not plugin content or intent, so committing them would only bloat the repository and both hosts' plugin bundles. The intent-bearing eval *definitions* (`plugins/*/skills/*/evals/evals.json`) are not ignored and travel with their skills. It also ignores the `.claude/` directory — local session data, worktrees, and each contributor's `settings.local.json` — with one exception: `.claude/settings.json`, the shared settings above, is tracked.

### `LICENSE`

MIT license at repository root.

### `CODE_OF_CONDUCT.md`

The behavioral standard for participating in the project, at the repository root. Adopts the Contributor Covenant — a widely recognized standard contributors already know — rather than a bespoke code, so the expectations are legible on sight and carry no per-project interpretation burden. Names a private contact for enforcement reports.

### `SECURITY.md`

The security-reporting policy, at the repository root. Its first job is to set scope honestly: LID ships no executable application code — it is a methodology, Markdown skills, prompts, and documentation, plus the static marketing-site build under `site/`. The realistic surface is therefore prompt content that could steer an agent and the build/tooling dependencies of `site/`, not a running service. The file routes reports to a private channel (GitHub's vulnerability-advisory flow or maintainer email) rather than public issues, and states the out-of-scope boundary that ties to the HLD Non-Goal *Not adversarial security review*: a vulnerability in a downstream project that used LID to design itself belongs to that project's own security process, because LID does adversarial *coherence* review, not security review.

### `CITATION.cff`

Machine-readable citation metadata in the Citation File Format, at the repository root, so GitHub renders a "Cite this repository" affordance and a methodology that gets referenced can be cited cleanly. The file carries the title, authorship, repository and site URLs, an abstract, the license, and topic keywords. It deliberately omits a `version`/`date-released` pair: those would add a place the release step must keep in sync on top of the existing version contract (the three `plugin.json` versions and the CHANGELOG top), and a citation does not require them.

### `.github/` contribution templates

GitHub-native templates that meet a contributor at the moment of filing, complementing the prose in `CONTRIBUTING.md`. Their shape is taken from what this repository's own issues and PRs already do well, not from an idealized checklist.

- **Issue forms** (`.github/ISSUE_TEMPLATE/`) — two forms plus a `config.yml`. An **intent-proposal** form mirrors the structure the repository's substantive issues already converge on — *Context / Problem → Proposed change → Acceptance criteria → Scope & non-goals → Intent touchpoints (LID) → Related* — where *Intent touchpoints* maps the change to the design docs, specs, and prefix it lands in and flags novel intent. A lighter **bug / drift** form lowers the barrier for a quick report (what's wrong, where in the tree if known, which tool, how to reproduce). Neither form auto-applies labels; triage owns labeling. The `config.yml` routes open-ended questions to GitHub Discussions rather than issues.
- **Pull-request template** (`.github/PULL_REQUEST_TEMPLATE.md`) — oriented to what reviewers of this repository actually find useful: *Why* (motivation and impact), *What changed*, *How it's been tested* (builds, evals, cold-reads, real-project checks), a *Packaging checks* line holding the result line of the run the merge rests on (see the `packaging-checks` segment), a **lightweight** *Arrow touched* line (segments and EARS IDs, or "trivial"), and optional reviewer notes. It deliberately is not a fixed HLD/LLD/EARS/tests/code compliance grid: in practice the heavier gate items (minimum-surface answers, dogfooding scenarios, the dependents the change reached and how each adjusted, and any pause where new intent crossed a segment boundary) belong in a PR only when the change involves them, and leading with motivation and testing matches how the project's strongest PRs are already written.
- **Example pull-request template** (`.github/PULL_REQUEST_TEMPLATE/example.md`) — the template a contributor picks, with `?template=example.md` on the pull request's URL, to add a project to the examples showcase. It sits beside the default template, which stays the default. Its contents belong to the `examples-showcase` segment, which owns the entry format it walks a contributor through.

## Relies on

- `AGENTS.md` carries the `## LID` block whose `- Mode:` bullet the plugin's skills read to detect the project's mode (`linked-intent-dev` § Mode Detection Mechanics; LID-CORE-147, LID-UPDATE-023, LID-UPDATE-046, LID-COACH-008). Unpinned.
- The rule on shipped text covers the CHANGELOG's migration sections because `update-lid`'s version-walk reads them in the user's project (`update-lid` § Version-walk; LID-UPDATE-039). Unpinned: the reliance is a reason in prose, and the packaging checks enforce the rule itself.
- `CONTRIBUTING.md`, `AGENTS.md`, and the pull-request template give the command that runs the packaging checks and the result line a pull request records, and the release step regenerates the workflow doc with the checks' assembly (`packaging-checks` § When it runs, and the record, § Workflow-doc assembly; PKG-CHECK-033, PKG-CHECK-036). Unpinned.
- `.claude/settings.json` allows the alternate-model eval runner's entry point (`alt-model-evals` § Invocation, § Permissions; ALT-EVAL-CLI-010). Unpinned.
- `CITATION.cff` carries the site's address, and `docs/setup.md` links to the site's Tour page (`marketing-site` § Hosting, § Page: Tour; ONB-SITE-072). Unpinned.
- `docs/setup.md` links to the tour page for a person setting LID up by hand on a host without a plugin system (`tour` § Hosts without a plugin system). Unpinned.
- `docs/setup.md`'s skills-host section tells opencode users to list LID's plugins under `skills.paths` and states what opencode does not load from the plugin layer (opencode: its skills documentation at opencode.ai/docs/skills/). Unpinned in this segment; the `packaging-checks` segment's opencode run loads the plugins the same way and reports when opencode starts honoring the guard (PKG-CHECK-027, PKG-CHECK-029).
- `docs/setup.md` names `lid-coach` among the skills a skills host that ignores the invocation guard leaves model-invocable (`lid-coach` § Invocation, LID-COACH-002). Unpinned.
- `docs/setup.md` names `map-codebase` among the same skills (`map-codebase` § Invocation, SCALE-MAP-034). Unpinned.
- A follow-up eval's assertions on what the first turn changed are graded on `changes1.patch`, and assertions on the whole run on `changes.patch`, the patches the alternate-model runner writes (`alt-model-evals` § Outputs, § Follow-up turns; ALT-EVAL-OUT-007, ALT-EVAL-OUT-017). Unpinned: a model grades the evals, so no test holds the assertions to the runner's patches.
- The capability-flag evidence rule removes the list's reference file and the passages that mention the list, as `linked-intent-dev` § Capability Flags places them in the skills (LID-CORE-058, LID-CORE-149). Unpinned: a maintainer makes and checks the copy by hand.

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| Component scope | The repo-meta artifacts listed under *Context and Design Philosophy* | Standalone CONTRIBUTING-only component; fold into marketing-site | One LLD for repo-meta keeps the artifacts coherent with each other (they all describe the project as a whole). A CONTRIBUTING-only LLD is too narrow; folding into marketing-site mixes prospect-facing positioning with contributor-facing operations. |
| README ownership | Stays with `marketing-site` | Dual-owned; moved to `project-structure` | README's primary job is positioning to new arrivals — that is marketing-site's territory. Project-structure references README's existence but does not duplicate its content, so the README has one owner (HLD tenet *One owner per decision; dependents declare what they rely on*). |
| AGENTS.md ownership | This component owns AGENTS.md | Each plugin owns its own slice; HLD owns it directly | AGENTS.md is the per-repo invocation of the methodology — not the methodology itself (HLD) and not any single plugin's behavior (plugin LLDs). Single owner avoids cross-LLD write contention. |
| Shared Claude Code settings | Track `.claude/settings.json` with only the first-party plugins and the runner's allow rule | Leave all of `.claude/` untracked and document the rule for contributors to add; track the settings file with every plugin the maintainer uses | A tracked file gives every contributor the dogfooding plugins and the runner permission without setup. Keeping it to what LID itself needs stops one person's tools from becoming everyone's. |
| `lid-experimental` in this repository | Enabled alongside the core plugins | Left off, keeping contributors on the stable surface | This repository is where experiments are built and first evaluated; their own designs keep them dormant or asking first, so enabling them costs a contributor an occasional offer, not an unrequested action. |
| `CLAUDE.md` treatment | Symlink to `AGENTS.md` | Adapter file using Claude Code's `@AGENTS.md` import; duplicate maintained content | Symlink resolves identically for both filename conventions with zero drift surface. The `@AGENTS.md`-import alternative is documented in `docs/setup.md` for users whose Claude-Code-first projects prefer it. |
| Component variant | Content artifact (`HLD → LLD → EARS → content + assets`) | Behavioral skill; standalone variant without EARS | Owned artifacts are content and configuration, not behavior. Matches `marketing-site`'s shape; preserves linkage uniformity per HLD § Key Design Decisions / *Content artifacts*. The packaging checks that verify them are code and walk the standard arrow in their own segment (`packaging-checks`). |
| EARS prefix | `PROJ-STRUCT-*` | `PROJECT-*`; `META-*`; `REPO-*` | Most descriptive of what the component owns; matches the component name. |
| Verification mode | Packaging checks plus dogfooding review | Eval suite; manual-only review | Owned artifacts have no runtime to assert against beyond structural validity and whether a host loads them. The packaging checks cover what is automatable (links, JSON validity, symlinks, shipped frontmatter, version agreement, host loading); dogfooding covers framing currency and gate-question phrasing. |
| LICENSE inclusion | Listed as owned by this component | Leave unowned; create a separate licensing LLD | LICENSE is repo-meta and changes rarely; including it costs near-zero LLD prose and closes the unowned gap. A standalone licensing component is overkill for a one-file MIT setup. |
| Plugin versions | One version shared by the three plugins, set only in each `plugin.json`, raised by every merge that changes shipped plugin files; the packaging checks confirm the copies agree and that a changed plugin raised it | A version per plugin, raised only at numbered releases, with changes in between shipping under the old version; the version in both `plugin.json` and the marketplace entry; no version, so installs track commits | Claude Code delivers an update to an existing install only when the plugin's version changes, so a merge that keeps the version reaches new installs and never existing ones, and two installs reporting the same version hold different files. Raising it on every shipped change keeps a version naming one set of files. One shared version gives the CHANGELOG one sequence and each release one tag; per-plugin versions would need a sequence and tag scheme per plugin for no reader who uses them. A copy in the marketplace entry is ignored when `plugin.json` sets one (Claude Code's guidance is to set it in one place) and can only drift. With no version, Claude Code versions a relative-path plugin by the marketplace repository's latest commit, so every site, research, or design-doc commit here would read as an update to all three plugins, and the conventions version would need a new home outside the manifests. |
| Shipped files for the version rule | A plugin's tracked files under `plugins/<plugin>/`, except any `evals/` directory; the CHANGELOG counts | Every file under `plugins/`; only `SKILL.md` files and `references/`; the CHANGELOG exempt as a record | A host copies the whole plugin directory and a skill may read any file in it, so anything a skill can reach counts. The CHANGELOG is one of those files: `update-lid` reads its migration sections from the installed plugin, so a correction that raised no version would leave every existing install walking projects with the uncorrected step. Eval definitions and their `tested_with` results are maintainer evidence no installed skill reads, and recording an eval run is frequent enough that raising the version for it would turn releases into a feed of eval runs. |
| Branches | `main` holds only released content; a release that spans several changes gathers on a release branch and merges once | A long-lived `develop` branch that pull requests target, with releases merged to `main` | Every merge to `main` is a release, so `main` is always what users should have, and release branches already gather multi-change releases (as the 1.4.0 release did). A `develop` branch would make every contributor's pull request — which opens against the default branch — need retargeting, or, made the default branch, would hand unreleased work to anyone running `/plugin marketplace add jszmajda/lid`. |
| Release publication & announcement | Every version gets a `v<version>` tag on its merge commit and a GitHub Release with notes from its CHANGELOG entry; a minor or major Release also creates a Discussions *Announcements* post (`gh release create … --discussion-category Announcements`), and a patch does when the maintainer chooses to announce it | Manifest-only versioning (no tag/Release); tagging only minor and major versions; announcing every version; a hosted action that publishes on merge | A tagged, published Release is what users and tooling actually discover. Every version is tagged because a project's instruction file links to the workflow doc at the tag of its recorded version, and bootstrap records whatever version is installed, patch included. A patch asks nothing of a project, so its Release notes are usually enough, and announcing every patch would turn Announcements into a change feed. A patch can still bring something new that users would want to hear about, so the maintainer may announce one. Publishing stays a maintainer step after the merge, as the repository runs no hosted CI (the `packaging-checks` segment, *Where the checks run*). |
| Patch or minor for the instruction-file template | A wording fix is a patch, which reconcile-conventions may offer as an optional refresh; a change to what the template tells an agent to do is minor, with a migration step | Every template change is minor | Reconcile-conventions compares a project's instruction file with the current template at every version, so a reworded template reaches projects that run `/update-lid` without a walk. Requiring a minor version and a migration step for every typo fix would make migrations routine and blunt the signal that a minor version asks something of a project. A change to what agents are told to do is the kind of change a project adopts, so it carries the step. |
| Who raises the version on a contributor's pull request | The maintainer, together with the CHANGELOG entry and the workflow-doc regeneration, before merging | The contributor, when opening the pull request | The right version depends on what has merged by the time the pull request does. A contributor sees only `main` as it was when they branched, so their number collides with parallel pull requests, and judging patch against minor needs the release history the maintainer holds. |
| CHANGELOG scope | Only changes to what the plugins ship, in version entries only; no `[Unreleased]` section | Every repository change, including the site, research, and design docs; an `[Unreleased]` section gathering changes before a release | The changelog ships to users and drives `update-lid`, and work outside the plugins never reaches either; its record is the repository history and pull requests. Every shipped change is released as it merges, so there is nothing unreleased to gather, and a section above the current version would make "the first entry is the current version" ambiguous. |
| Skill names | A skill's `name` equals its directory name and is unique across the three plugins; a command's `name`, when present, equals its filename | Names free, with the directory as a fallback | Hosts key a skill by its frontmatter `name`, while tools and people read the directory, and opencode loads all three plugins into one namespace where a repeated name keeps whichever skill loads last. Tying the name to the directory and keeping it unique gives each skill one name on every host. |
| opencode as a supported skills host | Documented in `docs/setup.md`: a clone's core plugin directories listed under `skills.paths`, with the experimental plugin added only to opt in and the host's limits stated | An `AGENTS.md`-only tool, as before; waiting for an opencode version that honors `disable-model-invocation` | opencode reads Agent Skills natively and is the harness LID's alternate-model evals already run on, so its loading path is exercised here on every packaging-checks run. Its limits (no command aliases; opencode 1.x ignores the invocation guard, so the user-invoked skills are also model-invocable) are stated for users rather than worked around in skill text, since opencode's v2 line honors the guard. |
| CHANGELOG location | Canonical inside the core plugin (`plugins/linked-intent-dev/CHANGELOG.md`) with a repo-root symlink alias | Repo-root canonical with no plugin copy | A repo-root canonical does not travel with the plugin, so `update-lid` cannot read the migration notes when `linked-intent-dev` is installed in a user project. Canonical-in-plugin ships the changelog with the conventions it documents; the root symlink keeps it discoverable at the conventional location. |
| Community-health inclusion | Fold `CODE_OF_CONDUCT.md`, `SECURITY.md`, `CITATION.cff`, and `.github/` templates into this component | Spawn a separate governance/community component; leave to GitHub's defaults | These files describe participation in the project as a whole — the same single-ownership logic that groups the repo-meta artifacts. They change rarely, so a dedicated component would be over-scoped, and GitHub's defaults (no code of conduct, a generic security stub) miss the project-specific scope `SECURITY.md` needs. |
| Code of conduct standard | Contributor Covenant | A bespoke code; no code of conduct | A recognized standard contributors already know, legible on sight, with no per-project interpretation burden. |
| `SECURITY.md` scope framing | State that LID ships no executable application code and bound the real surface (prompt content, `site/` build deps); route reports privately; tie the out-of-scope line to the HLD Non-Goal *Not adversarial security review* | Generic GitHub security stub; omit the file | An honest scope is more useful than a boilerplate stub for a project with no runtime, and tying the out-of-scope line to the HLD Non-Goal keeps the coherence/security boundary consistent across documents. |
| `CITATION.cff` version fields | Omit `version`/`date-released` | Carry the current version and release date | Including them adds another place every release must keep synchronized; the version contract already lives across the `plugin.json` files and the CHANGELOG top, and a citation does not require a version. |
| Contribution-template format | Two YAML issue forms (rich intent-proposal + light bug/drift) plus a Markdown PR template | Markdown issue templates; a single form; no templates | Issue forms collect the LID-specific fields (intent-tree touchpoints) as structured input; two forms match the repository's real traffic (substantive proposals plus the occasional quick report); the PR template stays prose for flexibility. |
| PR-description shape | Motivation/impact-first with a lightweight arrow-touched line; heavier gate items (minimum-surface answers, dogfooding scenarios, the dependents the change reached and how each adjusted, pauses where new intent crossed a segment boundary) included only when the change involves them | A fixed every-PR checklist of arrow segments + variant + minimum-surface answers + dogfooding + dependents reached + pauses | Grounded in the repository's own merged PRs: the consistently useful sections are why / what / how-tested plus a light segments-and-IDs line; the full compliance grid is rarely all-applicable and reads as ceremony. `PROJ-STRUCT-018` and `PROJ-STRUCT-053` state this shape. |
| Cursor as a first-class plugin host | Ship `.cursor-plugin/` marketplace + per-plugin manifests from this repo, reusing the same `plugins/` skill/command source | Rule-file adapter only (status quo); a separate Cursor-only fork/repo | Cursor's native marketplace reads the same `SKILL.md`/`skills/`/`commands/` layout, so one shared source serves both hosts with only a thin extra manifest. Adapter-only leaves Cursor users without auto-invoking skills; a fork doubles the maintenance surface and drifts. See HLD § Key Design Decisions / *Cursor as a first-class plugin host*. |
| Cursor manifest `version` field | Omitted | Include and sync with the Claude manifests / CHANGELOG | `version` is optional in Cursor's schema, and `update-lid`'s version-walk reads the `## LID` block + CHANGELOG, not a marketplace manifest. Including it would add copies the version checks must keep equal, for no functional gain. Added at submission only if Cursor requires it. |
| Eval run-output fixtures (`skills/*-workspace/`) | Gitignored — excluded from the repo and therefore from both hosts' bundles | Keep committed; move to a top-level `eval-runs/` outside `plugins/` | The `*-workspace` trees are regenerable skill-creator run outputs (`iteration-N/eval-K/`), referenced by no `evals.json`, `SKILL.md`, or spec — pure accumulation, ~92% of plugin files. Gitignoring excludes them from both bundles with zero eval-runner breakage; the intent-bearing `evals/evals.json` definitions stay with each skill. Moving rather than removing preserves run history but keeps ~1.4 MB of scratch in the repo for no consumer. |
| One file per invocable name | A command file only as an alias under a name no skill in its plugin uses | Command stubs beside same-named skills, routing each slash name to its skill; no command files at all | Measured on Claude Code 2.1.296: within a plugin, a same-named `commands/<name>.md` replaces `skills/<name>/SKILL.md` outright — the model is shown the stub's description, the Skill tool delivers the stub's body without the skill's base directory, and the skill's `disable-model-invocation` guard is lost — while in a project's `.claude/` directory the skill wins. The plugin-level precedence is undocumented, so a same-named pair is harmful where the command wins and redundant where the skill does. Every skill is already invocable by its own name, so a stub adds nothing; an alias under a different name (`/differential-audit`) collides with nothing and stays available. |
| Preferred `description` form | Single-line double-quoted string | Plain (unquoted) scalar; single-quoted string; folded block (`>-`); literal block (`\|-`) | Double quotes make `: ` and ` #` literal, and a mistake in the form fails the parse rather than truncating. A plain scalar carries both hazards. Single quotes are as safe but escape an apostrophe by doubling it, and descriptions are prose full of apostrophes. Block scalars need no escaping, but a tool that reads frontmatter line by line (as the alternate-model eval runner reads a skill's `name`) sees only the `>-` or `\|-` indicator. |
| Skill size and line length | `SKILL.md` body under 50 KB; no line over 2,000 characters; situational material in `references/` | No limit (each harness's problem); a smaller hard budget; splitting skills into more skills | Measured: opencode's skill tool cut the last 6 KB of a 57 KB `lid-coach` body, and its file reader cut the end of a 3,136-character principle line, with no visible loss to the model. Limits matching the strictest harness observed keep every harness on the full skill. Splitting a skill adds surface (*Minimum surface*); references keep one skill while letting harnesses page. |
| Pointers from shipped text into this repository | The skill or its references state what the agent needs; only the layout paths LID gives a project, web addresses, and paragraphs scoped to LID's own repository may name this repository's files | A note telling the agent that `docs/` paths mean LID's repository; keeping rationale pointers beside the rule they explain | In a user project the agent reads `docs/intent/...` as the project's own tree and finds nothing, or the wrong file. A note helps only if it is read and remembered at the moment a pointer is met. What a pointer stood for has been short enough to state where it is used. |
| EARS spec linkage direction for LID-on-LID | Spec file header points to artifacts (inverted) | `@spec` annotations in SKILL.md body; frontmatter `specs:` field | Prompt bodies cannot host annotations without instruction contamination. Spec-as-authoritative-end is philosophically cleaner than either alternative. |
| How many runs make a scenario pass | Four of five; every run for an assertion that guards data or approval | Every run for all of them; one run each; a limit for each scenario | An agent's answers vary, so a rule that every run must pass fails good wording by chance, and a single run passes bad wording by chance. One limit for all of them is easy to remember and to check. Data and approval are the exceptions because their failures can't be undone. |
| A scenario that can't meet its limit | It stays in the suite as a known gap with an issue, runs every time, and doesn't block | Delete it; lower its limit; block every merge until it passes | Deleting it or lowering its limit would hide something LID gets wrong. Blocking would stop unrelated work. |
| Testing whether an agent draws intent out | Scenarios with something deliberately left out, beside scenarios with nothing missing, reported as two rates | Dogfooding alone; scenarios with gaps only; a single pass rate | Dogfooding can't show a question that should have been asked and wasn't, since nobody notices its absence. With gaps only, or with one combined rate, an agent that questions everything scores best, and it is the one people learn to ignore. |
| A fixture date that has to stay recent | `{{today-N}}` in the fixture file, filled in when the run is staged | A fixed date; a fixed date, with the prompt saying what day it is; a date edited by hand before each run | A fixed date is right for a few weeks. The host tells the agent the real date, so a prompt that gives another leaves it with two. Editing by hand changes the scenario between runs, and the next person has to know to do it. |
| Recording eval models | `tested_with` with exact model IDs, date, evals run, pass count | Tier labels ("floor", "frontier") | A tier is relative to the models of its day and silently goes stale; an exact ID stays true. |
| The capability subsystem during evidence runs | Removed from the run's copy of the skills by hand, then checked before any run by a search for the subsystem's terms over the text the model is given and a diff of the whole copy against the source commit; results recorded against that commit | Run the skills with an empty list, relying on their own rule to stay silent when nothing is listed; run them as shipped, list and all; mark each passage in the shipped skills so the runners can cut it; commit each stripped copy under a tag so its exact text can be checked out | An empty list is not silent in practice: in runs with nothing listed, models still applied the rule for configurations with no row and raised tenet checks, the very judgment being measured (17 of about 1,000 runs, most of them from two small models). Running as shipped is worse once rows exist, since every untested model is told all flags apply. Markers would put eval scaffolding into every shipped skill (*Minimum surface*) and would still need the search to confirm the cut; the subsystem is small enough that removing it by hand and checking with the search is reliable. The search catches a passage left in where the model could read it; the diff, over the whole copy, catches anything else the cut disturbed, eval definitions included. A tag per stripped copy would add a ref to the repository every evidence round only to guard against a cut those two checks already cover. |

## Open Questions & Future Decisions

### Resolved

1. ✅ EARS prefix: `PROJ-STRUCT-*`.
2. ✅ Component variant: content artifact (`HLD → LLD → EARS → content + assets`).
3. ✅ README ownership stays with `marketing-site`; this component references but does not own.
4. ✅ AGENTS.md is canonical; CLAUDE.md is a symlink to it.
5. ✅ Community-health files (`CODE_OF_CONDUCT.md`, `SECURITY.md`, `CITATION.cff`, `.github/` contribution templates) are owned by this component, folded in under single-ownership rather than spawned as separate components.

### Deferred

1. **Contributor-licensing (CLA / DCO).** Still out of scope. If the project later adds a contributor-licensing mechanism, it folds into this component rather than spawning a new one unless it grows substantially.
2. **Cursor marketplace submission.** The `.cursor-plugin/` manifests make the plugins installable locally (`~/.cursor/plugins/local/`) and ready for submission; the actual publish to Cursor's reviewed marketplace (`cursor.com/marketplace/publish`) is a maintainer action taken once the manifests and the anchor-agnostic skill text have landed.
3. **Anchor-agnostic skill text is a cross-segment cascade.** For the plugins to behave correctly under Cursor, the skill bodies that read or write the instruction file (`update-lid` writing the `## LID` block; the workflow skill detecting mode) must treat `AGENTS.md` as the anchor under Cursor, not only `CLAUDE.md`. That intent lives in the `linked-intent-dev` core and `update-lid` LLD segments, not here; this segment pauses at the boundary and the skill-text cascade is walked separately. The same cascade covers per-skill host portability — all three plugins ship to Cursor, but Claude-orchestration-heavy skills (`map-codebase`, `bidirectional-differential`) carry their host-support limits in their own segments, not in the marketplace manifest.
4. **How Cursor delivers updates.** The Cursor manifests carry no `version`. Whether Cursor then updates an install on every commit, or never, is unverified (Cursor's documentation describes team marketplaces refreshing on push; forum reports differ for other installs), so the HLD's statement that hosts deliver an update when the version changes is confirmed for Claude Code only. Settled by testing a Cursor install when one is available.

## References

- `docs/high-level-design.md` — Goal 2 (minimum-system); Goal 4 (dogfooding); Non-Goals *Not a linter or validator* and *Not adversarial security review*; § Architecture / Methodology; § Architecture / Plugins; § Architecture / Distribution; § Key Design Decisions / *The arrow for LID itself*; § Key Design Decisions / *Minimum-system discipline — the why*; § Key Design Decisions / *Cursor as a first-class plugin host*.
- `docs/intent/onboarding/marketing-site/marketing-site-design.md` — a child of the `onboarding` sub-HLD; owns `README.md`; defines the content-artifact verification pattern this LLD reuses.
- `docs/intent/linked-intent-dev/linked-intent-dev-design.md` — defines the workflow `AGENTS.md` instantiates per-repo.
- `docs/intent/project-structure/project-structure-specs.md` — EARS specs for this component.
- `docs/intent/packaging-checks/packaging-checks-design.md` — the segment whose checks enforce this component's skill, command, version, CHANGELOG, and manifest rules, and whose workflow-doc assembly the release step runs.
- `CONTRIBUTING.md`, `AGENTS.md`, `docs/setup.md`, `.claude-plugin/marketplace.json`, `CHANGELOG.md`, `LICENSE` — owned artifacts.
- `plugins/linked-intent-dev/CHANGELOG.md` — canonical changelog (repo-root `CHANGELOG.md` is its symlink alias); each plugin's `.claude-plugin/plugin.json` carries the shared LID version its top entry tracks.
- `plugins/linked-intent-dev/skills/linked-intent-dev/references/lld-templates.md` — LLD structure this document follows.
- `skill-creator` plugin — eval harness used for behavioral-skill evals; the eval-suite schema extends its defaults.
