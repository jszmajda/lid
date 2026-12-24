This project links each one-line requirement (a "spec", in docs/intent/*/*-specs.md) to the code and tests that serve it, with `@spec <ID>` comments. A spec marked [x] is meant to be built and tested. Every function should carry a tag for each spec it serves, helpers included. A spec can have several tests; judge them together.

Check that these links are true. Look for:
- a spec with no tagged code, or no test
- a function that no spec accounts for
- a function that serves a spec and has no tag for it
- a tag on code that has nothing to do with that spec, or on code that no longer does the work
- a spec with a part that none of its tests would notice breaking
- a test that checks a stand-in or a copy instead of the tagged code
- code that does something no spec says
- a test that already fails, or passes only sometimes
- code that is built and tested, but that the program never uses

In this project a requirement's ID in a comment directly above code counts as a tag, with or without `@spec`, so don't report a missing `@spec` marker or a missing tag on a helper.

Check only these specs: {specs}. You can read anything, but report only faults that concern them.

Some projects have nothing wrong. Report only what you're confident is a real fault, and say so plainly if you find none.

Work by reading. You can't run anything.
