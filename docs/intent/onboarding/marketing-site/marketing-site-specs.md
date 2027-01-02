# Marketing Site Specs

**LLD**: docs/intent/onboarding/marketing-site/marketing-site-design.md
**Implementing artifacts**:
- site/src/**
- site/_site/** (build output)
- .github/workflows/site-build.yml
- README.md (the segment owns README content; see "Repository README")
- site/tests/site.test.js (checks the built pages)
- site/tests/rings.test.js (checks the rings drawing's module)

Status markers: `[x]` implemented · `[ ]` active gap · `[D]` deferred

---

## Home: Pitch and Framing

- `[x]` **ONB-SITE-001**: When a user loads the home page, the site SHALL present as its h1 the intent-gap question addressed personally to the reader: "How do you know your agent built what you meant?" The site h1 and the repository README's opening pitch are independently owned surfaces; only the Quickstart commands are synchronized between them (ONB-SITE-008).
- `[x]` **ONB-SITE-002**: When a user loads the home page, the site SHALL answer the h1 in at most two short paragraphs of connected sentences, with no list of fragments under the h1. The answer SHALL NOT display a literal spec ID (real IDs first appear in the narrowing explainer, where its requirements card explains them), and SHALL name the agent generically rather than as a specific tool.
- `[x]` **ONB-SITE-003**: When a user loads the home page, the site SHALL embed an asciinema recording of Claude Code, with LID installed, making the change explainer's change, "End trials at midnight in each user's own time zone.", in the `cascade-recording` segment's trial project.
- `[x]` **ONB-SITE-004**: When a user loads the home page, the hero SHALL present exactly two calls-to-action: a primary Install action that anchor-links to the Quickstart (ONB-SITE-040) and a secondary "Read the source" link to the GitHub repository. The page SHALL present no additional calls-to-action beyond install-and-use (ONB-SITE-022).
- `[x]` **ONB-SITE-005**: When a user loads the home page, the site SHALL present four audience-path links (evaluating, greenfield, brownfield, scoped), each linking to the corresponding section on the Start page.
- `[x]` **ONB-SITE-060**: The hero's first paragraph SHALL state the intent-gap problem in one sentence: a detail the request leaves unsaid is filled by the agent's best guess, and when the user comes back later, the agent there won't remember why. The second paragraph SHALL expand the product name at its first mention — "LID (Linked-Intent Development)" — SHALL say that the agent asks about the choices the user would care about and hasn't mentioned, SHALL state the change-once loop with the agent carrying the change down paired to the user's review of each step, SHALL NOT use hands-off verbs (closes, eliminates, rewrites itself) for agent work done under review, and SHALL close with the ceremony-disarm line (much of the design is what the user would type into the chat anyway; LID keeps it where their agent can find it next time). The hero copy SHALL NOT contain methodology acronyms (EARS, HLD, LLD, DAG) or the term "arrow." (The product name "LID" is not a methodology acronym for this purpose.)
- `[x]` **ONB-SITE-061**: On each site page, the first mention of a methodology term SHALL be plain English with the formal name or acronym introduced afterward (e.g., structured one-line requirements with greppable IDs, then EARS), and the term "arrow" SHALL be defined in one clause at its first use on the page. Internal workflow vocabulary (phase names, audit names) SHALL NOT appear on the site. A real spec ID MAY appear before EARS is named — showing the artifact is the show-then-name rule applied to identifiers; the format name still arrives with the trace. Diagram labels inside schematic figures MAY use methodology notation ahead of the prose definition; the one-clause prose definition still governs the term's first use in page prose.

## Home: Quickstart

- `[x]` **ONB-SITE-006**: When a user loads the home page, the site SHALL present a Quickstart section containing copy-pastable install commands with a one-line explanation per command.
- `[x]` **ONB-SITE-007**: The home page SHALL present its primary sections in this order: hero, the gap, the narrowing explainer, the change explainer with the cascade recording, the check-it-yourself section, the section on where the reader's time goes and the price, Teams, Quickstart, the experimental section, the ecosystem section, and the audience-path links.
- `[x]` **ONB-SITE-008**: The Quickstart commands SHALL match the repository README's Quickstart section exactly.
- `[ ]` **ONB-SITE-009**: When the README's Quickstart changes, the site's Quickstart SHALL cascade to match before the next deploy.
- `[x]` **ONB-SITE-040**: The hero SHALL include a primary call-to-action that anchor-links to the Quickstart section on the same page, so an evaluator who has already decided can reach the install commands without scrolling past the structural orientation content.
- `[x]` **ONB-SITE-050**: The Home page SHALL include a section, placed between the Quickstart and the ecosystem section, that surfaces the existence of the `lid-experimental` plugin as an optional, opt-in install — naming the plugin, showing its install command, framing it as not part of the core install path, and linking to the plugin's user-facing README — so an evaluator learns the experimental capabilities exist without those capabilities being promoted into the core four-command Quickstart flow.
- `[x]` **ONB-SITE-051**: The Start page's Evaluating section SHALL include a one-sentence mention of the experimental plugin as an opt-in onboarding consideration, with a link to the experimental skill's source in the repository for evaluators who want to inspect what the experimental layer contains.

## Home: The Gap

- `[x]` **ONB-SITE-099**: When a user loads the home page, the site SHALL present, directly after the hero, a section showing the request "Give new users a 30-day free trial." as a message from the reader to their agent, followed by the decisions it leaves to the agent: when the trial starts, what happens when it ends, whether someone can start a second trial, and when exactly day 30 ends.
- `[x]` **ONB-SITE-100**: The gap section SHALL name a signup at 11 p.m. on the 1st, in Tokyo, as the case that shows how the day-30 decision was made.

## Home: The Explainers

- `[x]` **ONB-SITE-101**: The narrowing explainer SHALL present six cards in this order: the request; the high-level design's goal line ("New users can try the app free for 30 days before they pay."); the tenet; the low-level design's rule ("The trial ends 720 hours after signup."); the requirements `TRIAL-001`, `TRIAL-002`, and `TRIAL-003`; and a failing-first test that cites `TRIAL-003` in an `@spec` comment.
- `[x]` **ONB-SITE-102**: Each excerpt of a project document in the explainers SHALL appear as a file excerpt labeled with its repository path: `docs/high-level-design.md` for the goal line and the tenet, `docs/intent/trial/trial-design.md` for the low-level design, `docs/intent/trial/trial-specs.md` for the requirements, and `tests/trial.test.ts` for the test.
- `[x]` **ONB-SITE-103**: The reader's requests in the gap section and the explainers SHALL appear as chat messages from the reader to their agent.
- `[x]` **ONB-SITE-104**: The explainers' tenet SHALL read "Customer delight over perfect cost management. When a choice could go either way, we lean toward the customer.", and its card SHALL state that another business could reasonably choose the other side.
- `[x]` **ONB-SITE-105**: Each requirement line shown in the explainers SHALL follow one of the patterns in LID's EARS reference (`plugins/linked-intent-dev/skills/linked-intent-dev/references/ears-syntax.md`).
- `[x]` **ONB-SITE-106**: The change explainer SHALL open by acknowledging that the levels are a lot to write down for one feature and stating that they pay off when the reader changes their mind.
- `[x]` **ONB-SITE-107**: The change explainer SHALL present four cards in this order: the reader's request "End trials at midnight in each user's own time zone."; the check that the high-level design and its tenet still hold; two drafts of the low-level design's new rule; and the search for `TRIAL-003` that finds its test and code.
- `[x]` **ONB-SITE-108**: The change explainer's draft card SHALL show the two drafts as numbered options holding only the draft text — draft 1, the trial ends at midnight on day 30 in the user's time zone; draft 2, the trial ends at the first midnight in the user's time zone after 720 hours — and SHALL give below the options the reason draft 1 is ruled out (the tenet, because a late-night signup would lose most of a day) and the reason draft 2 is approved.
- `[x]` **ONB-SITE-109**: The change explainer's last card SHALL show `TRIAL-003`'s new text and SHALL state that `TRIAL-001` and `TRIAL-002` still hold and only `TRIAL-003` changes.
- `[x]` **ONB-SITE-110**: The cascade recording (ONB-SITE-003) SHALL follow the change explainer's cards, under the heading "Watch Claude Code make the same change", with an introduction saying that the agent's working time is sped up and that each pause for review plays at full speed.
- `[x]` **ONB-SITE-145**: The narrowing explainer's requirements card SHALL say that the agent looks for choices the reader would care about that nothing written settles, SHALL give whether someone can start a second trial as its case, and SHALL say that the agent asks the reader before it writes any tests and that the answer goes in the design.
- `[x]` **ONB-SITE-146**: The change explainer's card that checks the change against the levels above SHALL say that when a request contradicts one of them and the reader may not have meant it to, the agent shows the reader both sides and asks which is right.
- `[x]` **ONB-SITE-134**: The published recording's cast file SHALL be committed at `site/recordings/cascade.cast`, beside the log of the take it came from at `site/recordings/cascade.take.json`. The log SHALL record the asciinema.org address the recording was uploaded to, and the home page's embed SHALL load that recording and open on the poster frame the log names.
- `[x]` **ONB-SITE-141**: The home page SHALL give the narrowing and change explainers' sections the ids `narrowing` and `change` and end each with a `<!-- /section:NAME -->` comment, SHALL mark each quoted file as a `<figure class="file">` whose `<figcaption>` is the file's path and whose `<pre>` holds the quoted lines, and SHALL put the change request in the `<p>` of the change explainer's first `<div class="bubble">`, after its `<span class="who">`.

## Home: The Rings Drawing

- `[x]` **ONB-SITE-111**: The hero SHALL show the rings drawing in its finished state, without labels, as static SVG in the page's HTML.
- `[x]` **ONB-SITE-133**: On screens narrower than 980 CSS pixels, the hero SHALL show the rings drawing beside the h1, at no more than a third of the screen's width.
- `[x]` **ONB-SITE-112**: Each explainer SHALL keep its rings drawing in view while the reader scrolls through that explainer's cards: beside the cards on screens 900 CSS pixels wide or wider, and above them on narrower screens.
- `[x]` **ONB-SITE-113**: While JavaScript runs, each explainer's drawing SHALL show the state of the last card whose top has scrolled past a fixed line on the screen, and before any card has reached that line, the state that precedes the explainer's first card.
- `[x]` **ONB-SITE-114**: Where a card's state is a sequence of steps, the drawing SHALL play the steps once when the card becomes active, and leaving the card SHALL cancel any steps not yet played.
- `[x]` **ONB-SITE-115**: When the user prefers reduced motion, the drawing SHALL show each card's final state directly, without animating between states.
- `[x]` **ONB-SITE-116**: Without JavaScript, every explainer card SHALL be readable in full and each explainer's drawing SHALL show that explainer's finished state as static SVG.
- `[x]` **ONB-SITE-117**: Each rings drawing SHALL carry a text description of what it shows.
- `[x]` **ONB-SITE-118**: The explainers SHALL take no input other than the reader's scrolling and SHALL store nothing.
- `[x]` **ONB-SITE-119**: Every ring in the drawing SHALL have a corner radius of one fifth of its shorter side.
- `[x]` **ONB-SITE-120**: In each explainer, a ring's label SHALL first appear with the card that names its level; of the requirement rings, only `TRIAL-003` SHALL carry a label; and while the change explainer shows the drafts, the low-level design's ring SHALL be labeled with the draft it shows.
- `[x]` **ONB-SITE-121**: While a card puts a level in question, the drawing SHALL show that level's ring and the rings inside it as orange and dashed, SHALL stop fading the programs inside them, and SHALL show the code as hollow with no test target.
- `[x]` **ONB-SITE-122**: The drawing SHALL mark with a check each level that holds after the change, including the low-level design in its approved place, and SHALL mark draft 1 with an orange ✗ while the low-level design's ring shows it.
- `[x]` **ONB-SITE-123**: In the change explainer's last card, the drawing SHALL highlight the `@spec` link before `TRIAL-003`'s ring moves, then move the test target with the ring as a failing test, then land the code in the target as a passing test.
- `[x]` **ONB-SITE-124**: When the narrowing explainer's test holds, the drawing SHALL fade the other programs in the requirements' overlap, leaving the one the test picks.

## Home: Check It Yourself, Where Your Time Goes, and Copy Rules

- `[x]` **ONB-SITE-038**: When a user loads the home page, the check-it-yourself section SHALL present a diagram that depicts a directed acyclic graph from a single high-level design node, through multiple low-level design nodes, EARS-spec nodes, and failing-first test nodes, terminating at code nodes, introduced as every feature's links across a whole codebase.
- `[x]` **ONB-SITE-042**: Every edge in the primary DAG diagram SHALL render with a directional arrowhead at its terminus so cascade directionality is unambiguous.
- `[x]` **ONB-SITE-043**: The primary DAG diagram SHALL include at least one edge rendered in the accent color whose endpoints demonstrate the DAG-not-tree property (one node with more than one outgoing edge to the tier below, or one node with more than one incoming edge from the tier above), and a legend beside the diagram SHALL say what the accent-colored edges show.
- `[x]` **ONB-SITE-044**: The site SHALL NOT name specific peer spec-driven-development systems anywhere in its content. LID's positioning is expressed through its own claim (a graph rooted in intent, traceable across the whole repository), not through comparison to named alternatives.
- `[x]` **ONB-SITE-045**: The check-it-yourself section SHALL show the result of searching a repository for `TRIAL-003`: the requirement line in its specs file, the test that cites it, and the code that cites it in an `@spec` comment, each with its file path.
- `[x]` **ONB-SITE-046**: The section on where the reader's time goes SHALL explicitly state where users spend their time in LID (the HLD and the LLDs) and that downstream artifacts (EARS specs, failing-first tests, code) are primarily agent-generated and reviewed rather than hand-written. The section SHALL also state that application changes and bug fixes both route back to an LLD edit, and that a change that comes across code that has drifted from the design repairs it.
- `[x]` **ONB-SITE-055**: The check-it-yourself section SHALL present a bounded verification claim: it SHALL lead with the concrete cite-chain (code cites spec, test cites spec, spec traces to design) before naming the graph; it SHALL state that checking the links is mechanical (a walk through the graph, suitable for CI), that whether the code does what a requirement says takes the test or somebody reading the two together, and that whether the design says what the user means remains a human judgment; it SHALL say that no search finds what nobody has written down; and it SHALL NOT hedge the mechanical claim with minimizers ("just a walk") that imply the walk certifies semantic correctness.
- `[x]` **ONB-SITE-056**: Beside the search result (ONB-SITE-045), the check-it-yourself section SHALL state the attestation claim: one search on a spec ID returns the spec line, the tests that cite it, and the code that cites it — framed as how a reviewer sets what was asked for beside what was built, not only as how an agent navigates.
- `[x]` **ONB-SITE-057**: The section on where the reader's time goes SHALL state the review posture that follows from locus-of-work: the user reviews intent and agent-proposed deltas, and the downstream linkage is what lets the user, an audit pass, or a fresh agent with no project context verify mechanically that what landed traces to what was written down.
- `[x]` **ONB-SITE-062**: The section on where the reader's time goes SHALL state explicitly that the five levels are not a one-way phase sequence: every level remains editable for the life of the project, and an edit at any level recompiles the levels below it.
- `[x]` **ONB-SITE-063**: The section on where the reader's time goes SHALL name the discipline's costs concretely — answering the agent's questions, and per-change review of design, specs, and tests before code; reading that shifts toward design diffs; additional agent tokens spent maintaining linkage — framed as a trade the reader can evaluate, and SHALL NOT present LID as cost-free.
- `[x]` **ONB-SITE-143**: The section on where the reader's time goes SHALL say in one line that a project simple enough to explain in one file can run in Lite mode, where the reader's time goes into answering the agent's questions instead of reviewing each step.
- `[x]` **ONB-SITE-067**: The gap section SHALL state why the reader's existing checks miss intent drift: green tests cannot catch a misreading on their own, because an agent writes its tests from the same guess as its code.
- `[x]` **ONB-SITE-068**: Persuasive headings — the h2s of the gap, the narrowing explainer, the change explainer, the check-it-yourself section, the section on where the reader's time goes, and Teams, plus the Examples and Anti-patterns page h1s — SHALL each state a claim that traces to a mechanism or artifact shown on the page; the Home h1 is the sanctioned exception, an interrogative naming the intent-gap doubt (ONB-SITE-001). Navigational headings (Quickstart, entry paths, experimental, ecosystem, the Start page) MAY merely orient. Metaphor SHALL NOT lead a persuasive heading.
- `[x]` **ONB-SITE-069**: Site copy SHALL contain exactly one authorial first-person sentence, placed with the price passage on the home page, carrying verifiable receipts — a link to the Examples page, where the author's own projects show their intent trees, and the breadth clause that LID runs on projects beyond the author's own — and the author's name SHALL appear in the site footer. First-person authorial voice SHALL NOT appear anywhere else in the site's own copy; hosted stories, which are their authors' words, are not site copy.
- `[x]` **ONB-SITE-070**: Site copy SHALL name the discipline's cost "the price" wherever the cost is referenced, on every page.
- `[x]` **ONB-SITE-071**: Site copy SHALL contain at most two "X, not Y" antithesis constructions across all pages.

## Home: Teams

- `[x]` **ONB-SITE-064**: The home page SHALL present a Teams section, placed between the section on where the reader's time goes and the Quickstart, carrying these beats: (1) intent review runs through pull requests — design conversations happen on HLD/LLD diffs before implementation, and once aligned intent lands, any team member cascades it; (2) the intent tree doubles as the onboarding surface because its docs are written to be read cold; (3) teammates on different coding agents share the same plain-markdown source of truth; (4) a sub-team adopts inside a larger organization via Scoped mode with an explicit declared boundary; (5) urgent hotfixes ship outside the workflow and are walked back through the design afterward so intent catches up. Each beat SHALL describe properties of the artifacts (files, git, markdown), not governance or tooling capabilities LID does not have.

## Start Page

- `[x]` **ONB-SITE-010**: When a user loads the Start page, the site SHALL present four audience sections matching the home-page path links — evaluating, greenfield, brownfield, scoped.
- `[x]` **ONB-SITE-011**: Each Start-page section SHALL contain a short description, the relevant plugin command(s) a user would run, and a link to the README for depth.
- `[ ]` **ONB-SITE-012**: Start-page section descriptions SHALL be approximately 150 words each; depth beyond that SHALL link to the README rather than expand inline.
- `[x]` **ONB-SITE-066**: The Start page's Evaluating section SHALL mention portfolio-tracker as a clonable example of the full arrow (design through `@spec`-cited tests and the CI coverage gate), with a link to the repository.
- `[x]` **ONB-SITE-052**: The Start page SHALL surface `/lid-coach` — the core `linked-intent-dev` plugin's principle-review skill — within the audience-path narratives (at minimum the Evaluating path), framed as a tool for reviewing an already-running LID project against the methodology's principles, and for asking about what its design might be missing, with a link to the skill's source in the repository. The site SHALL NOT add `/lid-coach` to the Home Quickstart command list or give it its own audience-path section, since it is neither an install step nor an audience path.
- `[x]` **ONB-SITE-144**: The Start page's greenfield section SHALL say that the agent first asks what the project is for, and that for a simple one it may suggest Lite mode, which keeps the whole design in one file and works without stopping for review.

## Anti-patterns Page

- `[x]` **ONB-SITE-017**: When a user loads the Anti-patterns page, the site SHALL present at least three scenarios in which LID is the wrong choice.
- `[x]` **ONB-SITE-018**: Anti-patterns page items SHALL be framed as fit problems ("LID is not for you when...") rather than product deficiencies.

## Structure and Navigation

- `[x]` **ONB-SITE-019**: The site SHALL contain exactly six top-level pages: Home, Start, Examples, Research, Anti-patterns, Tour.
- `[x]` **ONB-SITE-020**: When a user visits any top-level page, the site SHALL provide navigation to the other five top-level pages (Home, Start, Examples, Research, Anti-patterns, and Tour) and to the GitHub repository.
- `[x]` **ONB-SITE-021**: The site SHALL NOT contain forums, comment threads, discussion features, or newsletter signups, and SHALL NOT accept content from outside the repository other than showcased projects merged by pull request.
- `[x]` **ONB-SITE-022**: The site SHALL NOT contain calls-to-action beyond "install and use."
- `[ ]` **ONB-SITE-023**: The site SHALL NOT duplicate content from the README beyond the orientation material needed for an evaluator to decide whether to click through to it.
- `[x]` **ONB-SITE-058**: Anywhere on the onboarding surface (site pages and the repository README), attestation copy SHALL present linkage as the mechanism that makes verification cheap, because it shows where to check; it SHALL NOT claim that agent-written code is trustworthy by virtue of LID, SHALL NOT claim that a citation, or a check that finds nothing, shows that the code does what the design says, and SHALL NOT present traceability as a compliance guarantee.
- `[x]` **ONB-SITE-147**: Anywhere on the onboarding surface (site pages and the repository README), copy SHALL NOT claim that LID captures everything a person means, or that any check shows it has been captured.

## Visual Identity and Navigation

- `[x]` **ONB-SITE-125**: Every page's navigation SHALL show the Nodes wordmark with a slab I, in palette A on its own orange ground, linking to the home page.
- `[x]` **ONB-SITE-126**: The site's favicon SHALL be the flush-cut L icon in palette A.
- `[x]` **ONB-SITE-127**: On every page, the navigation SHALL stay at the top of the screen while the page scrolls and SHALL include an Install link to the home page's Quickstart, styled as the primary button.
- `[x]` **ONB-SITE-128**: On screens narrower than 900 CSS pixels, the navigation SHALL collapse its page links into a button labeled Menu that opens a list of the links, and the button SHALL work without JavaScript.
- `[x]` **ONB-SITE-129**: The primary Install action SHALL render as an orange pill with ink text, and the secondary action beside it as an outlined pill.
- `[x]` **ONB-SITE-130**: The site SHALL set headings and text in Geologica and code, file paths, and drawing labels in Spline Sans Mono.
- `[x]` **ONB-SITE-142**: The site SHALL request from its font service Geologica at weights 400, 700, and every weight its style sheet sets, and Spline Sans Mono at weights 400, 700, and every weight its style sheet sets in a rule that uses Spline Sans Mono.
- `[x]` **ONB-SITE-131**: Every page's footer SHALL show the flush-cut L icon, the author's name, the license, and links to this segment's design doc and specs.
- `[x]` **ONB-SITE-132**: At a screen width of 360 CSS pixels, no page SHALL scroll horizontally.

## Theme

- `[x]` **ONB-SITE-024**: When the user's system exposes a color-scheme preference, the site SHALL render using that preference via the `prefers-color-scheme` media query.
- `[x]` **ONB-SITE-025**: If the user has no system color-scheme preference, the site SHALL default to the dark theme.
- `[ ]` **ONB-SITE-026**: Both the dark and light themes SHALL meet WCAG AA contrast ratios for body text and interactive elements.

## Build and Deploy

- `[ ]` **ONB-SITE-027**: The site build SHALL render all Mermaid code blocks to static SVG at build time rather than loading a Mermaid runtime in the browser.
- `[ ]` **ONB-SITE-028**: The site build SHALL fail if any internal link resolves to a missing page, asset, or anchor.
- `[x]` **ONB-SITE-140**: Every link from the site to this repository's `main` branch (`github.com/jszmajda/lid/blob/main/…` or `…/tree/main/…`) SHALL point to a file or folder that exists in the repository at the commit being built.
- `[ ]` **ONB-SITE-029**: If the site build detects a broken external link, the build SHALL emit a warning but SHALL NOT fail.
- `[x]` **ONB-SITE-030**: The site MAY load typefaces from a no-tracking font service (such as Bunny Fonts) or self-hosted font files. Typefaces from services that log user requests for tracking or analytics purposes SHALL NOT be used.
- `[x]` **ONB-SITE-031**: The site SHALL NOT include analytics, tracking scripts, or cookie-setting code beyond what GitHub Pages emits by default.
- `[x]` **ONB-SITE-032**: When a change to `site/` is merged to the main branch, a GitHub Actions workflow SHALL build the site and deploy it to GitHub Pages.

## Cascade and Coherence

- `[ ]` **ONB-SITE-033**: When the HLD is modified, the site owner SHALL review site content for claim drift before the HLD change is considered complete.
- `[ ]` **ONB-SITE-034**: When a plugin LLD describing user-facing behavior is modified, the site owner SHALL review the affected Start-page path descriptions and the Quickstart commands.
- `[ ]` **ONB-SITE-035**: When skill behavior changes materially, the site owner SHALL re-record the asciinema demo before the next deploy.
- `[ ]` **ONB-SITE-036**: Where the `docs/arrows/` overlay is present in this repository, the site SHALL appear as a named segment in `docs/arrows/index.yaml` with the same schema as plugin segments.
- `[x]` **ONB-SITE-037**: The site SHALL NOT claim capabilities or behaviors that are not present in the current plugin LLDs.

## Link Previews

- `[x]` **ONB-SITE-135**: Every page SHALL carry `og:title`, `og:description`, `og:type`, and `og:site_name` metadata, with `og:site_name` set to "Linked-Intent Development" and the title and description matching the page's own.
- `[x]` **ONB-SITE-136**: Every page SHALL carry a canonical link and an `og:url`, both set to the page's absolute address on `https://linked-intent.dev`.
- `[x]` **ONB-SITE-137**: Every page SHALL carry an `og:image` given as an absolute `https` address, with `og:image:alt`, `og:image:width`, and `og:image:height`, and a `twitter:card` of `summary_large_image`.
- `[x]` **ONB-SITE-138**: When a page names no picture of its own, its `og:image` SHALL be `/assets/social-card.png`, a 1200×630 PNG.
- `[x]` **ONB-SITE-139**: The default card SHALL show the wordmark, the home page's h1 question, the site's address, and the rings drawing, and SHALL be made from a source page in `site/brand/social/`.

## Repository README

- `[x]` **ONB-SITE-059**: The repository README body SHALL state both linkage payoffs — navigation (the arrow walkable in tokens) and attestation (one search sets a requirement beside the tests and code that claim to meet it) — consistent with HLD § Approach: Linkage-based Intent Tracking, without modifying the README's opening pitch (independently owned; see `ONB-SITE-001`).
- `[x]` **ONB-SITE-148**: Before it states the linkage payoffs (ONB-SITE-059), the repository README body SHALL say what LID is for, consistent with HLD § What LID Is For: that what gets built is what the person meant, including what they hadn't thought to say, and that it stays true as the system grows. It SHALL say that the agent draws intent out, keeps it true, and checks what's built against it, and that no check can show that everything the person meant has been written down.
- `[x]` **ONB-SITE-053**: The repository `README.md` SHALL open with a badge row that includes, at minimum, badges for the license, the GitHub star count, Claude Code compatibility, the project website, an open-contributions signal, and a built-with-LID signal; each badge SHALL link to the resource it represents and SHALL trace to a fact already owned in the arrow. The README SHALL NOT carry build-status, test-coverage, package-download, or hand-maintained version badges, since the project has no such surface to report on. Badges SHALL be served as proxied static images so that no third-party tracking request is made on the reader's behalf, consistent with `ONB-SITE-031`.

## Ecosystem (social proof)

- `[x]` **ONB-SITE-054**: The onboarding surface SHALL surface the third-party extension ecosystem as a trust signal — at minimum a curated link from the repository `README.md` to `EXTENSIONS.md` and/or the canonical `linked-intent-development` topic, framed as projects building on LID, optionally enriched with a site element. It SHALL be a single curated maintainer link-out, not user-submitted content or an embedded feed, consistent with `ONB-SITE-021` (not a community hub). The ecosystem's substance is owned by the `extensions` segment; this segment owns only the trust-signal framing.

## Tour page

- `[x]` **ONB-SITE-072**: The Tour page, at `/tour`, SHALL present the newcomer tour's five steps, followed by the tour's topics as sections with a list of their titles at the top of that part of the page.
- `[x]` **ONB-SITE-073**: The site's build SHALL render the Tour page's steps and topics from `tour.md` and `tour-topics.md` in `plugins/linked-intent-dev/skills/linked-intent-dev/references/` at the commit being built, and SHALL NOT edit or paraphrase them.
- `[x]` **ONB-SITE-077**: The Tour page SHALL leave out the parts the tour files mark as making sense only inside the agent: the **next** and **done** choices, the **trace** offer, the notes, and the instructions to the agent.
- `[x]` **ONB-SITE-078**: The site's copy rules for its other pages SHALL NOT apply to the tour's text on the Tour page, which follows the `tour` segment's word rules.
- `[x]` **ONB-SITE-074**: The Tour page SHALL say which LID version its content comes from, taken from the plugin manifest at the commit being built.
- `[x]` **ONB-SITE-075**: The Tour page SHALL show `diff` fences in red and green and language-tagged fences in syntax colors, in both the light and dark themes.
- `[x]` **ONB-SITE-076**: The Start page SHALL link to the Tour page.
- `[x]` **ONB-SITE-079**: Each topic's section on the Tour page SHALL have a stable anchor, so that a link can point to one topic.
- `[x]` **ONB-SITE-080**: On a screen wide enough for two columns, the Tour page SHALL show a sidebar on the left of the content, staying in view as the page scrolls, with links to each step, to the "Going further" section, and to each topic.
- `[x]` **ONB-SITE-081**: On a narrower screen, the Tour page SHALL show the same links in a collapsible list above the content instead of a sidebar.
- `[x]` **ONB-SITE-082**: The Tour page SHALL set a short horizontal rule between consecutive steps and between consecutive topics.
