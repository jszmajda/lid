# Design consultation: intent that crosses component boundaries in Linked-Intent Development (LID)

You are being consulted as an outside expert on a design question in LID, an open-source methodology for keeping intent and code coherent in agent-written codebases. Please give a concrete recommendation. Disagree with the framing where you think it is wrong; the owner wants a real read, not agreement.

## 1. What LID is (just enough to reason about the question)

LID keeps every change on one chain, the **arrow of intent**: HLD → LLDs → EARS requirements → tests → code.

- **Design tree.** A root HLD (`docs/high-level-design.md`) over design docs in `docs/intent/<node>/`. Leaf design docs ("LLDs") own EARS requirement lines in a `<node>-specs.md` beside them. A node with internal depth becomes a **sub-HLD** (HLD-shaped, owns no requirements) over child leaves. Depth 2 (HLD over flat leaves) is the default.
- **EARS IDs are path-concatenated**: the ID is the root-to-leaf path, e.g. `BILLING-INVOICE-014`. Code and tests carry `@spec BILLING-INVOICE-014` annotations. Requirement markers: `[x]` implemented, `[ ]` gap, `[D]` deferred.
- **Arrow segment**: the territory of one leaf (its EARS IDs and the tests/code citing them). Segment boundary = leaf-prefix comparison.
- **Six phases per change**, each inspected by the human before the next: HLD check → LLD → EARS → cross-spec edge audit → failing tests first → code.
- **Cascade discipline**: when one level changes, downstream levels are updated in the same session. Cascade runs free *within* a segment and *pauses* (asks the human) when it would cross into another segment.
- **Optional overlay** (`arrow-maintenance` plugin, opt-in today, for projects too big for one context window): `docs/arrows/index.yaml` lists every node with `status`, `parent`/`children`, `blocks`/`blockedBy` dependency edges, `next`, `drift`, `audited_sha`, plus one "arrow doc" per segment pointing at its files. Audits compare docs with code.
- LID is prose (skills/instructions for coding agents), not a runtime. It runs in Claude Code, Cursor, Codex, etc.

### Relevant HLD tenets (verbatim; ordered by priority in the original, but this is an excerpt)

- **Verticalize intent.** Keep intent navigable along one axis — the design tree — never a second navigation structure (an index, tag system, or registry) parallel to it.
- **Intent attaches at the lowest node that dominates it.** A decision lives at the lowest design node whose subtree contains everything it affects.
- **Cascade within a segment; pause across.** Downstream propagation runs free inside one node's territory and deliberate across territories — real design docs are uneven, and boundaries are where incoherence spreads.
- **Minimum surface, maximum discipline.** LID's commands and conventions stay thin; the methodology may be as thick as the project requires.
- **LID runs on the agent, not a runtime.** Deterministic work is specified in prose for the agent to perform, not shipped as tooling the project must run; helpers may accelerate but are never required.
- **Design for the pair, not the model.** Where a judgment depends on the model's capability, bring it to the human rather than rewording LID to coax the model through it.
- **Speak the project's language.** Intent is expressed in the project's own domain vocabulary, not LID's.

The HLD's problem statement includes: "Modularization reduces local complexity while worsening whole-system understanding — implicit contracts across subsystems multiply." And: "Names echo LLDs; types echo EARS invariants; module boundaries echo arrow boundaries."

### Current rules on cross-boundary intent (paraphrased closely from the core spec)

- **LID-CORE-040**: When a concern spans multiple components and carries design decisions of its own, model it as its own design node, *referenced by dependent nodes from their own design docs*, rather than spread as labels across nodes or catalogued in a side structure. (Where the overlay exists, the dependency edge is also encoded in `index.yaml`.)
- **LID-CORE-030**: When a decision's substance sits in one segment but implementing it obligates a sibling, record the decision in the segment that owns its substance and *note the sibling obligation as a cascade*; only a decision whose substance genuinely spans siblings rises to their shared parent.
- **Split vs. consolidate**: "Split out what is independent; consolidate what is bounded." Requirement *categories* within one component (errors, security, performance of that component) are within-leaf facets (`<LEAF>-<TYPE>` IDs), not nodes. Test: does the concern carry its own design decisions spanning components (own node), or is it a sorting of one component's requirements (facet)?
- The LLD template's sections are: Context and Design Philosophy, major sections, Decisions & Alternatives, Open Questions, References. **None is named as the home for a cross-segment obligation.**

## 2. The owner's position and the question

The owner (LID's author) writes, in substance:

> LID is most effective when arrows don't overlap. Agents should work hard to factor out obligations so that subcomponents are MECE across the total intent, with stable interfaces between them that enable cross-arrow dependencies without violating the Law of Demeter. In this context, agents should treat *supporting human authors to achieve this structure* as a primary goal. (We likely should add a capability flag — LID's eval-backed list of judgments some models are known to miss, which routes those judgments to the human — to measure agents' ability to support this kind of work.)
>
> That said, not all intent can be factored that way, so perhaps there needs to be a special kind of intent that is *allowed* to crosscut. Options being weighed:
> (a) a new crosscut tree, e.g. `docs/crosscut-intent/`;
> (b) after making the arrow-maintenance overlay mandatory (which the owner intends to do in some form), leverage the maintenance index to track which intent is crosscutting and whether its obligations have been fulfilled by the other intent trees.

## 3. Known failures from LID's own issue tracker

- **No home for the obligation note.** LID-CORE-030 says "note the sibling obligation as a cascade" but no template slot exists. In LID's own repository, 7 of ~17 design docs invented a `## Cascade` section (some with Upstream/Downstream sub-lists, e.g. "Upstream: the HLD goal X and tenets Y are this segment's sources; a change to them reviews this LLD. Downstream: segment Z builds its page from this segment's files"); the rest record obligations inconsistently or not at all.
- **Links point the wrong way for the person making a change.** LID-CORE-040 links run from the *dependent* to the *source*. An agent changing a rule reads the source segment, finds no outward pointer, concludes the change stays inside its segment, and stops — and the cascade rule tells it that's the end of the work. Evidence (small: one project, one model, 9 forks per arm): a two-crate Rust project where the UI crate's specs restate rules owned by the core crate. When three changes altered such a rule, the LID agent preserved the UI's dependent behaviour in 4 of 9 runs; a bare agent with no LID in 7 of 9 (it grepped the whole tree). Where the dependency *was* written down on the source side, LID kept it 3 of 3 and the bare agent 0 of 3.
- **Shared state silently changes the meaning of completed segments.** A large brownfield reimplementation (~5,000 EARS, 24 leaves) found three data-loss bugs in completed, audited segments (log format, writes, retention) only when a later segment's compositional audit or an interop run composed new specs with old ones. Incremental audits select segments whose *files* changed, so a segment whose meaning changed but whose code did not is never re-checked.
- **Per-module implementation invents seam assumptions.** Delegated implementation is scoped per segment; each module's agent invents assumptions about its neighbours' behaviour at the seam and bakes them into tests that then read as verified. Mismatches surface only when something exercises both sides.
- **Dependency-edge semantics are undefined.** `blockedBy` is read as a shrinking to-do list in one doc and a fixed dependency list in another.
- **No help factoring.** Nothing in the design phases (or in brownfield mapping's choice of how to cluster a codebase into segments) looks at the dependency structure *between* the components a design produces, so users pick structures that bake cross-segment pauses into every future change.

## 4. Field evidence: how LID projects actually handle this

Two surveys. (A) 15 private LID projects on the owner's machine (anonymized as P1–P12; counts are regex-derived, ±10%). (B) About 60 public GitHub repos with LID artifacts, ~20 substantial (named; short quotes are from their public docs). "X-cite rate" = share of EARS lines that cite another segment's EARS ID.

### 4.1 Patterns

**F1. Interface-style crosscutting works without a new artifact kind.**
- *Crosscutting concern as an ordinary leaf that owns the rule, not its uses.* Public: turfops `web-ui` ("This component owns the rule and the palette values; features own the mappings"), ScaleUp `interface` (owns no behaviour; "The boundary is content, not file location"), urban-biomonitoring `data-model` (cited by 5 other nodes' specs), MtgGoldfishingMcp `application` (owns "dependencies point inward") and `telemetry`, bookclub-hub `design-system`. Private: a shared-module node (P5), a style leaf whose evals run once per chapter of a manuscript (P1), a privacy node that "constrains every component… earns its own sub-LLD" (P6b), a cost-tracking node with `## Inputs` (the record schema it receives) and `## Readers` (P6).
- *Sub-HLD as the home for contracts between its children.* Public: Hyveon ("Contracts between the children" table: Contract | Owner of the intent | Other party | What crosses), turfops ("The headline tier is the contract from models to management. Management sees tiers, never weather."), stratum (`world` sub-HLD "Shared rules"), forge (`spokes/protocol` leaf as seam), clj-surgeon (`mcp-operation-contract` parent). Private: P6 ("holds the cross-cutting model… shared by all and so lives in this parent"), P7 ("the cross-cutting machinery the children share").
- Cleanest private example (P5): a shared-module node plus HLD-level data contracts (files-on-disk table, annotation schema) → 0 foreign spec-ID citations, 0 code lines annotated with two segments' IDs. P2 similar: specs *name* the neighbour component and consume its output ("[A] shall show the age [B] reports for that dataset") with zero ID coupling; 72 of 86 cross-segment test annotations are seam tests. Neither has drift notes.
- Strain point: inside one sub-HLD this follows Demeter cleanly; *across* subtrees, Hyveon needed a second "Cross-subtree dependencies" table.

**F2. Failures cluster where crosscutting intent is spread as labels or restated per leaf.**
- Sub-prefix labels repeated per node: P8 ERR/CFG/VERIF across 5–6 nodes; P6 MON/SEC/PERF/API across 6–11 nodes; P4 LOG in 3 nodes — two job segments restate the same logging requirement, one shared-infra code line carries both IDs, and the infra node's own specs omit it.
- Restated shared rules, with drift notes: ScaleUp "The shared alignment core exists in four copies, identical by authorship rather than by construction"; showrunner "LLD still says the 429 mapping is movie-detail-only; it is the shared tmdb map_status" and "…disagree on who owns tracked_tmdb_ids_in"; flask-wishlist "GIV-SEC-001 duplicates GIV-CLM-011 (same code path)"; turfops' product-inventory design repeats the palette hex values its `web-ui` leaf owns.
- Counterpoint: sluice restates "Shared rules" in 3 leaves with no visible drift, and restatement keeps each doc readable cold.

**F3. Overlay-tracked crosscutting obligations already exist in the wild — with a mixed record.**
- P6: a "design-only cross-cutting" monitoring node whose specs "are defined in their owning domain nodes"; its arrow doc keeps a spec inventory across 6 nodes. Only 9 of 28 inventoried specs are implemented; an alarm went "phantom" when a redesign of another component removed a metric it relied on ("no [client] spec covers it"), and broke twice before being fixed. Separately, one design restated a neighbour's retry policy, which then contradicted the neighbour's own spec.
- Public sudoku-app runs crosscutting-only arrows with no design doc or specs of their own: `observability` "owns no spec IDs of its own (see GL-BE-040..047, SC-BE-005..022…)"; `security-standards` "has no single owner — it is maintained here so the rules are discoverable." Both are status OK and audited.
- A privacy node (P6b) says it constrains 5 siblings; 1 of them cites it. It works mainly because 25 of its 29 specs became its own code module. A firmware-config HLD (P9) says two concerns span named components; those components' specs never mention them. The exception is P1, whose style leaf's evals run against every consumer.

**F4. Citing a neighbour's spec ID inside EARS lines is the most common real link — and the main Demeter leak.**
- Private: a game (P3, content withheld) — 22% of EARS lines cite other segments' IDs (470 cites, 71 node pairs, 0 dangling); only 19% of those go to the designated shared-API child, 54% straight to sibling features. A multi-crate Rust service (P8) — 15%; 128 of 144 cross-citing lines also name code identifiers, including another component's struct methods. A design-only node in P6 cites 17 IDs its neighbour no longer defines.
- Public: 0–4% (paid ~0%, deepcrawl 0%, turfops 2.8%, Mtg 3.5%, urban-bio 3.8%). Registry variant: wearstream OPERATOR-VAL-002 "Configuration validation shall include every guardrail the other components define on settings (SUPERVISOR-JOB-002 and JOB-003, WHOOP-CAPTURE-JOB-004, CHECKS-SET-001)" — a hand-maintained list that goes stale silently when a guardrail is added.

**F5. Many projects invented an owner/consumer notation — each different.**
- Private: `CONTRACT:` notes on consumer EARS plus an owner's `## Cross-Cutting Ownerships` (P7); a producer/consumer rule, "the CONSUMER obligation X is NOT restated here; this spec owns only the producer's" (P8); "owned by [[x]] / consumed by [[y]]" wikilinks (P6); `## Interfaces` / `## Trust Boundary & Interfaces` with Inbound/Outbound in 8 of 11 leaves (P7); `## Cross-Node Obligations`, `## Cascades`, `## Invariants` sections (P3 variants); `## Downstream Consumers` spec section (P6b).
- Public: "What this segment owns / does NOT own" (paid; deepcrawl in 10 of 12 designs: "Loot reads tables and items and writes nothing of its own"); Hyveon arrow docs' "Cited from other leaves" (19 docs) from which its `blockedBy` edges are derived; `## Interface` in 25 of 32 designs plus a code-level `contracts.ts` (stratum); "Boundaries" tables (Component | Contract) (turfops, forge).
- No drift notes about ownership appear in repos that use an explicit ownership partition. The need recurs and the notation diverges — the strongest sign of a missing convention.

**F6. `## Cascade` sections are mostly a LID-repo habit.** LID's own repo has 9 (its spec says "note the sibling obligation as a cascade"); LID's cost-eval test project has 9 with Upstream/Downstream mirrored as index edges (10 of 11 edges have no reverse entry); one private game has 1 per variant; others ~0.

**F7. Index edges carry no obligations, and their meaning varies.** Build order (P3), crate dependency (P7, P8), depends-on/shared external state (P4), change propagation (LID repo, mostly one-sided), unused (P2, P9, P6 — 1 edge across 32 segments; 6 of 12 public overlays have none). Invented index fields: `notes:`, per-node `taxonomy:` (paid, 103 nodes), `utilities:`, `historical:`, `reverse_orphans:`, `audit:`. The only place a crosscut is "checked off" is free-text `drift:`/`next:`. Edges get used when tooling derives them (Hyveon).

**F8. When segments follow code modules, every feature is a crosscut.** P8's team works features in parallel workspaces: one workspace lands HLD decision rows, then each feature workspace cascades into 2–6 leaf design+spec pairs (segments are horizontal per crate; features are vertical). In a P3 variant, a feature node with cross-node obligations was promoted to a sub-HLD; its subtree cites 333 IDs in 8 outside nodes vs. 82 inside. Public: andreizimin's projects record cross-segment intent *per change* — change orders with a "Cross-Segment Effects" section ("Components outside the main one that this change reaches, and what each one has to absorb", ~23 orders). paid (173 nodes, flat tree) carries spanning decisions in 165 decision records linked from 70 intent docs.

**F9. Side catalogues outside the tree go unlinked.** paid's `SECURITY.md`, `OBSERVABILITY.md`, `STYLE_GUIDE.md`: 0–1 inbound links from 172 intent docs. Others: stratum `handoff.md`, `params.md`; urban-bio HLD §8. HLD-level "Cross-Cutting Concerns" / "Boundaries" sections are common (P9, P5, P8, P6) but rarely link down to specs. One older private project keeps `specs-index.md` and `llds-index.md` side registries.

**F10. Reach-ins documented rather than removed.** Hyveon's HLD: "An EARS spec lives in the leaf whose behaviour … it specifies, even when the code … sits in a file another leaf owns"; its "Cited from other leaves" sections list other leaves' files with line numbers; index comments record a real cycle. 1,647 EARS, mostly audited — a working project that rejects strict MECE/Demeter.

**F11. Cross-repo contracts.** sluice's HLD: "The bronze layout is a read contract owned by WearStream … A layout change is a WearStream release first, then a Sluice change." WearStream's docs never mention sluice; sluice restates the layout instead of citing it, and the two already differ ("13-digit fetch time" vs. "one or more decimal digits"). Provider side done well: jmbowman's "A release that adds a requirement to this contract is a major version", with cross-repo work sent as "outbox drafts".

**F12. Unowned shared decisions drift until someone creates an owner.** P6: "Several feature LLDs reference the app's tab navigation but none owns the design choice… [one] described 3 top tabs — out of date." The fix was a new node.

### 4.2 The surveyors' net readings (for you to weigh, not adopt)
- Private survey: "The hypothesis holds for interfaces. Failures follow internals-citing and label-spreading. A separate crosscut tree is not supported. The recurring gap is narrower: a standard way to record 'node A obliges node B' and a check that B fulfils it."
- Public survey: "The need is small and concentrated" (UI conventions, config validation, logging, security, data model); "projects lacked a convention, not a tree"; overlay-only tracking "risks being ignored" unless tooling derives it; but sudoku-app is a working precedent for overlay-side crosscutting arrows.

## 5. What I'd like from you

Answer in at most ~2,000 words, with headings matching these questions.

1. **Is a distinct kind of "crosscutting intent" warranted?** Or can everything the field evidence shows be expressed inside the single design tree (e.g., the crosscutting concern as its own node attached at the lowest dominating ancestor; explicit *interface/contract* nodes that both sides depend on)? Name the cases, if any, that genuinely cannot be factored into MECE components with stable interfaces, and what makes them irreducible.
2. **Evaluate options (a) a separate crosscut tree and (b) index-tracked crosscutting obligations**, plus any option you'd add. For each: what it buys, what it costs, which tenets above it bends or breaks (especially *Verticalize intent*, *Intent attaches at the lowest node that dominates it*, *Minimum surface*), and how it fails in practice when agents and humans are sloppy.
3. **Link direction.** How should a change at the *source* of a rule discover the segments that depend on or restate it, without creating a second navigation structure? Be specific about what is written where, and who keeps it current.
4. **"Fulfilled."** If a crosscutting concern places obligations on other components, what should it mean for an obligation to be fulfilled, how is that checked (in a prose methodology with no runtime), and what triggers a re-check when either side changes?
5. **Supporting the human author in factoring.** What should the agent do, at which phases, to help a human reach MECE components with stable interfaces? When should it push back on a structure the human asks for, and how, given LID's rule that the user is always right (with warning)? What vocabulary (interface, contract, seam, boundary…) should a methodology like this use, given it must speak the user's project language?
6. **Measuring it.** LID backs capability flags with evals: small test projects, ≥10 runs per model configuration, graded blind; a flag is listed when a configuration passes ≤7/10 on at least two projects. Sketch 2–3 test projects that would measure an agent's ability to support factoring work (or to notice an un-factorable crosscutting obligation), with what a pass looks like and what decoy makes it hard.
7. **The smallest first step** you'd ship, and what you'd defer.

Close with the main risk of your own recommendation.
