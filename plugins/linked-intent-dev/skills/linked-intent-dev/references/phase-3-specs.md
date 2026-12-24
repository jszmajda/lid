# Phase 3: Specs

Specs say what the system must do, one behaviour to a line, in EARS. `ears-syntax.md` gives the patterns, the ID format, and the status markers.

Follow every design change into the specs: new ones, revised ones, deleted ones. If nothing the system must do has changed, as when a design only records why a rule exists, say so. If the change ends before Phase 6 and the project has `docs/arrows/index.yaml`, update that first (`phase-6-code.md` § The overlay's index).

- **Specify choices that matter, and guards. Leave out description.** A choice matters in the three cases the workflow skill gives: the person would care, a wrong guess would be hard to undo, or another component has to match it. A guard has only one sensible way, and is easy to break without noticing: "While no password has been set, the system SHALL refuse every sign-in." A line that only says how the thing is built gets no spec, even when the design states it: "The reminder job SHALL be one script" would fail nobody if it became two. Nor does one that anyone would do given the specs that stay. In doubt, keep it. The design's prose still explains how it all works.
- **IDs are stable.** Revise a spec's text and keep its ID, unless what it covers has really changed. Never reuse a deleted ID.
- **Delete what's no longer wanted.** Don't mark it obsolete; version control keeps the history.
- **Requirements live only in the node's `{node}-specs.md`,** or in Lite mode in the component's section of `docs/design.md`. Any other design doc may cite a spec ID, but never holds a requirement line, a status marker, or its own account of what an ID requires.
- **Cite what another node decides.** Where a decision another node owns, or a rule an ancestor states, shapes a requirement, cite its spec ID, or its heading where it has none. A line that cites a decision and also repeats its value, threshold, or condition still restates it.
- **Mark your own readings.** A spec that states a first-row choice the person left to you, or one you read out of existing code, ends with `[inferred]`. A line without the marker is the best account so far, not proof that somebody meant it.

## Check that they agree

After you draft or revise, go through the specs and report briefly on each:

- **Coverage**: does the design hold a choice that matters, or a guard, that no spec states? Does a spec only describe how something is built?
- **Contradiction**: do two specs say different things about the same behaviour?
- **Implicit scope**: is a spec worded as if it always applied when it holds in only one mode or case? When the change adds a new mode or variant, look again at specs written when there was only one. `ears-syntax.md` § Scope Disambiguation has the test.
- **Reading cold**: does each line stand by itself? Specs are found by `grep`, so a section heading can't carry a condition, and "as discussed" means nothing.

Show the report with the specs.

**Stop for review,** unless this phase has no stop (`working-without-stops.md`).
