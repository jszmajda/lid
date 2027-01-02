# Reviewing a Lite project

Read before the inputs when the project's mode is Lite, or when it records no valid mode and has a marked `docs/design.md` but no `docs/high-level-design.md`.

A Lite project keeps its whole design in one file, `docs/design.md`, and its phases run without review stops. The `linked-intent-dev` skill's `references/lite-mode.md` shows what the file looks like and what Lite suits. Review the project as the shape it chose, not as a Full project with parts missing. The review covers the whole project.

## Reading the file

`docs/design.md` takes the place of the HLD, the files in `docs/intent/`, and the spec files:

- **Its opening is the HLD:** the purpose, the decisions about the whole project, and the tenets.
- **Each section with a `<!-- node: {name}, prefix: {PREFIX} -->` marker is a design node with its specs:** the component's LLD and spec file in one. Count it as an LLD when you decide how to sample.
- **A spec ID cited from another section declares that reliance,** as a `## Relies on` entry would. Judge it as you would an entry: does it resolve, does the section leave the decision to its owner without restating it, and does a test pin it where one could?

Every review dimension applies to the project read this way, starting with captured intent.

## What isn't a finding

These are part of the mode:

- no `docs/high-level-design.md`, no `docs/intent/` folders, and no separate spec files;
- no review stops between phases;
- HLD sections the Lite file leaves out, or a Tenets section marked "not yet specified";
- a component's design and specs in the same section;
- changes carried between sections without a pause.

## Has the project outgrown one file?

Mode fit asks this of a Lite project. Judge by the signs in `lite-mode.md` § When a project has outgrown Lite, looking for them in the whole file where that page speaks of one change. A section that has outgrown itself is one of them: sections don't nest, so report it under mode fit and don't recommend a sub-HLD. The length of the file, the number of specs, the project's age, the number of people working on it, and a wish for review stops are not signs.

When you see the signs, look for a decision row in the file's opening saying that the user has declined the move to Full. If there is one, recommend the move only for something that row doesn't cover. Otherwise report one mode-fit finding that names the idea or component the file has no room for, and recommends the move to Full with `/update-lid`. In the follow-up, say in the project's own terms what a fuller design would hold.
