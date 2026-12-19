# Phase 4 triage

## Batch A (core 023–115)

Answered by the approved design, so the spec is narrowed to match (LID-CORE-055):

- **028:** "new obligation" vs "keeping in step". The design's discriminator is "changing what that segment is for rather than keeping it in step"; the spec dropped that phrase. Restore it.
- **095:** "each listed dependent" means the list under 122, which comes from the whole-project search.
- **098:** a decision without its own heading. Point to the heading it sits under, as 119 already says.
- **102:** reliance found on the owner's code. It goes to the user under 127.
- **103 vs 115:** a node bound by an ancestor's rule cites the rule, not the content owner; the design says "their specs cite it". Scope 103 to reliance that doesn't arrive through an ancestor's rule.
- **105:** a decision deleted outright. Repair the pointer to where the decision now lives; when nothing replaces it, bring it to the user. The design says "the reliance may still be real".
- **107/111:** "can reach". Reach is everything except 111's cases. A test double of an external owner counts.
- **108:** a pinning test is annotated with the ID of the relying node's spec whose behaviour it pins.
- **109 vs 112:** the expected value comes from the owner, never a literal (design example: "fires on the failure count the log record carries", not "fires at 5"). 112 applies when the decision changes in a way the relying node doesn't absorb, and updates the node's behaviour along with the test.
- **113 vs 094:** a rule that binds many nodes applies when the project has decided that a class of nodes must follow it; 094 covers a node that relies on a decision by its own design. 113 describes the bound set in the project's words, as the design's example does ("every component that runs a background job").

Genuine, for the LID author:

- **F1. Pre-existing breakage** (023, 033, 105, 110). Before the change starts, there may already be failing tests, a dangling `## Relies on` entry, or a dependent that already disagrees with its owner. The whole-project test check and the cascade now reach these. Recommendation: take a baseline at the start of the change. The change must fix whatever it creates or worsens. Pre-existing breakage is surfaced at the stop where it is found, and the user decides whether to fold it into the change. It soft-blocks completion only if folded in.

Left as is:

- **030** (wire format: joint choice or the server's): this is per-case judgment, and the design's test applies.
- **040 vs 113:** they compose rather than conflict. 040 makes a concern with its own decisions a node; 113 places the rule that binds a class.
- **100** (pointer only): the design is explicit.
- **101:** all ancestor intent goes in References.
- **023** soft-block wording: unchanged from before.

## Own findings

- **F2. 117 sequencing.** Spec 117 says "declare and pin at the Phase 4 audit", but tests come in Phase 5. Recommendation: declare in Phase 4 and write the pinning test in Phase 5.
- **F3. 031, HLD-originating cascade.** It still pauses at every segment, even where a segment only relies on the HLD decision. Recommendation: carry the change into segments that only rely on it, and keep the pause where the HLD change is a new stance for that segment. This also needs the core design's *HLD-originating cascade* paragraph and the "change that starts in such a doc" clause in *Listing the dependents* to match.
