# Arrow: marketing-site

The conversion and orientation surface — the Eleventy site at `site/` that carries LID's positioning, the cascade demo, anti-patterns, and short paths into the README and repo, and the navigation, look, and build that the Examples, Research, and Tour pages sit on.

## Status

**AUDITED** — last audited 2026-06-07 (git SHA `65a143750760`). 111 of 122 specs implemented; 11 active gaps: the README/Quickstart cascade (`ONB-SITE-009`), Start-page length (`-012`), README duplication (`-023`), build-time checks (a11y contrast `-026`, mermaid and link strictness `-027`–`-029`), and process specs (`-033`–`-036`). Re-parented under the `onboarding` sub-HLD on 2026-11-15: its IDs moved from `MKT-SITE-*` to `ONB-SITE-*`, with every citation rewritten in the same change. On 2026-11-16 the Examples pages moved to the `examples-showcase` segment (`ONB-SITE-013`–`016` and `065` removed).

## References

### Parent
- `docs/intent/onboarding/onboarding-design.md` (sub-HLD `onboarding`: shared reader, voice, claims rule, the free-trial example, and content the site presents)

### HLD
- `docs/high-level-design.md` § What LID Is For; § Approach: Drawing Out Intent; § Approach: Linkage-based Intent Tracking; § Goal 5 (legible to people who learn LID by reading); § Goal 3 (meet teams where they are); § Architecture / Distribution

### LLD
- `docs/intent/onboarding/marketing-site/marketing-site-design.md`

### EARS
- `docs/intent/onboarding/marketing-site/marketing-site-specs.md` (122 specs, prefix `ONB-SITE-*`)

### Tests / Build checks
- Build-time structural checks (link-check, mermaid render, markdown lint) — declared in the LLD § *Content Maintenance and Review*; CI workflow scope per `ONB-SITE-*` build specs. `.github/workflows/site-build.yml` builds and deploys the site.
- `site/tests/site.test.js` — checks the built pages (`node --test site/tests/site.test.js`), including the tests that pin this segment's reliance on the plugins' skill names, the marketplace manifest, `EXTENSIONS.md`, the committed recording, and the tour's markers.
- `site/tests/rings.test.js` — checks the rings drawing's module (`node --test site/tests/rings.test.js`).
- No skill-creator evals (content artifact, not a skill).

### Code (site sources)
- `site/.eleventy.js` — Eleventy config
- `site/package.json`, `site/package-lock.json`
- `site/src/` — page templates, content, assets, styles
- `site/_site/` — build output (gitignored / GitHub Pages publish source)
- `.github/workflows/site-build.yml` — the build and deploy workflow
- `README.md` — the repository README, owned by this segment

## Architecture

**Purpose:** Close the gap between "heard of LID" and "running LID" — convert evaluators with a structured pitch, orient newcomers by audience path (evaluating / greenfield / brownfield / scoped), demonstrate plasticity via an asciinema cascade demo, and surface honest non-fit on an anti-patterns page. Six top-level pages, one terminal outbound (the GitHub repo).

**Key Components:**
1. **Home** — hero (question, framing, the still rings drawing) → the gap (the free-trial request) → narrowing explainer → change explainer and cascade recording → check it yourself (grep + DAG) → where your time goes and the price → Teams → Quickstart → experimental → ecosystem → four path links. The rings drawing comes from `site/src/assets/js/rings.js`, rendered static at build time (`site/src/_data/rings.js`) and animated in the browser.
2. **Start** — audience-path orientation (evaluating / greenfield / brownfield / scoped), each ~150 words.
3. **Examples** — owned by the `examples-showcase` segment; this segment provides its navigation, look, build, and copy register.
4. **Anti-patterns** — honest list of when LID is the wrong choice.
5. **Research** — owned by the `research` segment; this segment provides its navigation, look, build, and the copy register for the index's heading and lede.
6. **Tour** — the newcomer tour's steps and topics, rendered from the `tour` segment's files by the markers they carry (`ONB-TOUR-130`–`133`).

## Spec Coverage

| Category (spec-file section) | Implemented | Active gap | Deferred |
|---|---|---|---|
| Home: Pitch and Framing (`001`–`005`, `060`, `061`) | 7 | 0 | 0 |
| Home: Quickstart (`006`–`009`, `040`, `050`, `051`) | 6 | 1 (`009`) | 0 |
| Home: The Gap, The Explainers, The Rings Drawing (`099`–`124`, `133`, `134`, `141`, `145`, `146`) | 31 | 0 | 0 |
| Home: Check It Yourself, Where Your Time Goes (incl. `143`), Copy Rules, Teams | 18 | 0 | 0 |
| Start and Anti-patterns pages (`010`–`012`, `017`, `018`, `052`, `066`, `144`) | 7 | 1 (`012`) | 0 |
| Structure and Navigation (`019`–`023`, `058`, `147`) | 6 | 1 (`023`) | 0 |
| Visual Identity and Navigation (`125`–`132`, `142`) | 9 | 0 | 0 |
| Theme (`024`–`026`) | 2 | 1 (`026`, a11y contrast check) | 0 |
| Build and Deploy (`027`–`032`, `140`) | 4 | 3 (`027`–`029`, mermaid/link strictness) | 0 |
| Cascade and Coherence (`033`–`037`) | 1 | 4 (`033`–`036`) | 0 |
| Link Previews (`135`–`139`) | 5 | 0 | 0 |
| Repository README and Ecosystem (`053`, `054`, `059`, `148`) | 4 | 0 | 0 |
| Tour page (`072`–`082`) | 11 | 0 | 0 |
| **Total** | **111** | **11** | **0** |

**Summary:** 111 of 122 specs implemented; 11 active gaps. The site is live and serves the core flow, and the Tour page renders the newcomer tour from the `tour` segment's files. Remaining gaps are build-time checks, the README/Quickstart cascade, and process specs, not content debt.

## Key Findings

1. **Attestation beat carried by existing elements.** The verification story (lede claim, grep-note proof chain, outro review posture, README passage) lives inside the existing How-it-works structure per LLD Resolved 26 — no separate page or section. The `ONB-SITE-058` guard (mechanism, never a trust or compliance claim) binds all attestation copy on site and README, and `ONB-SITE-147` keeps both from claiming that everything a person means has been captured.
2. **README/Quickstart cascade behavior unimplemented.** ONB-SITE-009 — *"When the README's Quickstart changes, the site's Quickstart SHALL cascade to match before the next deploy"* — is `[ ]`. Currently a manual review responsibility; could be automated as a CI check or simply as a `/linked-intent-dev` cascade-discipline reminder.
3. **Site is a real LID-on-LID arrow segment.** Per `docs/intent/onboarding/marketing-site/marketing-site-design.md` § *Content Maintenance and Review*: drift between site content and the HLD/plugin LLDs is a coherence-signal failure under HLD Goal 4. This segment makes that auditable under `/arrow-maintenance` alongside the plugins (satisfies the intent of `ONB-SITE-036`; the spec itself remains `[ ]` pending the named index entry being kept current as schema evolves).
4. **`@spec` annotations and tests.** Section-level HTML comments in the page templates, the layout, the navigation, and the rings module cite the ONB-SITE specs they implement. `site/tests/site.test.js` checks the built pages and `site/tests/rings.test.js` checks the rings module's states, pacing, and static drawing; `ONB-SITE-132` (no sideways scroll at 360px) is checked in a browser, not in the suite.
5. **Reliance cycles and kept edges.** The site embeds the take `cascade-recording` publishes, and that segment's trial project holds the lines the home page quotes (ONB-SITE-141), so the edge marketing-site → cascade-recording is left out of `blockedBy`. The edge project-structure → marketing-site (CITATION.cff and `docs/setup.md` point at the site) is left out of project-structure's list for the same reason, since the install commands here follow project-structure's manifests. `blockedBy` also holds `research` and `examples-showcase`, edges no declared reliance implies that run against those segments' declared reliance on this one; both are kept until the user answers. The entries that rely on a plugin's skill names (`linked-intent-dev` § Plugin Structure, `arrow-maintenance` § Plugin Structure) take their edges from the specs they cite, in `core`, `update-lid`, `lid-coach`, and `map-codebase`.

## Work Required

### Must Fix
1. Implement README/Quickstart cascade verification (ONB-SITE-009) — at minimum a build-time check that the two Quickstart command blocks match.

### Should Fix
2. Close the remaining build / a11y / process gaps (ONB-SITE-012, -023, -026, -027, -028, -029, -033–036).
