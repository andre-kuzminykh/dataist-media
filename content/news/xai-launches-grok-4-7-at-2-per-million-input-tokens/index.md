---
lang: en
title: xAI launches Grok 4.7 at $2 per million input tokens
teaser: xAI has released Grok 4.7 as a coding and knowledge-work model, pricing it at $2 per million input tokens and $6 per million output tokens. The price is closer to Chinese models than to leading Western systems, but independent tests place Grok 4.7 well behind Claude Fable 5.1 and GPT-6. That makes the launch less a frontier-model challenge than a bet that lower operating cost can compensate for weaker performance.
published_at: '2026-09-21T17:08:58.630521+00:00'
listed_at: '2026-09-21T17:09:12.943027+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/xai-launches-grok-4-7-at-bargain-prices-but-benchmarks-reveal-a-wide-gap-to-claude-and-gpt-6/
author: neuronium
translation: /news/xai-predstavila-grok-4-7-po-nizkoi-tsene-no-testy-pokazali-bolshoi-razryv-s-clau/
robots: max-image-preview:large
---

## What xAI shipped

xAI says Grok 4.7 is built on a larger base model, trained for longer with reinforcement learning, and better at checking its own results. The model is available through:

```cards
- Grok API
- Cursor
- Grok Build
```

The pricing is the clearest positioning signal. At $2 per million input tokens and $6 per million output tokens, Grok 4.7 sits closer to Chinese models than to the leading Western models. The source does not establish that the price was set because of the benchmark results, but the combination is hard to ignore.

## The benchmark gap

Artificial Analysis Intelligence Index v4.3.2, an independent index combining ten benchmarks, gave Grok 4.7 a score of 46. Claude Fable 5.1 and GPT-6 led the ranking with 53 points each, leaving Grok 4.7 in the middle.

```figure
src: fig_0.jpg
caption: "Grok 4.7 (black) scores 46 overall, well behind Claude Fable 5.1 and GPT-6 at 53 each. Its two highest reasoning levels appear to perform about the same. | Image: Artificial Analysis"
source: "Source: [the-decoder.com](https://the-decoder.com/xai-launches-grok-4-7-at-bargain-prices-but-benchmarks-reveal-a-wide-gap-to-claude-and-gpt-6/)"
```

The gap becomes larger when the task involves AI agents writing code. In Terminal-Bench 4.0:

```cards
- Grok 4.7 scored 26%
- GPT-6 Astra scored 60%
- Claude Fable 5.1 scored 55%
- DeepSeek V4.1 Flash scored 27%
```

```figure
src: fig_1.jpg
caption: "Grok 4.7 scores 26 percent on Terminal-Bench 4.0's agentic coding test, far behind GPT-6 Astra (60 percent) and Claude Fable 5.1 (55 percent). | Image: Artificial Analysis"
source: "Source: [the-decoder.com](https://the-decoder.com/xai-launches-grok-4-7-at-bargain-prices-but-benchmarks-reveal-a-wide-gap-to-claude-and-gpt-6/)"
```

That last comparison matters. Grok 4.7 is not only behind the two leading models; it was also beaten by the cheaper DeepSeek V4.1 Flash, which scored 27%.

## A cheap model with an expensive question

My read is that xAI is selling Grok 4.7 on access economics rather than benchmark leadership. Lower token prices can matter to developers running large workloads, but the agentic coding result cuts directly against the model's stated role. A system intended for programming has less room for weakness when it must plan, execute and verify work across a terminal.

The announcement is quiet about the trade-off xAI expects customers to make. It explains the training changes and lists the platforms, but it does not show how much performance users give up for the lower price. For simple or high-volume workloads, that may be acceptable. For autonomous coding, the numbers suggest that price alone does not close the gap.

The practical tension is now clear: Grok 4.7 is easier to afford, but the tasks most likely to justify using an advanced model are where its disadvantage is largest.
