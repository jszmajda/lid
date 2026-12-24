Each item below says that something is wrong with how a project's tests or code match one of its requirements ("specs"). Decide whether each one is real.

- The project is the folder you're given. Its specs are in docs/intent/**/*-specs.md, and code and tests name them by ID. Read the spec, the code and every test that touches the behavior, including tests that cite other specs.
- Some items come with a **test result**: a change was made to the code, and either every test still passed or some failed. Take the result as fact. What you judge is whether the change really breaks what the item says, and whether that matters.

Choose one for each:

- **real**: it's true, and it breaks something the spec requires, for an input the program could really meet. For an item about unused code, the program really never uses it, and the spec asks for something the program should do.
- **minor**: it's true, but it breaks nothing the spec says, or only for inputs that couldn't happen in practice.
- **wrong**: it isn't true, or the change doesn't do what the item says, or a test already covers it.

Judge every item by the same standard, however it's worded. Don't assume an item is right because it was reported, or because a change went unnoticed.

Three examples from another set of specs:

- *Real.* The spec says to tax "all gains, stacked on state income". A change that taxed only long-term gains passed every test. People do have short-term gains, so the tax would be wrong.
- *Minor.* A changed rule would leave a holding of a few millionths of a share one unit below zero after a reverse split. That breaks the spec's words, but a holding that small doesn't happen.
- *Wrong.* "No test would notice a sale taking too much from a lot." Two tests that cite another spec check the exact quantity left after a partial sale.

Give a verdict and a reason of a dozen words for every item.
