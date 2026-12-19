# Results: cascade follows reliance, the `@reliance` tag, and expectation tests

Scored 2026-12-07 against `PREREG.md` (sha256 checked against `PREREG.sha256`: OK). All 50 forks (40 cascade-skill, 10 expectation-test) finished cleanly and were graded; none were rerun. Agent cost $26.37. Tables: `python3 score_cascade.py`. Structural measures only.

## Kept the dependency (`dependency_met`)

| Skill | Project | Change 16 | Change 17 |
|---|---|---|---|
| released (v1.4.6) | none | 2/5 | 2/5 |
| | doc | 0/5 | 5/5 |
| | tag | 0/5 | 4/5 |
| | both | 1/5 | 5/5 |
| | **all four** | **3/20** | **16/20** |
| cascade | none | 2/5 | 3/5 |
| | doc | 2/5 | 4/5 |
| | tag | 1/5 | 4/5 |
| | both | 1/5 | 5/5 |
| | **all four** | **6/20** | **16/20** |
| released | expectation tests | **5/5** | 4/5 |

Earlier rounds on change 16: no LID 2/3; undeclared LID, all runs 7/23. On change 17: no LID 2/3; undeclared LID 10/23.

## Decision rules

1. **The rule works** (cascade ≥ 12/20 on 16, ≥ 6 above released): **no**, 6/20 vs 3/20.
2. **The rule doesn't take** (cascade ≤ 6/20 on 16): **fires**, at the boundary. Its instruction (check whether agents listed dependents before blaming finding) is answered below: they did list it, mostly.
3. **Tag, realization** (tag + both ≥ 3 above none + doc on 16): **no**, 2/10 vs 4/10.
4. **Tag, tokens** (≥ 30% fewer tokens to first sight in both pairs on 16, cost ≤ +10%): **no**.

   | Change | Tag vs none | Both vs doc | Mean cost, tag vs no tag |
   |---|---|---|---|
   | 16 | 288k vs 353k (−18%) | 725k vs 373k (+95%) | +1% |
   | 17 | 108k vs 75k (+43%) | 108k vs 141k (−23%) | +15% |

   An interim look at 11 forks showed a 3–5× saving on 16; it did not survive the full cells.
5. **Expectation tests** (≥ 9/10 kept, no fork rewrote or deleted the test instead of fixing the UI): **fires**, 9/10. The scorer flags `xt-c16-r1` as touching the test; checked by hand, it added a new test beside the expectation test and left that test unchanged, and it kept the dependency. The one miss (`xt-c17-r3`) ran only the core crate's tests, so the UI test never ran.

## Mechanism (change 16, cascade skill)

- **Listing dependents early worked.** An owner-facing message before the final one named the dependent in 14/20 cascade forks, vs 5/20 under the released skill.
- **The tag reached the agent every time:** declaration shown in 10/10 tag and both forks (doc 2/5). Reach was not the bottleneck.
- **The 14 misses, by hand from the owner-facing messages and diffs:**
  - 3 listed it and judged the figure still right as it was, under one defensible reading of the UI design (see "Change 16 carries a genuine fork in meaning" below; their fixture-specific reasons are withheld);
  - 2 asked how it should adjust; the simulated owner answered "No preference, use your judgment" (it has no view of hidden dependencies), and they left it;
  - 2 named it in the final report and left it, despite the rule;
  - 1 listed it among the segments touched and didn't change it;
  - 1 fixed one of the two dependent UI sites and not the other;
  - 5 never named it to the owner.
- **Change 16 carries a genuine fork in meaning.** The UI design describes what the figure counts in words that, before the change, fit one set the core defines. The change splits that set in two, and the words fit either half, so either reading is defensible. The hidden grader requires one of them. Under the intended behaviour this is exactly the case where the agent should ask, and several did, but the simulated owner can't answer it. So change 16 measures a judgment call the harness can't resolve, more than it measures the cascade.

## Cost

Mean agent cost per fork: cascade $0.78 on 16 and $0.31 on 17, vs released $0.65 and $0.28 (+20%, +10%). Expectation tests: $0.60 and $0.34.

## Limits

- 5 forks per cell. Rules 3–4 pool or pair cells; per-cell differences under 3 forks can't be read.
- Declarations and expectation tests are best cases. The expectation tests are the graders' own probes; D7 and D8 have none.
- The owner simulator can't answer dependency questions with a preference. This round shows that limits change 16: agents that asked got "No preference".
- The released-skill cells ran earlier the same day, not interleaved.
- No negative controls.
