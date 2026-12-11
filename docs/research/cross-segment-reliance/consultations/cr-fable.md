## Findings, most important first

**1. The KDD conflicts with the placement rule.**
- **Problem:** The placement tenet and glossary put a decision at the lowest node whose subtree contains everything it affects. The KDD lets a cross-component rule be owned by "a node of its own" (a log format leaf), whose subtree does not contain the alerting that reads it. "Affects" versus "relies on" is never reconciled, though the glossary's "substance" versus "mere downstream obligation" is clearly the intended bridge.
- **Fix:** State that reliance does not count as "affects" for placement, and tie it to the glossary's wording.

**2. The cascade tenet and glossary still say what the PR says is wrong.**
- **Problem:** The Notes admit "pause across" reads today as "stop at the edge", but the tenet and "Cascade pauses at a boundary" are unchanged. Only the KDD bullet carries "look across, then pause", so the claim that the new tenet sets this up is unsupported; that tenet never mentions searching.
- **Fix:** Amend the cascade tenet now, for example "…pause across, after looking across".

**3. The search bullet is workflow, not principle, and misuses "segment".**
- **Problem:** "When a change alters… the agent looks… the pause then shows…" is a triggered action with reporting mechanics. Decision 3 says the KDD "keeps only the principles". The bullet also says "its segment", but the KDD lets parents own rules and the glossary says intermediate nodes own no segment.
- **Fix:** Reduce it to "Dependents are found by searching the tree, never from an owner-kept list" and move the rest to Phase 2.

**4. "A rule that binds every child" does not cover the KDD's own example.**
- **Problem:** "A rule every background job must follow" binds a scattered class, not all children of one parent. A new job then cannot find the rule "by reading its ancestors".
- **Fix:** Allow the lowest common ancestor to declare the rule with a stated scope ("every child that runs a background job").

**5. The new tenet passes both tests but is not one lean.**
- **What is fine:** Restating for locality and owner-kept registries are both reasonable opposites, and it is a standing lean, not a trigger. It does not contradict the glossary once finding 1 is fixed.
- **Problem:** It bundles three claims. The first repeats the placement tenet. The third ("not, by itself, a reason to restructure") is a rebuttal-shaped negative.
- **Fix:** Use "Dependents point to a decision's owner; they never restate it." and leave restructuring to the KDD.

**6. PR description claims that are unsupported.**
- **`PACKAGING_LINE`:** This is an unfilled placeholder, and "How it's been tested" defers to it. Fill it in or delete it.
- **Cold-read findings "in a comment below":** This is asserted as done but cannot be verified from the PR. Post the comment or reword the claim.
- **"Independently, both rejected…":** Each consultant was given the other's replies. Say "in the first round, independently", or drop the word.
- **"Priority order… set by its position in the list":** The Tenets intro shown says nothing about ordering. Cite where that is stated, or drop it. If it is true, justify ranking the new tenet above the cascade tenet.

**7. Vocabulary drifts.**
- **Problem:** The same relation is called "depends on", "relies on", "reach" and "downstream obligation". "Component", "node" and "segment" are used interchangeably. "Owner" and "reliance" are new terms with no glossary entry, though the placement rule says project-wide terms are defined in the HLD.
- **Fix:** Pick one verb (*relies on*), use "node" throughout, and add glossary entries.

**8. "The overlay" appears without being tied to "the arrow-maintenance index".**
- **Problem:** A cold reader must guess they are the same thing. The KDD also never says why dependent-side pointers are not themselves a second navigation structure under *Verticalize intent*.
- **Fix:** Use one name, and add one sentence saying pointers live inside tree docs, so the tree remains the only axis.

**9. Fresh-author test.**
- **What is fine:** The alternatives paragraph is legitimate, though "were set aside" is mild narration; "LID does not use…" is cleaner. The stale-list rationale is fine.
- **Survey-dependent claim:** "Catalogues kept outside the tree tend to collect few links…" leans on the unseen survey. State it as reasoning or cut it.
- **Rebuttal heading:** "Reach is not a defect" answers a charge only the conversation raised. Recast it positively: "Reliance between nodes is normal factoring."

**10. Plain-English lapses.**
- **"lean on"** is an idiom; use "refer to".
- **"holds"** is used in two senses in one sentence of the read-cold tenet.
- **"a run of changes"** should be "repeated changes".
- **"which it already does"** has a component doing the reading; say "the agent already reads".
- **"Advice on where boundaries go"** does not say whose advice; say "the agent's advice".
- **The read-cold tenet** is now three sentences, which strains "one-line lean".

**11. PR description passages the owner cannot follow cold.**
- **"the capability flag and its evals"** is never introduced.
- **"forks"** is undefined, and "LID kept… in 4 of 9 forks and a bare agent in 7 of 9" needs the plain statement that LID did worse.
- **"9 of 28 specs implemented"** has no stated connection to overlay-tracked obligations, and one project is thin support for "poor record".
- **"what a node provides to others"** (Phase 2) reads like the owner-side list the KDD forbids. Clarify that it lists what is provided, not who consumes it.

**What is fine:** The change table matches the diff, and the "HLD only, no EARS change" scope claim holds. The read-cold edit is consistent with the repository rule. The local-path and workspace notes are clear for the owner.
