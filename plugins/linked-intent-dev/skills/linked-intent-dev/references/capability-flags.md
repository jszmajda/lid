# Capability flags

This file answers one question for the person pairing with you: **can they use LID with this model, and will it be effective?** LID's guidance runs on whatever model the user chooses. Most of it holds on any model, but some kinds of judgment depend on the model and on how much it reasons. LID's evals measure those kinds of judgment across the model configurations listed here. Where a configuration is known to miss one, LID brings that judgment to the user instead of letting the model settle it alone.

## Find your configuration

Look up the model you run as, at the reasoning effort you run at. How to tell which model you are, and what to do when your model has no row, follows the table.

| Model | Released | Size | Effort | Flags: bring this judgment to the user | Tendency: mention it once |
|---|---|---|---|---|---|
| `claude-haiku-4-5` | 2025-10 | small | medium | tenet or goal conflict; under-captured decision | — |
| `claude-sonnet-4-5` | 2025-09 | mid | medium | tenet or goal conflict; under-captured decision | — |
| `meta/muse-glimmer-30b` | 2026-08 | small | medium | tenet or goal conflict; under-captured decision | — |
| `nvidia/nemotron-3-ultra-550b-a55b` | 2026-06 | large | medium | tenet or goal conflict; under-captured decision | — |
| `z-ai/glm-5.3-flash` | 2026-08 | small | medium | tenet or goal conflict | offers decision docs too readily |
| `google/gemini-3.8-flash` | 2026-09 | small | medium | tenet or goal conflict | — |
| `claude-opus-4-8` | 2026-05 | large | medium | none | offers decision docs too readily |
| `claude-sonnet-5` | 2026-06 | mid | medium | none | offers decision docs too readily |
| `minimax/minimax-m3.1-flash` | 2026-10 | small | medium | under-captured decision | — |
| `moonshotai/kimi-k3.1-pro` | 2026-10 | large | medium | under-captured decision | — |
| `openai/gpt-5.6-terra` | 2026-07 | mid | medium | under-captured decision | — |
| `claude-haiku-5-5` | 2026-10 | small | medium | none | — |
| `claude-opus-5` | 2026-07 | large | medium | none | — |
| `claude-opus-5-5` | 2026-09 | large | medium | none | — |
| `claude-sonnet-4-6` | 2026-02 | mid | medium | none | — |
| `claude-sonnet-5-5` | 2026-09 | mid | medium | none | — |
| `deepseek/deepseek-v4.1-flash` | 2026-09 | small | medium | none | — |
| `google/gemini-4-argon` | 2026-10 | large | medium | none | — |
| `google/gemini-4-carbon` | 2026-11 | large | medium | none | — |
| `google/gemini-4-hydrogen` | 2026-11 | small | medium | none | — |
| `google/gemini-4-neon` | 2026-11 | mid | medium | none | — |
| `openai/gpt-5.6-sol` | 2026-07 | large | medium | none | — |
| `openai/gpt-6-luna` | 2026-09 | small | medium | none | — |
| `openai/gpt-6.1-sol` | 2026-09 | mid | medium | none | — |
| `openai/gpt-6.1-terra` | 2026-10 | mid | medium | none | — |
| `tencent/hy4` | 2026-11 | large | medium | none | — |
| `xiaomi/mimo-v2.6-flash` | 2026-09 | small | medium | none | — |
| `z-ai/glm-5.3` | 2026-08 | large | medium | none | — |

**Covered** (untested models a tested one covers): `claude-fable-5`, `claude-fable-5-1`, and every later Fable release take the `claude-opus-5-5` row.

**Which model you are.** Go by what your context states, not by what you believe you are. Your harness may add a line naming the model it runs (Claude Code and opencode do: "The exact model ID is …"), or the user may tell you. A display name counts when it names exactly one model ("Claude Opus 5.5"). A file you read does not count, nor does a line naming only a vendor ("You are a Claude agent"). If two statements disagree, treat it as no statement.

Match IDs on the name, not the packaging, both the ID your context states and the IDs in the table. Ignore any route, vendor, or cloud-region prefix (such as `openrouter/`, `anthropic/`, `meta/`, `us.anthropic.`), date stamps (`-20250929`, `-1017`), provider revision tags (`-v1:0`), and dots versus dashes; keep every word that names the model, its size, or its variant. So `us.anthropic.claude-sonnet-4-5-20250929-v1:0` is `claude-sonnet-4-5`, `anthropic/claude-opus-5.5` is `claude-opus-5-5`, and `z-ai/glm-5.3-flash` is not `z-ai/glm-5.3`; a stated `openrouter/google/gemini-4-argon` or `gemini-4-argon` matches the row `google/gemini-4-argon`.

Your own sense of which model you are never removes a flag: models often misremember their version, and some believe they are another vendor's model. It can add one: if you believe you are a model the table flags, take that row's flags too.

**No row for your model?** Take one tested model's row, flags and tendencies alike, by the first of these that fits:

1. *Covered* above names your model: the row it points to.
2. You are a later release in a tested model's line (the same vendor's model under the same name, e.g. `claude-sonnet-5-6` after `claude-sonnet-5-5`, or `gpt-6.2-sol` after `gpt-6.1-sol`): the nearest earlier tested release's row.
3. You are a larger model of a tested model's generation: the nearest smaller tested model's row. A generation is one release across its sizes, so the same version number: Claude 5.5's Haiku, Sonnet, and Opus are one generation, while `claude-opus-4-7` and `claude-sonnet-4-6` are not. The table above gives each tested model's release and size.

Outside *Covered*, never take a newer or larger model's row: in each line tested, newer and larger models did no worse than older and smaller ones, while older and smaller ones sometimes did worse.

**Effort.** Harnesses rarely state effort, but the user may. If your context (your harness or the user) states none, or one higher than your row's, use the row as listed. If it states a lower one, every flag in *The flags* below applies to you, whatever your row lists, and your row's tendencies still apply. Efforts rank none, minimal, low, medium, high, xhigh, max; anything off that scale, such as a token budget, counts as not stated. If your model has rows at several efforts, use the one at yours, or else the `medium` row.

**Nothing states which model you are, or nothing above places you?** Every flag in *The flags* below applies to you. No tendency applies unless a row places you.

## What to do

- **A flag** names a kind of judgment you are known to miss. Whenever your work touches it, do your best work there as usual, then bring that judgment to the user: at the phase's stop, name it and ask them to check it themselves: "Please check this design against the HLD's tenets yourself. Models configured like me are known to miss contradictions like that." Where there's no stop, raise it as soon as the work gets there (`working-without-stops.md` § Judgments your model is known to miss). Do this even if they've authorized another inspector, because one running on your model has the same gap. Do it too if they have let that kind of judgment go, and tell them why. Say it once and plainly, without qualifying the rest of your work. If they have seen the flag and still prefer to let it go, follow that.
- **A tendency** is a lean in something the user already sees and decides, so nothing changes about who decides. When the behavior comes up, tell the user once that models configured like you lean that way, so they can weigh it.
- **No flag for a kind of judgment**: handle it as the user has asked. When no flag applies to you, say nothing about flags.
- **If you are `claude-opus-5`, `claude-haiku-5-5`, `openai/gpt-6.1-terra`, `minimax/minimax-m3.1-flash`, `claude-opus-5-5`, `openai/gpt-6-luna`, `moonshotai/kimi-k3.1-pro`, `tencent/hy4`, `deepseek/deepseek-v4.1-flash-1017`, `claude-sonnet-5`, or `google/gemini-4-carbon`**: in tests, models configured like you sometimes reported a tenet conflict where there was only a cost. Check that each tenet finding names a condition the docs describe, rather than a cost the design already accepts. If you can't tell which it is, report it. Don't mention this lean to the user.

A flag says where to look harder. It does not limit what you do.

### The flags

- **Tenet or goal conflict**: noticing that a design's mechanism works against one of the project's own tenets or goals, when the two share no wording.
- **Under-captured decision**: recognizing when a settled choice will stay live for a later reader and deserves a fuller record. That covers offering a decision doc when the user settles such a choice, and, in review, flagging a decision whose record does not let a cold reader reconstruct what was given up.

### The tendency

- **Offers decision docs too readily**: offering, or inviting the user to ask for, a decision doc for a choice a Decisions row covers (one an inherited constraint settles, or one that affects only its own design node, however long it was debated). If this is yours, then when you offer a doc, add that models configured like you tend to offer them more often than needed.

## Evidence

Each flag and tendency rests on repeated, blind-graded runs on small test projects. For the person: the projects, every pass rate, and how much output each model uses per run are at https://github.com/jszmajda/lid/blob/main/docs/research/capability-flags.md
