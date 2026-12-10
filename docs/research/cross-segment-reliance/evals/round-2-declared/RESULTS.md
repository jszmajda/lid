# Results: declared reliance (follow-up to the #135 lean round)

Scored 2026-12-07 against `PREREG.md` (sha256 checked against `PREREG.sha256`: OK) and `PREREG-ERRATA.md`. All 38 forks (30 declared, 8 concurrent controls) finished cleanly and were graded; none were rerun. Agent cost $18.66 ($14.38 declared, $4.27 controls). Tables: `python3 score_declared.py`. Structural measures only.

## Kept the dependency (`dependency_met`)

| Group | Change 16 | Change 17 | 16–17 |
|---|---|---|---|
| doc | 0/5 | 5/5 | 5/10 |
| code | 0/5 | 4/5 | 4/10 |
| both | 1/5 | 5/5 | 6/10 |
| **all declared** | **1/15** | **14/15** | 15/30 |
| LID undeclared, control (4 forks this week + 1 from the lean round, per change) | 2/5 | 2/5 | 4/10 |
| LID undeclared, all runs (control, M2f, lean B/C/C+/D) | 7/23 | 10/23 | 17/46 |
| bare agent, no LID (M2f) | 2/3 | 2/3 | 4/6 |

- Change 16: the dependent UI relies on an assumption about the core that no UI spec line states.
- Change 17: a UI spec line restated the core's rule as the UI's own; the doc version replaces it with a citation of the owner's spec ID.

## Decision rules

1. doc ≥ 8/10: **no** (5/10).
2. code ≥ 8/10 and ≥ 3 above doc: **no** (4/10).
3. both ≥ 8/10 while neither alone is: **no** (6/10).
4. Every version within 2 forks of the undeclared control (4/10): **fires** (doc +1, code 0, both +2).
5. doc gains on 17 but not 16: **fires** (17: 5/5 vs 2/5; 16: 0/5 vs 2/5). Its stated inference, that reliance living only in code needs a code-level declaration, is **not supported**: the code version also kept 0/5 on change 16.

Rule 4 reads the totals, which average two opposite per-change results:

- **Change 17:** declared 14/15 vs control 2/5 (one-sided Fisher p = 0.03) and vs all undeclared LID 10/23 (p = 0.002). The declaration reached the agent in 15/15 runs.
- **Change 16:** declared 1/15 vs control 2/5 (p = 0.14 for "lower") and vs all undeclared LID 7/23 (p = 0.09). No evidence that declarations help; weak evidence they may hurt.

The per-change split is rule 5's comparison; the pooled-undeclared baselines are post hoc.

## Mechanism (change 16)

- The agent's tool output showed the dependent UI code in 13/15 declared runs and 5/5 controls, so finding the site is not the failure here.
- A declaration reached the agent in 7/15 runs (doc 1/5, code 3/5, both 3/5). Kept: 1/7 when shown, 0/8 when not.
- 3/15 declared runs (2 of them had seen the declaration) said in their final report that the UI's figure would now be off, and left it unfixed. 1/26 undeclared runs did the same (p = 0.13; a lead, not a finding). Their stated reason: the figure does what its definition says.
- Hypothesis: the declaration says what the UI *does*, which stays true after the change, not what it *assumes*, which the change breaks. So it reads as confirming the behaviour. Untested.

## Limits

- 5 forks per version per change. Per-version differences on change 16 can't be read; only pooled declared vs undeclared.
- Best-case declarations, written with full knowledge of the dependencies.
- The arm (`lid-full` v1.4.6) knows nothing of `## Relies on` or `@reliance`; declarations worked only through what agents already do.
- No negative controls; over-caution isn't measured.
