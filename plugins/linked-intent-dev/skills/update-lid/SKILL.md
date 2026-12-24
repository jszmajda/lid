---
name: update-lid
description: "Configure or reconcile a project for linked-intent development (LID). Dispatches on project state — fresh bootstrap, append directives to an existing agent-instructions file (AGENTS.md or CLAUDE.md), add a missing mode marker, reconcile convention drift, or move the project between modes, such as from Lite to Full. Invoked as /update-lid. For fresh projects with no LID artifacts, users typically invoke /linked-intent-dev (the workflow skill) instead and the workflow's Phase 1 calls this skill's bootstrap branch."
---

# update-lid

Set a project up for LID, keep its setup current, and move it between modes. What you find in the project decides what to do, not whether the request says "set me up" or "update what we have".

*The person* here is whoever you're working with. *The workflow skill* is `linked-intent-dev`, and its files named here are in `../linked-intent-dev/references/`. *The installed version* is the `version` in this plugin's manifest, `plugins/linked-intent-dev/.claude-plugin/plugin.json` (`../../.claude-plugin/plugin.json` from this skill). The three LID plugins share it, and it's also the version of LID's conventions.

## The instruction file

LID's directives, the `## LID` block, and the navigation table live in the project's agent-instructions file. Never branch on which host you're running under.

- **To read or update a project:** use `AGENTS.md` if it exists, and otherwise `CLAUDE.md`. Update that file in place. A project that uses `CLAUDE.md` keeps it; don't move it to `AGENTS.md`.
- **When there is neither:** create `AGENTS.md`, and a `CLAUDE.md` symlink to it (`ln -s AGENTS.md CLAUDE.md`), so that every host reads the same content. Where symlinks aren't available, as on Windows without Developer Mode, write a `CLAUDE.md` whose only content is `@AGENTS.md`.

## What to look for

Check all of these on every run, by exactly these signs. Don't guess or match loosely.

- **LID directives:** the instruction file contains `linked-intent-dev` or `Linked-Intent Development`. Either is enough.
- **The `## LID` block,** the only thing that says what mode and version a project has. Its bullets are:
  - `- Mode: {Full|Lite|Scoped}`, in any letter case and with any spacing. Any other value counts as no mode recorded;
  - `- Version: {X.Y.Z}`, the LID version the project's docs conform to;
  - `- Upkeep:` (*Recording the run*) and `- Workflow doc: declined` (*Workflow doc*), where the project has them.

  It's malformed when the heading is anything but a bare `## LID` (such as `## LID Mode: Full`), when it has no valid `- Mode:` bullet, or when it holds any other bullet. A missing `- Version:` doesn't make it malformed.
- **The project's version against the installed one.** Compare major.minor.
  - **Lower:** the project is behind. A lower patch number alone isn't, because a patch asks nothing of a project.
  - **Newer, patch included:** a newer LID plugin has already worked on this project.
  - **Not written as `X.Y.Z`:** read what parses. Drop a leading `v`, and take a missing patch as `0` (`v1.3` is 1.3.0). When that's behind, walk from there: writing the installed version over it would skip every migration in between.
  - **Missing, or nothing parses:** the project predates versioned conventions, and is walked from the start.
- **The arrow-maintenance overlay:** `docs/arrows/` exists in the project root. The navigation table has the overlay's row if and only if it does.
- **Convention drift:** see *Reconciling conventions*.

## What to do

Take the rows in order. Stop at the first that applies, unless it says to go on.

| What you found | What you do |
|---|---|
| The project's version is **newer** than the installed one | **Stop,** whatever was asked for. Tell the person to update their LID plugins, and change nothing: reconciling against an older plugin would undo what the newer one did |
| No mode is recorded, `docs/design.md` holds a `<!-- node: … -->` marker, and there's no `docs/high-level-design.md` | **Ask whether the project is meant to be in Lite mode,** and change nothing until they answer, because the answer decides where the design is. On a yes the mode is `Lite`, and the next row doesn't apply, because nothing has to move. On a no it's the one they give, or `Full`. Then go on |
| They want to move **into Lite, or from Lite to Scoped,** and the project has LID directives, or a design in `docs/high-level-design.md` or `docs/intent/` | **Stop.** Say that there's no path for that move, and change nothing. Changing the mode alone would send every skill to look for the design where it isn't |
| No instruction file, or one with no LID directives | **Set LID up** (below) |
| LID directives, but no `## LID` block or a malformed one | **Fix the block** (below), and go on |
| The project's version is **behind**, or it records none | **Walk it forward** (*Version-walk*), and go on |
| They asked for another mode | **Change the mode** (*Moving between modes*). Go on if you also walked the project forward in this run |
| Nothing above is left to do | **Reconcile conventions** (below). When there's no drift, tell the person what you found, and change nothing but the date in *Recording the run* |

Propose every change before you make it, and wait for a yes, except where this page says not to ask. Put each choice in the project's own terms, its components, designs, and specs, and not in LID's vocabulary.

## Setting LID up

**When another skill calls this.** `/map-codebase` passes the mode, and in Scoped the paths: use them, and go straight to step 3 without asking anything again. The workflow's Phase 1 has already asked step 1's question, so start at step 2. In both cases that skill has offered the newcomer tour, so don't.

**Newcomer tour.** Otherwise, check whether the memory your harness has already put in your context shows that this person has met LID: a record of the LID tour, or other memories of working with LID. If it doesn't, read the workflow skill's `references/tour-offer.md` and follow it. It puts a card in your first turn, above step 1's question or step 2's proposal. A project that already has LID directives gets no offer.

### 1. Ask what the project is for

Skip this when the person's own words say what a good result and a bad one would be. A list of features, or the problem by itself, doesn't. Otherwise ask about one concrete case in the project's own terms, where the answer would change the design: "Suppose that a year from now half the street borrows tools, but the two people who run the shed are worn out. Did it work?" Don't ask for goals or requirements by name. The answer shows which mode suits the project, so don't recommend one yet. Create nothing, and wait.

### 2. Propose a mode

Do this in your next message, or in your first when step 1 wasn't needed.

- **Recommend Lite** when what they've said shows the kind of project that `lite-mode.md` says Lite suits. Give that as the reason, and say what comes with Lite (below) in the same message. The number of features or rules is never a reason, for Lite or against it.
- **Otherwise propose Full.** When they passed over step 1's question, say in a sentence how Lite differs.
- **When only part of a larger project will use LID,** that's Scoped. Ask which paths are in scope (at least one) and which to exclude, if any.
- **When they aren't sure,** describe all three before you ask them to choose:
  - **Full**: the whole project, with a design doc for it and one for each component. They review each phase's work before the next begins.
  - **Lite**: the whole project, with its entire design in one file and no review stops.
  - **Scoped**: one part of a larger project. The docs are the truth inside that part, and the rest is left alone.
- **When they've already chosen,** don't propose another mode. Asking for a single design file or for the light version is choosing Lite, and so is accepting your recommendation. If they've named Full, or Scoped with its paths, go ahead without waiting: the request was their yes. If nobody chooses, the mode is Full.
- **When `docs/design.md` already exists without LID's node markers** and the mode is to be Lite, say what's in it, and ask whether to build the Lite file from it or keep it under another name. Never overwrite it.

**What comes with Lite.** Before you set it up, the person has to have heard this and replied, even when they asked for Lite themselves:

- the phases run without review stops, so they won't be shown the design or the specs before the code is written;
- you work straight through what they've settled, and stop to ask about what they haven't. You can't tell in advance where that will be, so it will happen along the way;
- you can miss a choice they would have caught by reading;
- where your host has no subagents, your checks are of your own work;
- they can have the stops by asking;
- the project can move to Full later without losing anything.

If their first request asks for Lite, say this in the same message as step 1's question, or with the proposal when there's no question. If they ask for it later, say it in your next message.

### 3. Write the files

- **The instruction file,** from `references/agents-md-template.md`, with the mode, and the installed version as `- Version:`. In a file that's already there, append the directives, and leave everything else as it is.
- **In Full or Scoped,** whatever is missing of `docs/`, `docs/intent/`, and `docs/high-level-design.md`, the last from the workflow skill's `hld-template.md`. Specs live in the node folders under `docs/intent/`, with no folder of their own.
- **In Lite,** `docs/design.md` unless LID's is already there, from the template in `lite-mode.md`, and neither `docs/high-level-design.md` nor `docs/intent/`. Ask about leans first, as its § Starting the file says, in the message that proposes Lite or says what comes with it. Start the file with the purpose and any tenets. When the project already has code, name the parts the file doesn't cover yet. Each component gets its section from the change that first touches it.
- **In the design file, only what the person has said about the project,** their answer to step 1 included. Mark every other section "not yet specified". When they passed over the question about what the project is for, add where it was asked ("asked at setup", or "asked at a change" when the workflow asked it) to the section the answer would have filled.

Don't create `docs/planning/`, now or on any later run: plans belong to the agent's own tools. Don't create folders for decision docs either. The first decision doc at each level brings its own: `docs/decisions/` for the project, `docs/intent/<segment>/decisions/` for a segment.

## Fixing the `## LID` block

Write the block in its proper form, in place of the malformed one, so that there's never a second: a bare `## LID` with the bullets listed above, and no others.

- **Mode:** the one the block records, in its heading or anywhere else, or the one the person has just given. When there's neither, `Full`.
- **Version:** the one recorded, read as above. When there's none, don't write one: the version-walk will, when it completes.
- **The other two,** as they are, where the project has them.

**Don't ask first,** since the fix has only one right result. In your reply, say what's wrong with the block and what you're changing it to, and then make the edit in the same turn. If your harness asks the person to approve the edit, that approval is their go-ahead, so don't ask for it in the reply as well. Report the fix with your other changes, with what was wrong as well as what it says now: "The mode was written into the heading, where LID's skills don't look for it. It's now on a line of its own." It isn't an update that changes the project's version.

## Version-walk

Bring the project forward one release at a time, in ascending order, from its version to the installed one. Each minor or major release in `plugins/linked-intent-dev/CHANGELOG.md` (`../../CHANGELOG.md` from this skill) has a `### Migration (v1.3 → v1.4)` section with the steps for a project's docs. Patches have none. Read each section on the way, and sort its steps, splitting any that mix the two kinds:

- **Mechanical steps** have one right outcome, such as adding `parent:` and `prefix:` frontmatter to design docs, or raising `schema_version` in `docs/arrows/index.yaml`. Propose them together, and apply them on one confirmation. When the project has a `docs/lid/workflow.md` that nobody has edited since its version's release, copying the shipped doc over it is one of them; bring up an edited copy when you reconcile instead.
- **Judgment steps** need the person's decision, such as turning an informal parent doc into a sub-HLD. Propose each by itself, with the migration's text, the files it affects, and what you recommend. Never apply one without their word.

A step marked informational asks nothing of the project. Sum these up in your reply.

**Then set `- Version:`, and the version in the workflow doc's URL, to the installed version,** once, at the end of the walk. If the person turned down the mechanical steps, leave it as it was, so that the next run offers them again. Do set it when the main structural move is made and they've only put off a judgment step: a project that has made a release's main structural move is on the new conventions, and leftover cleanup doesn't hold the version back. What you owe the person is a clear account, so name each release you walked through and what it asked of this project, every step they put off, and every marker still there. Leave the markers in place, so that later runs find them again.

### Nodes left unresolved

Some migrations leave a sign that a node still needs a decision. There are two:

- **a node folder that holds a design doc or spec file other than its own** `<node>-design.md` and `<node>-specs.md`. This is an LLD that hasn't moved into a folder of its own, which is the step most often dropped;
- **a design doc whose `prefix:` is an array.**

They're easy to forget, because everything around them looks finished. So bring each one to the person, during a walk and whenever you reconcile. Name the node in the project's own terms, and recommend a way to settle it: move the extra LLD into its own child folder, turn a node's several prefixes into types within one leaf (`<LEAF>-<TYPE>`), or split it into sibling leaves. Apply it only when they agree. Never leave one without saying so, and never settle one silently.

## Reconciling conventions

Look for these differences, whatever version the project is at, and propose a change for each one you find, for the person to confirm:

- **missing design files** that the mode needs: `docs/high-level-design.md` and `docs/intent/`, or in Lite `docs/design.md`. If the design is where another mode keeps it (a marked `docs/design.md` in a Full project, or `docs/intent/` in a Lite one), somebody changed the mode without making the move. Say so, ask which mode is meant, and create no design file until they answer, because every skill would read the empty one;
- **a Scoped project whose `## LID Scope` section is missing or names no paths.** Ask which are in scope;
- **outdated directives** in the instruction file, compared with the template as it reads for this project's mode and overlay. Sentences the project has added, such as what to ask about or whether to stop for review, aren't drift;
- **a `- Version:` that isn't written as `X.Y.Z`,** where what parses is the installed major.minor;
- **unresolved nodes** (above);
- **a copy of the workflow doc** that's out of date or edited (*Workflow doc*).

When you apply any of them, set `- Version:`, and the version in the workflow doc's URL, to the installed version. When you apply none, leave it as it is. If the person declines them all, still sum up what you found.

## Moving between modes

- **Scoped to Full:** move the design docs into the standard places: `docs/high-level-design.md`, and a folder for each node in `docs/intent/` with its `{node}-design.md` and `{node}-specs.md`. Where two scoped arrows cover the same components, show the person one overlapping pair at a time, and have them reconcile it before you go on. Never merge them yourself. Change the `- Mode:` bullet, and remove the `## LID Scope` section.
- **Full to Scoped:** ask for the paths, change the `- Mode:` bullet, and add a `## LID Scope` section from the template. Move no files.
- **Scoped with other paths:** rewrite the `## LID Scope` section.
- **Into Lite, or from Lite to Scoped:** there's no path, whether or not the project records a mode (*What to do*).

### From Lite to Full

**Propose the move once, as a whole,** even when the person asked for it, because the proposal is where they see what it does: the file's opening becomes the high-level design, each section becomes a folder of its own, and nothing the design says changes, spec IDs included. After it, the phases stop for review unless they'd rather not. If they've already said yes to the workflow's offer, that's their yes, so don't ask again whether to move.

Before you move anything, raise these two where they apply, in the same message as the proposal when you make one:

- **Sections that keep changing together,** by the history of `docs/design.md`. Name them, and ask whether to divide them differently, since that's much cheaper in one file than across folders. If they want to, do it in the file first, as a change of its own. Say that a plain yes moves the sections as they are.
- **Uncommitted work.** Suggest committing it first, so that the move can be read and undone by itself.

Then move everything in one run. Before you start, list the project's spec IDs and run its tests, so that you can compare afterwards.

1. **The opening becomes the HLD.** Turn `docs/design.md` into `docs/high-level-design.md`. Keep its purpose, tenets, and decisions, apart from a row that recorded a no to this move, and add the other sections in `hld-template.md`. Write into them only what the project's docs and the conversation already say, and mark the rest "not yet specified".
2. **Each marked section becomes a folder.** Put its specs in `docs/intent/{node}/{node}-specs.md`, and the rest in `{node}-design.md` beside it. The marker becomes frontmatter: `parent: high-level-design`, and `prefix:`. Each citation of another section's spec gets a `## Relies on` entry that names the test that pins it, or says that it's unpinned (`relies-on.md`). A decision doc about this component alone moves into the folder's `decisions/`. One about several stays in `docs/decisions/`.
3. **Leave every spec's ID, status marker, and `[inferred]` marker as it is, and every `@spec` tag.**
4. **The instruction file follows.** Change the `- Mode:` bullet, use the template's navigation table for Full, and take out the bullet about Lite.
5. **Check the result:** the same spec IDs as before, each in exactly one spec file; every `@spec` tag names one of them; and the tests pass as they did. When a check fails, repair the move or put the files back as they were, and tell the person what failed and which you did.

**Afterwards,** tell them that phases stop for review from here on, unless they'd rather not. If they'd rather not, follow `working-without-stops.md` § Turning stops off or on. Name the decisions still marked `[inferred]` and the sections still open, and offer to start on what prompted the move. None of this is a condition of the move.

## Workflow doc

An agent on a host with no plugins reads the whole workflow from `docs/lid/workflow.md`. The instruction file's workflow section tells it to, and has it offer the person the doc when it's missing.

- **Don't offer the doc yourself.** You're on a host that has the skill, where the doc adds nothing, and a copy ties the project to the release it came from.
- **Keep a `- Workflow doc: declined` bullet** wherever you find it. Never write one, and never treat its absence as drift.
- **When the person asks for the doc,** copy this skill's `references/workflow-doc.md` to `docs/lid/workflow.md` as it is, with the header that names its version and says where changes belong. Never write or edit the workflow for one project.
- **When you reconcile and a copy differs from the shipped doc,** in its version or its content, show the person the difference and recommend what to do: copy the shipped doc again, and move anything the project added into the instruction file or upstream to LID. Never overwrite an edited copy without their yes.
- **For Aider,** when the person wants it to load LID's instructions every time, offer a committed `.aider.conf.yml` that says `read: AGENTS.md`, and no instruction file of Aider's own. LID's setup guide has notes for each tool: https://github.com/jszmajda/lid/blob/main/docs/setup.md

## An old `docs/planning/` folder

LID doesn't use one. When the project has it, say that it's obsolete, sum up what's in it, and offer to remove it. Never remove it without the person's explicit yes.

## Recording the run

When a run that set LID up or checked for drift is finished, write today's date after `update-lid` in the `## LID` block, even if nothing else changed. A run that set LID up writes the same date after `suggested`. Add the bullet if it's missing, with `never` wherever there's no date:

```markdown
- Upkeep: update-lid 2026-12-01, lid-coach never, arrow-maintenance never, suggested 2026-12-01
```

Say in your reply that you're writing it, and don't ask first. Change only that bullet, and leave any uncommitted edits in the file as they are. If the bullet itself has some, leave it and say so. A run that's waiting for the person's answers isn't finished yet. The date isn't an update that changes the project's version, and a missing bullet isn't drift. Write no date when the bullet says `- Upkeep: off`, when you stopped without changing anything because of the project's version or a move that has no path, or when all you did was change the mode.

## Before you finish

- **If you changed any file,** read it back, and sum up which files changed and which sections you added or altered. The person should never need a diff to learn what you did.
- **If you changed nothing but the date,** say what you found: the mode, the version and whether its major.minor is the installed one, whether the overlay is there, and which design files exist. Never end a run without a word.
