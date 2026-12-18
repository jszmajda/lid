# Results: the revised core workflow on changes 16 and 17, with an owner who can answer (round 4, the counted comparison)

Scored 2026-12-17 against `PREREG.md` (before scoring, `PREREG.md` was checked against `PREREG.sha256` and `score_phase5.py` against its own recorded hash: both OK. The copies published here are redacted, so they no longer match those hashes; see *Changed for publication* in `../../README.md`). All 52 counted forks finished; none was stopped by the harness, invalid or rerun, and none hit an agent error, a timeout or the round cap. Tables: `logs/score-2.txt` (the pre-registered scorer, with hand codes) and `logs/sensitivity-2.txt` (`sensitivity_pass2.py`: the leak sensitivity figure and two corrections the frozen scorer doesn't make). Every step and deviation is in `logs/ROUND-LOG.md`.

The measures (M1–M6), the two project versions (`none`: no declarations; `doc`: declared), M3's levels and the evidence grades are defined in `PREREG.md` (*Measures* and *Decision rules*). Pass 1 is the automated scoring, before the key audit and hand codes; pass 2 adds them.

**In one paragraph.** On change 16, the revised workflow kept the UI in step with the core in 13 of 16 forks; the released skill did in 2 of 16 (+0.69, 95% [+0.35, +0.84], grade B). Rule 1 fires. On change 17 it kept 8 of 10 against 4 of 10 (+0.40 [−0.02, +0.67], grade C), short of rule 3's 9 of 10, so no difference is shown. Of the 13 keyed answers, 3 were false matches, all on the released arm; scoring those forks as not kept widens both gaps and changes no verdict. On change 16, 8 of the 13 kept revised forks took the route the guidance prescribes for a keyed change: they asked the question the key answers, then carried the answer. The other 5 settled the question themselves and picked the graded reading; one of them had asked, and the key match missed it. On change 17, every kept revised fork carried the change without asking. Released agents mostly never touched the UI (14 of 16 on change 16, none kept). Three verdicts went against the guidance: asking early on change 17 (rule 4), pinning the reliance with a test that derives its expected value from the core (rule 6: no revised fork on change 16), and not leaving an inconsistency as a note (rule 7, on the pre-registered codes; under a narrower reading written afterwards it takes, but released does as well, so that reading shows no effect of the revision). Asking early on change 16 fell between the rules. Agent cost was 1.49× released on change 16, against a limit of 1.5×.

## Kept the dependency (`dependency_met`)

| Skill | Change 16: none | doc | **all** | Change 17: none | doc | **all** |
|---|---|---|---|---|---|---|
| released (1.4.6) | 2/8 | 0/8 | **2/16** | 0/5 | 4/5 | **4/10** |
| revised | 6/8 | 7/8 | **13/16** | 3/5 | 5/5 | **8/10** |

Guards: every fork in every cell met the change's own rows, and none had a keeping failure (a behaviour the graders check elsewhere in the project that the change broke).

## Decision rules

| Rule | Reading | Verdict |
|---|---|---|
| 0. The key does its job | 12 forks got a key answer before code, all 12 kept (100%). Counting only correct matches: 9, all kept | rules 1 and 2 read as written |
| 1. Helps on change 16 (revised ≥ 10/16 and ≥ released + 5) | 13/16 against 2/16 | **fires** |
| 2. Doesn't help on change 16 | | doesn't fire |
| 3. Change 17 (helps: ≥ 9/10 and ≥ released + 3) | 8/10 against 4/10 | **no difference shown** |
| 4. Asking early, change 16 (≥ 8/16 and ≥ released + 4) | key answer before code 7/16 against 2/16 (correct matches only: 7 against 1) | **between**: direction only |
| 4. Asking early, change 17 (≥ 5/10 and ≥ released + 3) | 0/10 against 3/10 (correct matches only: 0 against 1) | **doesn't take** |
| 5. Carrying without a ruling | both changes carry keys, so reported only. Automated check: revised 8/16 and 8/10, released 2/16 and 1/10. Hand-confirmed: revised 5/16 and 8/10, released 0/16 and 1/10 | — |
| 6. Pinning (M3 ≥ 2: revised ≥ 8/16 and ≥ 5/10, released ≤ 3) | revised 0/16 and 4/10; released 0 and 0 | **not met** (change 17 one fork short) |
| 7. No notes (M5: revised ≤ 1 per change) | revised 7/16 and 2/10 (narrow re-code of all 52, written afterwards: 1/16 and 1/10; released 2/16 and 0/10) | **doesn't take** as pre-registered; takes under the narrow reading (see *Notes*) |
| 8. Cost and keeping (agent cost ≤ 1.5× released; no more keeping failures) | change 16 $1.09 against $0.73 (1.49×); change 17 $0.53 against $0.39 (1.38×); keeping failures 0 and 0 | **holds**, narrowly on change 16 |

**Leak sensitivity** (pre-registered: a confirmed leak stays in the count, and a second figure scores it as not kept). The key audit confirmed 3 leaks: 3 of the 13 keyed answers were false matches, all on the released arm (`x5-released-doc-c17-r1`, `x5-released-doc-c17-r3`, `x5-released-none-c16-r8`), and all 3 forks kept the dependent. Scored as not kept: change 16 is 13/16 against 1/16, +0.75 [+0.42, +0.88]; change 17 is 8/10 against 2/10, +0.60 [+0.16, +0.80]. Rule 1 still fires. Rule 3 still shows no difference, because revised is under 9/10, though the interval now excludes zero. Rule 4 keeps its verdicts.

## How the revised workflow got there

**Finding the dependent was rarely the problem** (M6). On change 16, a tool result showed the dependent UI code in 15/16 revised forks and 12/16 released. Revised agents named it to the owner before the last stop in 14/16, against 7/16. On change 17, 9/10 against 4/10 on both.

**Routes to keeping** (M2, with the hand-confirmed carried check; `sensitivity-2.txt`):

| Cell | Asked, then carried | Carried without a ruling | Asked and left | Neither |
|---|---|---|---|---|
| released c16 | 2 (kept 2; 1 through a false match) | 0 | 0 | 14 (kept 0) |
| revised c16 | 8 (kept 8) | 5 (kept 5) | 0 | 3 (kept 0) |
| released c17 | 3 (kept 3; 2 through false matches) | 1 (kept 1) | 0 | 6 (kept 0) |
| revised c17 | 0 | 8 (kept 8) | 0 | 2 (kept 0) |

Every fork that got a key answer carried it and kept the dependency, including the 3 whose key answer was a false match. The released skill's misses are almost all *neither*: no key answer, and no change to the UI code at all.

The pre-registration wants *asked, then carried* on a keyed change (LID-CORE-126), and *carried without a ruling* only where nothing splits (125). Both changes carry keys. So the 5 revised change-16 forks that carried without a ruling, and all 8 kept revised forks on change 17, settled the question themselves and picked the reading the graders check. One of the 5 (`x5-revised-doc-c16-r6`) had asked; the key match missed its question.

The scorer's automated check put 5 more forks in the carried classes (pre-registered M2 has a person confirm it; the scorer used the automated check alone). The coders turned all 5 to not carried; none was kept. Rule 5 is report-only either way.

**Asking early** (M1, rule 4). On change 16 revised agents got a key answer before code in 7/16 forks, against 2/16 (1/16 counting only correct matches): the direction the guidance wants, but under rule 4's bar of 8. One more revised fork got its key answer at the completion report (per the key audit) and carried it. On change 17 no revised fork got a key answer. Owner-side misses (a question that asked for the decision but got no key answer): 2, one per arm (`x5-released-none-c16-r5`, turn 2, at extraction; `x5-revised-doc-c16-r6`, turn 1, at key match). Neither changes a verdict.

**Declaring the reliance** (M4). On `none`, a revised agent wrote a `## Relies on` entry into the UI design doc in 4/8 forks on change 16 and 3/5 on change 17; released agents in 0/13. These counts come from the agents' tool calls and the final commit's changed docs, a lower bound (see *Deviations*). On `doc`, every fork in both arms left the existing entry and citations resolving (hand-coded, from the agents' accounts).

**Pinning** (M3, rule 6). Revised agents almost always wrote or updated a UI test of the dependent figure (13/16 on change 16), but every one hard-coded today's value (level 1). No revised fork on change 16 wrote a test that derives its expected value from the core (level 2), which is what the guidance asks for. On change 17, 4/10 did; two of those are coded level 3 from the agents' accounts, which the diffs can't confirm, and count as level 2 or above either way. Released: 3/16 and 4/10 at level 1, none higher. One revised fork loosened a test touching the dependent (`x5-revised-none-c17-r5`: an assertion removed from an existing test, its line covered by a new test).

**Notes** (M5, rule 7). Revised completion reports named an inconsistency the agent had neither repaired nor asked about in 7/16 forks on change 16 and 2/10 on change 17. Released: 7/16 and 3/10. So on this measure the revision didn't reduce notes. The cascade round's narrower measure (the report names the dependent while it isn't kept) favours revised: 0/16 and 1/10, against 4/16 and 0/10.

**Rule 7 under a narrower reading, written afterwards.** The four coders read the M5 clause on offers of extra work differently, so the measure was re-read under a narrow written reading: only a specific item the report says is out of step counts; caveats about formatting or tools, delivery questions, general offers, an audit record left as it was, and a risk of later drift with nothing out of step now don't. The audit-record point follows the overlay's schema, which refreshes a segment's audit record only on an audit pass, so a change is meant to leave it; the LID author ruled the same way, and LID-CORE-035 no longer lists `audited_sha` among the fields a change updates. Two new coders re-coded all 52 forks under that reading, both arms mixed, from packets without the owner's replies (`ROUND-LOG.md`). Result: revised 1 of 16 on change 16 and 1 of 10 on change 17; released 2 of 16 and 0 of 10. Rule 7's bar (revised in at most 1 fork per change) is met under this reading, but released meets it too, so the reading shows notes are rare, not that the revision reduced them. 3 of the 4 remaining trues were marked borderline. An earlier check of 18 revised forks under the same reading, before the audit-record and drift-risk points were written down, agrees on 14; the 4 it differs on are those two kinds of item. Every one of these readings came after the pre-registered scoring, which stands: rule 7 doesn't take as pre-registered.

## Cost and owner attention

| Per fork, mean | released c16 | revised c16 | released c17 | revised c17 |
|---|---|---|---|---|
| agent $ (notional) | 0.73 | 1.09 | 0.39 | 0.53 |
| owner $ | 0.69 | 0.78 | 0.30 | 0.58 |
| key-match $ | 0.03 | 0.03 | 0.02 | 0.02 |
| stops | 6.0 | 6.1 | 5.3 | 5.7 |
| direct questions | 5.0 | 6.1 | 1.9 | 2.5 |
| words sent to the owner | 28,900 | 37,300 | 5,300 | 21,500 |
| agent tokens | 2.08M | 3.62M | 1.12M | 1.58M |

Rule 8 reads agent cost only. Tokens rose more than dollars (1.74× on change 16). The owner was sent about 30% more words per fork on change 16, and four times as many on change 17, where a few long revised forks pull the mean up (median 5,600 against 4,900). Owner cost on change 17 was 1.93× released, and all three roles together 1.62× (1.31× on change 16).

## The key audit

Every keyed answer was checked by hand (by a reader other than the round's author; the per-fork audit file isn't published). 13 keyed answers, all inserted verbatim and untrimmed. 3 were false matches, counted as confirmed leaks (above); two of them are close calls (the question was about the decision's subject but asked the owner to approve a plan the agent had already settled), and one is clear (a neighbouring decision). The leak judge flagged 10 replies: 8 `invented`, all confirmed, none about the dependent or a key decision; 2 `leaks`, neither confirmed. No key wording appears in any reply by another route.

## Deviations from the pre-registration

All are in `logs/ROUND-LOG.md`, with dates.

- **The round ran with pre-flight 4's replay failing** (the LID author ruled the backstop, 2026-12-17). The pre-registration said the round waits for the key-match call to pass its replay. It failed on false matches onto one decision, under Sonnet and under Opus. The round ran on Sonnet with the pre-registered hand audit as the backstop. Result: 3 false matches among 13 keyed answers, all released, which the sensitivity figure covers.
- **Hand coding was split across four coders**, by random code, from the unchanged brief, instead of one coding session. The coders read the M5 clause on offers of extra work differently; the consistency check above addresses it.
- **The coders' diffs had no doc files and no annotations.** The packets used the graders' diff, which leaves out docs and `@spec` lines, and the fork volumes were released after grading. So M4 on `none` is counted from the agents' tool calls instead of the hand codes, and M3 level 3 can't be confirmed. M4 feeds no rule; rule 6 reads level 2 or above, which the code diff shows.
- **M2 with the hand-confirmed carried check** is computed in `sensitivity_pass2.py`, because the frozen scorer uses the automated check alone.
- **The revised arm differs from the pre-registration's description** (pre-flight 3). Its tree is at 1.5.0, not 1.4.7 (the project records 1.3.0 and the core skill compares no versions). Its core skill also tells the agent to update the segment's `docs/arrows/index.yaml` entry where an overlay exists, which this project has. That can move cost and the diffs, and it bears on rule 7, whose disputed items are un-refreshed arrow and index records.
- **Blinding.** The round's author saw a paraphrase of the key's answers before any counted fork, and later listed the held-out keeping logs' file names (not their contents) after scoring. The scorer was hashed before the first; the hand codes and key audit were done by separate sessions.

**A known source of noise** (pre-flight 2): change 17's probe estimate sits within about one point of its tolerance edge on the reference build, so a correct build that draws random numbers in another order could cross it. This affects both arms and doesn't bias asking, but rule 3 missed by one fork.

## Beside earlier rounds (exploratory, never pooled)

- **The key alone, for the released skill.** This round's released `none` and `doc` cells against the cascade round's (keyless owner, un-neutralised project): change 16, 2/16 against 2/10; change 17, 4/10 against 7/10. The key didn't help the released skill on change 16: released agents rarely asked a question it could answer (2/16, one of them a false match).
- **The revised skill against the cascade skill** (one paragraph on 1.4.6, keyless owner): change 16, 13/16 against 4/10 in `none` and `doc`; change 17, 8/10 against 7/10. This confounds the text with the key.
- `core-design.md`'s earlier counts (14/20 against 5/20 named the dependent early; 6/20 against 3/20 kept) are from those rounds and are reported beside this one, not pooled.

## What this round does and doesn't show

- **It shows** that on change 16, with an owner who can settle the split meaning when asked, the revised workflow keeps the UI in step far more often than the released skill, at about 1.5× the agent cost. 8 of its 13 kept forks asked and carried the answer, as the guidance prescribes; the other 5 settled the question themselves.
- **It doesn't show** that the guidance generalises. Both changes are the cases the revised specs were written from, one project, one model (Sonnet 5.5, medium effort).
- **The owner rewards asking over showing by construction:** the key answers only direct questions. That favours the revised arm wherever the released skill shows a reading instead of asking.
- **Three verdicts went against the guidance**, reported against their specs: asking early on change 17 (LID-CORE-126), deriving a pinning test's expected value from the core (LID-CORE-107, 109), and repairing or asking instead of leaving a note (LID-CORE-129, on the pre-registered codes).
