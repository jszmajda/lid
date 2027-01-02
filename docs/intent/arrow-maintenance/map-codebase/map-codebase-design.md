---
parent: arrow-maintenance
prefix: SCALE-MAP
---

# LLD: arrow-maintenance map-codebase Skill

## Context and Design Philosophy

The `map-codebase` skill is the brownfield-bootstrap half of the `arrow-maintenance` plugin. It maps an existing codebase into the tail of the LID arrow so a project can adopt LID without rewriting from scratch. It is a one-time (or occasional) operation: it produces the `docs/arrows/` overlay and skeleton upstream docs where none existed, after which the sibling `maintenance` skill takes over ongoing navigation and audit, and `linked-intent-dev` drives per-change work.

The shared design this skill targets — the `docs/arrows/` overlay, the `index.yaml` schema (including the `parent`/`children` tree links), the arrow-doc format, and the tree-mirrored directory layout — is specified in the parent sub-HLD at `docs/intent/arrow-maintenance/arrow-maintenance-design.md`. This LLD describes the mapping workflow that *produces* those artifacts; it does not re-specify their schema. Terms like *arrow*, *segment*, *drift*, *coherence*, and *cascade* are defined in the HLD's Glossary section.

This LLD owns the `SCALE-MAP` segment and its specs at `docs/intent/arrow-maintenance/map-codebase/map-codebase-specs.md`. The skill is behavioral — it produces verifiable project-state changes — so its assertions are covered by EARS and gated by an eval suite.

**What code can't show.** A sweep recovers what a system does. It can't recover what the system is for, whom it serves, or which of its behaviours anyone meant, and a mapping that reads complete hides that. A bug written down as a requirement looks like any other requirement, and later sessions will defend it. So the skill asks the person for the purpose, marks what it read out of the code as unconfirmed, and puts the few readings that matter most in front of the person while the evidence is fresh (`core` § Drawing out intent).

**A note on actors.** "The skill" refers to the prose guidance; the agent is the actor. All sweeping, clustering, and artifact-generation happens through the agent acting on skill guidance (or subagents the agent dispatches).

## Intent

Map an existing codebase into the tail of the LID arrow so the project can adopt LID without rewriting from scratch. The command produces three outputs: the `docs/arrows/` overlay (index + per-segment docs), first-draft upstream docs (HLD, LLDs, EARS spec files) with everything unconfirmed marked, and a prompt to the user to flesh them out through `linked-intent-dev`.

## Invocation

`/map-codebase` asks the user at invocation for the starting scope — whether to map the whole project (implies Full LID mode) or specific parts (implies Scoped LID mode, with the user identifying which parts). This single scope question determines both the sweep scope and the LID mode written at terminal verification; the user is not asked a separate "Full or Scoped?" question later. It also offers the option to enable subagent-parallel mapping (one subagent per initial scope area, outputs merged). Parallelism is recommended for large codebases where a single-agent sweep would be slow or hit context limits; single-agent mode is sufficient for smaller ones.

**User-invoked only.** The skill runs only when the user invokes `/map-codebase` themselves. Its frontmatter sets `disable-model-invocation: true`, so a host that honors the flag refuses an invocation the model starts. Another skill that finds a project needing a brownfield mapping tells the user to run `/map-codebase`, rather than starting it by any route, including by reading this skill's `SKILL.md` and following it. A sweep this costly starts only on the user's own decision. On a host that ignores the flag (opencode 1.x), the model can still load the skill on its own; `docs/setup.md` states that limit.

**Token-intensity warning.** `/map-codebase` is token-intensive by design — it reads every file in the declared scope, proposes multiple clustering lenses, drafts skeleton docs for every segment, and walks the user through multi-step reconciliation. The skill warns the user upfront at invocation: this is not a lightweight operation, and the quality of the mapping depends on the thoroughness of the work. Users who expect a one-shot quick-mapping are steered toward that expectation being wrong; they can proceed or reconsider.

**State dispatch.** If the project already has partial LID docs (an HLD or some LLDs exist), the command asks the user whether to treat the existing docs as authoritative (draft skeletons only for segments not yet covered) or to supersede them. There is no silent overwrite. If the project already has full LID docs and no `docs/arrows/`, the command redirects the user to `/arrow-maintenance`, which generates the overlay from existing docs without the brownfield sweep. When the project has no LID docs and what the repository shows of it suits Lite (`core` § Lite mode), the skill says so before the sweep, and suggests setting it up in Lite with `/update-lid` instead: a mapping would give it an overlay and a tree of folders that it doesn't need. The user decides. A project already in Lite isn't mapped, because the mapping would build a second design tree beside its one file. The skill says so, and says that a component gets its section, read out of its code, when a change first touches it. For a person who wants the full tree now, it points to `/update-lid`. When no mode is recorded, `docs/design.md` carries node markers, and there is no `docs/high-level-design.md`, the skill asks whether the project is Lite before it does anything else (`linked-intent-dev` § Mode Detection Mechanics).

**Newcomer tour offer.** Unless the state dispatch sends the person to `/arrow-maintenance`, the skill's first message to the person carries LID's newcomer tour offer at its top when the person may be new (HLD § Key Design Decisions, *Introducing LID inside the agent*). That message usually holds the cost warning and the scope question. The `tour` segment sets the condition and owns the offer's form. This skill loads the `linked-intent-dev` skill, reads its `references/tour-offer.md`, and follows it. A redirect to `/arrow-maintenance` carries no offer, and neither does a run where the `linked-intent-dev` skill is not installed. Because the offer comes before the sweep, a person new to LID can learn what it is before the long and costly part of the work.

## Five Critical Rules

Five rules govern the entire workflow, applied consistently by the agent regardless of phase:

1. **Read actual code, don't guess.** Every claim in the generated artifacts traces to file/line evidence. Speculation about behavior is flagged explicitly rather than presented as fact.
2. **Each STOP is mandatory.** The workflow has multiple stop points (after lens selection, after slicing, after user reconciliation, and, during artifact generation, after each segment's arrow doc, after each segment's skeleton LLD, after each segment's EARS spec file, and after the skeleton HLD if one is drafted). None of them are optional. Rushing past a stop is how brownfield mapping produces bad LLDs that poison subsequent work.
3. **LLDs describe current reality, not aspirational design.** The output is what the code *is*, not what a greenfield version *would be*. Inferred design decisions, and the specs read out of the code, carry `[inferred]` markers; known technical debt and behavioral quirks are recorded in Open Questions — the user decides later whether to endorse, fix, or change.
4. **Be thorough over fast.** Token budget is a real constraint but not a dominant one; skimming produces mappings that miss behaviors and lock in the wrong segmentation.
5. **Be humble but guide.** The agent is not the expert on the user's system; the user is. But the agent also doesn't silently defer to whatever the user says — when the user's framing seems wrong given the evidence, the agent surfaces the tension with evidence rather than just going along. Humble but not passive.

## Comprehensive Mapping Workflow

Unlike the per-change flow in `linked-intent-dev`, `/map-codebase` runs a *comprehensive* sweep before any segmentation decisions are made. This is deliberate. Segment-by-segment mapping produces over- or under-sized segments because the agent cannot see the full shape of the codebase when it starts; early segments either absorb too much (because nothing downstream exists yet) or too little (because dependencies are not yet visible). A comprehensive first pass exposes natural seams; segmentation decisions come after.

Phases:

1. **Sweep (reconnaissance).** The agent (or subagents in parallel) reads *every file in the declared scope*, not a sample. Sampling risks missing behaviors that only surface in edge-case files. For each file, the agent records:
   - **Purpose** — what this file appears to do.
   - **Exports** — what the file exposes to other parts of the system (functions, classes, types, endpoints).
   - **Dependencies** — what it imports or calls.
   - **Data shapes** — structures it produces or consumes.
   - **Side effects** — file system, network, database, logs.
   - **Role** — how this file fits into the larger system (UI component, API handler, background job, pure utility, etc.).
   - **Observations** — anything unusual, deprecated-looking, or flagged by comments.

   Output: a flat list of observed behaviors with file/line references. No segmentation attempted here. When sweep output exceeds the orchestrator's context window, each subagent writes its sweep to a per-subagent file (e.g., `docs/arrows/_map-codebase/sweep-{N}.md`); the orchestrator processes them in chunks during the next phase. The file format is left to implementation; the file-based handoff is the mechanism.

2. **Purpose, then seam identification — lens selection.** Before the lenses, in the same message, the agent asks **one question about what the project is for**. It is built on something the sweep found, where the code shows what happens and not whether that is a good result: "An overdue loan gets three reminders, and then nothing else happens. When a tool never comes back, is that a loss the library accepts, or should someone be chasing it?" The answer goes into the skeleton HLD in the user's own words. The HLD is drafted last, so until then the answer is kept in a file in the run's working directory, `docs/arrows/_map-codebase/`. It also helps with the choice of lens, since a clustering suits a project only in light of what the project is for. The agent doesn't ask when the project already has an HLD that says. A user who passes over the question is not asked again during the mapping, and the HLD's sections stay marked "not yet specified".

   The agent proposes **3–5 fundamentally different clusterings** of the swept behaviors, each using a *different lens*. Good lenses include:
   - **Data flow** — what data originates where, how it moves between modules.
   - **User-facing capability** — clusters organized around things a user can do (sign in, check out, export data).
   - **Domain concept** — clusters matching domain language (order, inventory, keeper, entry).
   - **Behavioral boundary** — where the system changes state in coordinated ways (authentication flow, payment pipeline).
   - **Creative / unconventional** — a lens not already tried, presented as a counterweight.

   Anti-pattern lenses the agent explicitly avoids proposing:
   - **Frontend vs. backend split** — deployment-location, not intent.
   - **Files that deploy together** — infrastructure grouping, not intent.
   - **Team ownership** — org chart, not intent.
   - **Utils / shared / common directory** — tooling leftover, not a real concept.

   The agent presents each lens as: name, lens description, the clusters it produces, pros/cons, and best-for (what kind of reasoning this lens supports well). **STOP for user lens selection.** Multiple lenses are the primary edge-detection mechanism — the user's choice of lens reveals latent intent in a way that a single proposed clustering cannot.

3. **Seam identification — slicing granularity.** After the user picks a lens, the agent proposes **2–3 slicing variations** within that lens: coarse (3–4 large segments), medium (6–8 segments), fine (10+ finer-grained segments). Coarse segments absorb more code per LLD; fine segments give more precise tracking at the cost of more docs. The user picks the granularity best suited to the project's maturity and their appetite for maintenance. **STOP for user slicing selection.**

4. **User reconciliation.** With a chosen lens + granularity, the agent presents the final candidate clustering. The user approves, modifies, rejects, combines, or splits proposed segments. Where subagents disagreed on a segment assignment earlier, the conflicts are flagged prominently here. **STOP for user reconciliation.** This is the edge-detection moment where the agent's interpretation meets the user's latent intent.

   **Component quality guidance.** When reviewing proposed segments, the agent applies a working definition of "intent component": a thing achieving an independent purpose in the system. Good components are self-contained in intent (auth, payment, notification, recording pipeline). False components to challenge include clusters organized around team boundaries, deployment units, file locations, or generic "utils." When a proposed segment matches an anti-pattern, the agent flags it for the user rather than accepting silently. Segment and component names are derived from the codebase's existing vocabulary (module/directory names, domain terms), not imposed by LID (HLD tenet: *Speak the project's language*).

5. **Artifact generation.** For each approved segment, the agent drafts the following, **with a STOP after each sub-step**:

   - **Per-segment arrow doc** (at the tree-mirrored path under `docs/arrows/`, per the parent sub-HLD's directory layout) with references to actual files and initial status `MAPPED`. **STOP after each segment's arrow doc.**
   - **Skeleton LLD** (at the mirroring path under `docs/intent/`). Uses the standard LLD template — *not* a separate brownfield template. Content reflects brownfield state: the Decisions & Alternatives table is populated with observed decisions, carrying `[inferred]` markers in the Rationale column unless a comment, doc, or commit message states a decision's intent plainly; Open Questions holds observed-but-unexplained behaviors and technical debt; major sections describe current state, each claim traced to the code that shows it. Dependencies the sweep recorded from this segment into another segment become `## Relies on` entries pointing to the decision in the other segment's skeleton, each marked `[inferred]` until the user confirms it: one entry per decision relied on, however many call sites use it, each confirmed on its own. The segment's LLD stop lists them together, so the user can rule on any of them in one reply. Approving the LLD without ruling on an entry leaves its marker. Where the other segment's skeleton does not state the decision, it is added there as an `[inferred]` decision for the entry to point to. An entry the user rejects is deleted, along with any `[inferred]` decision added to the other skeleton only for it; an entry the user leaves unanswered keeps its marker. An entry names an existing test that pins the reliance where the sweep found one, and otherwise says the reliance is unpinned; the sweep writes no tests. A dependency on the other segment's internals, rather than on anything its design would state, is listed under Open Questions instead. **STOP after each segment's LLD.** At this stop the agent also asks about the inferred decisions that pass the test in `core` § Drawing out intent, where there is more than one reasonable way to go, and either the user would care which or a wrong guess would be hard to undo. It asks about no more than three for each segment, the most consequential first, each with what the code does now and the other reasonable choice. A decision the user confirms loses its marker and gains their reason. One they reject is corrected in the design, and the difference from the code is recorded as a gap in the segment's specs. The rest keep their markers. The mapping writes no tests, so a confirmed spec that no test cites is listed in the segment's Open Questions as confirmed and not yet tested, and the first change that reaches it writes the test (`core` § Coherence verification).
   - **EARS spec file** beside the segment's design doc (`docs/intent/<segment-path>/{segment-name}-specs.md`) with a reserved spec-ID prefix (the segment's root-to-leaf path). It holds a spec for each behavior the sweep observed in the segment, stating what the code does, each ending with `[inferred]`:

     ```markdown
     - `[x]` **LOAN-004**: When a loan has been overdue for 21 days, the system SHALL stop sending reminders. [inferred]
     ```

     The status marker says whether the code does it. A spec marked `[ ]` states what the evidence, or the user, says is wanted, and carries `[inferred]` unless the user said it. `[inferred]` says that nobody has confirmed it is wanted. Approving the file at its stop confirms that it describes the code accurately, and removes no marker. A marker goes when the user rules on that spec, or confirms the segment's behavior as a whole in the way `core` § Drawing out intent describes, here or in a later change. Until then a difference between the spec and the code is a question for the user rather than a repair. Initial status semantics for brownfield mapping:
     - `[x]` — behavior is observed in current code (the spec describes what exists and works).
     - `[ ]` — behavior is broken or partial in current code, by the code's own evidence (a failing test, a comment, an unfinished branch), or the user has said it should be otherwise.
     - `[D]` — explicit non-wants (intentional non-features); rare in brownfield.
     **STOP after each segment's specs.**
   - **Entry in `index.yaml`** including the taxonomy placement and `parent`/`children` tree links chosen during reconciliation, and the `blocks`/`blockedBy` lists derived from the skeletons' `## Relies on` entries.
   - **Skeleton HLD** (`docs/high-level-design.md`) *if one does not already exist*. Uses the standard HLD template. The sections on the problem, the users, and the goals are written from what the user said the project is for, as far as it reaches, and every other body is marked "not yet specified." When the user passed over the question, the section on the problem says that it was asked during mapping. **STOP after HLD draft.** If an HLD already exists, skip this step, except that where it doesn't say what the project is for, the user's answer is added to it in their own words and shown to them.

6. **Terminal verification and flesh-out prompt.** After artifact generation completes, the skill runs `/update-lid` (or its equivalent bootstrap logic) to ensure the project's instruction file (`AGENTS.md`, with `CLAUDE.md` as its alias) is configured with LID directives and the chosen mode marker — passing through the mode determined by the invocation scope question so the user is not re-prompted. Then it issues a **flesh-out prompt** directing the user to move into the `linked-intent-dev` workflow segment-by-segment to deepen the first-draft LLDs and confirm or correct the EARS specs. It says how many decisions and specs in each segment are still unconfirmed, which HLD sections are open, and which segment it would start with, judged by how much the unconfirmed readings there would matter. Without this prompt the user may leave the reconstruction incomplete, and partial arrows propagate incoherence into future sessions. The prompt is not optional from the skill's side; it is the terminal step. The exact ordering of the `update-lid` call and the flesh-out prompt is an implementation choice — both must happen before the command exits. The run also removes its working directory, `docs/arrows/_map-codebase/`, when it ends, or when the user gives it up before anything of phase 5 is written. A user who means to go on with the run later keeps it.

## Output Summary

After `/map-codebase` completes (whether the user has started fleshing out skeletons or not), the project has:

- a navigable `docs/arrows/` overlay (index + segment docs at tree-mirrored paths);
- a `docs/intent/` tree with a first-draft LLD for each segment, describing what the code does now;
- an EARS spec file for each segment, holding the behaviors observed in its code, each marked `[inferred]` until the user confirms it;
- a skeleton HLD that says what the user told the skill about the project's purpose, with the rest open (or the existing HLD, with nothing changed but that answer, where it was missing);
- the project's instruction file (`AGENTS.md`, with `CLAUDE.md` as its alias) updated with a `## LID` block carrying `- Mode: Full` (or the user-chosen mode) and the standard LID directives;
- the prompt to resume via `linked-intent-dev` on a segment-by-segment basis.

This is enough for `linked-intent-dev` to start operating immediately on subsequent changes. The agent does not need `arrow-maintenance`-specific knowledge to fill in the skeletons — they live in standard LID locations, so the core workflow picks them up naturally.

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| Mapping: comprehensive vs. segment-by-segment | Comprehensive sweep first | Segment-by-segment walk; single-pass top-down | Segment-by-segment over- or under-sizes early segments because the full shape is invisible at the start. A comprehensive sweep exposes seams; segmentation decisions follow with the user in the loop. |
| Mapping output | Arrow docs + skeleton upstream + flesh-out prompt | Arrow docs only; full fabricated upstream docs | Arrow docs alone leave reconstruction incomplete; users may never return to fill in upstream. Full fabrication risks inventing intent that was never there. Skeleton + prompt keeps the agent honest (empty sections are visible gaps) while giving `linked-intent-dev` enough scaffolding to start operating. |
| What a mapped spec file holds | A spec for each observed behavior, marked `[inferred]` until the user confirms it | Empty files with a reserved prefix; observed specs with no marker | Empty files throw away what the sweep learned and leave the user a blank page. Specs with no marker present whatever the code happens to do, bugs included, as something somebody asked for, and later sessions would protect it. |
| Asking what the project is for | One question, after the sweep, built on something the sweep found | Leave the HLD entirely to the flesh-out prompt; a set of questions at invocation; draft the purpose from the README and the code | Left to later, it is often never answered, and every segment is then mapped without it. At invocation the agent has no concrete case to ask about. A README says what a project offers, seldom what would count as it failing, and a drafted purpose reads as though the user had said it. |
| How many inferred decisions are put to the user | At most three for each segment, chosen by the test in `core` | All of them; none, leaving the markers for later | A mapped segment can hold dozens, and a user asked about all of them stops reading. With none asked, the readings that matter most wait among the ones that don't. |
| Subagent parallelism for mapping | Optional, asked at invocation | Always serial; always parallel | Small codebases do not need parallelism; large ones materially benefit. Asking respects the user's judgment about their project's size. |
| Reconnaissance: sample vs. read-every-file | Read every file in scope | Sample representative files; stop after N files | Sampling risks missing behaviors that only surface in edge-case files; mapping locks in segmentation based on an incomplete view. Read-every-file is expensive but produces mappings that hold up over time. |
| Seam identification: one clustering vs. multiple lenses | 3–5 fundamentally different clusterings via distinct lenses, then slicing granularity | Single candidate clustering; free-form user input | A single clustering is the agent's best guess; the user's *choice among lenses* is what reveals latent intent. Anti-pattern lenses (frontend/backend, team ownership) are explicitly excluded because they reflect deployment or org structure, not intent. |
| Brownfield LLD template | Standard LLD template with inline `[inferred]` markers | Separate brownfield-specific template; full greenfield rewrite | One template keeps minimum-system. Brownfield state is carried by *content* (inferred markers, Open Questions for quirks) rather than by a separate schema. Content matures into standard-form content in place via normal cascade. |
| Scope question carries the mode | One scope question (whole project → Full, parts → Scoped); passed through to `/update-lid` | Separate "Full or Scoped?" prompt at terminal verification | The scope answer already determines the mode; a second prompt at the end of a long flow is a bad user experience. The caller passes the mode through and `update-lid` honors it. |
| Who can start the skill | The user only (`disable-model-invocation: true`); other skills direct the user to `/map-codebase` | Model-invocable on brownfield signals; invocable by other skills as an inline dispatch | The sweep reads every file in scope and walks the user through a long reconciliation, so it should begin on the user's explicit choice, with the cost warning in front of them — not on a model's reading of a prompt, and not as a side effect of another skill's dispatch. The same posture as `/lid-coach`, an expensive explicit review. |

## Open Questions

### Resolved

1. ✅ `/map-codebase` runs a comprehensive sweep before segmentation; reconnaissance reads every file in scope with structured per-file reporting.
2. ✅ `/map-codebase` produces arrow docs + skeleton HLD/LLD/EARS + flesh-out prompt, with STOP points between each artifact-generation sub-step.
3. ✅ `/map-codebase` asks for scope at invocation (which sets the LID mode), offers optional subagent parallelism, and warns about token intensity upfront.
4. ✅ Seam identification is two-step: 3–5 lens-based clusterings (with named lenses and anti-patterns) then slicing granularity (coarse/medium/fine).
5. ✅ `/map-codebase` on partial-LID projects asks the user whether to treat existing docs as authoritative or supersede; on full-LID projects with no overlay it redirects to `/arrow-maintenance`.
6. ✅ Subagent conflicts during mapping are tentatively resolved by the orchestrator and flagged for user reconciliation.
7. ✅ Sweep overflow beyond context window uses per-subagent files as the handoff mechanism, processed in chunks.
8. ✅ Brownfield LLDs use the standard LLD template with `[inferred]` markers, and each observed spec carries one too. Initial EARS status: `[x]` for observed, `[ ]` for broken, `[D]` for explicit non-wants.
9. ✅ Five Critical Rules govern `/map-codebase`: read actual code, each STOP mandatory, LLDs describe current reality, thorough over fast, humble but guide.
10. ✅ `/map-codebase` terminal step runs `/update-lid` (or equivalent) plus a flesh-out prompt — both required, mode passed through from the scope question.

### Deferred to implementation

1. **Subagent output reconciliation format.** When parallel subagents report their mapping results, what exact structure does the top-level agent consume to identify seams? Likely a JSON schema with observed behaviors, dependencies, and entry points; specifics pend the first real `/map-codebase` run on a non-trivial codebase.
2. **Sweep-file format.** The file-based handoff is the mechanism; the exact schema of each `docs/arrows/_map-codebase/sweep-{N}.md` file is left to implementation. Likely YAML front matter plus markdown sections, but shape should follow from what subagents naturally produce.

## Relies on

- Shows the tour offer as the tour states it, reaching `tour-offer.md` through the `linked-intent-dev` skill's references (`tour` § Offering the tour; ONB-TOUR-001, ONB-TOUR-002). Unpinned.
- Skeleton LLDs follow core's content rules for brownfield LLDs (`core` § Brownfield LLD content, LID-CORE-038). Unpinned: reliance in prose.
- Asks about purpose, chooses which inferred decisions to ask about, and marks decisions and specs in the way core does (`core` § Drawing out intent; LID-CORE-152, LID-CORE-157, LID-CORE-158, LID-CORE-180, LID-CORE-247). Unpinned: reliance in prose.
- Suggests Lite for a project that suits it (`core` § Lite mode; LID-UPDATE-063), and asks before acting where a Lite project may have lost its mode (`linked-intent-dev` § Mode Detection Mechanics; LID-CORE-147). Unpinned: reliance in prose.
- Skeleton LLDs declare the reliance the sweep finds between segments in `## Relies on` entries written as core writes them, limited to decisions the owning skeleton states (`core` § Decisions other nodes rely on, *Declaring reliance*; LID-CORE-097, LID-CORE-098, LID-CORE-100, LID-CORE-102, LID-CORE-143). Unpinned: reliance in prose.
- Each inferred entry names the existing test that pins its reliance, or says it is unpinned, as core's pinning rule asks of an entry (`core` § Decisions other nodes rely on, *Pinning reliance in a test*; LID-CORE-108, LID-CORE-111). Unpinned: reliance in prose.
- Each segment's spec file reserves the segment's root-to-leaf path as its spec-ID prefix (`linked-intent-dev` § Spec ID Format; LID-CORE-029, LID-CORE-146). Unpinned: reliance in prose.
- Terminal verification runs `update-lid` with the mode the scope question set, relying on it to take that mode without asking again and to write the LID directives, the mode marker, and the arrow-navigation rows into the instruction file it creates or finds (`update-lid` § Instruction-file anchor, § State dispatch, § Arrow-maintenance coordination, § Mode interaction; LID-UPDATE-002, LID-UPDATE-003, LID-UPDATE-007, LID-UPDATE-009, LID-UPDATE-025, LID-UPDATE-045). Unpinned: reliance in prose.

## References

- `docs/intent/arrow-maintenance/arrow-maintenance-design.md` — parent sub-HLD; authoritative for the `docs/arrows/` overlay it produces, the `index.yaml` schema (including `parent`/`children` tree links), the arrow-doc format, and the tree-mirrored directory layout.
- `docs/intent/arrow-maintenance/map-codebase/map-codebase-specs.md` — the `SCALE-MAP` specs this LLD owns.
- `docs/intent/arrow-maintenance/maintenance/maintenance-design.md` — sibling leaf; the navigation/audit skill that takes over once the overlay exists, and the redirect target for full-LID projects that only need overlay bootstrap.
- `docs/intent/linked-intent-dev/linked-intent-dev-design.md` — the core plugin's sub-HLD, over the `core` leaf, whose skill's references hold the LLD, HLD, and EARS templates the skeletons use, and the `update-lid` leaf this skill's terminal step invokes.
- `plugins/arrow-maintenance/skills/map-codebase/` — the compiled skill (`SKILL.md` + `references/`).
