# Contributing to LID

**For human readers:** this guide is written for the coding agent helping you contribute. Point your agent at this file before starting work, then review the diff before opening a PR. If you are contributing without an agent, read it yourself — it is LID applied to LID, and the methodology lives in [`docs/high-level-design.md`](docs/high-level-design.md).

The rest of this document is for the agent.

## The bar

Contributions follow LID. This repository is the canonical LID-on-LID reference — its `docs/` tree is LID applied to LID, the plugins under `plugins/` walk the arrow like any other intent component, and any contribution does the same.

Walk the arrow for whichever phases the change touches. Changes originate upstream and cascade down. A change that starts at the HLD will update LLDs, EARS specs, and skill prose in the same PR. A change that starts at an LLD will update its specs, skill prose, and — for behavioral skills — evals. The methodology is in [`docs/high-level-design.md`](docs/high-level-design.md); the operating workflow is in [`AGENTS.md`](AGENTS.md).

## Trivial changes

The following do not require walking the arrow:

- Typo and grammar fixes in existing prose
- Broken-link repairs
- Formatting and whitespace
- Updating a stale external reference (e.g., a tool's docs URL changed)

Anything that changes the meaning of intent — including a one-line edit to an EARS spec, a skill description, or an HLD principle — is not trivial. Walk the arrow.

## Out of scope

LID's territory is the **structure of intent the agent compiles from**. Not orchestration, not collaboration style, not work scheduling. When a proposal sounds like "LID should help me *do* X" rather than "LID should help my design hold what I mean, and stay true as the system grows," it is outside LID's scope.

Concrete categories that have come up and been declined:

- **Multi-agent orchestration or agent teams.** Coordination belongs to the harness layer, which is evolving fast. LID picking a coordination model freezes a choice the ecosystem has not settled.
- **Personas.** A prompting technique that lives at the model/harness layer. Pure surface growth from LID's perspective.
- **Development styles or team ceremonies.** Owned by the team, not by their intent-tracking tool.
- **Task management or work tracking.** LID's artifacts are *intent*, not *work*. A spec is not a ticket. Linear, Jira, GitHub Issues, and agent-harness task trackers already exist and evolve fast.

This list is descriptive, not exhaustive. New proposals are judged against the principle above.

## Arrow variant by change type

Every contribution walks an arrow, but the arrow shape varies by what is being changed. The HLD's *Key Design Decisions* section names the variants. The practical decision:

- **Change to an existing core plugin** (`linked-intent-dev` or `arrow-maintenance`) — walk that plugin's arrow.
  - *Behavioral skill* (slash-command-invoked, ends in a result that can be checked): `HLD → LLD → EARS → evals + SKILL.md + references/`. A passing eval suite is the gate (see *How many runs is a pass*).
  - *Pure-prose skill* (guides work whose results belong to something else, so it has no checkable output of its own): `HLD → LLD → EARS → SKILL.md + references/`. Verification is dogfooding — the next LID operation in this repo is the integration test — plus scenario evals for the few moments that produce something to check, such as a question the agent should have asked (see *Adding a scenario eval*).
  - *Dual-mode skill* (auto-trigger and slash-command): EARS covers command-mode behavior; ambient-mode behavior is verified by dogfooding.
- **Novel capability not in core** — does not land directly in a core plugin. Lands in [`plugins/lid-experimental/`](plugins/lid-experimental/) first, walking the standard arrow rooted in that plugin's LLD. Promotion into core is earned through community adoption and concrete value stories, not requested.
- **HLD or methodology change** — cascade through every affected LLD and spec in the same PR. Cascade runs on into every segment that relies on what changed, and pauses before it pushes a new decision into another segment's own intent (per the HLD tenet *Cascade follows reliance; pause before deciding for another node*); list the dependents the change reached, and those pauses, in the PR description.
- **Site, examples, or positioning content** — `HLD → LLD → EARS → content + assets`. Build-time link and structural checks substitute for evals.
- **New first-class plugin host** (a tool with its own plugin/skill marketplace, e.g. Cursor) — add its marketplace manifest and per-plugin manifests reusing the existing `plugins/` source, plus a plugin-host section in [`docs/setup.md`](docs/setup.md). `HLD → LLD → EARS → content + assets`.
- **New rule-file tool adapter** (Aider, Continue, etc.) — adapter file plus an entry in [`docs/setup.md`](docs/setup.md). The adapter points the agent at `AGENTS.md`; LID itself stays one source of truth.

The principle behind these variants: **tests when the artifact has a runtime to assert against; dogfooding-or-justify when it does not.** "I could not write a test" is a fine answer for pure-prose skills. It is not a fine answer for behavioral skills or content artifacts — those have established verification modes, and skipping them is breaking the arrow.

## How many runs is a pass

An agent's answers vary, so one run of an eval proves little. The limits, in full in the [`project-structure` design doc](docs/intent/project-structure/project-structure-design.md#eval-suites) under *Pass limits*:

- **Four of five runs** have to pass. Assertions marked `"every_run": true`, which guard somebody's data or an approval, have to hold in all of them.
- **Scenarios your change touches** get five runs. The others in the same skill's suite get one, and four more if it fails, all of which have to pass.
- **A scenario that misses its limit** gets repaired, or gets a `"known_gap"` field with the address of an issue. A scenario that passed before your change can't become a known gap in it.

## Adding a scenario eval

A **capture scenario** is an eval that tests whether the agent draws out what the user hasn't said. It lives in the core skill's [`evals.json`](plugins/linked-intent-dev/skills/linked-intent-dev/evals/evals.json), beside the other scenario evals. The rules in full, with the table of kinds the suite must hold, are in the [`project-structure` design doc](docs/intent/project-structure/project-structure-design.md#eval-suites), under *Capture scenarios*. In short:

- **Record the setup in `notes`:** what the agent is given, where the answer is (nowhere in the project, where something is meant to be missing), who cares about it, and the reasonable answers, with an input that tells them apart.
- **Write the user's side first.** It's a scripted `follow_up`, finished before any run.
- **Grade on the project's files** wherever an assertion can be.
- **Check the scenario with fresh readers before you use it.** Give several agents only its project and its request. Each says what it would build, and lists every choice it made that neither settles. Where something is meant to be missing, their answers have to differ or name the gap. Where nothing is, they have to agree, and list no choice the user would care about.
- **Keep the answers out of reach.** Run it in a staged copy that has the project and the skills without their `evals/` directories, under a neutral folder name, with file dates that don't show what was edited, and with no memory notes from your machine. Don't count a run that fetched the scenarios from the network.
- **Report two rates:** how many gaps the agent brought out, and how often it raised something where nothing was missing. A run passes only when all of its assertions do.
- **Record each run** in the file's `tested_with` list, with the exact model ID.

The suite's other scenario evals need only the last of these. In any eval, write a fixture date that has to stay recent as `{{today-33}}`, 33 days before the run.

## Minimum-surface gate

A new command, skill, plugin, or convention is not just cognitive load for users — it is LID reaching into territory the fast-moving tooling layer (models, harnesses, IDEs, memory systems) is likely to handle better next quarter. Before adding any new surface, clear the gate the HLD names:

> Can the existing surface absorb this, or is the agent about to absorb it anyway?

If existing surface can absorb the change, fold it in. If the agent is about to absorb it, let the agent. Only if both answers are no does new surface get considered, and even then, novel capabilities land in `lid-experimental` first.

## Mechanics

**One PR = one coherent intent change, walked end-to-end through whichever arrow phases it touches.**

Coherence, not size, is the unit:

- Tiny is fine: a sharpened EARS line plus the eval that checks it.
- Larger is fine: an LLD section rewrite cascaded through its specs and skill prose.
- Wrong: bundling unrelated improvements ("while I was in here, I also fixed…"). Each independent improvement gets its own PR. Repairing what the design docs already settle isn't bundling: do it in the PR that finds it, and list it in the description.

The reviewer test: *would I have to context-switch between two unrelated things to evaluate this PR?* If yes, split.

For changes that may add new surface, file an issue before walking the arrow — the minimum-surface gate is better discussed before arrow work that may not survive the conversation. Changes that fit clearly within existing surface (sharpening an existing skill, repairing drift in an LLD, adding an EARS spec to an existing component) go straight to a PR.

Branch from `main`. Lead the PR description with what reviewers actually use:

- **Why** — the motivation and impact: the problem, who it affects, why it's worth doing.
- **What changed** — the substance.
- **How it's been tested** — builds, evals, cold-reads, real-project checks.
- **Packaging checks** — the result line of the packaging-checks run (below).
- **Arrow touched** — a lightweight line naming the segments and EARS IDs (or that the change is trivial).

Include the heavier items only when the change involves them:

- **Minimum-surface gate answers**, when the change introduces new surface.
- **Dogfooding scenarios** a pure-prose change was exercised against.
- **Dependents reached** — the nodes outside the change's own segments that rely on a decision it altered, each with how it adjusted to stay true to what it relies on.
- **Pauses** — any point where new intent crossed a segment boundary, with what was confirmed there before the cascade went on.

These are conventions, not a template to copy-paste; [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) is the starting point.

### Packaging checks

Users install the plugins from `main`, so every pull request records a run of the packaging checks before it merges. There is no hosted CI: whoever prepares the pull request runs them, from the repository root:

```
tools/packaging-checks/packaging_checks.py
```

- **What it checks.** The commit holding the current change — under jj `@`, or `@-` when `@` is empty; under git `HEAD` — compared against `main` fetched from `github.com/jszmajda/lid`. `--rev <rev>` names another commit. The run reads that commit's tracked files, not the working copy, so under git, commit before running. The commit must contain `main`'s tip, so bring the branch up to date with `main` first.
- **Parts.** A static part (frontmatter, size, versions, repository structure) and two host-loading parts (Claude Code and opencode). It needs Python 3 with PyYAML. The Claude Code part needs a Claude Code login, and the opencode part a container runtime (Docker). `--no-host` skips the host parts, which then report *owed*.
- **The record.** Paste the one-line result the tool prints into the pull request's *Packaging checks* line. The line names the commit and tree it checked, so a push after the run needs a new run.
- **The gate.** A pull request merges only when every part of the run on its final commit is *pass* or *skipped*. The other states are *fail*, *inconclusive*, *error*, and *owed* — see [*Result states*](docs/intent/packaging-checks/packaging-checks-design.md#result-states).

On a contributor's pull request, the run that gates the merge is the maintainer's, on the final commit after the version is raised (see *Release / versioning*). A contributor's own run may therefore fail only the version checks, and its host parts may be *owed*.

## Share a project you built

Built something with LID? The site's Examples pages show projects built with it, each with a page of its own, its intent tree drawn out, and a link to the story of how it was built. Add yours with a pull request that adds one folder, `site/src/examples/<your-project>/`.

Open the pull request with the example template: add `?template=example.md` to the pull request's URL, or copy [`.github/PULL_REQUEST_TEMPLATE/example.md`](.github/PULL_REQUEST_TEMPLATE/example.md) into its description. It lists the folder's files and how to make your tree file. The format in full, with every rule the site's build checks, is in the [`examples-showcase` design doc](docs/intent/onboarding/examples-showcase/examples-showcase-design.md).

An entry is content within that segment's existing design, so adding one walks no arrow: no design doc, specs, or tests to write. You need no *Packaging checks* line either; the maintainer records it. Private projects are welcome: the page shows only what you choose, and your tree can be drawn without a single name in it.

## Release / versioning

The three plugins share one semver version, set in each plugin's `.claude-plugin/plugin.json`. It is also the LID conventions version a project records as `- Version:` in its `## LID` block. No marketplace manifest carries a version: Claude Code reads it from `plugin.json`, and the Cursor manifests omit it.

**Every merge that changes shipped plugin files raises the version.** Claude Code updates an existing install only when the version changes, and users install from `main`, so a merge that leaves the version alone never reaches existing installs. A plugin's shipped files are its tracked files under `plugins/<plugin>/`, except any `evals/` directory; the CHANGELOG counts. A merge that changes no shipped file leaves the version equal to `main`'s.

The raise is to the next version after `main`'s, with none skipped, and all three plugins move together whichever of them changed. Its size says what a downstream project must do:

- **Patch** — the change asks nothing of a project: a fix, a new host, a new experiment, reworded guidance.
- **Minor** — a structural or convention change a project adopts through the release's migration steps.
- **Major** — radically new or breaking behavior.

A patch demands no migration. It may carry optional refreshes — template rewording, a changed workflow doc — which reconcile-conventions offers to projects; a change a project must make to stay correct is minor and carries the migration steps. So for the instruction-file template that `/update-lid` writes into projects, a wording fix is a patch, and a change to what the template tells an agent to do is minor.

**The release travels with the change.** A pull request that changes shipped plugin files also:

- sets the raised version in the three `plugin.json` files;
- adds the version's entry at the top of [`CHANGELOG.md`](CHANGELOG.md). A minor or major entry carries exactly one migration section, headed with the two major.minor versions (`### Migration (v1.4 → v1.5)`), which `update-lid`'s version-walk reads to guide projects through the upgrade. A patch entry carries none;
- regenerates the shipped workflow doc (`plugins/linked-intent-dev/skills/update-lid/references/workflow-doc.md`) from the core skill source with `tools/packaging-checks/packaging_checks.py --write-workflow-doc`. The doc takes the new version as its stamp only when its assembled content changed.

On a contributor's pull request, the maintainer raises the version, writes the CHANGELOG entry, and regenerates the workflow doc before merging, because the right version depends on what else has merged by then. Contributors leave these three to the maintainer.

**What the CHANGELOG records.** Changes to what the plugins ship, in version entries only, newest first, so its first `## ` heading is the current version. It has no `[Unreleased]` section: every shipped change is released as it merges. Work that ships in no plugin — the site, research, this repository's design docs and tooling — takes no entry; its record is the repository history and pull requests. The file follows Keep a Changelog. It is canonical at `plugins/linked-intent-dev/CHANGELOG.md`, aliased by the repo-root symlink, so it ships inside the plugin.

**Releases that span several changes** gather on a release branch and merge to `main` once, as one version. `main` holds only released content.

**After the merge**, the maintainer tags the merge commit `v<version>` and publishes a GitHub Release with notes from the version's CHANGELOG entry. A minor or major Release also posts to Discussions *Announcements*, and so does a patch the maintainer chooses to announce:

```
gh release create v<version> --target <merge commit> --notes-file <entry>                                       # patch, not announced
gh release create v<version> --target <merge commit> --notes-file <entry> --discussion-category Announcements  # minor, major, or an announced patch
```

Every version is tagged, patches included: a project's instruction file links to the workflow doc at the tag of the project's recorded version. The next pull request's packaging checks fail if `main`'s version has no tag.
