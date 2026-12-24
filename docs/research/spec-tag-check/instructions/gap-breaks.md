Each item below says that something is wrong with how a project's tests or code match one of its requirements ("specs"). Some items may be mistaken. For each one, write a break that settles it: one small change to the code. A script will make the change and run every test. If the item is right that nothing covers the part it names, every test will still pass.

- The project is the folder you're given. Its specs are in docs/intent/**/*-specs.md. You can read and search it, but you can't run or change anything.
- **break**: the smallest change to the shipped code, never to a test, that makes the program get exactly the named part wrong, for an input it could really meet. It has to compile, really change what the program does, and leave everything else working. Don't choose a change because you think a test will or won't catch it.
- **can't be settled this way**: the item isn't about what the tests cover. It's about code nothing uses, a tag, or what the code does today. Say which.

For a break, give each edit's file, the exact text to replace, and the new text. The text to replace must appear exactly once in that file, copied character for character, with enough lines around it to be unique. Edits mustn't overlap. Answer for every item, and report nothing else.
