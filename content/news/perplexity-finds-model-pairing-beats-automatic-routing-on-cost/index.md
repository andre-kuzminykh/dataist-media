---
lang: en
title: Perplexity finds model pairing beats automatic routing on cost
teaser: Perplexity compared two automatic model routers with a setup in which a stronger model delegates some of its work to a cheaper one. On a test of 158 tasks, Gemini 4 Neon paired with Deepseek V4.1-Flash scored 53.1% at a cost of $3.32 per task. OpenRouter Auto Router and TypeSafe’s Jev Router performed worse and cost more. Gemini 4 Neon on its own scored almost as well, but cost nearly twice as much as the pair.
published_at: '2026-12-15T16:09:24.504688+00:00'
listed_at: '2026-12-15T16:09:39.637542+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/perplexity-says-pairing-a-strong-ai-with-a-cheap-one-beats-automatic-model-routers-on-agent-tasks/
translation: /news/perplexity-sviazka-silnoi-i-deshevoi-ii-modelei-spravliaetsia-s-agentskimi-zadac/
---

## Delegating subtasks to a cheaper model beats automatic routing on cost

```figure
src: fig_0.jpg
caption: "On terminal tasks, the pair matched Gemini's solo results at lower cost on TerminalBench 4.1, but at higher cost on TerminalBench Science 0.1. | Image: Perplexity"
source: "Source: [the-decoder.com](https://the-decoder.com/perplexity-says-pairing-a-strong-ai-with-a-cheap-one-beats-automatic-model-routers-on-agent-tasks/)"
```

On terminal tasks, the pair matched Gemini 4 Neon on its own on TerminalBench 4.1, but cost less. On TerminalBench Science 0.1, the pair cost more. The pair also saved money on Perplexity’s own research benchmark, WANDR: almost all the savings compared with Gemini on its own came from that benchmark.

**Test results:**

```cards
- **Gemini 4 Neon and Deepseek V4.1-Flash** — 53.1% at $3.32 per task.
- **OpenRouter Auto Router** with the same models — 41.4% at $7.06.
- **TypeSafe’s Jev Router** — 40.9% at $6.94.
- **Gemini 4 Neon on its own** — 53% at $6.32.
```

Each model pair and each router was tested only once. Perplexity says the stronger model should take the lead: when the roles were reversed, the score fell to 33.5%.

## Debate over the value of multiple agents

Perplexity’s data comes amid disagreement over how useful teams of AI agents are. Vals AI recently found a measurable advantage for such teams in only one of four comparisons. Anthropic, by contrast, advises companies to use one primary agent instead of several supporting agents.

Perplexity itself sells a model-routing product: since November, the company has offered Orchestrator, an API for connecting models from different providers.

**Dataist’s take:** Perplexity’s results show that a particular model pair has an advantage in its tests, but they do not prove that this approach is always cheaper: on TerminalBench Science 0.1, the pair cost more than Gemini on its own. And because each option was tested only once, the results do not establish how consistent the performance is.
