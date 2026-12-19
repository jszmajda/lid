---
# A filled-in sample research entry. Copy this folder to site/src/research/<slug>/, where <slug>
# is the report's URL: lowercase letters, digits, and hyphens. The build does not publish it.
#
# title: the report's title, as shown on its card and as its page's h1.
title: "What a study found"
# date: the day the study's results were in (its last run or analysis), YYYY-MM-DD, which can be
# well before the report is published; it orders the index, newest first.
date: 2026-01-15
# revised: the day of its latest revision, later than date. Leave it out until it's revised.
revised: 2026-02-01
# superseded_by: only once a later report replaces this one; that report's slug. Leave it out
# until then. A report that replaces another can't itself name a replacement.
# superseded_by: a-later-study
# summary: one or two sentences in the study's own words, plain text, at most 300 characters.
summary: "One or two sentences on what the study found, with its main caveat."
# tested: what was tested, so every number can be scoped: the LID version, the coding agent and
# its version, and the model and its effort.
tested:
  lid: "1.4.6"
  agent: "Claude Code 2.1.323"
  model: "Claude Sonnet 5.5, medium effort"
# records: a public https URL for the study's notebook, data, and code.
records: "https://github.com/jszmajda/lid"
# depth: how the study measures up to each of the bar's five parts, in this order. For each part,
# meets is yes (it meets that part), no (it falls short), or not recorded (the study's records
# don't say), and says is that part's fact in plain text, at most 40 characters, shown on the
# part's pill. A report is Evidence only when all
# five parts are yes; otherwise it's a Lead.
#   baseline: measured against something else (a bare agent, a released LID, another approach,
#     other models); a fixed target alone is not a baseline.
#   preregistered: its analysis, and the result that would count, written down before any runs.
#   runs: at least 5 runs of each approach in every comparison.
#   projects: at least 3 projects differing in language, domain, or size, the main result
#     pointing the same way on each.
#   held_out: the cases tested aren't the ones the guidance was written from or tuned on.
depth:
  baseline: { meets: yes, says: "Against a bare agent" }
  preregistered: { meets: no, says: "Not pre-registered" }
  runs: { meets: no, says: "3 runs a comparison" }
  projects: { meets: no, says: "1 test project" }
  held_out: { meets: "not recorded", says: "Held out not recorded" }
---

## The question

The report itself, in Markdown. The page's header holds the title, so headings start at h2.
Links are https URLs, anchors within the page, or the bare file names of images in this folder.
