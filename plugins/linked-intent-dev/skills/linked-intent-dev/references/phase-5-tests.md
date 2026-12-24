# Phase 5: Tests first

Write the tests before the code that will pass them. Written afterwards, tests describe what the code happens to do.

- Each test carries an `@spec` tag with the ID it checks, on the test that exercises the behaviour, not on every assertion.
- Don't go on to code until the tests exist and fail for the reason you expect.
- Test every behaviour this change builds, marked `[inferred]` or not. Also test any spec read out of existing code that this change alters, relies on, or confirms by itself.

## Reliance on other nodes

- **Pin it.** Where a node's behaviour depends on another node's decision, give it a test of its own that drives the owner through what the owner states, and checks that the two still agree. Tag it with the relying node's spec, name the decision in it, and name the test in the `## Relies on` entry. Take expected values from the owner, and any test data the decision sizes or shapes, never from today's number. Where no test can reach it, the entry says that it's unpinned.
- **When the owner's decision changes,** move the pin with it. Never loosen, skip, or delete it to let a change pass.
- **Test helpers count.** Tests that call another node's helpers rely on it, and those tests are the pin. Give the reliance an entry of its own that points to the heading where the owner states the helpers. Don't check what a helper does; its owner's tests do that. When the component you're changing is the owner, its design states each helper it offers, and its own tests check that each does what it says.
- **Reliance that first shows up here** is declared, pinned where a test can reach it, and shown at this stop.

`relies-on.md` § Pinning reliance in a test has the detail.

If a subagent writes the tests, its prompt carries all of this (`handing-work.md`).

**Stop for review,** unless this phase has no stop (`working-without-stops.md`).
