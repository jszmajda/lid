# Tool library

A small library that lends tools to its members. Run the tests with `python3 -m unittest discover -s tests -t .`

## LID
- Mode: Full
- Version: 1.5.0

## Linked-Intent Development

Consult the `linked-intent-dev` skill for all code changes.

This is a very small project, so its whole design is one file, `docs/high-level-design.md`. Each area of the library has a section there, marked with its node name and spec prefix, holding its design, its EARS specs and its decisions. Every piece of code traces to a spec: `@spec` comments name the IDs.
