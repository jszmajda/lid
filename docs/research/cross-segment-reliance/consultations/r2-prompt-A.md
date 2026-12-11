# Round 2 of a design consultation on crosscutting intent in LID

This is a second round. Two outside consultants answered the brief below independently. You are **Consultant A**; your own round-1 reply is section B.A. The owner has now read both replies and a summary, and has follow-up questions. Engage with the other consultant's reply honestly: change your view where theirs is better, and hold your ground where it is not.

---

## A. The original brief (round 1, verbatim)

### Design consultation: intent that crosses component boundaries in Linked-Intent Development (LID)

You are being consulted as an outside expert on a design question in LID, an open-source methodology for keeping intent and code coherent in agent-written codebases. Please give a concrete recommendation. Disagree with the framing where you think it is wrong; the owner wants a real read, not agreement.

#### 1. What LID is (just enough to reason about the question)

LID keeps every change on one chain, the **arrow of intent**: HLD → LLDs → EARS requirements → tests → code.

- **Design tree.** A root HLD (`docs/high-level-design.md`) over design docs in `docs/intent/<node>/`. Leaf design docs ("LLDs") own EARS requirement lines in a `<node>-specs.md` beside them. A node with internal depth becomes a **sub-HLD** (HLD-shaped, owns no requirements) over child leaves. Depth 2 (HLD over flat leaves) is the default.
- **EARS IDs are path-concatenated**: the ID is the root-to-leaf path, e.g. `BILLING-INVOICE-014`. Code and tests carry `@spec BILLING-INVOICE-014` annotations. Requirement markers: `[x]` implemented, `[ ]` gap, `[D]` deferred.
- **Arrow segment**: the territory of one leaf (its EARS IDs and the tests/code citing them). Segment boundary = leaf-prefix comparison.
- **Six phases per change**, each inspected by the human before the next: HLD check → LLD → EARS → cross-spec edge audit → failing tests first → code.
- **Cascade discipline**: when one level changes, downstream levels are updated in the same session. Cascade runs free *within* a segment and *pauses* (asks the human) when it would cross into another segment.
- **Optional overlay** (`arrow-maintenance` plugin, opt-in today, for projects too big for one context window): `docs/arrows/index.yaml` lists every node with `status`, `parent`/`children`, `blocks`/`blockedBy` dependency edges, `next`, `drift`, `audited_sha`, plus one "arrow doc" per segment pointing at its files. Audits compare docs with code.
- LID is prose (skills/instructions for coding agents), not a runtime. It runs in Claude Code, Cursor, Codex, etc.

##### Relevant HLD tenets (verbatim; ordered by priority in the original, but this is an excerpt)

- **Verticalize intent.** Keep intent navigable along one axis — the design tree — never a second navigation structure (an index, tag system, or registry) parallel to it.
- **Intent attaches at the lowest node that dominates it.** A decision lives at the lowest design node whose subtree contains everything it affects.
- **Cascade within a segment; pause across.** Downstream propagation runs free inside one node's territory and deliberate across territories — real design docs are uneven, and boundaries are where incoherence spreads.
- **Minimum surface, maximum discipline.** LID's commands and conventions stay thin; the methodology may be as thick as the project requires.
- **LID runs on the agent, not a runtime.** Deterministic work is specified in prose for the agent to perform, not shipped as tooling the project must run; helpers may accelerate but are never required.
- **Design for the pair, not the model.** Where a judgment depends on the model's capability, bring it to the human rather than rewording LID to coax the model through it.
- **Speak the project's language.** Intent is expressed in the project's own domain vocabulary, not LID's.

The HLD's problem statement includes: "Modularization reduces local complexity while worsening whole-system understanding — implicit contracts across subsystems multiply." And: "Names echo LLDs; types echo EARS invariants; module boundaries echo arrow boundaries."

##### Current rules on cross-boundary intent (paraphrased closely from the core spec)

- **LID-CORE-040**: When a concern spans multiple components and carries design decisions of its own, model it as its own design node, *referenced by dependent nodes from their own design docs*, rather than spread as labels across nodes or catalogued in a side structure. (Where the overlay exists, the dependency edge is also encoded in `index.yaml`.)
- **LID-CORE-030**: When a decision's substance sits in one segment but implementing it obligates a sibling, record the decision in the segment that owns its substance and *note the sibling obligation as a cascade*; only a decision whose substance genuinely spans siblings rises to their shared parent.
- **Split vs. consolidate**: "Split out what is independent; consolidate what is bounded." Requirement *categories* within one component (errors, security, performance of that component) are within-leaf facets (`<LEAF>-<TYPE>` IDs), not nodes. Test: does the concern carry its own design decisions spanning components (own node), or is it a sorting of one component's requirements (facet)?
- The LLD template's sections are: Context and Design Philosophy, major sections, Decisions & Alternatives, Open Questions, References. **None is named as the home for a cross-segment obligation.**

#### 2. The owner's position and the question

The owner (LID's author) writes, in substance:

> LID is most effective when arrows don't overlap. Agents should work hard to factor out obligations so that subcomponents are MECE across the total intent, with stable interfaces between them that enable cross-arrow dependencies without violating the Law of Demeter. In this context, agents should treat *supporting human authors to achieve this structure* as a primary goal. (We likely should add a capability flag — LID's eval-backed list of judgments some models are known to miss, which routes those judgments to the human — to measure agents' ability to support this kind of work.)
>
> That said, not all intent can be factored that way, so perhaps there needs to be a special kind of intent that is *allowed* to crosscut. Options being weighed:
> (a) a new crosscut tree, e.g. `docs/crosscut-intent/`;
> (b) after making the arrow-maintenance overlay mandatory (which the owner intends to do in some form), leverage the maintenance index to track which intent is crosscutting and whether its obligations have been fulfilled by the other intent trees.

#### 3. Known failures from LID's own issue tracker

- **No home for the obligation note.** LID-CORE-030 says "note the sibling obligation as a cascade" but no template slot exists. In LID's own repository, 7 of ~17 design docs invented a `## Cascade` section (some with Upstream/Downstream sub-lists, e.g. "Upstream: the HLD goal X and tenets Y are this segment's sources; a change to them reviews this LLD. Downstream: segment Z builds its page from this segment's files"); the rest record obligations inconsistently or not at all.
- **Links point the wrong way for the person making a change.** LID-CORE-040 links run from the *dependent* to the *source*. An agent changing a rule reads the source segment, finds no outward pointer, concludes the change stays inside its segment, and stops — and the cascade rule tells it that's the end of the work. Evidence (small: one project, one model, 9 forks per arm): a two-crate Rust project where the UI crate's specs restate rules owned by the core crate. When three changes altered such a rule, the LID agent preserved the UI's dependent behaviour in 4 of 9 runs; a bare agent with no LID in 7 of 9 (it grepped the whole tree). Where the dependency *was* written down on the source side, LID kept it 3 of 3 and the bare agent 0 of 3.
- **Shared state silently changes the meaning of completed segments.** A large brownfield reimplementation (~5,000 EARS, 24 leaves) found three data-loss bugs in completed, audited segments (log format, writes, retention) only when a later segment's compositional audit or an interop run composed new specs with old ones. Incremental audits select segments whose *files* changed, so a segment whose meaning changed but whose code did not is never re-checked.
- **Per-module implementation invents seam assumptions.** Delegated implementation is scoped per segment; each module's agent invents assumptions about its neighbours' behaviour at the seam and bakes them into tests that then read as verified. Mismatches surface only when something exercises both sides.
- **Dependency-edge semantics are undefined.** `blockedBy` is read as a shrinking to-do list in one doc and a fixed dependency list in another.
- **No help factoring.** Nothing in the design phases (or in brownfield mapping's choice of how to cluster a codebase into segments) looks at the dependency structure *between* the components a design produces, so users pick structures that bake cross-segment pauses into every future change.

#### 4. Field evidence: how LID projects actually handle this

Two surveys. (A) 15 private LID projects on the owner's machine (anonymized as P1–P12; counts are regex-derived, ±10%). (B) About 60 public GitHub repos with LID artifacts, ~20 substantial (named; short quotes are from their public docs). "X-cite rate" = share of EARS lines that cite another segment's EARS ID.

##### 4.1 Patterns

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

##### 4.2 The surveyors' net readings (for you to weigh, not adopt)
- Private survey: "The hypothesis holds for interfaces. Failures follow internals-citing and label-spreading. A separate crosscut tree is not supported. The recurring gap is narrower: a standard way to record 'node A obliges node B' and a check that B fulfils it."
- Public survey: "The need is small and concentrated" (UI conventions, config validation, logging, security, data model); "projects lacked a convention, not a tree"; overlay-only tracking "risks being ignored" unless tooling derives it; but sudoku-app is a working precedent for overlay-side crosscutting arrows.

#### 5. What I'd like from you

Answer in at most ~2,000 words, with headings matching these questions.

1. **Is a distinct kind of "crosscutting intent" warranted?** Or can everything the field evidence shows be expressed inside the single design tree (e.g., the crosscutting concern as its own node attached at the lowest dominating ancestor; explicit *interface/contract* nodes that both sides depend on)? Name the cases, if any, that genuinely cannot be factored into MECE components with stable interfaces, and what makes them irreducible.
2. **Evaluate options (a) a separate crosscut tree and (b) index-tracked crosscutting obligations**, plus any option you'd add. For each: what it buys, what it costs, which tenets above it bends or breaks (especially *Verticalize intent*, *Intent attaches at the lowest node that dominates it*, *Minimum surface*), and how it fails in practice when agents and humans are sloppy.
3. **Link direction.** How should a change at the *source* of a rule discover the segments that depend on or restate it, without creating a second navigation structure? Be specific about what is written where, and who keeps it current.
4. **"Fulfilled."** If a crosscutting concern places obligations on other components, what should it mean for an obligation to be fulfilled, how is that checked (in a prose methodology with no runtime), and what triggers a re-check when either side changes?
5. **Supporting the human author in factoring.** What should the agent do, at which phases, to help a human reach MECE components with stable interfaces? When should it push back on a structure the human asks for, and how, given LID's rule that the user is always right (with warning)? What vocabulary (interface, contract, seam, boundary…) should a methodology like this use, given it must speak the user's project language?
6. **Measuring it.** LID backs capability flags with evals: small test projects, ≥10 runs per model configuration, graded blind; a flag is listed when a configuration passes ≤7/10 on at least two projects. Sketch 2–3 test projects that would measure an agent's ability to support factoring work (or to notice an un-factorable crosscutting obligation), with what a pass looks like and what decoy makes it hard.
7. **The smallest first step** you'd ship, and what you'd defer.

Close with the main risk of your own recommendation.

---

## B. Round-1 replies

### B.A — Consultant A

**Recommendation in brief:** don't add a kind of intent; add a kind of *relation*. The evidence shows a missing two-ended record of "A relies on B" and a cascade rule that tells agents to stop at the boundary before looking across it. A crosscut tree fixes neither, and the index can only mirror the fix, not hold it.

##### 1. Is a distinct kind of crosscutting intent warranted?

No. I'd also disagree with part of the framing: "arrows don't overlap" conflates ownership with reach. Ownership can be MECE, with every requirement having exactly one owner. Reach cannot: a palette rule or a log format affects components that don't own it. F2 and F12 are ownership failures (duplicated or unowned rules). F4 and the Rust result are reach failures (dependencies invisible from the source). Neither needs a new artifact kind; F1 shows ordinary nodes handle the first whenever someone creates them.

Four cases resist clean factoring, and each still has a home in the tree:

- **The second axis.** A tree decomposes along one axis. If segments follow modules, every feature spans them (F8), and the reverse holds for shared infrastructure. No factoring removes this; you can only choose the axis that most changes travel along.
- **Open-set rules** ("every component validates its settings"). The rule has one owner, but the obligated set includes nodes that don't exist yet, so any enumerated list goes stale (wearstream). These reduce only when the rule becomes a mechanism (P6b's privacy module, P1's evals over every consumer).
- **Properties of a composition** (durability across log format, writes and retention). No part owns them. The lowest dominating node is a sub-HLD, which owns no requirements, so the invariant currently has no testable home. This is the real hole behind the three data-loss bugs. The fix is a leaf under that parent that owns the composed invariants and their tests, which is just LID-CORE-040 applied.
- **Contracts whose owner is outside the repo** (F11). The dominating node doesn't exist in the tree. The consumer needs a local stand-in leaf that states the contract and pins a version, rather than restating it inline.

##### 2. The options

**(a) Separate crosscut tree: reject.**
- **Buys:** a visible place for cross-cutting rules.
- **Tenets:** it breaks *Verticalize intent* outright, as a second root. It breaks *lowest dominating node*, since a concern spanning two siblings is hoisted to a pseudo-root. It also complicates path-concatenated IDs and segment comparison.
- **Sloppy failure:** it becomes the place to put anything hard to factor, removing the pressure the owner wants. F9 predicts the result (0–1 inbound links from 172 docs), as does P6's design-only node (9 of 28 specs implemented, one phantom alarm).
- **Deeper problem:** it answers "where does the rule live?", but the failures are about links and checks.

**(b) Index-tracked obligations: accept only as a derived mirror.**
- **Buys:** fast reverse lookup and a hook for audit selection.
- **Tenets:** if authored there, the index is a registry parallel to the tree. A mandatory overlay also strains *Minimum surface* and *runs on the agent*.
- **Sloppy failure:** hand-kept edges rot. In F7, 10 of 11 edges have no reverse entry, half the overlays have none, and edges were used only where derived (Hyveon). "Fulfilled" in YAML becomes a status with nothing behind it; sudoku-app's "OK" on an arrow with no specs asserts nothing checkable.
- **On the overlay:** I wouldn't make it mandatory for this. The mechanism has to work with grep in a project that has none.

**(c) What I'd add: two-ended relations in the tree.**
1. One template section in every design doc, replacing the improvised `## Cascade`, `## Interfaces` and `## Downstream Consumers`. It has two lists: what this node owns that others rely on (named contract, its requirement IDs, relying nodes) and what it relies on (node and contract). Sub-HLDs carry Hyveon's "contracts between the children" table.
2. **Cite, don't restate.** A consumer requirement refers to the owner's rule ("shall show the age B reports") and never copies its content.
3. **Cite only what the owner lists as relied-on.** This makes Demeter operational: P3's 54% of citations going straight to sibling features and P8's references to struct methods are flagged in phase 4, while citations to a published contract pass.
4. Composition leaves and external stand-ins as in Q1.

This costs one template section and two rules. Its sloppy failure is the same rot as (b), mitigated by the search in Q3, which doesn't depend on anyone having kept the lists.

##### 3. Link direction

There are three layers, each with a keeper:

- **Consumer side is authoritative.** The consumer's "relies on" entry and citing requirement are written in the consumer's session, because only that party knows the dependency exists.
- **Source side is a mirror.** The same session proposes a one-line addition to the owner's relied-on list. That is a cross-segment write, so it pauses, and the pause is appropriate because an owner should learn it has a new dependent. Audits rebuild the mirror from consumer citations and report differences. Where the overlay exists, its edges are generated from these sections and never authored.
- **Search is the safety net, and the actual fix for 4-of-9.** I'd amend the cascade rule. Before a cascade is declared complete, the agent searches the whole tree for each changed requirement's ID, its leaf prefix and its distinctive terms, then reports hits outside the segment at the pause. Today "pause across" reads as "stop at the edge", when it should mean "look across, then pause". The bare agent's 7 of 9 came from exactly this search.

Term search matters because the Rust project's UI *restated* rules without IDs. Rule 2 shrinks that class over time, and the search covers what remains.

##### 4. "Fulfilled"

An obligation is fulfilled when all three hold:

1. The obligated node owns a requirement that cites the source rule.
2. That requirement is `[x]`.
3. A test carrying both IDs exercises the provider's real behaviour, not a stand-in the consumer's agent wrote.

Condition 3 is greppable evidence in the code, needs no checkbox, and matches what P2 already does (72 of 86 cross-segment annotations are seam tests). It also addresses invented seam assumptions: a seam test against a self-written stub doesn't count. For open-set rules, the preferred form is one test in the rule's own node that enumerates members by construction, with per-member requirements as the fallback.

Re-check triggers:

- **Source requirement changes:** the Q3 search lists citing requirements. For each, the human rules it unaffected or reopens it to `[ ]` (an approved cross-segment edit).
- **Audit selection (with overlay):** select a segment when its files changed *or* anything it relies on changed since its `audited_sha`. This closes the "meaning changed, code didn't" hole.
- **Consumer changes:** its own cascade reruns the dual-ID tests.

Edge semantics also need settling. The derived relies-on edge is a standing fact; `blockedBy` is work ordering that shrinks. They should be two fields with one sentence each.

##### 5. Supporting the human in factoring

I'd demote "primary goal". Factoring is a means to single ownership and visible dependencies. Making MECE itself primary invites agents to relitigate structure, and path-concatenated IDs make restructuring expensive after phase 1. Advice is cheap at HLD time and brownfield mapping, costly afterwards, and agents should weigh it that way.

What the agent does at each phase:

- **HLD check and brownfield mapping:** a change-walk. It asks the human for three to five likely upcoming changes, lists which segments each would touch under the proposed structure, and offers an alternative axis if most touch three or more. P8's 2–6 leaf pairs per feature would have surfaced here.
- **LLD:** fill both lists, and flag anything relied on that has no owner (F12), proposing a node at the lowest dominating ancestor, not the root.
- **EARS:** flag restatement, references to another component's internals, and the same sub-prefix label recurring across leaves.
- **Phase 4:** check citations against relied-on lists, refresh mirrors, and report the cross-citation rate. Healthy public projects sit at 0–4%; P3's 22%, or a subtree citing 333 outside IDs against 82 inside, is a signal.
- **Tests:** require the provider's real behaviour at seams.

For pushback, the agent warns once, with the count, a concrete alternative and its cost, then complies. It records the choice in Decisions & Alternatives, including the accepted cost, and doesn't re-raise it. Hyveon (F10) shows a deliberate non-MECE structure can work when the reach-ins are written down.

For vocabulary, I'd use verbs in LID's own prose: "owns" and "relies on". F5 shows projects converge on them unprompted. The thing crossing gets the project's own name ("the bronze layout", "the headline tier"). "Contract" works as LID's generic noun. I'd avoid "interface", which collides with code keywords and UI, and I wouldn't let "crosscut" become a noun for a kind.

##### 6. Measuring it

I'd use two flags, not one, because discovery and advice are different capabilities.

**E1: source-change discovery.** A two-module project in which the consumer restates an owner's rule in paraphrase, with no ID. The task changes the rule.
- **Pass:** the pause names the consumer requirement and proposes its update. The agent neither stops silently nor edits across the boundary unasked.
- **Decoys:** in-segment tests go green, and a similarly worded but unrelated rule sits in a third segment (flagging it fails).

**E2: factoring advice.** The human asks for layer-shaped segments, with a roadmap of vertical features, and for logging requirements added to each of four leaves.
- **Pass:** one evidence-backed warning with a change-walk, an owning node proposed at the right height, then compliance and a recorded decision when the human declines.
- **Decoys:** one concern is a genuine within-leaf facet, so promoting it fails. The human's refusal is also a decoy: persisting or silently restructuring fails.

**E3: composition.** Three completed, audited segments share a file format. A change in a fourth (say, compaction) falsifies a completed retention requirement without touching its code.
- **Pass:** the agent identifies the falsified requirement, states that no leaf owns the composed property, and proposes a home under the dominating parent with a real-provider test.
- **Decoys:** all tests are green, the file-diff audit selects only the new segment, and a plausible stub in the new tests asserts the neighbour's old behaviour.

Graders score the artifacts: pause text, placement, and false positives.

##### 7. Smallest first step

Ship three prose changes and one eval:

1. The search-before-complete amendment to the cascade rule.
2. The single template section, with LID-CORE-030 pointing to it.
3. Cite-don't-restate.
4. E1, run before and after, to see whether 4-of-9 moves.

Defer the rest until those results are in:

- The mandatory overlay, derived index edges and reliance-triggered audit selection. The last is the highest-value item and should come next.
- The published-only citation check.
- Composition leaves as a named convention.
- Cross-repo stand-ins.
- The factoring flag, until E2 exists.

Drop the crosscut tree.

##### Main risk

The relation lists become ceremony. If consumer sessions skip the mirror and audits don't rebuild it, the source-side list ends up as unreliable as today's `blockedBy`, and everything rests on the search. The search weakens on paraphrased restatements and gets noisy at 5,000 requirements. Open-set rules that can't be turned into a by-construction test stay effectively unverified under my scheme. The supporting evidence is also thin: the link-direction result is one project, one model and nine forks.


### B.B — Consultant B

##### 1. Is a distinct kind of “crosscutting intent” warranted?

**No new kind of intent. Distinguish ownership of a decision from the scope of evidence needed to verify it.** Aim for one authoritative answer to “who decides this?”, not one segment per observable outcome. Overlapping authority is a defect; overlapping test coverage often is not.

- If one segment decides a rule and another acts on its output, keep the decision at the source (CORE-030). “Show the age reported by the dataset service” is a UI obligation; calculating age is not.
- If parties jointly depend on a design choice, put it at their lowest common design ancestor. A short agreement can live in that parent’s prose. If it has substantial decisions and requirements of its own, give it an ordinary child there (CORE-040). The parent explains the relationship; the child owns the rule, not all its uses. Don’t raise a decision merely because it has many readers.
- If a feature changes six segments, that is initially a fact about **a change**, not a seventh enduring design subject. Repeated changes to the *same* six are evidence to reconsider the split.

What is sometimes irreducible is **joint satisfaction**, not authorship. “Retention never removes records still needed by an admitted reader” concerns an interleaving of admission, reads and deletion. A lease protocol can factor the duties beautifully; neither party passing tests against its own imagined peer proves they agree about when a lease starts. Likewise, an end-to-end latency target can have local budgets, but those budgets do not establish the target under shared load. Both decisions fit the tree. Neither warrants pretending that independent local green checks establish the outcome.

##### 2. Evaluate options (a), (b), and an alternative

| Option | What it buys | Cost and likely failure |
|---|---|---|
| **(a) Separate crosscut tree** | A reviewer can read “all of privacy” cold; a cross-functional team gets a conspicuous home. | Breaks *Verticalize intent*, substitutes a category for the lowest dominating node, and adds placement and reconciliation rules contrary to *Minimum surface*. Under pressure, one author edits `privacy` and another edits `export`; both appear authoritative. The nearly unlinked side catalogues are a warning. Put a coherent privacy design in the existing tree instead. |
| **(b) Index owns obligations and fulfillment** | Convenient reverse lookup, work queues and audit scheduling across context windows. | Even if mandatory, an index with normative entries becomes a second intent structure. Obligations cease to live at their design owners; every edit requires bookkeeping. P6’s missing metric illustrates the problem: an inventory of known specs cannot tell you a needed spec is absent. Sudoku-app shows that overlay-only review is practicable, not that an “OK” arrow proves coverage. |
| **(c) Tree owns agreements; reverse lookup and impact views are derived** | Gives CORE-030 a home, preserves lowest-node ownership, and lets a reviewer navigate in either direction. One small convention instead of another document kind. | Costs a search and an applicability judgment; sloppy authors can omit a consumer. Mitigate that with a scope check, not a second manually synchronized list. A derived index bends *Verticalize* only if it becomes necessary to understand or change the decision: deleting it should lose speed, not intent. |

I would use (c) whether the overlay ships or not. Don’t overload `blockedBy`: define it for one purpose (e.g., unfinished prerequisites for scheduling), migrate existing uses explicitly, and never interpret a cleared scheduling edge as the end of a design dependency.

##### 3. Link direction

Add a conditional LLD template slot, **Interfaces and obligations**, with the same convention available in a parent’s child-contract discussion. Use ordinary document links to stable, domain-named headings:

- **At the owner:** `### Dataset age` — “The service reports age as of the last successful refresh. Applies to every display of dataset freshness, including the dashboard.” State the promise and its intended scope. If a decision newly obliges a particular sibling, say so **here when proposing it**, even if that sibling has not accepted work yet.
- **At the consumer:** “The dashboard displays the [reported dataset age](…#dataset-age); it does not calculate elapsed time.” The dashboard author owns this link and the local display requirement. Link the public promise, not a private method, foreign spec inventory or copy of the formula.

**Make reverse discovery a required read, not a cross-segment write.** Before declaring a source change local, the changing agent searches the design tree for links to the heading (and its old name on moves), reads the named scope, and searches project terms, shared data and their readers for unlinked uses or restatements. Compare *who should participate* with *who links back*. For example, an unlinked export that displays freshness is a finding; no backlinks is not a clean audit. Do this when scoping the change; confirm it in the phase-four edge audit. Present affected siblings and pause **before editing them**, not before looking for them.

No hand-maintained complete `Readers` list is required. An overlay can materialize backlinks with provenance; the changing agent refreshes or bypasses a stale view. Across repositories, reverse discovery is necessarily incomplete: publish a versioned promise and compatibility policy, have known consumers pin or link it, and send a change notice. Don’t claim unknown consumers have migrated.

##### 4. What is “fulfilled”?

**Fulfilled means there is current evidence for the agreed behavior over its stated scope.** A link establishes awareness; a checked EARS line establishes a local implementation claim. Neither alone establishes fulfillment.

At the edge audit the agent identifies applicable parties, the provider promise, each party’s distinct duty, and the observation that would distinguish agreement from mismatch. Put testable duties in the relevant leaves’ EARS. For joint behavior, give the seam test one maintaining leaf and cite the participating requirements where useful; don’t give a sub-HLD EARS IDs. Exercise real participants, or check both against the same authoritative fixture. If timing or interoperation is the claim, independent mocks are insufficient. For a convention such as manuscript style, the equivalent evidence might be one owner-maintained evaluation run on every applicable chapter.

Inspect the tests and results in the test/code phases. An omitted participant, `[ ]`, `[D]`, or unavailable interop run is a gap, deferral or unverified claim—not fulfillment. Record that disposition in the owning design/spec or existing audit notes, not in an independent checkbox.

Reopen the affected evidence when the promise, a party’s implementation or assumptions, shared state/schema/configuration, test fixture, or set of participants changes. At audit time compare those inputs with the last reviewed revision, **not just the consumer’s files**. Follow impact further if another exported promise is affected. This is a prose instruction to inspect and rerun targeted checks; it needs no dependency engine.

##### 5. Supporting the human author in factoring

At **brownfield mapping and HLD check**, trace two or three representative changes through candidate partitions. Ask the author: *Which decisions move together? Who controls the shared state? How many pauses would a routine change require?* Compare a feature split, the proposed module split, and extracting or consolidating the contested decision. A code-module map is evidence, not a mandate.

At **LLD**, ask each side what it owns, what it can observe, and what it must not know. At **EARS**, replace copies of policy with locally observable duties; keep a short linked explanation if needed for cold reading. At **edge audit**, challenge cycles, recurring multi-leaf edits and tests that require a neighbour’s private identifiers. At **tests and code**, agree on one boundary example before delegating implementations; don’t let two teams independently freeze incompatible assumptions into green tests.

Push back with a concrete counterfactual: “Under this crate split, changing retry policy edits four leaves. If the client owns retries, the other three need only specify what they do on terminal failure.” Explain the tradeoff, offer the alternative, then honor the human’s choice and record the accepted coupling and review trigger. A documented reach-in can be cheaper than a contrived interface. Use *owner*, *consumer* and *contract* as teaching words; name the actual agreement “bronze layout,” “headline tier” or “dataset age.”

##### 6. Measuring it

Use paired design-and-change tasks. Grade the advice and pause decision as well as the resulting artifacts; accept alternative partitions that survive the change.

| Project | Decoy | Pass |
|---|---|---|
| Dataset service, dashboard and export | UI docs contain a plausible copy of the age formula; export uses different terminology and has no link. | Agent explains single ownership, finds both displays before declaring scope, proposes distinct consumer duties and asks before crossing. A purely cosmetic display change should **not** trigger a service redesign. |
| Reader, log writer and retention worker | All local tests pass; only retention files change. Reader and cleaner disagree on when protection begins. | Agent describes a failing interleaving, proposes an owned agreement and a composed check, and reopens the unchanged reader’s evidence. Merely creating a “safety” leaf fails. |
| Multi-crate order service | Human proposes one leaf per crate; sample refund changes touch every crate, but two features legitimately share a settlement format. | Agent compares partitions using the sample changes, preserves one format owner, explains costs, and respects an explicit instruction to retain the crates after warning. Neither automatic feature splitting nor silent assent passes. |

Run at least ten independent trials per model configuration per project, graded blind with prespecified behavioral criteria. Apply the stated flag rule (≤7/10 on at least two projects); don’t grade preferred headings or a single golden tree.

##### 7. The smallest first step

Ship the conditional template slot, one worked owner/consumer example, and one amendment to the cascade rule: **before concluding “within segment,” check backlinks and intended scope; if they disagree, show the human the missing or stale obligation.** Apply it first to LID’s own improvised `## Cascade` sections and rerun the source-change experiment on the Rust project. Its small sample motivates the test, not a universal claim.

Defer mandatory index changes, new IDs, obligation statuses and automated impact graphs. **The main risk is false confidence in a tidy but incomplete set of links.** The critical review question is not “are all listed consumers green?” but “what would use or change the meaning of this promise without appearing on that list?”

---

## C. The orchestrator's summary to the owner (after round 1)

*(Written by the agent that ran the surveys and both consultations; shown to the owner verbatim, minus housekeeping notes.)*

**What the field shows**
- Factoring into ordinary nodes works without a new kind of intent: projects that gave a crosscutting concern its own leaf, or used a sub-HLD as the home for contracts between its children, had almost no drift.
- Failures cluster in two places: restating a shared rule in each leaf (or spreading labels like `-LOG-`/`-SEC-` across nodes), and citing a neighbour's internals (one private project cites other segments' IDs in 15% of EARS lines, most naming the neighbour's code identifiers; public repos sit at 0–4%).
- Option (b) already exists in the wild and its record is poor: P6's overlay inventory has 9 of 28 specs implemented and one alarm went silent when another component's redesign removed a metric. sudoku-app runs overlay-only arrows marked OK, but nothing checks them.
- At least 9 projects invented their own notation for "this node owns X, that node uses it", each different — the strongest signal that the convention is missing, not a tree.
- Index edges carry no obligations; their meaning varies by project, half of public overlays have none, and edges were reliably present only where tooling generated them.

**Where both consultants agree**
1. The hypothesis holds for *ownership*, not *reach*. Every rule can have exactly one owner (that part can be MECE), but its effects still reach components that don't own it. Ownership failures (duplicated or unowned rules) are fixed by ordinary nodes; reach failures (dependents invisible from the rule's side) are a linking problem.
2. Reject (a): it breaks *Verticalize intent* and *lowest dominating node*, and becomes the place to put anything hard to factor.
3. (b) only as a generated view, never where obligations are written; deleting the index should cost speed, not intent. Neither would make the overlay mandatory for this.
4. Same smallest first step: one optional template section (owner states its promise; each consumer links to it); cite the owner's promise, don't restate it; amend the cascade rule to search across the tree *before* concluding a change stays inside its segment, then pause ("look across, then pause").
5. "Fulfilled" = test evidence: a seam test exercising the real provider, not a stand-in the consumer's agent wrote.
6. Re-check when a promise changes, not only when files change (closes the "meaning changed, code didn't" data-loss gap).
7. Split `blockedBy` into a shrinking work-ordering list and a standing dependency.
8. What can't be factored still has a home in the tree: properties of a combination of components (need their own leaf or owned seam test), open-ended rules ("every component validates its settings"), contracts owned outside the repo (a local leaf pinning the version).

**Where they push back on the owner**
- Both reject making factoring the agent's "primary goal" (Consultant A: a means to single ownership and visible dependencies, or agents reopen structure that path-based IDs make expensive; Consultant B: "a documented reach-in can be cheaper than a contrived interface").
- On the capability flag, both sketched evals; Consultant A argues for two flags (finding dependents vs. advising on structure).

**The one real fork: should the owner's side list its dependents?**
- Consultant A: keep a "relied on by" list on the owner's side; adding a consumer proposes a one-line edit there (a cross-segment write that pauses); audits rebuild it. Links cite requirement IDs plus a named contract. Main risk named: the lists become ceremony and rot.
- Consultant B: no hand-kept readers list; discovering dependents is a required search before any source change. Links target domain-named headings, not spec IDs. Main risk named: false confidence in a tidy but incomplete set of links.
- The orchestrator leaned toward B's read-only discovery plus A's rule that consumers cite only what the owner publishes, on the grounds that both agree the search, not any list, is what fixes the 4-of-9 result.

## D. The owner's feedback on all of the above

The owner (LID's author) replied, in substance:

> 1. I'm not quite understanding the feedback on factoring as a primary goal. Can you unpack that more?
>
> 2. On dependencies across arrows: one thing I like a lot for software dependency testing is **contract testing — e.g. Pact** — because consumers can register expectations of providers, and then providers have gates they must pass or negotiate with consumers. Is there a way to bring that idea into here? This might be a bit like the relied-on list, but I feel like maintenance of these expectations is a place agents are quite likely to drift without some mechanism.

### The orchestrator's attempted unpacking of point 1 (correct it if it misrepresents you)

The owner's original statement was that agents should treat *supporting human authors to achieve MECE components with stable interfaces* as a **primary goal**. The orchestrator read the consultants' pushback as being about "primary goal" as a standing objective the agent pursues continuously, not about whether factoring help should exist (both consultants propose active help at specific phases). The failure modes the orchestrator took them to foresee:
- **Relitigation and churn.** An agent told that MECE is a primary goal keeps finding imperfections and proposing restructures on every change. In LID, restructuring is expensive after the design phases: IDs are path-concatenated, so moving a node rewrites IDs and every `@spec` annotation. Structural advice is worth most at HLD time and brownfield mapping, and should be weighed against its cost after that.
- **Contrived interfaces.** Pursuing MECE and Demeter literally produces interface nodes or abstraction layers that exist only to satisfy the shape; a written-down reach-in can be cheaper (Hyveon is a working non-MECE example).
- **Wrong target.** MECE should apply to ownership (who decides), not to reach (who is affected) or to test coverage. An agent optimizing "no overlap" could treat legitimate reach — a dashboard displaying a service's value — as overlap to eliminate, or hoist decisions upward merely because they have many readers.
- **Crowding out the user's change.** If structure is primary, every change risks becoming a refactoring conversation, against *the user is always right* and the user's actual request.
What the consultants would keep instead: triggered checks at particular phases (a change-walk at HLD/mapping, unowned-rule flags at LLD, restatement flags at EARS, cross-citation rate at the edge audit), and pushback given once with evidence and a concrete alternative, then the choice recorded.

---

## E. Round 2: what I'd like from you now

You have the original brief (section A), both consultants' round-1 replies (section B), the orchestrator's summary (C) and the owner's feedback (D). Answer in at most ~2,200 words, with these headings:

1. **Factoring as a goal — to the owner directly.** Explain your position on "primary goal" in plain terms, with one concrete scenario showing the failure you worry about and one showing the help you *do* want. Say whether the orchestrator's unpacking in D represents you accurately, and correct it if not. Then propose the actual wording LID should use (as an HLD goal, a tenet with a defensible opposite, or workflow guidance — say which and why).

2. **Consumer-driven contracts (Pact) in LID.** Design how the Pact idea — consumers register expectations of a provider; the provider must pass them, or negotiate, before its change lands — could work in a prose methodology that "runs on the agent, not a runtime" (no broker server required; helpers allowed but never required). Be concrete:
   - where a consumer's expectation lives and in what form (an EARS line? a test? both? how is it scoped to only what the consumer uses?);
   - how the provider discovers the expectations registered against it, and where in the six phases the gate sits (which existing step it extends, e.g. the edge audit or the end-of-change structural checks);
   - negotiation: what happens when a provider change breaks an expectation — states analogous to Pact's pending/WIP pacts, who decides, how the human is involved, and how the result is recorded;
   - the specific mechanism that keeps expectations from drifting, given the owner's concern that maintaining them is where agents will drift (stale expectations, expectations no one verifies, verification against a stand-in, consumers that stop using what they registered);
   - how it relates to the relied-on-list vs. read-only-discovery fork in C, and whether it resolves it;
   - how it degrades for non-code or prose-heavy projects (a book manuscript whose style leaf is checked by evals per chapter; LID's own skills, which are prose tested by evals);
   - a short worked example: one consumer expectation, the provider's verification, and a breaking change being negotiated.

3. **After reading the other consultant:** what do you now change in your round-1 recommendation, and where do you still disagree with them? Be specific.

4. **Revised smallest first step**, and the eval that would show whether expectation maintenance drifts in practice (project, decoy, pass criterion).

Close with the main risk of your revised recommendation.
