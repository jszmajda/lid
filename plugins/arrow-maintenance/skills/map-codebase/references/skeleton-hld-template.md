# Skeleton HLD Template

For `/map-codebase`'s Phase 5 skeleton HLD generation, use the standard HLD template from the linked-intent-dev plugin:

**Template path**: `plugins/linked-intent-dev/skills/linked-intent-dev/references/hld-template.md`

## Brownfield adaptation

When drafting a skeleton HLD for a brownfield project:

- Use the same section structure as greenfield HLDs. There is no separate brownfield HLD template.
- Write the Problem, Target Users, and Goals sections from what the user said the project is for, in their own words, as far as that reaches. Don't fill them out from the README or the code: a README says what a project offers, seldom what would count as it failing.
- Mark every other body `*(not yet specified)*` rather than filling it with placeholder prose. Visible gaps beat invented content.
- If the user passed over the question, mark Problem `*(not yet specified; asked at mapping)*`, so that a later change knows it was asked.
- The HLD is drafted *after* the per-segment LLDs.

## Do not modify existing HLDs

If `docs/high-level-design.md` already exists when `/map-codebase` runs, skip the skeleton HLD. The one thing to add is the user's answer about what the project is for, in their own words, where the HLD doesn't say; show them the addition. Change nothing else. The user may update it after the mapping completes, using the `linked-intent-dev` workflow.
