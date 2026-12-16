---
lang: en
title: OpenAI launches Decisions API and cuts paid plans to three
teaser: OpenAI has launched Decisions API, a tool that turns model judgments into probabilities for yes-or-no answers, a choice among predefined categories, or a score on a scale. The company also cut its paid API plans from five to three. Together, the changes make evaluation easier to package and buy, though the announcement says less about how reliably the API makes those judgments.
published_at: '2026-10-07T16:26:35.668327+00:00'
listed_at: '2026-10-07T16:26:51.921832+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/openai-launches-decisions-api-that-reduces-complex-evaluations-to-yes-no-or-pick-one/
author: neuronium
translation: /news/openai-zapustila-decisions-api-on-svodit-slozhnuiu-otsenku-k-otvetu-da-net-ili-v/
---

## What the API returns

OpenAI cites damage detection in photos, routing customer inquiries and document classification as possible uses. The API also supports a mode that stores no data and use that meets HIPAA requirements in the US and Europe.

```chips
photo damage | inquiry routing | document classification
```

The launch follows a modest burst of interest in “decision-making models” that Jave kicked off in mid-September. The source does not specify how Decisions API performs or compare it with other ways to build these workflows.

## Three paid tiers

OpenAI has replaced five paid API tiers with three: Build, Launch and Grow. Organizations move automatically to the next tier when their total purchased credits reach a set threshold. Monthly usage limits are $500, $5,000 and $200,000, respectively.

I think the more interesting question is what the API’s simplified output hides: the announcement describes the answer formats and example tasks, but gives no accuracy figures. For applications such as routing or damage detection, a clean yes-or-no output is useful only if teams can judge when to trust it. The new tiers make spending easier to navigate; they do not answer that question.
