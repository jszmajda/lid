# Arrow: tour

The newcomer tour segment: the short introduction LID offers a person the first time they meet it inside their coding agent, the topics they can go further into, the notes during their first change, how their answer is recorded, and the content of the marketing site's Tour page.

## Status

**MAPPED**, landed with issue #84 in 1.4.3; not yet audited. All 139 specs implemented, including the by-eye render check (`ONB-TOUR-080`) and the markers the site's Tour page reads (`ONB-TOUR-130`–`133`). Re-parented under the `onboarding` sub-HLD on 2026-11-15: its IDs moved from `TOUR-*` to `ONB-TOUR-*`, with every citation rewritten in the same change.

## References

### Parent
- `docs/intent/onboarding/onboarding-design.md` (sub-HLD `onboarding`: shared reader, voice, claims rule, the free-trial example, and content the site presents)

### HLD
- `docs/high-level-design.md` § Goal 5; Tenets (*Friendly over exacting when introducing LID*, *Introduce LID fast*); Key Design Decisions *Introducing LID inside the agent*, *Product documents and the HLD*, and *Harness capabilities: used when present, never required*

### LLD
- `docs/intent/onboarding/tour/tour-design.md`

### EARS
- `docs/intent/onboarding/tour/tour-specs.md` (139 specs, prefix `ONB-TOUR-*`)

### Tests / Evals
- Scenario evals carrying `ONB-TOUR-*` IDs: `linked-intent-dev` evals 4–7, `update-lid` evals 21–23, `map-codebase` eval 3 (and one assertion on eval 2).
- `PKG-CHECK-039` (packaging checks) keeps `tour.md` and `tour-topics.md` out of the workflow skill's reference list.
- `marketing-site`'s `site/tests/site.test.js` ("renders the tour's steps and topics as the tour's files mark them") reads the markers `ONB-TOUR-130`–`133` state.
- The content check: a blind reader given only the tour files and the specs checks the fixed text against the requirements.

### Code (owned artifacts)
- `plugins/linked-intent-dev/skills/linked-intent-dev/references/tour-offer.md`: who sees the offer, the card, answers, the memory record; assembled into the workflow doc
- `plugins/linked-intent-dev/skills/linked-intent-dev/references/tour.md`: the five steps, the notes, the example, the markers
- `plugins/linked-intent-dev/skills/linked-intent-dev/references/tour-topics.md`: the 19 topics

The routes' own passages (the workflow skill, `update-lid`, `map-codebase`) and the site's Tour page belong to those segments.

## Architecture

**Purpose:** Give a person meeting LID for the first time a short, friendly introduction at the moment they meet it, without holding up their work, and keep that introduction coherent with the HLD.

**Key Components:**
1. **The offer card**: a quoted card in the route's first turn, set apart from the rest of the reply and placed above the route's own message, which follows it unchanged. Carrying on declines it.
2. **The opening**: five steps, one per message, built on a 30-day free-trial example.
3. **Topics**: short, self-contained explanations of LID's other capabilities, reachable during the tour or at any time.
4. **The record**: one fact in the harness's per-person memory, never in the project's files.

## Spec Coverage

| Category (spec-file section) | Implemented | Active gap | Deferred |
|---|---|---|---|
| Files (001–004, 111, 130–133) | 9 | 0 | 0 |
| Who sees the offer (005–009) | 5 | 0 | 0 |
| The offer card (010–015, 138) | 7 | 0 | 0 |
| Answers (016–021, 089, 090, 112, 129) | 10 | 0 | 0 |
| The opening (022–042, 091–093, 113–121, 134, 135, 139, 140) | 37 | 0 | 0 |
| The built-in example (043–047, 094, 122) | 7 | 0 | 0 |
| Going further (048–054, 095–099, 123) | 13 | 0 | 0 |
| Notes during the first change (055–061, 100–104, 136) | 13 | 0 | 0 |
| Claims (062, 063) | 2 | 0 | 0 |
| Words (064–072, 105, 124–128) | 15 | 0 | 0 |
| How it looks (073–080) | 8 | 0 | 0 |
| Recording the answer (081–085, 106, 107) | 7 | 0 | 0 |
| Hosts without a plugin system (086–088, 108–110) | 6 | 0 | 0 |
| **Total** | **139** | **0** | **0** |

## Key Findings

1. **The routes own *when*; this segment owns *how*.** Each route's passage only checks memory and points to `tour-offer.md`, so changes to the tour's wording never reach the routes.
2. **Reliance cycles with the routes.** `core`, `update-lid`, and `map-codebase` each show the offer as the tour states it, and the tour's topics explain each of them, so declared reliance forms a cycle with each. The edges core → tour, update-lid → tour, and map-codebase → tour are left out of `blockedBy` in `index.yaml` and named in those segments' `drift`. `project-structure`'s setup guide links to the tour page while the tour follows that segment's conventions, a cycle whose edge project-structure → tour is left out the same way. The cycles are open for the user to resolve.
3. **Two files ship to hosts without plugins differently.** `tour-offer.md` rides in the workflow doc; `tour.md` and `tour-topics.md` are fetched by link only when asked for.
4. **The tour is downstream of the workflow and of every capability its topics describe.** Changes there review the matching tour text (`ONB-TOUR-098`, `ONB-TOUR-099`). Its `blockedBy` holds the leaves its topics explain, including those whose specs carry out the `linked-intent-dev` and `arrow-maintenance` sub-HLD decisions its entries cite (`core` and `update-lid` for mode detection and capability flags; `maintenance` and `map-codebase` for the overlay), and `project-structure`, whose repository conventions the HLD binds to every node.

## Work Required

### Nice to Have
1. Run the tour evals across more models than the one smoke run so far, and record them in each suite's `tested_with`.
