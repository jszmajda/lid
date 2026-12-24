---
node: high-level-design
---

# Decision: Instrument selection is conversational, not configured

## Context

The HLD's narrowing approach names two kinds of intent work — specifying and inspecting the cascade — each admitting plural instruments: drafting-then-review or elicitation for specification; personal review, zero-context readers, delegated inspectors, or out-of-band review for inspection. Something must determine which instrument a session uses. The obvious mechanism is configuration — a bullet in the instruction file's `## LID` block beside `- Mode:`, declaring the project's posture. The stake: a mechanism too rigid freezes a property that varies moment to moment; one too weak makes the instruments undiscoverable and re-negotiated every session.

## Decision Elements

*Background invariant (constrains every option, decides none): whatever selects the instrument leaves inspection on by default — a mechanism that could silently reach "nothing inspects" would fail the* Every phase is inspected *tenet and is outside the option space.*
- **Fit to the property's variance (major).** Instrument choice varies per session, per artifact, and per moment: the same user elicits one concept, reviews the next document whole, delegates inspection of a mechanical change and reads a risky one line-by-line. A storage mechanism should match the variance of the property it stores (*minimum surface, maximum discipline*).
- **Surface cost (moderate).** Every configuration key is surface: users must learn it, `/update-lid` must reconcile it, docs must define it (*minimum surface, maximum discipline*).
- **Discoverability (moderate).** Users should learn the instruments exist without reading the whole methodology.

## Options in the Domain

### A `## LID` block bullet

A declared per-project posture (for example `- Inspection: delegated`), read the way `- Mode:` is read, defaulting to personal review when the bullet is absent.

- Variance fit: **weak** — a per-project key stores a per-moment property; in practice it is either ignored or pressures sessions toward a posture that does not fit the work at hand.
- Surface cost: **weak** — a new key, a reconcile rule, migration surface.
- Discoverability: **strong** — the key is visible in every instruction file.

### Conversational selection with a stated default

The skill states the default (the human inspects each phase's output at its stop) and offers alternatives at natural moments — an instrument shift when the user's interaction grain changes, delegation when the user asks for it. The choice lives in the session; nothing persists.

- Variance fit: **strong** — the choice is made exactly where it varies.
- Surface cost: **strong** — no key, nothing to reconcile.
- Discoverability: **partial** — carried by the skill's offer language rather than a visible artifact.

### Hybrid: project default plus session override

A `## LID` bullet sets the default posture; sessions override it conversationally.

- Variance fit: **partial** — the override rescues per-moment cases, but the stored default still misdescribes many of them.
- Surface cost: **weak** — the key *and* an override protocol; the most surface of the three options.
- Discoverability: **strong**.

## Selection

Conversational selection with a stated default. It is the only option strong on the major criterion — the choice is made at the moment the property varies — and it costs no surface. The discoverability gap is closed by the skill's own offer language, which names each alternative at the moment it is useful.

Implications: there is nothing persistent for `/update-lid` to reconcile, apart from Lite mode below. A user with a standing preference has it as prose in their own instruction file, which the agent reads like any other project guidance. They can write it themselves, or ask the agent to write it there in their words. Not wanting review stops, or wanting only some, is such a preference, in any mode, and what then makes up for the missing stops is the same everywhere (`core` § Working without review stops). The `lid-experimental` plugin may trial a *declared posture* for review-cadence experiments — a deliberate exception confined to experimental surface; promoting such an experiment into core reopens this decision with evidence in hand.

Lite mode is the one place in core where a declared setting carries a cadence (HLD § Approach: Narrowing the Latent Space). A project whose intent is simple enough to explain in one file has little of the variance the major criterion is about: once the person has answered the agent's questions, there is seldom much more to learn from reading each phase's output, however many rules the file holds. The person chooses Lite after being told that the review stops go with it, and can have the stops back in conversation at any time, so the setting is a default and the choice still lives in the session. It rests on the maintainer's judgment that stops cost more than they return in a project this simple. No measurement stands behind that judgment. What is tested is the other half: whether an agent without the stops still brings the person the choices that are theirs (`project-structure` § Eval suites).

Every phase is still inspected in Lite, by other means than the person reading it. Choosing Lite authorizes these: the design probe, the edge audit, and the tenet check read the design and the specs, each done where the platform allows by a reader that hasn't seen the conversation, and the tests and coherence checks cover what follows. Specifying keeps its questions: the agent asks whenever it is in doubt about what the person means, and marks the choices they leave to it. What Lite gives up is the person's own reading of the drafted design and specs, which can catch a choice the agent didn't notice it was making. The person is told this when they choose, and using what was built is the next chance to catch one.

Turns on *minimum surface, maximum discipline*; the background invariant it preserves is *Every phase is inspected*.
