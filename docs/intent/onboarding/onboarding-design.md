---
parent: high-level-design
prefix: ONB
---

# Sub-HLD: Onboarding

## Context and Design Philosophy

Onboarding is the material people read or watch to understand LID: the marketing site and the repository README, the newcomer tour, the examples of what people have built, the research on what LID costs and what it buys, and the recording that shows one change moving through every level. LID is quick to adopt and needs no deep understanding to start, so most people learn it by using it, in conversation with their agent. This subtree serves the other way in: a person who would rather come and read, whether they are deciding to try LID or want to understand it better after months of use. It is the realization of HLD Goal 5 (*Make LID legible to people who learn it by reading, from first contact to deeper understanding*), and it is load-bearing intent like any other part of the tree: what it claims must stay true of the system it describes.

This document is a **sub-HLD**: an HLD-shaped node in LID's design tree that owns no EARS of its own. It holds what its children share: the reader they are written for, the rule that their claims trace to the HLD, the voice they speak in, the one example three of them follow, and how the site presents content another segment owns. Its children are:

- **`marketing-site`** (`docs/intent/onboarding/marketing-site/marketing-site-design.md`, segment `ONB-SITE`): the website and the repository README.
- **`tour`** (`docs/intent/onboarding/tour/tour-design.md`, segment `ONB-TOUR`): the short introduction LID offers inside the agent, and its topics.
- **`cascade-recording`** (`docs/intent/onboarding/cascade-recording/cascade-recording-design.md`, segment `ONB-REC`): the repository tool that records the home page's cascade demo.
- **`examples-showcase`** (`docs/intent/onboarding/examples-showcase/examples-showcase-design.md`, segment `ONB-SHOWCASE`): the site's showcase of projects built with LID, the entry format they arrive in, and the drawing of their intent trees.
- **`research`** (`docs/intent/onboarding/research/research-design.md`, segment `ONB-RESEARCH`): the site's section of research reports on what LID costs and what it buys, and the entry format a report arrives in.

The node roots the `ONB` prefix, so `grep ONB` gathers the whole subtree. Terms like *arrow*, *segment*, *cascade*, and *sub-HLD* are defined in the HLD's Glossary.

## The Reader

Every child is written for a person who learns LID by reading. Most have chosen to; a reader of the tour may instead have met LID inside their agent, partway through other work. That person may not have adopted LID yet, may be setting it up, or may have used it for a long time and want to know why it works the way it does. What they share is the medium: they read a page, a document, or a short message, or watch a recording, rather than learning from the workflow's stops as they work.

The children are written so a reader at any depth gets something from them. The first screen of any page assumes no vocabulary, and depth sits a click or a scroll further on. Learning by use, through the workflow's stops and the coach's reviews, is the skills' work, not this subtree's; where the two meet, such as the tour's offer inside the agent, the tour owns what is read, the HLD sets when it is offered (§ Key Design Decisions, *Introducing LID inside the agent*), and each skill that offers it carries that rule.

## Claims Trace to the HLD

Everything in this subtree makes claims about LID, and each claim traces to the HLD section or LLD that makes it true. A child that says LID does something LID does not do fails Goal 5 as cleanly as a broken test fails its spec. A research report makes a different kind of claim: what a study measured when LID was used, not what LID's mechanism does. Its claims trace to the study's own records, and each report states what was tested (the LID version, the coding agent and model, and the date) so a reader can scope every number. Each child records, in its own design doc, where the claims it makes trace: HLD sections in its References, and decisions another node owns, such as a plugin's design, under `## Relies on`. When the HLD or a plugin LLD changes, the children whose claims depend on it are reviewed in the same change.

**What no child claims.** LID limits what it says for itself (HLD § What LID Is For, § Approach: Linkage-based Intent Tracking), and every child keeps to the same limits. A link from code to a requirement shows where to check, so no child says that a link, or a check that finds nothing, shows the code is right. Nothing can show that everything a person meant has been written down, so no child says that LID captures all of it.

**What a child that describes LID's purpose includes.** LID is for getting what the person means into the design, including what they hadn't thought to say, building from it, and keeping both true as the project changes. A description shows all three. One that shows only the levels agreeing with each other leaves out where the design comes from, and one that shows only the agent's questions leaves out what they are for.

## Voice

**Share, not oversell.** Onboarding speaks like a colleague who has found an approach that works for them and is showing it to someone, not like a vendor. It names LID's price as plainly as its payoff, and it never claims that agent-written code is trustworthy because LID was used: it claims only what the mechanism does.

**Show the thing before naming it.** The reader has not learned LID's words. A term earns its place only after the thing it names has been shown; first mentions are plain English, and words that describe LID to its maintainers stay out.

**Each child keeps its own word rules where its medium needs them.** The tour has rules for text read inside an agent; the site has a copy register for its pages. Both sit under these two.

## The Shared Example: a 30-Day Free Trial

Three children follow one example, so a reader who meets LID in more than one place meets one story. It is a request most people have met as users of software, small enough to trace briefly at each level, and vague in a way a careful reader notices at once. The example belongs here because all three depend on it:

- **The request:** "Give new users a 30-day free trial."
- **What it leaves to the agent:** when the trial starts, what happens when it ends, whether someone can start a second trial, and when exactly day 30 ends.
- **The boundary it follows down:** when day 30 ends, and in whose time zone. Someone who signs up at 11 p.m. on the 1st, in Tokyo, is about to find out.
- **The tenet that settles it:** "Customer delight over perfect cost management: when a choice could go either way, we lean toward the customer." Its opposite is a choice another business could reasonably make, which is what makes it a tenet; it rules out ending trials at the server's midnight.
- **The settled line:** the trial ends 720 hours after signup, so everyone gets exactly 30 days.

The tour walks this example through its opening steps; the home page traces it through its explainers to one requirement, its test, and its code; the cascade recording drives a real agent through a change to it in a small project whose files match the home page. Each child decides how much of the example it shows and in what form. When any of the five points above changes, all three children change in the same change.

## Content the Site Presents

The site is onboarding's web surface, and it presents content that other segments own. The `tour` segment's steps and topics are the first case: the site's build reads them from the tour's own files and renders them as a page. A showcased project's story is another: its author owns its words, and the site presents it. The rule for every such case is the same: **the owning segment owns the words and their claims; the site owns the route, the navigation, the layout, and the look.** The site never edits or paraphrases content it presents, and its own copy register does not apply to that content. An index page's own copy, and a showcased project's tagline and brief, are the site's framing, so they do follow the register. Material for practitioners, when it arrives, follows the same rule from wherever it lives.

## Component Map

| Leaf | Segment | Concern |
|---|---|---|
| `marketing-site` | `ONB-SITE` | The site's pages, navigation, look, and build, and the repository README. Owns `docs/intent/onboarding/marketing-site/marketing-site-specs.md`. |
| `tour` | `ONB-TOUR` | The introduction offered inside the agent: the offer, the five steps, the topics, and the notes. Owns `docs/intent/onboarding/tour/tour-specs.md`. |
| `cascade-recording` | `ONB-REC` | The tool that records the home page's cascade demo in a trial project that matches the page. Owns `docs/intent/onboarding/cascade-recording/cascade-recording-specs.md`. |
| `examples-showcase` | `ONB-SHOWCASE` | The showcase's index, project pages, and hosted stories; the entry format and tree file; the tree drawing and the counter that measures a tree; the pull-request route projects arrive by. Owns `docs/intent/onboarding/examples-showcase/examples-showcase-specs.md`. |
| `research` | `ONB-RESEARCH` | The research section's index and report pages, and the entry format a report arrives in. Owns `docs/intent/onboarding/research/research-specs.md`. |

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| How to group the material people read to learn LID | A sub-HLD, `onboarding`, over the segments in *Component Map* | Keep them as flat siblings under the HLD; name the group "documentation" | The children share a reader, a voice, and a claims rule, and three of them an example, which flat siblings could only coordinate sideways. "Documentation" suggests reference material to look things up in; this subtree introduces and explains, starting from a reader who knows nothing. |
| Where the shared example lives | Here, in the parent | In the `tour` segment, with the others following it | A decision lives at the lowest node whose subtree contains everything it affects, and the example affects three children. |
| Which example | A 30-day free trial | The marketing site's account-scoped sign-in; a tax holding period; a split bill | Most people have met a free trial as users. The question of when day 30 ends, and in whose time zone, is concrete and has a real cost when guessed wrong. The site's sign-in example traces cleanly but has no natural boundary question to show a pause catching. |
| Who owns content the site shows | The segment that owns its substance; the site owns its presentation | The site owns all text it shows | One source per piece of content: the tour stays the same inside the agent and on the page, and future guides can live beside the skills that carry them. |
| Where published research sits | A child of this sub-HLD, `research`, beside the showcase | A top-level `research` node beside `onboarding`; a page inside `marketing-site` | A report is read by the same reader, in the same voice, and presented under the same rule as the other children, so it shares their parent. The studies themselves, their notebooks and harnesses, sit outside the design tree, so a top-level node would hold one section of the site. A page inside `marketing-site` would put a study's words under the site's copy register, which the rule for content the site presents keeps apart. |

## References

- `docs/high-level-design.md`: Goal 5; § What LID Is For; § Approach: Drawing Out Intent; § Approach: Linkage-based Intent Tracking; Tenets (*Friendly over exacting when introducing LID*, *Introduce LID fast*, *Name for any English reader*, *Intent attaches at the lowest node that dominates it*); Key Design Decisions (*Introducing LID inside the agent*, *Content artifacts*).
- The child design docs listed in *Component Map*.
