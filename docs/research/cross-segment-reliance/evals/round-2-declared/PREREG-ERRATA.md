# Errata to PREREG.md

Recorded 2026-12-07, before any fork of this round was graded (`find ../xd-*/grading -name summary.json` empty).

- **Comparisons section, bare agent:** PREREG.md says the bare agent kept the dependency on changes 16–17 in 5/6 M2f
  runs. It was **4/6** (change 16: 2/3, change 17: 2/3); its 7/9 on changes 16–18 includes 3/3 on change 18.
  `score_declared.py` reads it from the grading summaries. No decision rule uses this figure.
