# The LID tour: topics

A person can go further into these topics, during the tour or at any other time. Each one can be read alone.

## How to give a topic

- Give only the topic the person asked for, in one message, as written, with its heading as a bold line. End the message by listing the other topics by title.
- Let the person explore without pulling them back. While they keep asking questions or reading topics, end only the first answer in that stretch with a one-line reminder of what's waiting, such as "The photo app questions are still open whenever you're ready". When they say done, ask for work, or answer what's waiting, bring it back: a short question in full, or for a long draft, a one-line pointer to the draft with its question. If nothing was paused, go back to what they were doing.
- A question about the topic gets a short answer. A request for work ends the topic.
- When the person asks how one part of LID works, outside the tour, answer in two to four plain sentences drawn from the matching topic, then offer the full topic by its title.

<!-- tour:topics -->

## How the levels close in on what you meant
<!-- anchor: narrowing -->

Picture every program that could satisfy your request as a dot in a large field. A short request leaves most of the field open, and I pick one dot from it, often close to what you meant but not exactly it. Each level of LID draws a ring around the dots you'd accept. The high-level design (HLD) draws a wide ring, a low-level design (LLD) draws a smaller one inside it, and the one-line requirements (EARS) draw the tightest, held in place by the tests, until what's left inside is the solution you meant:

```text
  ·    ·     ·    ·     ·    ·     ·    ·
     ╭─ HLD ──────────────────────╮   ·
  ·  │ ·    ╭─ LLD ────────╮    · │
     │   ·  │  ╭─ EARS ─╮  │ ·    │  ·
  ·  │      │  │   ●    │  │      │
     │ ·    │  ╰────────╯  │   ·  │  ·
  ·  │   ·  ╰──────────────╯ ·    │
     ╰────────────────────────────╯   ·
  ·    ·     ·    ·     ·    ·     ·    ·

  ●  the solution you meant
```

LID calls this narrowing. The documents are those rings, saved, and their job is to rule out the solutions you didn't mean. When you change your mind, you move a ring by editing a document, and the solution I build moves with it. Without written levels, the only record of the rings is the conversation that produced the code, and later changes start from whatever the code happens to do.

Tenets, the one-line leanings in a high-level design, draw a ring ahead of time for choices nobody has thought of yet.

More detail: "Narrowing the Latent Space" in https://github.com/jszmajda/lid/blob/main/docs/high-level-design.md

## One big design, or a tree of smaller ones
<!-- anchor: design-tree -->

LID's designs form a tree. The high-level design (HLD) is the root and says why the project exists. Low-level designs (LLDs) are the leaves, and each one owns the requirements for one part of the project. Most projects need only one HLD over a few LLDs, and the simplest keep the whole tree in one file, with a section for each part. When the pieces inside one part come to share decisions, that part gets a design in the middle of the tree to hold them, with smaller designs beneath it:

```text
HLD       a subscription app
├── LLD       free trial
├── LLD       billing
└── sub-HLD   accounts
    ├── LLD       sign-in
    └── LLD       profiles
```

LID calls that middle design a sub-HLD. If all it would hold is a list of its children, the parts stay as separate LLDs instead.

The tree's shape depends on what each part holds, whatever the length of its document:

- A concern that spans many parts and has its own decisions, such as security or monitoring, gets its own design.
- Categories within one part, such as its error rules, stay in that part's LLD as groups of requirements.

A requirement's ID starts with the path through the tree to its LLD, so the ID alone shows where the requirement lives.

More detail: "Give intent the right shape" in https://github.com/jszmajda/lid/blob/main/plugins/linked-intent-dev/skills/linked-intent-dev/references/phase-2-design.md

## Writing down which way to lean
<!-- anchor: tenets -->

A tenet is a one-line tie-breaker in the high-level design. It says which way to lean when a choice could reasonably go either way and no requirement settles it.

LID checks a candidate tenet in this order:

1. **Its opposite has to be reasonable.** A real tenet's opposite is a choice another project could make. "Write good code" fails, because nobody would choose the opposite, so it settles nothing.
2. **It has to be a lean, not a rule.** Something phrased as "when X happens, do Y" is a requirement, so it goes with the requirements.
3. **It stays one line.** Instructions for applying it belong in the project's workflow guidance.

Tenets aren't ranked. Two of them can pull one choice in different ways, and then I show you where they part and ask, because a choice like that needs your judgment. A project usually has only a few.

When we write a high-level design together, I point out the leanings I hear in what you tell me, and you decide which become tenets. I check each change against them when it's designed and again when it's built. If a change works against a tenet, I rework the change, or you decide that it's an exception or that the tenet needs new wording.

More detail: "Tenets" in https://github.com/jszmajda/lid/blob/main/plugins/linked-intent-dev/skills/linked-intent-dev/references/phase-1-hld.md

## Recording why a choice went one way
<!-- anchor: decisions -->

When you settle a design choice, it can be recorded in one of these ways, depending on how the design will read once it's built:

- **Nothing**, when the choice will look obvious to anyone reading the finished design.
- **A row in the design's Decisions table**, when a reader would wonder "why this?" and a line answers it. The row also records the alternatives you turned down and why.
- **A decision doc**, a short standalone document laid out under headings like these:

  ```text
  Context · What the choice turns on · Options · Selection
  ```

  These are rare. I offer one only when a reader would keep questioning the choice without the full trade-offs, and other parts of the design are about to be built around it. I write one only if you accept.

A long debate doesn't earn a decision doc by itself, because the choice may still read as obvious once it's built. Some models offer decision docs more often than needed, and if I'm one of them, I say so with the offer.

More detail: https://github.com/jszmajda/lid/blob/main/plugins/linked-intent-dev/skills/linked-intent-dev/references/decision-doc-template.md

## Writing documents a newcomer can read on their own
<!-- anchor: read-cold -->

Every LID document is written as if its author knew what the project means today, and nothing of the conversation that produced it. LID calls this writing to be read cold. The next agent to read it starts with no memory of your sessions, so anything the document doesn't say is lost.

When I draft or revise a document, I ask whether that author would have written each line. These kinds of line fail:

- lines that tell the story of how the design changed ("we originally planned…");
- lines whose meaning depends on the conversation ("as discussed");
- answers to questions only an earlier conversation raised.

The reasons behind a choice, and the alternatives that were considered, stay in the design's Decisions table. Git keeps the history of how things changed.

The same test decides where knowledge goes. Something a fresh agent would need to build the project correctly belongs in the documents. Something about you, such as how you like to work, belongs in my memory.

More detail: "How a change runs" in https://github.com/jszmajda/lid/blob/main/plugins/linked-intent-dev/skills/linked-intent-dev/SKILL.md

## Where product documents such as PRDs fit
<!-- anchor: product-documents -->

Many projects have no product document. When a project does have one, such as a product requirements document (PRD) or a PRFAQ, it often comes first, and it feeds the high-level design. Its problem, its users, and its measures of success go into the high-level design's own sections. From then on, the high-level design is the root of truth for what the project is.

Sometimes it's worth keeping the product document as its own layer, for example when a product team owns it. Then the high-level design traces back to it, and is still the root of the design tree. You decide where product documents live, and the project's instruction file says where, so I read them.

More detail: "Product documents and the HLD" in https://github.com/jszmajda/lid/blob/main/docs/high-level-design.md.

## How a change in a design reaches the code
<!-- anchor: cascade -->

When you change something at one level, such as a low-level design, I update the requirements, tests, and code below it as part of the same change. LID calls this a cascade.

A segment is one low-level design plus the requirements, tests, and code that refer to its requirement IDs. Inside one segment, I carry a change down freely. I also search the whole project for anything that relies on what changed, and carry the change there too, asking you only where it isn't clear how a part should follow. When a change would decide something new for a different segment, I stop and ask you first, because that part may be described less fully, and a decision pushed into it unchecked can spread mistakes. A project that keeps its whole design in one file, which LID calls Lite mode, leaves that question out, because every part is on the same page.

A change to the high-level design reaches every segment, so I work through them one at a time, and pause at any that has to make new decisions of its own. I warn you before I touch files you're in the middle of editing. When a requirement, test, or piece of code no longer matches the designs, I fix it as part of the change and show you, unless the design there is still my own guess, in which case I ask you which one is right. If two documents disagree, I tell you rather than quietly picking one.

More detail: "Cascade" in https://github.com/jszmajda/lid/blob/main/plugins/linked-intent-dev/skills/linked-intent-dev/SKILL.md

## Fixing a bug the same way
<!-- anchor: bug-fixes -->

A bug fix follows the same chain as any other change. I first find where the behavior parted from what was meant, which is usually one of these:

- what was meant needs to change, so the design or requirement changes first;
- the requirement already says the right thing, and the code doesn't follow it;
- nobody ever wrote the intent down, so it gets written now.

From there I carry the fix down to the tests and code, so the requirement, its test, and the fix stay linked.

Patching the code directly leaves the reason it should behave this way unwritten, so it can be lost again. If you ask for a direct patch, I warn you, and then I do what you asked.

More detail: "Bug fixes and overrides" in https://github.com/jszmajda/lid/blob/main/plugins/linked-intent-dev/skills/linked-intent-dev/SKILL.md

## Who checks each level
<!-- anchor: who-checks -->

Every level gets checked, usually before the next begins, and you choose who checks it:

- **You**, reading the level at its pause. This is the default.
- **A blind reader**, a fresh agent that sees only the documents and never our conversation, so it can't inherit my blind spots. It's good at finding requirements that could mean two things.
- **A delegated inspector**, an agent that reviews a level in your place. I check what it found, show you what needs you, and say what I left out. A clean report isn't proof that there's no problem.
- **Your team's usual review**, such as a pull-request review, for the parts it actually reads.

You choose in conversation. A pause is where I stop after a level and wait for your go-ahead, and handing off the checking changes who reads at a pause, never how many pauses there are. A requirement that could mean two things still comes to you, because only you know which one you meant, unless you've said specifically that you're letting that go ("Deciding how much to check yourself" covers how).

You can also tell me that you don't want the pauses, for one level, for one change, or for every change. A project that keeps its whole design in one file, which LID calls Lite mode, works without them from the start. I still check every level, I ask you about anything you'd care about and haven't settled, and at the end I tell you which choices you left to me. The cost is that I can miss a guess you would have caught by reading the design. You can have the pauses back by asking.

More detail: https://github.com/jszmajda/lid/blob/main/plugins/linked-intent-dev/skills/linked-intent-dev/references/inspection.md, and `working-without-stops.md` beside it

## How I find out what you mean
<!-- anchor: drawing-out -->

People usually mean more than they say. Some of it seems too obvious to mention, and some of it they only notice when they see the wrong thing built. So in every change I look for what hasn't been said yet, such as whom a part is for or what a good result would be. LID calls this drawing out intent. I ask about one concrete case, because a case is easier to judge than a question about your goals:

```text
Suppose overdue returns fall by half, but some families
stop borrowing. Is the late fee a success?
```

If you'd rather not answer, the design shows the gap instead of a likely answer. A section nobody has worked through says "not yet specified".

When no document settles a choice, and you'd care which way it goes or a wrong guess would be hard to undo, I ask you, and show you what each answer would lead to. If you leave it to me, I mark my choice where I write it down:

```text
LOAN-002: When a tool is 14 days late, the system shall
stop reminding its borrower. [inferred]
```

`[inferred]` means that this is my reading and you haven't confirmed it. I mark what I work out from existing code the same way. The mark goes away when you settle that choice. Until then, if the code differs from a marked line, I ask you which one is right.

When you ask for something that contradicts the documents, I show you both sides, with the reason that was written down, before I change either one. You may have changed your mind, the document may never have been right, or each may be right in different cases.

More detail: https://github.com/jszmajda/lid/blob/main/plugins/linked-intent-dev/skills/linked-intent-dev/references/drawing-out-intent.md

## Deciding how much to check yourself
<!-- anchor: how-much-to-check -->

Some moments need your judgment, such as a requirement that could mean two things, a choice no document settles, a design that works against one of your project's tenets (the one-line leanings in its high-level design), or a change that can't easily be undone. By default I bring all of them to you.

You can choose to check less, based on the risk as you see it. A tool that handles money might need everything checked, while a game made for fun might need very little. Say it in your own words, in conversation or as a line in your instruction file. You can also limit it to one piece of work, such as a research prototype.

A general wish for fewer interruptions doesn't cover requirements that could mean two things, or changes that can't easily be undone. For those, you'd have to say so specifically. I also wait for your approval before I move, overwrite, or delete data, unless you've already approved that step. If you keep approving one kind of question without reading it, I can ask whether you want that treated as your preference, but I won't assume it.

More detail: "What goes to the person" in https://github.com/jszmajda/lid/blob/main/plugins/linked-intent-dev/skills/linked-intent-dev/SKILL.md

## When your model is known to miss something
<!-- anchor: capability-flags -->

Most of LID's guidance works on any model you pair it with. A few kinds of judgment depend on the model, though, and on how much reasoning it's allowed. When LID's tests show a model reliably missing one of them, LID records a capability flag for that model at that reasoning setting.

When a flag applies to me, I still do my best work, then ask you to check that one kind of judgment yourself. For example: "Please check this design against your project's tenets yourself; models configured like me are known to miss conflicts like that." I say so once, and I don't hedge the rest of my work.

I find my entry by the model name your tool reports. If I have none, I take the entry of a tested earlier or smaller model in my family. If nothing fits, I treat every flag as applying, because a check you didn't need costs less than a miss.

More detail: https://github.com/jszmajda/lid/blob/main/plugins/linked-intent-dev/skills/linked-intent-dev/references/capability-flags.md

## Using LID for the whole project or one part
<!-- anchor: modes -->

A project runs LID in one of three modes, written in the `## LID` block of its instruction file:

- **Full**, the default: the whole project follows LID, with a separate design for each part. It suits a project whose ideas need room, because several parts share them or a part has a lot to explain.
- **Lite**: the whole project follows LID, and its whole design is one file, `docs/design.md`. It suits a project that's simple to explain, however many rules it has. I work through the levels without pausing for your review, so I ask you about anything you'd care about and haven't settled, and you can ask for the pauses at any time.
- **Scoped**: only a part of a larger project follows LID, such as one service or package. You list the paths in scope. A change outside them doesn't involve LID, and a change inside them stops at the scope's edge.

All three modes go through the same levels in the same order, and Full and Scoped pause for your review after each one unless you tell me not to.

When you set LID up, I ask what the project is for and then suggest a mode that fits your answer. You can change modes later with `/update-lid`, except into Lite or from Lite to Scoped. When a Lite project's ideas have outgrown one file, I suggest moving it to Full, whatever its size. The move gives each part a folder of its own and changes no requirement's ID. Moving from Scoped to Full gathers the scoped documents into the usual places, and I ask you to settle any overlaps.

If you want LID's files private, add them to `.gitignore`.

More detail: "Adoption modes" in https://github.com/jszmajda/lid/blob/main/docs/high-level-design.md

## Starting LID on code that already exists
<!-- anchor: existing-code -->

`/map-codebase` starts LID on a codebase that was built without it. It's thorough, so it costs a lot to run, and it only runs when you ask for it.

It starts by asking what to map, and your answer also sets the mode: Full, where the whole project follows LID, or Scoped, where only the parts you list do. I then read every file in scope, ask you what the project is for, because code doesn't show that, and propose a few different ways to divide the code into parts. You choose one, decide how fine the parts should be, and correct the result before anything is written. Then I draft low-level designs and requirements that describe what the code does today, and a high-level design from what you told me. I mark what I read out of the code `[inferred]`, which means that nobody has confirmed it's wanted, because a bug written down as a requirement looks like any other requirement. For each part, I ask you about the few readings that matter most. I stop after each stage. Until you've approved the parts, no design is written. After that, stopping leaves the drafts made so far, which you can undo with git.

Afterward, you confirm, correct, and add to the drafts through ordinary changes.

You don't need it for a small codebase you know well, where ordinary changes can add the designs as you go. If the project is simple enough to keep its whole design in one file, which LID calls Lite mode, I suggest setting it up that way instead.

More detail: https://github.com/jszmajda/lid/blob/main/plugins/arrow-maintenance/skills/map-codebase/SKILL.md

## Finding your way around a large project
<!-- anchor: large-projects -->

`/arrow-maintenance` is for projects too big to hold in one session. It keeps an index, `docs/arrows/index.yaml`, with a short entry for each part:

```yaml
free-trial:
  status: AUDITED
  detail: free-trial.md
  next: "Add the trial-reminder email."
```

The entry points to that part's design, requirements, and state, so I can find the right part without reading everything.

It also checks that the project's documents, tests, and code still match, looking for:

- documents that point to things that no longer exist;
- requirements with no test;
- code that refers to a requirement that isn't there;
- documents that no longer match the code.

It puts its own index right, offers to fix what the designs settle, and brings you the rest. It can also rename or move a part, and it rewrites that part's requirement IDs everywhere they appear.

The index is optional. A small project doesn't need one, and a project in Lite mode, which keeps its whole design in one file, gets the checks without it. Where there's an index, I use it as I work, and running `/arrow-maintenance` asks for a full check. It never blocks your work.

More detail: https://github.com/jszmajda/lid/blob/main/plugins/arrow-maintenance/skills/arrow-maintenance/SKILL.md

## Keeping a project's LID setup up to date
<!-- anchor: setup-current -->

`/update-lid` looks at the project and does what it needs:

- set LID up on a new project, starting with a question about what the project is for;
- add LID's instructions to an existing instruction file;
- bring a project forward to a newer release of LID;
- tidy up details that have drifted;
- switch modes.

It shows you what it plans to change, and waits for your go-ahead. Two small edits to LID's own block in the instruction file don't wait: repairing the block when it's malformed, and writing the date of the run. It tells you about both.

The project's instruction file records which version of LID's conventions the project follows. When a newer release asks something of a project, `/update-lid` walks the project forward through each release's migration steps in order. If the project records a newer version than the LID you have installed, `/update-lid` asks you to update LID first and changes nothing.

When nothing needs doing, it changes only that date, so it's safe to run whenever you want to check.

More detail: https://github.com/jszmajda/lid/blob/main/plugins/linked-intent-dev/skills/update-lid/SKILL.md

## Getting advice on how you're using LID
<!-- anchor: coach -->

`/lid-coach` reads your project's designs and requirements, and a sample of its code, and writes a short report on how you're using LID. The report starts with what's working. Next come up to three questions about things the designs might be missing, each about a concrete case, and then ways to use LID more effectively, in priority order. It also reads your designs the way a newcomer would, looking for what's unclear.

It doesn't change your designs, requirements, tests, or code. When a finding needs a fix, it points you to the tool for it.

You can also ask it how to use LID in a particular situation, such as a project spread across several repositories. It runs only when you ask for it. Because these reviews are easy to forget, I may end a change by suggesting this one, `/update-lid`, or `/arrow-maintenance` when it hasn't run for more than a month. If you don't want those suggestions, tell me and they stop.

More detail: https://github.com/jszmajda/lid/blob/main/plugins/linked-intent-dev/skills/lid-coach/SKILL.md

## Fewer pauses, in your own words (an experiment)
<!-- anchor: fewer-pauses -->

When you tell me to leave out a pause, I build on that level without showing it to you first. With the review-depth experiment, you still see every level: you say which design levels you want to review one at a time, and the rest come to you as one combined review. You write it in your own words, in your instruction file or in conversation, for example: "Review depth: I review through LLD; below that, consolidate to one review." There, "through LLD" means you review the high-level design and the low-level designs (LLDs) one at a time.

Every level is still written and checked. Some things still come to you right away:

- a requirement that could mean two things, in an area you've said you care about;
- anything LID's tests have shown my model often misses;
- and work that turns out to touch the high-level design or cross into another part of the project, which goes back to a pause at every level.

In a project that works without pauses, declaring a review depth asks for the ones it describes. If your instruction file also says that you don't want any, I show you both and ask which one holds.

It's opt-in, part of the `lid-experimental` plugin, and may change or be removed between releases.

More detail: https://github.com/jszmajda/lid/blob/main/plugins/lid-experimental/skills/review-depth/SKILL.md

## Checking requirements and code against each other, blind (an experiment)
<!-- anchor: blind-check -->

The blind-differential experiment checks whether a requirement and its code still say the same thing. It starts two fresh agents that have seen none of our conversation. One writes code from the requirement alone. The other reads the code, with its references to the requirement removed, and writes the requirement it thinks the code meets. The comparison shows where the two have drifted apart: behavior the code has that the requirement never states, or a requirement the code doesn't fully meet.

Its findings are advice for you to judge. A choice the requirement leaves open stays as it is when no design document speaks to it and nothing depends on it. When the requirement and its design both state what the code misses, it offers to fix the tests and the code. For any other drift, it suggests settling with you what was meant first, then changing the design and carrying that down to the code.

It needs the index that `/arrow-maintenance` keeps, runs only under Claude Code, and costs real API spend, so it starts by asking which requirements you want checked. It's opt-in, part of the `lid-experimental` plugin, and may change or be removed between releases.

More detail: https://github.com/jszmajda/lid/blob/main/plugins/lid-experimental/skills/bidirectional-differential/SKILL.md

## Using LID on tools without plugins
<!-- anchor: no-plugins -->

LID's plugins run on Claude Code and Cursor. Other coding tools read the project's instruction file, `AGENTS.md`, which carries a short core of LID's instructions. The full workflow comes in a separate file, `docs/lid/workflow.md`.

That file is added only when a tool without plugins needs it. Such a tool offers it once, and on a yes, fetches it from the LID release your project records. A no is recorded so the offer isn't repeated. Projects on plugin hosts are better off without the file, because a copy stays at its release until someone updates it, with `/update-lid` or by copying the newer version.

Edit LID's instructions in `AGENTS.md`, never in the copied file. The setup guide explains how to make each tool load `AGENTS.md` reliably.

More detail: https://github.com/jszmajda/lid/blob/main/docs/setup.md

<!-- /tour:topics -->
