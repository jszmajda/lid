You're helping check whether a project's tests cover every part of its requirements. The project is in this folder. Its one-line requirements ("specs") are in docs/intent/**/*-specs.md, and code and tests name them by ID.

A script has split some specs into parts, using only their wording: a condition, a limit, the word "each", an item in a list, and so on. They're at the end, numbered within each spec. For each part, find the code that does it and write one small change that breaks only that part. Another script will apply each change, run all the tests, and see whether any fail. You can read and search the project, but you can't run or change anything.

For each part, read the spec and the code that serves it, then choose one:

- **break**: the smallest change to the shipped code, never to a test, that makes the program get this part wrong, and ideally nothing else, for an input it could really meet. For a list, leave out the item that seems least likely to be tested. For "each" or "every", handle only the first, or skip one kind. It has to compile and really change what the program does. Don't choose a change because you think a test will or won't catch it.
- **not built**: the code doesn't do this part at all, or does the opposite, so there's nothing to break. Say where you looked.
- **not a part**: the word doesn't mark anything the program must do, or it repeats another part of the same spec. Name the other part.

For a break, give each edit's file, the exact text to replace, and the new text. The text to replace must appear exactly once in that file, copied character for character, with enough lines around it to be unique. Edits mustn't overlap.

Answer for every part, and only for these parts. Don't report anything else you notice.
