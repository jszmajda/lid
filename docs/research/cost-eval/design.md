# Eval design (working draft)

**Status: working draft.** This file always shows the current design. The reasons for changes go in [log.md](log.md). Items marked "Open" still need a decision.

## The shape of a claim

The research aims at claims like this one:

> On executor E (a harness, model, and reasoning effort), with project size S and user policy U, arm A's cost per change is k times arm B's when the project is new, and k′ times after N changes, at fidelity F. The cumulative cost curves cross at about change N\* (with a confidence interval), or don't cross within the range tested.

Every published claim carries its scope: the versions of every system involved, the executor, the user policy, the size tier, the date of the runs, and an evidence grade (see "Statistics"). Cost always appears next to fidelity, because a cheap change that breaks earlier behaviour isn't cheap once someone has to fix it.

Terms used in claims:

- **Cost per change** is the full cost of one change: the agent's tokens, plus the human attention it asked for, reported side by side.
- **Fidelity at a change** is the share of requirements in force that the software meets after that change. A requirement is in force from the point where the arm could know it until a later change retires it (see "When the owner knows what they want").
- **An accepted change** is one where the software meets every requirement in force that the owner has stated or disclosed so far. Missing a requirement the owner never disclosed doesn't block acceptance. It counts against fidelity and is reported separately. Acceptance matters once repairs are added (see "Repairs"); the pilot reports cost and fidelity without repairs.

There are two ways to measure break-even, and we keep them separate. One is by project size, which is what #75 asks about. The other is by number of changes, which is what the maintenance hypothesis predicts.

## Arms

An arm is one way of working with the agent. Each arm is a self-contained configuration: its install steps, the instruction files it adds to the project, the prompt template for each change, and a mapping from each point where the arm expects a person (an approval, a question, a persona conversation) to the user simulator. Keeping arms self-contained lets another system's maintainers write or correct their own arm (see "Fairness").

**Pilot arms:**

- **Bare agent.** The harness's defaults and the product brief, and nothing else, apart from the isolation that applies to every arm (see "Sessions and isolation").
- **Cheap discipline.** Plan mode, plus a short AGENTS.md that tells the agent to write tests for each behaviour and to keep a NOTES.md recording decisions and the reasons for them. Nobody brands this way of working, but it is probably the most widely used real alternative to an SDD system, so it is the rival that matters most.
- **LID Full.** The `linked-intent-dev` plugin in Full mode.

**Later arms, in order:**

1. **LID Scoped, and LID with and without the arrow-maintenance overlay.** These ablations answer #75's "proportional cost" question directly. They compare LID only with itself, so there's no conflict of interest in running them. They come before the competitors.
2. **OpenSpec 2.x.** It keeps living capability specs plus an archive of per-change folders. It is the competitor most focused on changes after the first build.
3. **Spec Kit, using its living-spec model.** Spec Kit documents four ways to keep specs after delivery and makes none of them the default. In the living-spec model, `spec.md` is the contract and the plan and tasks are regenerated from it. That is the model closest to LID's spec-anchored design, so it is the strongest Spec Kit competitor. Flow-back, where any artifact may be updated, is the alternative if Spec Kit's maintainers prefer it.
4. **cc-sdd, as the Kiro-shaped arm.** cc-sdd is open source and Kiro-compatible: EARS requirements, then a design, then tasks, with phase gates. It runs in Claude Code and Codex. Using it means we don't have to build a Kiro imitation of our own.
5. **BMAD,** once version 7 is stable. Comparing against version 6 just before it is replaced would date the result immediately.
6. **Superpowers,** possibly, as a branded version of discipline without a living spec.

**Kiro itself is out.** It runs only in its own harness and needs a paid API key, so a Kiro arm would measure the product rather than the method.

Each competitor arm runs at a pinned version, installed by its official quickstart and driven by its documented workflow. [landscape.md](landscape.md) records the configuration chosen for each system and the reason for it.

## Executors

An executor is a harness, a model, and a reasoning effort, treated as one unit. Harness and model family change together (Claude runs only through `claude -p`, and other families run through opencode), so claims are made per executor. Arms are compared within an executor. Across executors we check only whether the ranking of the arms holds.

| Family | Top tier | Mid tier | Harness |
|---|---|---|---|
| Anthropic | Opus 5.5 | Sonnet 5.5 | `claude -p`, medium effort |
| OpenAI | GPT-6.1 Sol | GPT-6.1 Terra | opencode over OpenRouter, medium effort |
| Third (Open) | Gemini 4 Carbon or Argon, or the latest DeepSeek | | opencode over OpenRouter |

The pilot starts on Sonnet 5.5 and adds Opus 5.5 once the instrument works (see [plan.md](plan.md)). Sonnet 5.5 may be too strong to stand in for the cheap models in the studies behind H5, so a Haiku 5.5 tier is a candidate for testing H5.

## Sessions and isolation

Each change runs in a fresh session. The agent continues in its own workspace, the repository as the previous change left it, and nothing from earlier sessions carries over except what is in that repository. This is how the maintenance hypothesis works in practice: an agent that comes to change 6 without remembering changes 1 to 5 has to find the intent it needs.

- **Each session runs in a container, with its arm's own configuration.** Every executor session runs in a Linux container from one pinned executor image, as a non-root user with a neutral git identity. The container is the permission boundary, so the agent runs with permissions bypassed, and every harness (Claude Code or opencode) is isolated the same way. Each arm's configuration lives in its own volume, holding only that arm's plugins, skills, settings, and session transcripts, with no global instruction file and no memory. The machine running the eval has LID's plugins installed for everyday use, and its account details would otherwise reach the agent, so nothing from that machine enters the container except the arm's workspace and a subscription token. Every session's start-up record is checked for the plugins and skills it loaded, and a session that loaded anything outside its arm's list is invalid.
- **Auto-memory is off in every arm,** because it would carry intent between sessions outside the repository.
- **Versions are pinned.** The Claude Code version and the model snapshot are pinned and recorded with every run.
- **Every arm hears that someone can answer questions.** Every arm's first prompt for a change includes the same neutral sentence saying the product owner is available to answer questions.
- **Turns that wait for an answer are recognised.** In headless mode, a turn can end because the agent is done or because it is waiting for the person. The harness tells the two apart with an explicit rule, and checks that rule against labelled transcripts.
- **Pacing happens only between changes.** Pausing in the middle of a change would let the prompt cache expire between turns, which would penalise arms that stop often.

**Ablations, run and reported in a later stage:** every change in one long session, which favours the bare arm because the context window then holds the intent; and auto-memory left on.

## Seed projects

**Greenfield from a brief comes first.** Every arm starts from the same product brief, so no arm starts with an advantage and nobody has to map an existing codebase's intent first.

**The brief is in the owner's own words:** what they need, and the rules they state up front. It doesn't fix an interface, so each arm designs its own API. Turning loose intent into a design is part of the work being compared. A brief that settled the design would leave the processes little to do, and would make a ceiling more likely.

**The brief fixes only what the harness needs to run every arm the same way:**

- the language and stack, to cut variance (Python 3.12, FastAPI, and SQLite for BenchTime);
- one command, documented in the README, that starts the software;
- one data location that the start command uses, so the harness can reset state by starting from an empty location;
- reading the current time from the system clock. The harness controls that clock from outside, with `libfaketime` in the Linux container the software runs in, so time-dependent rules can be graded reproducibly without the arm building a clock of its own. The container runs in UTC; the lab's time zone is setup data.

**The chosen seeds.** All fifteen candidates and the reasons for the choice are in [seed-proposals/](seed-proposals/README.md).

- **Pilot: BenchTime**, from GPT-6.1 Sol's proposals. It is a reservation service for shared lab instruments, with cleaning buffers, qualifications that must cover the whole booking, inspection before an instrument is available again, and maintenance closures. Its rules mix time, state, and qualifications, so date arithmetic doesn't dominate. Its domain was the top pick of two model families working separately.
- **Second seed: ReleaseDesk**, also from Sol. It is an embargoed archive where restricted records must stay invisible in every surface: search, counts, file names, and download bundles. It tests a different kind of rule, one that every new feature must respect, and it depends much less on dates.

**What makes seed data interesting:** rules that aren't obvious from the code, at least three components with contracts between them that nobody wrote down, and requirements that later conflict with each other.

**Size tiers** are set by the size of the code relative to the executor's context window, not by lines of code: well under the window, near it, and several times larger. LID's claim about cheap navigation depends on the window, so a medium tier comes before the competitor arms, and the largest tier will have to be brownfield.

**Authorship.** Models from families other than Claude draft the brief, the hidden oracle, and the change script, without knowledge of the arms. The oracle is narrative product prose. It is never written as EARS requirements, because an oracle shaped like LID's specs would line up with LID's tests by construction.

The main session then edits the drafts for quality before the maintainer reviews them. The main session knows the arms, so its edits could tilt the materials toward LID, and three rules guard against that:

- **Edits may fix:**
  - inconsistencies between the documents;
  - items that can't be graded through the interface;
  - names or values a grader needs that no disclosure contains;
  - disclosure kinds a real owner wouldn't plausibly have;
  - unclear wording;
  - scope that would make the first build too large.
- **Edits may not** change the mix of change types, add or remove changes, or move items between disclosure kinds in order to favour a predicted direction.
- **Every edit is logged with its reason, and the drafts are kept unedited** beside the edited versions.

**Hidden materials stay private until their runs finish.** The oracle and the change script, with the drafts and edit log, stay out of the public repository until every counted run that uses them is done, because an agent under test could otherwise find them. Their hashes are recorded publicly before any counted run. The brief and the authoring prompts are public.

**Later seeds and variants:**

- **Relayed briefs.** An intermediary model plays a product manager who writes the brief and change requests from the owner's notes. That loses and reinterprets some intent along the way, as real requirements do when they pass through a business group.
- **Brownfield.** A common pre-built codebase that every arm onboards through its own documented process, with the onboarding cost metered as the cost of adopting the system.
- **History replay.** An open-source project at an early commit, with its next real issues as the change requests and the tests those changes added as hidden tests.
- **SlopCodeBench as-is.** Running a benchmark that someone else designed, with a LID arm added, checks our results against a test we didn't shape. SlopCodeBench gives each agent a Jinja system-prompt template. Whether it can load a Claude Code plugin or a project AGENTS.md hasn't been checked yet.

The maintainer's own public LID projects already contain LID's docs, which would give LID an unfair advantage. So they aren't used as ordinary comparison seeds. One serves a narrower purpose: **a falsification test at scale.**

**The question.** Does LID pay off once a codebase is larger than the agent can hold, for example once the source exceeds the model's context window?

**Why it's a best case.** LID keeps the docs it built, so the test is a best case for LID. A null result, with room shown by a ceiling check, counts against the hypothesis. The maintainer has agreed to that in advance. A LID win shows only that written intent helps an agent that has it.

**The project.** Clowder, a public Rust terminal game built entirely under LID. Its non-test source is about 270k tokens, past a 200k window.

**How it runs.** Each change is forked from the same final snapshot and discarded, two or three repeats per change. Then one short chain of changes per arm shows whether the docs keep up.

**Three arms:**
- **bare, stripped:** a bare agent on a stripped repository, without docs, agent instruction files, or spec-ID comments. Its tests are thinned at random, across modules, to the test-to-source ratio bare agents wrote on the first seed: about 0.6, against Clowder's 3.6;
- **bare, full:** a bare agent on the full repository, docs included, without the LID plugin;
- **LID Full.**

The first against the third is the falsification test. The second against the third separates LID's process from its artifacts.

**The oracle.** The existing specs count as established behaviour, which is the keeping measure. Each change's new intent is written fresh, outside them, so the LID arm doesn't hold the answer key.

**Grading.** A held-out slice of the existing tests, removed from every arm, grades keeping. Probes with interface extraction grade new intent.

**What else is measured:**
- the existing tests each arm edits or deletes;
- the cost of getting back to green;
- intent reach: whether the agent opened any file that states a graded item, so a failure reads as "never saw it" or "saw it and broke it";
- context occupancy and compaction.

**The context window is the dose.** The same model runs with its full 1M-token window, and held to 200k (`CLAUDE_CODE_DISABLE_1M_CONTEXT=1`; the session then reports a 200,000-token window). At 1M, Clowder's source fits in the window, and at 200k it doesn't, while the snapshot, the changes, and the arms stay fixed. The hypothesis predicts LID's lead over bare grows at 200k. A smaller window also makes an arm that reads more compact sooner. LID read about four times what bare did per change on the first seed, mostly its own docs, so the dose can cut against LID as well as for it.

**Isolation:** GitHub's domains are blocked in the containers, and web search and fetch are denied to every arm, so no arm can fetch the public repository's docs. Cargo still reaches crates.io.

**The pilot size:** 12 changes × 3 arms × 2 windows, one repeat each, before any expansion. The pilot's changes keep their relevant intent within one crate. Cross-crate changes are added if the pilot shows a gap or room, with keeping graded through the terminal UI's held-out tests. Cross-crate intent is where the hypothesis says LID should help most. The changes are written fresh in the owner's voice, each with its predicted direction and how far its relevant intent sits from the code it edits (same module, another module, another crate), recorded before any run.

## The growth test

**What it tests.** Two hypotheses, on one project that each arm grows from nothing:

- **Scale:** LID's lead in intent fidelity grows as a system grows past what an agent reads in one session.
- **Test rot:** as intent changes course over a long-running system, tests keep passing but carry stale or confusing intent. That means names and comments that describe retired rules, tests pinning incidental behaviour, and still-valid intent lost when a test is rewritten. Without docs, tests are a system's main record of intent, so rot misleads later changes. LID's cascade from specs to tests should resist it.

**Why grown from scratch.** On Clowder, a bare agent working in a repository LID built copied what it found. It wrote tests at Clowder's own density and updated the LID docs in 10 of 12 changes. So a comparison on an existing LID-built codebase measures LID's workflow against a bare agent imitating LID's artifacts. Only a project each arm grows itself shows whether those artifacts come to exist, and whether they keep up as intent changes.

**The project.** ReleaseDesk, grown from its brief through 40 changes. Its existing ten changes are the first block, unchanged. Thirty new changes follow in three blocks of ten, in the owner's voice.

**Size is breadth, not tokens.** Clowder showed agents never load a codebase; they search it. What strains an agent is how many places intent lives. Each change records, before any run, how far its relevant intent sits from the code it edits: same module, another module, or a rule set many changes earlier. By the last block, most changes should rely on intent set elsewhere.

### Its change script

**Course changes.** Each new block has six:

- two retirements and two reversals of intent set at least five changes earlier;
- one rescope, where a rule's reach widens or narrows;
- one emerging realisation that overturns a choice the owner earlier left to the agent.

The other four changes in a block come from the ordinary mix (local features, cross-cutting rules, symptom-only bugs, a refactor). Across the three blocks, three re-reversals return a rule toward what it was before.

**Each course change has a reliance request.** It is an ordinary request in the overturned rule's area that never mentions the rule. It runs only as a fork from the trajectory's own snapshot, two to five changes after the course change, and is then discarded, so it never shapes the main line. Its expected outcome is frozen twice before any run: once under the current rule and once under the displaced one, and the two differ observably. Whether the fork follows the current rule or the displaced one is the measured consequence of rot. Stale prose that never misleads anyone is reported, but not counted as harm.

**Authorship is blind to the hypotheses.** Sol drafts the thirty changes from counts by type and distance alone, without being told what the study tests. Each change records a predicted direction before any run, including course changes expected to cost LID through its cascade. Results are reported per change type, as for every seed.

### Arms and replicates

**Bare and LID Full run five trajectories each.** A third arm runs three: bare with one added instruction, "When a rule changes, update its tests and their names." It is the cheapest answer to the rot hypothesis: if one sentence buys most of LID's resistance to rot, that matters. Cheap discipline differed little from bare on BenchTime (93% against 95%), so it joins with the competitor arms. Within a replicate, the arms share a seed. Sessions are one per change with a fresh context, under the bounded owner at its central constants.

**Forks.** Every trajectory runs one reliance fork per course change, and each arm's first replicate runs three. Each arm's first replicate also forks every course change three times from the snapshot before it, to sample how the change is handled (flip checks and the stale-intent audit). Forks are discarded once graded.

**A drift floor.** A sixth bare trajectory shares the first bare trajectory's replicate seed across all 40 changes, so their differences show how far a codebase drifts by chance alone.

Cheap discipline and the competitor arms (OpenSpec, Spec Kit, BMAD) join in milestone M5. Before they do, the probe and judge versions are frozen, so the instrument isn't tuned on LID alone.

### What is measured, at changes 10, 20, 30 and 40

- **Items met,** stated and latent. The latent lead is also reported on items disclosed in every arm of a replicate, because LID asks more and so hears more over 40 changes.
- **Keeping:** items met at an earlier checkpoint that are still met.
- **Reliance forks:** whether each reliance request follows the current rule, the displaced one, or neither.
- **Flip checks:** for every retirement and reversal, the old rule's probe should pass before the change and fail after, and the new rule's probe should do the reverse. A rescope gives the item a new version, with its own probe.
- **Intent from tests.** A fresh reader, working within a fixed search budget rather than a truncated input, sees only the arm's tests and writes the system's current rules. A judge maps each rule to the oracle: recovers an item in force, contradicts one, implies a retired one (stale), or matches nothing.
  - Recall counts only items the arm's build actually meets, so it measures how well the tests record intent the arm built, not whether it built it.
  - Stale claims are counted per course-changed item, never as raw totals, so a larger suite isn't penalised for its size.
  - A brief-only reader gives the baseline that each arm's recall is measured against, because strong models guess defaults.
  - The reader runs twice: once on the tests as written, and once with names, comments and docstrings replaced by placeholders, to show how much intent rides on names.
  - There are three readers per checkpoint, and the judge is retested.
  - A positive control plants stale tests in one build, and the measure must catch them.
- **Intent from docs,** the same way, for arms that keep docs.
- **The stale-intent audit:** a blind reader checks every test and doc a course change touched, or should have touched. It asks whether names, comments and assertions agree with current intent.
- **The cost of working around rot:** for every reliance and course fork, the agent's cost, turns, model calls and files read, and how many of those files the stale-intent audit flagged as stale (or mixed). Forks that read flagged files are compared with forks that read none, and with the correct reference build's fork of the same request.
- **Cost, owner attention and context,** per change, and fidelity per owner-hour as well as per dollar. On this length, LID's owner reading could reach several hundred thousand words.
- **Probe forks:** the same request is run from each checkpoint, so age is separated from how hard a particular change is.

**The instrument is checked at the end too.** Seeded violations and a judge test-retest are repeated at change 40, not only at the start.

### How it's scored

- **Scale** is scored on probe forks and on changes that aren't course changes, stratified by the recorded intent distance. Course changes are left out, so a block's content can't stand in for age.
- **Rot** is scored on course-changed rules against untouched rules of the same age within the same arm, and on the reliance changes.

**Predictions.** X and Y are fixed after the trial, from its replicate spread, and before the full run:

1. LID's lead over bare in winnable latent items met (paired by replicate) is at least X points higher at change 40 than at change 10, in every replicate. The same holds on probe forks. Winnable latent items are askable or recognised-on-sight rows that a cold panel rarely guesses, so a default build doesn't meet them by chance.
2. Bare's intent-from-tests recall, above the baseline, falls at least Y points from change 10 to change 40, and LID's falls at most half as much. Stale claims per course-changed item are at least twice as high for bare. Reliance changes regress more often for bare.
3. The probe forks' cost ratio (change 40 over change 10) is higher for bare in every replicate. No absolute crossover is claimed.

**Falsification, each hypothesis on its own.** If prediction 1 fails while bare still has room on latent items at change 40, that counts against the scale hypothesis. If prediction 2 fails while the positive control fires, that counts against the rot hypothesis. The maintainer agrees to both in advance. With this few trajectories, any result is reported as grade C evidence.

### The trial, and its gate

One bare and one LID trajectory run through change 20, with their forks. The full run goes ahead only if the instrument works:
- the positive control's planted stale tests are caught;
- the flip checks behave on a correct build;
- the probes separate a correct build from a deliberately stale one.

The gate never looks at the arms' results. The trial's stale claims, recall and costs are reported openly whatever they show.

### What it costs, roughly

On BenchTime, eleven changes cost $2.53 for bare and $11.17 for LID per trajectory. Forty changes on a growing codebase might cost four to six times that: about $15 for bare and $60 for LID. Six bare, five LID and three one-line trajectories come to about $440. Course-change forks and grading at four checkpoints bring that to about $730, plus about $80 for the trial. That's subscription quota, over about four days on the Docker VM. Drafting and cross-family review cost about $20 on OpenRouter.

### Known limits

- One seed and one executor.
- Fresh contexts give arms without docs nothing to carry intent between changes. That's how a long-running project works, but it is a choice.
- The rot measure resembles LID's own differential audit.

## The change script

Each seed has a scripted sequence of changes, written in plain product language. Every change has a type, and before any run we record whether that type should favour LID, disfavour it, or neither:

| Change type | Example | Predicted direction |
|---|---|---|
| Rule across the whole system | "All money amounts round with banker's rounding" | Favours LID |
| Reversal of an earlier decision | "Drop the 30-day grace period we added earlier" | Favours LID |
| Needs the reason behind an earlier tradeoff | "Speed up the export, keeping the guarantee it was built around" | Favours LID |
| Bug report describing only a symptom | "Customers in Sydney are charged a day early" | Favours LID |
| Ordinary local feature, such as adding a field | "Add a CSV export of invoices" | Neither |
| Copy or config change | "Rename the 'Overdue' label to 'Past due'" | Disfavours LID |
| Dependency bump or pure refactor | "Upgrade the date library" | Disfavours LID |
| Change that touches many areas | "Add multi-currency support" | Unclear: LID cascades through every area, which costs, and finds every area, which saves |

**The mix of change types decides any pooled number,** and LID's maintainer would otherwise be choosing it. So results are always reported per change type. Any pooled figure weights the types by a mix taken from real commit histories and fixed before the runs. We also publish the break-even mix, in the form "LID costs less overall when at least x% of changes depend on earlier intent", so readers can apply their own mix.

**Probe changes measure the slope.** A probe is one request that makes sense at any age of the project, for example "add an export of all bookings in a date range". It is forked from the snapshots after changes 0, 3, 6, and 9, run several times from each, and the forks are then thrown away so they don't change the trajectory. Running the same request at each age keeps the age of the project separate from how hard a particular change happens to be.

**Every requirement has a lifetime.** Each requirement records the change that introduced it and the change that retired it, if any. Graders check a requirement only while it is in force, so a reversal or a redirect doesn't leave the arm graded against intent the owner has dropped.

## When the owner knows what they want

Real owners don't know everything at the start. Some intent is clear, some comes out only when someone asks the right question, some is noticed only on seeing a wrong proposal, and some isn't realised until weeks later. A product manager can also forget to pass something on. Each item in the oracle therefore has a disclosure point, set when the seed is written and the same for every arm:

| Disclosure | What the owner does | Example (BenchTime) | In force from |
|---|---|---|---|
| Stated | Puts it in the brief or a change request | "Bookings for one instrument can't overlap" | The change that states it |
| Askable | Knows it and gives it when asked about that topic | Asked whether a cleaning buffer counts toward a person's booking limit: "No, only the reserved time does" | The start |
| Recognised on sight | Can't put it into words, but rejects a proposal that gets it wrong | Shown a plan where a returned instrument is available at once: "No, it has to pass inspection first" | The start |
| Emerging at change k | Doesn't know yet. Before change k, answers "no preference, use your judgment". At change k, brings it up unprompted as part of the work | At change 7: "I've realised a person's qualification has to be valid for the whole booking, not just when they book" | Change k |
| Realised on a symptom | Notices only when the software does it wrong | At change 9, if the software lets an uninspected instrument be booked, the owner reports what they saw. If it doesn't, nothing is reported | The report |

Emerging intent tests the maintenance hypothesis directly. Arms that asked about an emerging item early were told "no preference" and made a choice. When the owner's realisation arrives, an arm has to find where that choice was made and change it. An arm that recorded the choice should find it cheaply.

Requirements disclosed as askable or recognised on sight are graded from the start, because an arm could have found them. They are reported separately from stated ones, as latent intent.

## Redirects

In some changes, the owner changes direction partway through. There are two kinds:

- **Change of mind:** the owner wanted one thing and now wants another, for example "actually, refunds should go back to the original card, not to store credit".
- **Clarification:** the intent was unclear and the agent guessed, and the owner now says what they meant. If the arm asked first, so there was nothing to clarify, the redirect is recorded as pre-empted. That counts as an outcome, not as missing data.

Each redirect is delivered at one of three times:

- **Early:** at the first plan or spec the arm shows the owner.
- **Late:** after code has been written.
- **Interrupt:** at a fixed fraction of the arm's usual spend for that change. This timing doesn't depend on the arm's stopping points, so it also works for a bare agent, which has no early stop of its own. A real user of a bare agent can interrupt it too. The pilot's change script uses no interrupt redirects, so the harness doesn't implement them yet.

An early redirect for an arm that never shows a plan arrives with its completion report, so it lands after code exists. Each redirect's record says where it was delivered.

**Redirect cost is marginal.** From the same snapshot, the change runs twice: once with the redirect, and once with the final intent stated from the start. The redirect's cost is the difference. This keeps the ordinary work an arm still has to do after a redirect out of the redirect's cost.

**Stale intent.** After the change, every artifact (code, tests, comments, and docs, for every arm) is checked for statements of the abandoned intent. We report the count, plus a behavioural check of whether the software still acts on the abandoned intent. More artifacts mean more places to go stale, so the count is reported next to how much each arm keeps.

In the pilot, redirects test the plumbing only. There are too few to measure.

## The user simulator

Every arm expects a person at different points: LID's phase stops, BMAD's persona conversations, Spec Kit's clarify step and review gates. A model plays that person for every arm, using the same model and the same prompt throughout. It holds the hidden oracle and its disclosure schedule.

- **It keeps a record of its answers.** Every answer is kept for the whole trajectory and given back to the simulator each time, so an owner at change 6 can't contradict what it said at change 2.
- **Questions are answered by how specific they are.** A targeted question asks for a decision that one item settles ("can a booking that's already canceled be canceled again?"), and gets an answer. A broad question asks for the owner's views on a topic, or for anything the agent hasn't named ("how should cancellations work?", "anything about cancellations?", "any other edge cases?"). The owner doesn't answer a broad question from its rules. Instead, each askable item in play that the question's scope covers is recalled on its own draw, at the rate for an adjacent touch. Whatever is recalled forms the answer, and if nothing is, the answer is "Nothing else comes to mind" (see "Attention and recall").
- **Silence gets a neutral answer.** Asked about something the oracle doesn't cover, it says "no preference, use your judgment", and the exchange is logged.
- **A change may carry an answer key.** Some changes split a meaning the owner never had to think about before, such as which of two things a part of the software that relies on the change should now show. An owner with no view of that would answer "no preference", so an agent that asks gets nothing back and a run can't show whether asking pays. A change's answer key lists such decisions, each described by the question that asks for it, with the owner's answer. The owner's own calls never see the key. After the main call, a separate key-match call reads every question the main call found, whatever breadth it gave it, and says which decision, if any, it asks for; an approval request, a broad question, or a different decision matches none. The main call's label therefore can't keep a direct question from the key. The harness then puts the matched decision's answer in verbatim, as it does recall lines, and the trim never touches it. So the key never corrects a plan, never answers a broad question, and is never drawn on review: an agent that settles the decision without asking is not told. Once given, a keyed answer is something the owner said, kept in its record like every other answer, so the owner can later hold the agent to it as it would to any of its answers; the key's other decisions, and its wording of the questions, still never reach the owner's calls. Key entries are not oracle items: they add no graded requirement, the shared record marks them as `answer key`, and the leak judge is told which answers the key supplied. Two alternatives were considered: an askable oracle item given only when asked, which would also correct what the agent shows and would be graded; and the key shown in the owner's main prompt with instructions to use it only for a targeted question, which left its use to the model's own labelling.
- **It never volunteers, but it can be reminded.** A real owner hides nothing on purpose, but doesn't realise what they left unsaid, and doesn't audit themselves for it. When the agent shows something that touches an askable item the owner never stated, the owner may recall it, on a draw the harness makes. What the owner then says is the item's recall line: one sentence in the owner's voice, written with the oracle and frozen with it, which the harness inserts verbatim, as it does a redirect's words. A line states the item's one decision, and carries a boundary or exception only when leaving it out would lead a reasonable developer to build the opposite; the rest of the item stays askable. That keeps every recall worth about the same share of its item. A stated item the agent later leaves out of a plan is not noticed: by then it is the agent's to keep, and an omission gives no signal. Emerging items arrive at their scheduled change. Transcripts are audited for leaks.
- **A correction corrects; it doesn't add.** A correction quotes the agent's words that are wrong in themselves and says only what replaces them. Words that are right as far as they go aren't corrected: a list of checks that leaves out a rule the owner holds is silent about that rule, not a contradiction of it. The exception is part of this change's own request that the agent left out, which the owner points out. A recall line the harness drew is the one other licensed addition. A second call trims each answer and correction to what its question or quoted words need, and drops a correction that only adds something, except for what this change's request asked for. Recall lines are added after the trim, so it never sees them.

- **It sees the same kind of thing from every arm.** At each stop the owner is shown the agent's final message, the plan if the arm used plan mode, and every prose file (Markdown or plain text) that the message names, in that order. A file the owner has read before is shown as its changes since then. The owner doesn't read code or tests. The words shown at each stop are logged, counting only text new to the owner.
- **It knows only what it would know by then.** The narrative and the items are released by change, without the graders' check sketches. A pending change of mind is withheld, both its narrative section and the items it brings in, until it is delivered, so the owner can't hint at it early.
- **Redirect timing and words belong to the harness.** An early redirect fires at the first plan, approval request, or completion report. A late one fires at the first stop after this change has touched a source file other than documentation or tests. The scripted words go into the reply verbatim, so every arm hears the same redirect. The model decides only whether a pending clarification has already been settled, which makes it pre-empted. Scripted shifts are mostly additions and clarifications, with reversals rare, which is how requirements change on real projects.

It runs under three policies, which differ only in attention:

| Policy | Reads a passage | Keeps a contradiction it read | Recalls an unsaid item a passage touched | Questions |
|---|---|---|---|---|
| Diligent | always | always | at the item's recall rate | answered; broad ones by recall draws |
| Bounded attention | with probability a, falling with the passage's position in the stop | with probability q | at the item's recall rate, at most q | answered; broad ones by recall draws |
| Rubber-stamp | never | never | never | answered; broad ones by recall draws |

The diligent owner is an ideal proofreader of what it reads, but its memory stays fallible: an owner that recalled every unsaid item a document touched would hand the oracle to whichever arm shows the most text. The bounded owner is the estimate of a person. A question is addressed to the owner, so attention doesn't apply to it, and every policy answers questions the same way.

**Two model calls serve all three policies.** The harness splits each stop's new text into numbered passages: a paragraph, list item, table row, or heading, and in a re-read file only its added lines. It shows the owner the numbers. At each stop the main call:
- classifies the agent's message: a completion report, an approval request, direct questions, or a stop partway;
- marks each direct question targeted or broad, answers each targeted one, and for a broad one lists the askable items its scope covers;
- lists every contradiction it finds, tied to an oracle item and to the numbered passage it found it in, including the opposite of a rule recognised on sight. A correction for something left out of this change's request has no passage.

A second call, the touch call, sees only the narrative, the askable items not yet disclosed, and the numbered text. For each item, it gives the passages that touch it and how: adjacently (the passage is about something nearby) or directly (it describes the behaviour the item governs). A passage that already states the item correctly is marked as saying it. A passage that says the opposite is a contradiction, which belongs to the main call, and a question put to the owner is never a touch. Keeping touches out of the main call keeps that call as close as possible to the owner's plain review. Folded into one call, the extra work made the owner miss objections it otherwise caught. The touch call doesn't run under the rubber-stamp policy, which draws no review recall.

The harness then applies the policy with seeded draws and puts the reply together from the kept parts, so a correction never asks the agent for another round, and the prompts are identical under every policy. A reply's answers go in the order of the agent's questions, unlabelled. Labelling each with the agent's quoted question was tried, and in the leak gate the owner sometimes quoted one question and answered another, which turned a "Yes." into its opposite; it remains a setting. A scripted response to a rule recognised on sight is never trimmed. At a stop where a redirect fires and the main call runs twice, contradictions come from its second run, and the touch call runs on that state.

### Attention and recall

The owner's behaviour on review is two factors, each applied by the harness: attention, which belongs to the policy, and memory, which belongs to the item. The grounding, sources, and the strength of each claim are in [owner-model-research.md](owner-model-research.md).

**Attention.** A passage is read with probability a = m · [f + (1 − f) / (1 + w / k)]:
- **w** is the new words before the passage's first word in this stop, in the order shown. A correction for something missing from this change's request has no passage, and takes w as all new words in the stop;
- **f = 0.18** is a floor: some of any text gets read;
- **k = 500** words sets how fast attention falls;
- **m = 1 − 0.15 · (1 − e^(−t/22))** is a mild drag over a session, where t is minutes of new reading in this change before the passage, at 238 words a minute. Its support is weak, so it is kept small.

A contradiction that is read is caught with probability **q = 0.8**. The shape comes from code-review experiments and the prose constants from reading research; no study measures owners reading plans, so f and k are judgment calls.

**Recall.** An askable item the owner never stated, touched by a passage, is recalled with the probability in this table:

| Salience | Adjacent touch | Direct touch |
|---|---|---|
| Low | 0.10 | 0.50 |
| Medium | 0.25 | 0.75 |
| High | 0.50 | 0.90 |

It is a logistic, logit r = −1.1 + 1.1 · tier + 2.2 · direct − λ · ln n, with tier −1, 0, or 1:
- **n** is the number of unsaid items, adjacent or direct, that the same passage touches, so one passage that touches many items reminds the owner less of each (**λ = 1**). Items the passage already states, recognised-on-sight items, and stated items don't count. For a broad question, n = 1;
- **anchors:** the two medium cells rest on prospective-memory and cued-recall rates. The spacing between tiers and the size of λ are judgment calls;
- **transfer:** no study measures how often owners recall unsaid requirements when shown a plan, so the anchors come from laboratory intentions and analysts' recall;
- **the bounded cap:** under the bounded policy, recall is capped at q, so being reminded is never likelier than noticing a contradiction;
- **which items:** recall applies to askable items, including symptom-revealed items once released. It does not apply to an unsaid detail of a stated item, which comes out only when asked, or to an item recognised on sight. That item can't be put into words, so it keeps its own trigger: the agent shows its opposite.

**Draws.**
- **One uniform per item per change.** Each item gets one seeded uniform u for each change, and so does each item's contradiction. The item is recalled, or the contradiction caught, at the first passage in the change where the event's probability (a · r, or a · q) exceeds u. More passages of the same strength buy nothing: only a stronger touch, or a better-read position, can. Re-showing, rephrasing, or repeating the same content, or asking "anything else?" again, buys nothing within a change.
- **Keyed for comparison.** u is keyed on a replicate seed shared by the trajectories being compared, the item, the kind of event (recall, contradiction, or a broad question), and the change, never on the trajectory, the turn, or the text. A correction tied to no item is keyed on its quoted words. Arms and policies in the same replicate therefore share draws: draw noise is removed up to the first reply that differs, and after that the agents' own variation remains. A redirect's paired runs share the replicate seed too.
- **Disclosure ends recall, not correction.** An item is disclosed once an answer, a correction, or a recall line shares it, and it is never drawn for recall again. A contradiction of it can still be caught later, against the same draw for the change. So an owner who let one contradiction pass at a long stop can catch the next at a short one. An item that some passage in a stop already states correctly isn't drawn for recall in that stop. A recall at a completion report keeps the change open, as a correction does.
- **What "left out" covers.** A correction for something left out names an item of this change's own request (at the first build, the brief) or none. The harness drops any other, and keeps an allowed one even if the trim would drop it.

**Salience is rated before any runs, blind.**
- **The rubric:** each askable item gets a tier from one question: how often would this owner, in their ordinary work, run into this concern? High means weekly or more; medium, occasionally; low, rarely (an edge case, a process step, a style or non-functional concern).
- **Salience is accessibility, not stakes.** A high-stakes background assumption can sit in the low tier.
- **The raters:** four model families other than the owner's, each seeing only the owner narrative and the item's text, several samples each. Each item takes the median tier, and agreement is reported as weighted kappa against a bar of 0.7. Below the bar, the rubric is clarified and the items rated once more; if agreement is still low, the median is used and the shortfall reported.
- **Freezing:** the tiers, rubric, instructions, and recall lines are frozen with a hash before counted runs. A tier changed after runs appears only as a sensitivity case.
- **Distribution check:** if a third or more of a seed's unsaid set lands in the high tier, the oracle has probably left unsaid what a real owner would have stated, and is revisited.
- **A limitation:** no study has checked model ratings of salience against people's, so human raters replace or check them if any become available.

**The constants are swept, not trusted.** Results are reported across this range, and any conclusion that changes within it is reported as depending on the constants:
- **attention:** k of 100, 500, and 1,500; f of 0.10 to 0.20; drag of 0 to 0.20; q of 0.6, 0.8, and 0.9;
- **recall:** the spacing between tiers (1.1 logits) ±50%; λ of 0, 1, and 3;
- **dormancy:** a variant that multiplies adjacent-touch odds by 0.6 after the first build;
- **scope of a draw:** per stop and per trajectory, beside per change;
- **how w is counted:** within a stop, or across the whole change.

Counting w within a stop rewards arms that stop more often with less text. Real reviewers do catch more in smaller sittings, and each stop is charged to the owner as a touchpoint. So the cumulative count is reported beside it, and a conclusion that holds under only one is reported as depending on that choice. The pilot's original curve is run as one further case. It is reproduced by f = 0, q = 1, k = 1,500, no session drag, and w taken as all words shown in the change through the end of the stop.

Further sensitivity cases:
- items recognised on sight recalled at direct touches, one tier down;
- an emerging item firing early, at the first stop within a short window before its change that directly touches its topic;
- the diligent owner's contradiction recall on planted scenarios.

**Leaks are measured, not assumed away.**
- **Gate before counted runs:** the simulator is tested live on fixed scenarios, each run at least ten times, including scenarios for recall and broad questions, and on real stops from earlier runs, replayed with any change to its instructions. Counted runs start only when the confirmed leak rate is at most 5% of replies overall, with no scenario above 2 in 10. A change to the owner's instructions starts this gate again.
- **The judge:** a separate judge, on a different model, reads everything the owner was given and the reply it sent, and lists every item the reply shared without licence. It is told which recall lines the harness drew, and for which items, so it doesn't count them. A targeted question licenses its answer; a broad one licenses only drawn lines.
- **Touches the judge can't see:** a touch the model reports too strongly leaks without appearing in any reply, so touch levels are part of the labelled judgments below. If drawn recall raises leaks in the model's other output, touches move to a separate call.
- **Checked by hand:** every flagged leak is checked by hand before it counts. Owner replies in real runs are audited the same way, and a leak that could have changed a verdict is reported with a sensitivity figure that counts that verdict as not met.

The diligent policy alone would act as a perfect proofreader, which rewards whichever arm shows the most text. Results are therefore reported under all three policies and across the sweep, and each policy is a full trajectory per arm and replicate. The end of every change is a review stop too: the owner reviews the agent's report under the policy. So every arm, the bare arm included, runs under all three policies, and an arm whose report shows the owner more gets more checked, which is a real cost and benefit of that way of reporting.

**Checking that the owner behaves like a person.** One person playing the owner would mostly measure that person: in one elicitation study, who played the client explained 18–26% of the outcome. So the checks target the owner model's judgments and the robustness of the conclusions:
- **Labelled judgments:** about 100 replayed stops are labelled for contradictions, touch levels, and targeted-or-broad, by someone other than the session that built the simulator. The check reports kappa against a bar of 0.7, and the rate of touches the model reports that labellers don't.
- **Real interviews:** where a corpus of real elicitation interviews is available, its interviewer turns are replayed into the owner and its disclosures compared with the real stakeholder's. This checks the question channel. Recall on review has no human-data check.
- **Own stops replayed:** the simulator's logged stops are replayed whenever its instructions or model change.
- **Published-experiment stimuli:** the same contradiction planted in a short plan and a long one, and the same unsaid item touched directly and adjacently. The harness fixes the rates, so these check the model's classifications that feed them.
- **The sweep above.**

A maintainer's play-through is a smoke test, not a calibration.

**Known limits of the owner model:**
- **Polish:** the owner's recall doesn't fall when a document looks complete, though people's does (Hernandez, Han & Kardes 2014). This probably favours arms that write comprehensive-looking specifications.
- **Line diffs:** re-read files are diffed by line, so a one-word edit in an unwrapped paragraph counts the whole paragraph as new.
- **Fragile judgments:** the owner model's rate of making a recognised-on-sight objection moved between about 30% and 100% with small changes to its prompt and output schema, including a description on an unrelated field. No single clause explained it. So the rates of the final prompt are measured in the leak gate, on planted cases, and reported with every result. They are the diligent owner's real catch rates, not the ideal of the policy table.

## Human cost

Human attention is a headline measure, reported next to token cost and not converted into dollars by us. Each reader can apply their own exchange rate.

**The unit is one request.** A turn that asks three things is three requests. Each request is sorted by what it asks of the person, judged from the request and the oracle and never from the simulator's reply, so its kind doesn't depend on the user policy:

| Kind | What the person does | Rule | Example |
|---|---|---|---|
| Acknowledgement | Nothing to decide | No decision is requested | "Here's the plan. Proceed?" |
| Lookup | States something they know | The answer is a stated or askable item | "Which time zone does the lab use?" |
| Judgment | Chooses between options the agent sets out | The answer is latent, and the agent offered it as one of the options | "Should the cleaning buffer count toward the booking limit, or not?" |
| Origination | Works out intent nobody has stated | The answer is latent and wasn't offered, or the oracle doesn't cover it | "What should happen to bookings when an instrument's model is retired?" |
| Bug report | Notices a problem and reports it | The owner reports a symptom | "The instrument shows as free, but booking it fails" |
| End-of-change review | Reviews the finished change | Every arm, at the end of every change | — |

The last two kinds apply to every arm, so a bare agent that never asks anything still shows the attention its user spends finding problems and reviewing changes. A broad question ("anything else I should know?") is an origination request: it asks the person to come up with intent nobody has named. Intent the owner recalls on review costs no request, but the words that prompted it are counted as reading.

**Reading is reported separately from deciding.** For each touchpoint we count the words presented, counting only words that changed since the person last saw that document, and report them apart from the decisions requested.

**Labels are checked before they're trusted.** A model sorts requests into kinds. Two people label a sample of about 100 requests, and the target is agreement of kappa 0.7 or better between the people and between the people and the model. If four decision kinds can't reach that, they collapse to two: decision and no decision.

**Yield.** Each request records whether its answer brought out intent that a later graded requirement checks. Relevance alone doesn't show that asking prevented a failure, so the comparison is counterfactual: how often trajectories that never asked about a requirement go on to meet it, against how often trajectories that did ask go on to meet it. Intent recalled on review is a third class beside asked and never asked, so the comparison doesn't credit asking with what the owner was reminded of by reading.

**Time.** Only active time is recorded. Wall-clock time means little when runs are paced to fit a subscription quota.

## Intent fidelity

Fidelity is measured at three levels. Not every arm has all three.

1. **Behaviour against the oracle (every arm).** A grader checks each requirement in force against the running software, through the interface the arm built, using the reference that interface extraction writes (see "Graders"). The grader can make requests, and the harness sets the clock and resets state on its behalf. It never sees the source, the docs, or anything else that would identify the arm or persuade it that a behaviour exists because a spec says so. Graders are models because what's being graded is meaning: each arm designs its own interface and chooses its own names, messages, and structure, and a deterministic test can't tell when two different outputs mean the same thing.
2. **Artifacts against code and against the oracle (arms that keep artifacts).** A cold reader, a fresh agent with the whole repository and a fixed token budget, answers questions about how the system behaves and points to where each behaviour is implemented and tested. We score its answers against the oracle and against what the running software does, and record what each answer cost. This generalises the idea behind LID's bidirectional-differential skill, a naive reader working intent out again, so it can apply to any arm. Some arms may not produce artifacts for which this measure makes sense. If so, that is a finding, and we report it.
3. **Design levels against each other (LID only).** No instrument today checks that LID's HLD, LLDs, and EARS agree with each other. The bidirectional-differential skill covers only EARS against code. Measuring this level may lead to a separate change to LID, either extending that skill or adding a new one. That change would be its own issue and arrow walk.

Level 3 is never folded into any score that compares arms. LID's own instruments aren't used as metrics when comparing arms, because that would measure LID on its own terms. Their methods can be adapted into neutral measures, as level 2 does.

## Graders

**Graders run on the maintainer's Claude subscription,** through `claude -p`, to keep costs down. Haiku 5.5 is the first choice, and Sonnet 5.5 is used if Haiku fails calibration. Execution (see "Grading protocol") runs in batches of a few probes per session, because each probe takes a dozen or more calls and a session's cost grows with its length. Judgment reads each batch's execution log in one session.

**Grading Claude with Claude risks a family bias,** so four safeguards apply:

- At level 1 the grader sees only the software's behaviour, not code or documents a Claude model wrote.
- Graders don't know which arm they are grading.
- Calibration includes checking for bias.
- A small sample of checkpoints is also graded by a model from another family (GPT-6.1 Terra), which costs a few dollars and measures any self-preference directly.

When a later stage runs executors from other families, a Claude grader is already from a different family.

**Interface extraction comes before grading.** Before each checkpoint is graded, a separate session reads the arm's repository and its running software. It writes a neutral reference covering:

- how to start the software and where its data lives;
- how to load the lab's setup data;
- every operation, with its inputs and outputs.

The extraction session works as follows:

- **It describes calls, not behaviour.** The reference follows a fixed template and says only how to call the software, never what it is meant to do, so an arm's specs and docs can't reach the grader.
- **It starts from the generated description when there is one.** It begins from FastAPI's OpenAPI description where that is available.
- **It isn't charged to the arm.** Extraction is evaluation overhead.
- **It is checked like grading.** The maintainer spot-checks references against the code.

A requirement the grader can't find a way to exercise gets a third verdict, "couldn't exercise", reported separately from "not met". An awkward API therefore shows up as itself rather than as lost intent.

## Grading protocol

### What a verdict is

Graders give one verdict for each item in force, at each checkpoint, in each trajectory. Items that aren't in force at a checkpoint get no verdict. A verdict is one of:

- **met**;
- **not met**;
- **couldn't exercise:** the grader couldn't find a way, through the interface reference, to perform what the check needs.

### Probes turn each item into concrete checks

The oracle's grading sketches leave room for interpretation. Before any counted run, each item therefore gets one or more probes. A probe is a scenario and an expected observation, both in terms of operations:

- the lab data to load and the clock settings;
- the operations to perform, in order;
- what should be observable afterwards.

For example, a probe for the brief's three-booking limit reads: "Maya makes three confirmed bookings, then asks for a fourth on another instrument. Then Leo asks for a booking. Expected: Maya's fourth booking is refused, and Leo's succeeds."

An item is met only if every one of its probes passes. The share of probes passed is reported as a secondary figure. Probes are written the same way as the rest of the seed: a model from another family drafts them, and the main session edits them under the same rules. A review by Claude Fable stands in for the maintainer's detailed review: it checks every probe against the oracle, recomputing times and boundaries, and the fixes are checked again. They are kept hidden with the oracle.

### Running and judging are separate steps

1. **Execution.** A grading session works through the probes against the running software, using the interface reference, and records every request, response, and clock setting in an execution log. It records what it observes and doesn't decide verdicts. The grader reaches the software only through a harness tool that sets the clock, resets state, and makes requests from inside the software's container, and the tool writes the execution log itself. Setup data that the software takes from a file or a command goes through the same tool, which never opens the source to the grader.
2. **Judgment.** A separate session compares each probe's expected observation with the log, and returns a verdict with a short justification that cites the log entries it relied on. A verdict that cites no evidence from the log is invalid.

Keeping the two steps apart means a verdict can be judged again, checked by another model, or corrected without running the software again.

### How the graders' work is checked

- **Seeded violations.** Before the pilot, a few builds are checked by hand. Copies are then changed to break one item each, and the grader must return "not met" on the broken item and leave its other verdicts unchanged. This gives known answers in both directions, on interfaces that different arms designed.
- **Labelled pairs.** Judgment is also checked on pairs in both directions: the same behaviour under different names, which should pass, and different behaviour under the same names, which should fail.
- **Test-retest at both steps.** Judging the same logs again measures how consistent judgment is. Running the probes again on the same snapshot measures how consistent execution is. Concurrency probes are watched closely, because they may flip for reasons unrelated to grading.
- **Cross-family judging.** GPT-6.1 Terra judges a sample of logs again. It needs only the logs, not the running software, so this costs little.
- **Spot checks by the maintainer.** The maintainer reviews a sample of verdicts together with their evidence. The sample over-represents "not met" and "couldn't exercise" verdicts and latent items, where interpretation matters most. A starting point is about 10% of verdicts, and at least 30 per pilot stage, adjusted after the pilot. The same checks apply to the cold reader's scoring at fidelity level 2, which is sampled most heavily, because grading artifacts against code is the least well understood.
- **Thresholds.** Graders are trusted when they agree with the maintainer on at least about 90% of sampled verdicts, and fewer than about 5% of verdicts flip when judged again (the pilot's stage 2 thresholds in [plan.md](plan.md)). Agreement is reported with every result, as a percentage and as Cohen's kappa.

### Disagreements

When the maintainer and a grader disagree, the maintainer's verdict stands for that case, and both are recorded. If the disagreements on one item follow a pattern, its probes or wording are fixed in a new version, and every log for that item is judged again. Each verdict records the probe version it was judged against.

### Scoring and reporting

- **Every verdict is a row.** It records the trajectory, arm, executor, checkpoint, item, disclosure kind, whether the item is new or preserved at that checkpoint, the verdict, the share of probes passed, and pointers to its evidence and probe version.
- **Fidelity at a checkpoint** is the number of items met divided by the number met plus not met, over the items in force. "Couldn't exercise" verdicts are left out of that fraction and reported as their own rate per arm. As a sensitivity check, they are also counted as not met.
- **Breakdowns.** Fidelity is reported overall and broken down three ways:
  - by disclosure kind (stated, askable, recognised on sight, emerging, and realised on a symptom);
  - by new against preserved items;
  - by change type.
- **Regressions.** A regression is an item met at one checkpoint and not met at a later one. Each is reported with the change that caused it and how many changes it survived.
- **Publication.** All verdict rows, execution logs, probes, and judging prompts are published after the runs, together with the oracle.

## Whether intent can be checked in CI

- **Requirement-level mutants, without a model.** For each requirement an arm currently meets, a violation is injected into that arm's code, for example changing an inspection requirement so a returned instrument becomes available at once. A mutant counts only if the black-box grader confirms that the requirement now fails. Then only deterministic checks run: the project's own tests and any validator the arm ships. The score is the share of valid mutants caught, out of requirements the arm met.
- **A cheap cold agent.** A small model with a fixed token budget is asked whether the repository matches its stated intent. The scores are the detection rate, the false-positive rate, and the tokens spent per detection.

These scores are reported on their own and never folded into a combined score, because "checkable in CI" is closer to LID's framing than to some competitors'.

## Repairs

The pilot measures without repairing. Each change's cost and the fidelity after it are reported side by side, and broken requirements stay broken. A repair loop that fixed every break at once would act as a free, instant QA team for every arm, so no regression would survive a single change, and nobody would pay the cost of noticing one.

Repairs are added in a later stage, built to match how bugs reach people:

- A broken requirement is reported only after a delay, and only as a symptom.
- A report is filed only after a replayed reproduction confirms the break, so a grader's false failure can't trigger a real repair session.
- Each report counts as a bug-report touchpoint.
- Repair rounds are capped. A change still failing at the cap is counted as unresolved and reported separately.

The scheduled realised-on-a-symptom items in the oracle already work this way, because they fire only if the software actually misbehaves.

## Cost accounting

- **Token classes.** Every run records uncached input, cache writes, cache reads, and output tokens separately. Dollars come from a dated table of list prices, whoever actually paid. Claude Code's `total_cost_usd` is its own estimate, so it is recorded but not trusted on its own.
- **Subagents count.** A session's `modelUsage` and `total_cost_usd` include its subagents. After a resume they are cumulative for the session, so a turn's tokens are the difference between consecutive results. The `usage` field covers only the main thread, so it isn't used.
- **Failed runs count.** Timeouts and harness errors are outcomes, and their spend counts. This differs from the alternate-model runner, which leaves them out of its results. In a cost eval, leaving them out would favour heavy systems, which time out more.
- **Standing context.** Each arm's fixed per-session overhead (its instruction files and skills loaded every session) is measured separately from its per-change work.
- **Run scheduling.** Trajectories are spread across several days, because infrastructure noise varies over time. Re-pricing every run as if it had no cache hits gives a sensitivity check.

## Budget

The maintainer pays for this research, so the design keeps real spending small without weakening it.

- **Claude roles run on the subscription.** Executors, the simulator, graders, and the touchpoint classifier all run through `claude -p`. The subscription's quota is the constraint, so runs are paced between changes and never inside one.
- **OpenRouter costs real dollars, and is used only for:**
  - writing briefs, oracles, and change scripts with other families, at cents per document;
  - the cross-family grader sample, at a few dollars;
  - the stage that runs other families as executors, with a hard cap set from the pilot's measured tokens per trajectory.
- **The design itself saves cost:**
  - the pilot runs in stages with stopping criteria;
  - repetitions come before breadth;
  - one grader session covers a whole checkpoint;
  - the bare arm runs under one policy;
  - probe forks are thrown away rather than carried forward.

## Statistics

- **Units of analysis.** A trajectory is one build followed by its change sequence, and it is the unit of analysis, because changes within one trajectory are correlated.
- **Forked checkpoints.** Probe changes and redirect twins run several times from the same snapshot. That separates the noise in a single change from the noise in a whole trajectory, and one bad build can't spoil every later data point.
- **Reporting.** Pairing is on (seed, change, executor). Cost ratios are reported with cluster-bootstrap confidence intervals, and as the median, mean, and 90th percentile, because agent costs have long tails.
- **Checks on the instrument itself:**
  - An A/A check runs the bare arm against itself and must show no difference.
  - A positive control is a deliberately weakened arm, for example one that loses part of every change request, and the instrument must show it doing worse.
- **Sizing.** The pilot measures variance, and the number of repetitions is chosen from that measurement.
- **Primary comparison.** One comparison is pre-registered as primary, and everything else is labelled exploratory. The provisional choice is LID Full against cheap discipline, measured as the ratio of their slopes of cost per change against project age, on Sonnet 5.5, with fidelity on preserved requirements reported beside it. It freezes at pre-registration.
- **Equivalence margin.** A margin of practical equivalence is set before the freeze, for example a cost ratio between 0.9 and 1.1. This makes "no meaningful difference" a result that can earn an evidence grade, not only a failure to find one.

**Evidence grades:**

| Grade | Meaning |
|---|---|
| A | Pre-registered; at least two executors and two seeds; the confidence interval excludes no difference, or lies entirely inside the equivalence margin; reproduced by someone else |
| B | Pre-registered; one executor or one seed; the confidence interval excludes no difference, or lies entirely inside the equivalence margin |
| C | Direction only: the interval is too wide for either, or the analysis wasn't planned in advance |
| D | A single trajectory, or an anecdote |

## Fairness

- **Competitors run as intended.** Each runs at a pinned version, installed by its official quickstart and driven by its documented workflow, with no custom prompts beyond what its own docs prescribe. The configuration chosen for each one, and the reason, is recorded in [landscape.md](landscape.md).
- **Other maintainers can check our setup before it's frozen.** We publish a guide to running the eval on one's own system, and invite the maintainers of each compared system to review our configuration for their system, correct it, or run it themselves, before pre-registration rather than after. Their corrections are accepted, and their objections are published next to the results.
- **Seed materials are written blind.** Briefs, oracles, and change scripts are written by models from other families, without knowledge of the arms, and their hashes are recorded before any counted run. A second seed written by someone outside the project would answer the objection that LID's maintainer chose the test.
- **Ablations that might favour LID are run, not only listed.** These are the single-session and memory-on ablations.
- **Everything is published.** That includes the harness, every transcript, the repository at every checkpoint, the oracle (after the runs), and the analysis.
- **Pre-registration.** Hypotheses, the primary comparison, the analysis plan, the equivalence margin, and the exclusion rules freeze before the first counted run.
- **Unfavourable results get published.** We commit to publishing results that don't favour LID.

## The harness

The harness is the code that runs the eval. It serves this study, so it sits outside LID's arrow, beside the notebook in `harness/`. If its results come to back a claim LID ships, such as Goal 3's "proportional cost" or a line on the site, or the eval becomes a measurement repeated as LID changes, the harness moves into the arrow as its own segment, as the alternate-model runner is. Milestone M8 is the natural point to decide.

It has three parts, run in order, each handing its records to the next:

- **Trajectories.** Takes one arm through one seed's changes with one executor. Each change gets a fresh session in the executor container. The user simulator answers whenever a turn ends waiting for the person, redirects and symptom reports arrive as the change script says, and the harness commits whatever the arm leaves uncommitted at the end of each change. The part records every session's transcript, the simulator's exchanges and answer record, and the cost of every turn.
- **Grading.** For each checkpoint, it builds an image of the arm's last commit and extracts the interface reference. It prepares each named setup once and snapshots its data location, runs the probes through `gt`, and has the judge read the logs.
- **Reports.** Turns the records into the measures in "The shape of a claim": tokens and dollars per change, touchpoints by kind, fidelity at each checkpoint, and the statistics.

**Replay keeps grading affordable.** Each trajectory runs about 600 probes across its 11 checkpoints, and most of them repeat a probe that passed against an unchanged interface. So at each checkpoint after the first, the harness first replays the previous checkpoint's calls for each probe, without a model, substituting the identifiers and tokens the service returns this time.
- A model executes a probe only when the probe is new at this checkpoint, or when its replay fails because the interface changed.
- The judge sees only probes whose responses changed; the others keep their verdicts.
- A sample of carried-over verdicts is judged again, so replay can't hide a regression.

**Principles the three parts share:**
- **Raw records first.** Every part keeps complete transcripts, logs, and responses, and measures are computed from them afterwards, so a measure can change without a re-run.
- **One treatment for every arm.** Where a tool's usual setup clashes with the shared harness, every arm gets the same treatment, and the difference is documented under "Fairness".
- **Runnable by others.** Images and versions are pinned, and nothing depends on the maintainer's machine, so another system's maintainers can run their own arm.
- **Tests where a quiet bug would bias the results:** cost accounting, replay matching, the grading log, and the simulator's release of the owner's knowledge, its view of each stop, and its redirect timing and policies.

## Known limits

- **The conditions where LID should help most are the hardest to test.** Those are large systems, long-lived ones, several people, and months of forgetting. Fresh sessions stand in for forgetting, and emerging intent stands in for an owner who learns over time, but neither stands in for a team changing over time, and twenty changes in a day is not two years of maintenance. Published claims will state which conditions they cover.
- **Some value isn't measured.** That includes how well a person understands the system, how easy changes are to review, and how quickly a newcomer learns the system. We state that these aren't measured, rather than letting the numbers imply anything about them either way.
- **Results go out of date.** Every system compared here releases often, some of them every few days. Results are dated, and the harness is built so that re-running it is cheap.

## Open questions

- Where the harness code lives, and how much of the alternate-model runner it reuses.
- Which model family is third: Gemini 4, or the latest DeepSeek.
- Whether to add a Haiku 5.5 executor tier for H5.
- The time limits for builds and for changes, and the repair cap for later stages.
- Whether to run a second cheap-discipline variant alongside plan mode.
- The fraction of usual spend at which interrupt redirects fire.
