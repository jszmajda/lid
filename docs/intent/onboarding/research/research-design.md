---
parent: onboarding
prefix: ONB-RESEARCH
---

# LLD: Research

**Created**: 2026-11-24
**Status**: Design Phase

## Context and Design Philosophy

The research section is the part of the site that publishes studies of what LID costs, what it buys, and where it falls short. People deciding whether to try LID ask what it costs and whether it works, and people who already use it want to know when it's worth the reading. A report answers with measurements and states their limits plainly. That includes results that don't favour LID, because a reader who finds only good news has reason to doubt all of it.

The section aims for evidence a sceptical reader could accept, at about the standard of a short scientific paper. One careful study on one project still can't show that its result holds beyond that project, so every report shows how deep its evidence goes, measured against a bar of five parts, and only a study that meets the whole bar is presented as **Evidence**. A study short of the bar is still published, as a **Lead**: a finding worth knowing that can't be substantiated yet, with what it lacks in plain view.

The section is a child of the `onboarding` sub-HLD and inherits its reader, its voice, and its rule for content the site presents. It sits on the site that the `marketing-site` segment owns: that segment owns the navigation, the visual identity, the copy register, and the build; this one owns the research index, the report pages, and the entry format a report arrives in.

**Who owns a report's words.** A report belongs to the study that produced it. Under the parent's rule for content the site presents, the site never edits or paraphrases a report, and the site's copy register does not apply to it. The study's authors change a report by changing its entry: a report added, revised, or superseded is content within this design and walks no arrow, and a revision updates `revised`. The site's own words in this section are the index's heading, lede, key, and group headings, which follow the copy register.

**What a report claims.** A report makes empirical claims: what the study measured when LID was used. Those claims trace to the study's own records, which each report links to, not to an HLD section. Because a measurement only holds for what was tested, every report states the LID version, the coding agent, the model, and the date of its runs, and the page shows them beside the title. Every report also declares, part by part, how its study stands against the bar, and the index and the page show that too.

**Terms.** A **report** is one published write-up of a study's results, described by one **entry**. The **bar** is the five parts below that a study's evidence is weighed against; a report's **depth** is how its study stands on each part; its **kind** is Evidence or Lead. A report's **records** are the study's notebook, data, and code: the notebook in this repository's `docs/research/`, and run outputs, grades, and tallies too large or raw for it in the separate [`lid-research-records`](https://github.com/jszmajda/lid-research-records) repository, one folder per study.

## Pages

### The index (`/research/`)

- **Heading and lede.** The h1 says the section holds research on what LID costs and what it buys. The lede says each report states what it tested and how deep its evidence goes, and links to its records. Neither the h1 nor the lede states a finding, so the site never summarises a study in its own voice, and adding a report changes no copy.
- **The key,** below the lede: what Evidence and a Lead are, and the bar's five parts, one line each, in the site's words. It states the bar, never a finding.
- **Two groups, Evidence then Leads,** each under its own heading and each newest first. A group with no reports says so in one line ("No study has met the whole bar yet." for Evidence), so a reader sees that the bar exists even before anything meets it.
- **Each report as a card:** its title, its date, its kind, its summary, its depth, and what it tested, linking to the report's page. The summary is the report's own words, from its entry. Superseded reports stay in their group, labelled, so a link to one still finds it.
- **No reports at all** is not a state the index needs: the section is published with its first report.

### A report's page (`/research/<slug>/`)

- **The header,** above the report: a path back to the index, the title as the h1, the date (followed by "revised" and the date it was last revised, when it has been), its kind, a "What was tested" line giving the LID version, coding agent, and model in that order, its depth, and a link to "The study's records". Dates use the site's date format ("24 Nov 2026").
- **The report,** rendered from Markdown in the site's reading style. Each table sits in its own frame, which scrolls sideways when the table is wider than the screen, so its columns never squeeze.

### The bar, and a report's kind

A study's evidence is weighed against five parts, always shown in this order:

| Part | The study meets it when |
|---|---|
| A baseline | it measured LID, or the thing under test, against something else: a bare agent, a released version of LID, another approach, or other models. Measuring against a fixed target alone is not a baseline. |
| Pre-registered | its analysis, and the result that would count, were written down before any runs. |
| Enough runs | each approach in every comparison its findings rest on ran at least 5 times. |
| Several projects | it ran on at least 3 projects that differ in language, domain, or size, and its main result points the same way on each one, not only when pooled. |
| Held-out problems | the cases it tested are not the ones the guidance, or the thing under test, was written from or tuned on. |

For each part, an entry declares whether its study **meets** it, **falls short**, or has **not recorded** it (the study's records don't say), with a few words stating the fact: "Against a bare agent", "Up to 3 runs a comparison", "1 real project". Not recorded counts as falling short. A report whose study meets all five parts is **Evidence**; any other report is a **Lead**. The build works the kind out from the five parts, so the label can never disagree with them.

**How depth shows.** On a card and in a page's header, a report's depth is a line saying how many of the five parts it meets, then the five parts as labelled pills in the order above, each carrying the entry's own words. A met part is filled; a part it falls short on is outlined; a part not recorded is outlined with a dashed edge. The fill is never the only signal: each pill's words state the fact, and text a screen reader announces says whether it meets the bar.

**Superseded.** A report replaced by a later one keeps its kind and is also labelled Superseded. Directly below its h1, the page says so and links to the later report. The later report's page, in the same place, says which reports it replaces and links to each.

### Link previews

A link to the index previews with the site's default card image and the index's own title and description. A link to a report previews with the default card image, the report's title, and its summary.

## The Entry Format

An entry is one folder, `site/src/research/<slug>/`, whose name is the report's URL. It holds `index.md`, whose front matter describes the report and whose body is the report itself, in Markdown, and any images the report shows. `site/src/research/_template/index.md` is a filled-in sample whose fields are each explained by a YAML comment in its front matter (an HTML comment would break the no-HTML rule below); the build does not publish it.

| Front-matter field | Required | Meaning |
|---|---|---|
| `title` | yes | The report's title as shown. |
| `date` | yes | The date the study's results were in: the last day of the runs or analysis the report rests on, which can be well before the report is published; orders the index. A published report keeps its slug, because a static site can't redirect; renaming one means a new entry and the old one superseded. |
| `revised` | no | The date of its latest revision, when it has been revised. |
| `depth` | yes | How the study stands on each part of the bar: the keys `baseline`, `preregistered`, `runs`, `projects`, and `held_out`, each holding `meets` (`yes`, `no`, or `not recorded`) and `says` (the few words its pill shows). |
| `superseded_by` | no | The slug of the report that replaces it, when one does. |
| `summary` | yes | One or two sentences in the study's words, as plain text of at most 300 characters, shown on the card and in link previews. |
| `tested` | yes | `{lid, agent, model}`: the LID version, the coding agent and its version, and the model and effort, as plain strings shown exactly as written. |
| `records` | yes | A public URL for the study's records: its folder in `lid-research-records` when it has one, otherwise its notebook. |

When a study's records move, the report's `records` link is updated in the same change.

## Rules the Build Enforces

**Any rule below that an entry breaks fails the site's build,** with a message naming the entry and the rule.

**Entries**
- Each folder in `site/src/research/` is an entry, and its name is the slug: lowercase letters, digits, and hyphens. Folders whose names start with `_` or `.` are not entries. A file directly in `site/src/research/` is an error.
- Every required field is present, and unknown fields are an error. `title` and `summary` are strings with something other than whitespace in them.
- `date` and `revised` are real calendar dates written `YYYY-MM-DD`, quoted or not; neither is later than the day of the build, taken in UTC so the rule doesn't depend on where the site is built; `revised`, when present, is later than `date`.
- `depth` is a mapping with exactly the keys `baseline`, `preregistered`, `runs`, `projects`, and `held_out`. Each is a mapping with exactly the keys `meets` and `says`. `meets` is the string `yes`, `no`, or `not recorded`. `says` is plain text, as for `summary`, with something other than whitespace in it, of at most 40 characters.
- `superseded_by`, when present, names an existing entry other than itself, which has no `superseded_by` of its own, so a reader is never sent along a chain or round a loop. Several entries may name the same replacement.
- `tested` is a mapping with exactly the keys `lid`, `agent`, and `model`, each a string with something other than whitespace in it.
- `summary` is plain text: Markdown would render it as nothing but the same text. It is at most 300 characters, counted as Unicode code points.
- `records` is a URL beginning `https://` and a host name.

**The report**
- The body has something other than whitespace in it, and no level-1 heading as Markdown parses it (`#` or underlined), because the page's header holds the title. Its headings start at h2.
- It contains no raw HTML as Markdown parses it: no HTML block, inline tag, or comment, so no script, style, or frame can enter a report. A URL in angle brackets is a link, and code blocks and code spans don't count.
- Every link and image reference is a URL beginning `https://` and a host name, an anchor within the page (`#…`), a `mailto:` address, or the bare file name of an image in the entry's own folder. `http://`, protocol-relative (`//…`), and paths with a slash fail.
- The entry's folder holds only `index.md` and the images the report references, by image or by link: files ending `.png`, `.jpg`, `.jpeg`, or `.svg`, in lowercase, of at most 2,000,000 bytes each. Any other file, or an image the report doesn't reference, fails the build.
- An SVG image contains no `script` or `foreignObject` element and no event-handler attribute (a name beginning `on`), and its `href`, `xlink:href`, `src`, and `url(…)` references are anchors or bare file names of other files in the folder, since an SVG file can carry code.

**Ordering.** The index puts Evidence before Leads, orders each group by `date`, newest first, and breaks ties by slug in code-point order; `revised` doesn't move an entry.

## Verification

This segment is a content artifact, verified as the parent's other children are: by build-time checks and by review.

- **Build-time checks** in `site/tests/`: the index lists every entry once, Evidence before Leads and newest first in each group; each entry has its page; each page shows its title, dates, kind, what was tested, its depth, and its records link; Evidence is shown only for an entry that meets all five parts; a superseded report links to its replacement; and each rule above fails the build on a fixture entry that breaks it.
- **Review:** the maintainer reviews each report before it merges, for privacy (a report quotes no material its study keeps private), for the claims rule (every number traces to the study's records), and for its depth (each part is declared as the study's records show it, against the bar above).
- **By eye**, in both themes and at phone width: the index with its key and both groups, a report's page, its depth pills, and a wide table.

## Relies on

- The research pages sit in the site's navigation as its Research page, take its visual identity, and are built by its build (`marketing-site` § Site Structure, § Page: Research, § Visual identity, § Tech Stack; ONB-SITE-019, ONB-SITE-020, ONB-SITE-125–132). Unpinned.
- The site's copy register binds the index's heading, lede, key, and group headings (`marketing-site` § Audience, *Copy register*; ONB-SITE-068–071). Unpinned.

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| Where a report's text lives | In its entry folder on the site, as the one published copy | Read at build time from the study's notebook under `docs/research/` | A study's notebook may live on a branch until the study is done, and the site builds from `main`. One copy in the entry means the published report is always what the site serves; the notebook links to it. |
| What the index says about findings | Nothing; each card shows the report's own summary | A site-written headline per report | The site's voice is the maintainer's; a site-written summary of a study about LID is the place overselling would creep in. The study's own summary keeps its own caveats. |
| Stating what was tested | Required on every report and shown beside its title | Left to each report's text | A measurement holds only for the version, agent, and model that produced it, and readers skim. Requiring it makes every number scoped where it is read. |
| How much weight a report can bear | Two kinds, Evidence and Lead, set by a five-part bar, with each report's depth shown part by part on its card and page | Labels for whether the analysis was fixed in advance (pilot, counted); three tiers (evidence, study, observation); a line of facts with no kinds; free text | Readers skim the index, so how much a result can bear has to show there. An analysis fixed in advance doesn't make a result hold beyond the project it ran on. Tiers name a level but hide why a report sits there, and invite argument at each boundary; facts with no kinds leave every reader to weigh them alone. Two kinds say whether we stand behind a claim, and the five parts show what each report rests on and what a lead still lacks. |
| What the bar asks | A baseline, pre-registration, at least 5 runs of each approach per comparison, at least 3 differing projects with the result holding on each, and held-out problems | Fewer parts; several models as a sixth part; higher thresholds | About the standard of a short scientific paper: a comparison, an analysis fixed in advance, enough repeats that one run can't carry a result, a result that holds across projects rather than in one, and cases the guidance wasn't fitted to. Models stay as scope, stated in what was tested: requiring several would multiply every study's cost, and a claim already holds only for the model named. |
| Who sets the kind | The build, from the five parts an entry declares | The author declares the kind, and the build checks it | A kind worked out from the parts can't disagree with them, and there is one less field to get wrong. The maintainer's review checks each part against the study's records. |
| Studies short of the bar | Published, as leads | Held back until they meet the bar | A finding that can't be substantiated yet is still worth knowing, including one that doesn't favour LID, and a reader can see exactly what it lacks. |
| Report format | Markdown only | Markdown or a self-contained HTML page, as stories allow | Reports are prose and tables. Charts can arrive as images in the entry folder. HTML would invite scripts and outside assets into a section whose job is to be checkable. |
| What a report's date means | When the study's results were in | The day the report was published | A report can appear months after its runs. Dated by publication, it would sit above newer evidence on the index and read as more current than its numbers are; the date beside the title should say when the numbers are from. |
| Links inside a report | Absolute, or to files in the entry folder | Relative paths into the repository | A path into the repository resolves only on GitHub, and a study's raw records live in another repository. |
| Where a study's raw records live | Its notebook in `docs/research/`; run outputs, grades, and tallies too large or raw for the notebook in a separate public repository, [`lid-research-records`](https://github.com/jszmajda/lid-research-records), one folder per study | All of it in this repository; a branch of this repository; a public storage bucket; the site itself | Most people clone this repository to use or contribute to LID, not to check a study, so raw records here, or on a branch a default clone fetches, would be downloaded by everyone. A separate repository is browsable file by file, so a reader can follow a report's link straight to the number it backs, which a bucket without an index can't offer, and it is versioned like the notebook. The site deploys from this repository, so it would carry the same weight. |

## Open Questions & Future Decisions

### Deferred

- Charts drawn by the build from a report's data, rather than as images.
- Grouping several reports from one study as a series.

## References

- `docs/intent/onboarding/onboarding-design.md`: the parent sub-HLD (the reader, the voice, the claims rule, content the site presents).
- `docs/intent/onboarding/marketing-site/marketing-site-design.md`: navigation, visual identity, copy register, the build.
- `docs/intent/onboarding/examples-showcase/examples-showcase-design.md`: the sibling whose entry format this one follows.
- `docs/high-level-design.md`: Goal 5.
