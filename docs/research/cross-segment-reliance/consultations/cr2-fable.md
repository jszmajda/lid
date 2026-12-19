**Blocking**

1. **The KDD's placement test contradicts the Glossary and itself.**
   - **Problem:** The Placement rule says substance that would force a sibling to change rises to the shared parent. The KDD repeats this, then lets "a node of its own" own a privacy policy or log format that siblings must conform to. Nothing separates "relies on" from "forced to change": alerting must change if the log format does.
   - **Fix:** State the test in one sentence and amend the Placement rule entry in this phase. Its "cascades a note to the sibling" also implies the owner writes the note, against dependent-side declaration.

2. **The tenet and the KDD disagree on who declares.**
   - **Problem:** The tenet says each relying node points to the owner. The KDD says a rule binding a class of nodes is declared once at the lowest common ancestor and descendants inherit it by reading ancestors.
   - **Fix:** Widen the tenet to "a node that relies on it, or an ancestor declaring for a class of nodes, points to the owner".

3. **"Searching the tree" is ambiguous.**
   - **Problem:** It could mean the design docs only, or also specs, tests and code. This matters because undeclared reliance exists only in code, which is what the bare agent in #135 found.
   - **Fix:** Name the search scope in both the cascade tenet and the KDD.

4. **The read-cold tenet over-forbids.**
   - **Problem:** "Never to context outside it" literally bans citing code, issues or external standards.
   - **Fix:** Say "never to a conversation or other unrecorded context".

5. **The PR description has three defects.**
   - **Placeholder:** "Packaging checks" contains a literal `PACKAGING_LINE`, so the "see below" claim is unsupported. Fill it in or remove it.
   - **Stale title:** Notes for reviewers cites a KDD paragraph "Dependents are found from the change, not from a list". The diff's bullet is "Dependents are found by searching the tree".
   - **Undefined term:** "Overlay" is never tied to "arrow-maintenance index". Use one term.

**Non-blocking wording**

- **"Normal factoring"** is software jargon. Try "an ordinary result of dividing a design into nodes".
- **"Carries most weight"** is idiomatic and ambiguous. Try "is cheapest to act on".
- **"Which the workflow already has the agent do"** hints at history. Drop "already".
- **Title versus body:** the KDD title says "components" and the body says "nodes". Pick one.
- **Mechanics (your Decision 4):** the ancestor-reading sentence and the advice-timing sentence read as workflow mechanics.

**Fine**

- **New tenet:** passes both tests. A project could reasonably choose an owner-kept consumer registry or restated rules, and the tenet is a standing lean, not a trigger. Its first clause overlaps *Intent attaches…*, but the dependent-side lean is distinct.
- **Cascade sentence:** borderline, because it reads as a procedure ("on a change, search"). The PR surfaces this correctly as Decision 2; I would move it to Phase 2 requirements.
- **Rejected-alternatives paragraph:** reads as fresh-author rationale, not rebuttal.
- **Glossary:** no conflict with *Verticalize intent* or the Arrow segment and Arrow boundary entries.
- **Research and phase plan:** follow cold.
