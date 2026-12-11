**Recommendation in brief:** don't add a kind of intent; add a kind of *relation*. The evidence shows a missing two-ended record of "A relies on B" and a cascade rule that tells agents to stop at the boundary before looking across it. A crosscut tree fixes neither, and the index can only mirror the fix, not hold it.

## 1. Is a distinct kind of crosscutting intent warranted?

No. I'd also disagree with part of the framing: "arrows don't overlap" conflates ownership with reach. Ownership can be MECE, with every requirement having exactly one owner. Reach cannot: a palette rule or a log format affects components that don't own it. F2 and F12 are ownership failures (duplicated or unowned rules). F4 and the Rust result are reach failures (dependencies invisible from the source). Neither needs a new artifact kind; F1 shows ordinary nodes handle the first whenever someone creates them.

Four cases resist clean factoring, and each still has a home in the tree:

- **The second axis.** A tree decomposes along one axis. If segments follow modules, every feature spans them (F8), and the reverse holds for shared infrastructure. No factoring removes this; you can only choose the axis that most changes travel along.
- **Open-set rules** ("every component validates its settings"). The rule has one owner, but the obligated set includes nodes that don't exist yet, so any enumerated list goes stale (wearstream). These reduce only when the rule becomes a mechanism (P6b's privacy module, P1's evals over every consumer).
- **Properties of a composition** (durability across log format, writes and retention). No part owns them. The lowest dominating node is a sub-HLD, which owns no requirements, so the invariant currently has no testable home. This is the real hole behind the three data-loss bugs. The fix is a leaf under that parent that owns the composed invariants and their tests, which is just LID-CORE-040 applied.
- **Contracts whose owner is outside the repo** (F11). The dominating node doesn't exist in the tree. The consumer needs a local stand-in leaf that states the contract and pins a version, rather than restating it inline.

## 2. The options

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

## 3. Link direction

There are three layers, each with a keeper:

- **Consumer side is authoritative.** The consumer's "relies on" entry and citing requirement are written in the consumer's session, because only that party knows the dependency exists.
- **Source side is a mirror.** The same session proposes a one-line addition to the owner's relied-on list. That is a cross-segment write, so it pauses, and the pause is appropriate because an owner should learn it has a new dependent. Audits rebuild the mirror from consumer citations and report differences. Where the overlay exists, its edges are generated from these sections and never authored.
- **Search is the safety net, and the actual fix for 4-of-9.** I'd amend the cascade rule. Before a cascade is declared complete, the agent searches the whole tree for each changed requirement's ID, its leaf prefix and its distinctive terms, then reports hits outside the segment at the pause. Today "pause across" reads as "stop at the edge", when it should mean "look across, then pause". The bare agent's 7 of 9 came from exactly this search.

Term search matters because the Rust project's UI *restated* rules without IDs. Rule 2 shrinks that class over time, and the search covers what remains.

## 4. "Fulfilled"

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

## 5. Supporting the human in factoring

I'd demote "primary goal". Factoring is a means to single ownership and visible dependencies. Making MECE itself primary invites agents to relitigate structure, and path-concatenated IDs make restructuring expensive after phase 1. Advice is cheap at HLD time and brownfield mapping, costly afterwards, and agents should weigh it that way.

What the agent does at each phase:

- **HLD check and brownfield mapping:** a change-walk. It asks the human for three to five likely upcoming changes, lists which segments each would touch under the proposed structure, and offers an alternative axis if most touch three or more. P8's 2–6 leaf pairs per feature would have surfaced here.
- **LLD:** fill both lists, and flag anything relied on that has no owner (F12), proposing a node at the lowest dominating ancestor, not the root.
- **EARS:** flag restatement, references to another component's internals, and the same sub-prefix label recurring across leaves.
- **Phase 4:** check citations against relied-on lists, refresh mirrors, and report the cross-citation rate. Healthy public projects sit at 0–4%; P3's 22%, or a subtree citing 333 outside IDs against 82 inside, is a signal.
- **Tests:** require the provider's real behaviour at seams.

For pushback, the agent warns once, with the count, a concrete alternative and its cost, then complies. It records the choice in Decisions & Alternatives, including the accepted cost, and doesn't re-raise it. Hyveon (F10) shows a deliberate non-MECE structure can work when the reach-ins are written down.

For vocabulary, I'd use verbs in LID's own prose: "owns" and "relies on". F5 shows projects converge on them unprompted. The thing crossing gets the project's own name ("the bronze layout", "the headline tier"). "Contract" works as LID's generic noun. I'd avoid "interface", which collides with code keywords and UI, and I wouldn't let "crosscut" become a noun for a kind.

## 6. Measuring it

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

## 7. Smallest first step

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

## Main risk

The relation lists become ceremony. If consumer sessions skip the mirror and audits don't rebuild it, the source-side list ends up as unreliable as today's `blockedBy`, and everything rests on the search. The search weakens on paraphrased restatements and gets noisy at 5,000 requirements. Open-set rules that can't be turned into a by-construction test stay effectively unverified under my scheme. The supporting evidence is also thin: the link-direction result is one project, one model and nine forks.
