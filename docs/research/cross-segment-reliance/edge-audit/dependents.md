# This change's own dependents (LID-CORE-122, checked per LID-CORE-095)

Search: whole repository except node_modules and eval workspaces; terms "pause across", "Cascade within a segment", "across segment boundar*", "cross-segment", "before propagating", "cascade note", "auto-repair", "pause points", "segment"+"pause"/"boundar"; the changed IDs LID-CORE-023/028/030/033/040.

| Dependent (owning segment) | What it relies on | How it adjusts | When |
|---|---|---|---|
| `CONTRIBUTING.md` §HLD or methodology change, line 83; `.github/PULL_REQUEST_TEMPLATE.md` reviewer notes; PROJ-STRUCT-018, -053; design rows (PR template, README ownership, PR-description shape); `docs/arrows/project-structure.md` finding 2 (project-structure) | the old tenet, quoted; "cross-segment pause points" as a PR item | PRs list the dependents and how each adjusted, plus any pause where new intent crossed a boundary; the tenet quote updated | specs and design rows with Phase 6's PR text; CONTRIBUTING and template in Phase 6 |
| `README.md` § Keep it coherent (marketing-site) | "Across segment boundaries, pause and confirm" | cascade carries into what relies on the change; pause before deciding for another segment | Phase 6 |
| `tour-design.md` topic row "why it pauses between segments"; `tour-topics.md` cascade topic (tour) | "When a change would reach a different segment, I stop and ask you first" | carries the change into what relies on it; asks first only before deciding something new for another segment | Phase 6 (topic text and design row together) |
| `agents-md-template.md` Arrow segment glossary (update-lid); `tools/cascade-recording/trial-app/AGENTS.md` (cascade-recording, a copy of the template's directives at the shipped version) | old rule | glossary line updated; trial project follows the template at the version raise | Phase 6 |
| lid-coach `SKILL.md` lines 156, 188; core `SKILL.md`, `workflow-doc.md` | own segments | Phase 6 | Phase 6 |
| The `## Cascade` sections (extensions, packaging-checks, project-structure, onboarding, research, cascade-recording, examples-showcase, tour), marketing-site "Cascade Concerns" | LID-CORE-030's "note the sibling obligation as a cascade" | fold the reliance they record into `## Relies on`; drop notes about who depends on them | Phase 6 (as planned) |

Checked, unaffected:
- `EXP-DEPTH-003` (review-depth fail-open on "cascades across a segment boundary"): a cascade into dependents still crosses a boundary, so consolidated review still reverts to per-phase stops, which keeps the Phase 2 stop where the list is shown.
- `site/src/research/first-results`, `docs/research/formal-verification-exploration.md`, cost-eval docs: dated reports describing the version they studied.
- `README.md` Phase 4 description ("cross-segment interactions"): still true.
