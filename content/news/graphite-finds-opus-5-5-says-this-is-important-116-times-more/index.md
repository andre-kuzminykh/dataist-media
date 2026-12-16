---
lang: en
title: Graphite finds Opus 5.5 says “this is important” 116 times more
teaser: 'Graphite’s comparison of 10,000 pre-ChatGPT articles with model-written versions finds that AI tells on itself in the details: Claude Opus 5.5 uses “this is important” 116 times more often than human writers, while OpenAI Astra leans on a distinctive way of reframing ideas. The more revealing finding is that familiar habits such as the long dash may fade, but new ones take their place.'
published_at: '2026-10-01T18:14:23.740541+00:00'
listed_at: '2026-10-01T18:14:38.640939+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/10/01/opus-5-5-loves-to-tell-you-this-matters-and-other-ai-writing-tells/
author: neuronium
translation: /news/opus-5-5-obozhaet-povtoriat-eto-vazhno-i-drugie-primety-tekstov-ii/
---

## How Graphite looked for AI patterns

Graphite started with 10,000 articles published before ChatGPT’s release, then had different models rewrite them from short summaries. That approach was meant to reduce the influence of the original wording. Researchers compared the human and model samples for both word choices and broader sentence patterns.

Graphite defined a tell as an expression appearing at least twice as often in AI writing as in human writing. It found 13,000 such expressions.

## Each model has its own tells

Claude Opus 5.5’s strongest tell is “reliable,” which appears 23 times more often in its sample than in human writing. It now avoids the “not X, but Y” construction, but often reaches for another: “it’s more than X, it’s Y.”

Its habit of spelling out significance is even more pronounced. “This is important” appears 116 times more often than in human writing, and “why X matters” appears 92 times more often.

OpenAI Astra has a different set of tics:

```cards
- It often describes a topic as having “another dimension.”
- It softens claims with phrases such as “may bring” or “may provide” a benefit.
- Graphite’s most distinctive label for it is “corrective framing”: describing something as “not just X” or contrasting it with what one would do “instead of relying on X.” These constructions appear more than 100 times as often as in human writing.
```

## The dash is fading; the tells remain

Graphite’s sample suggests developers have responded to complaints about overused em dashes. Opus 5.5 used them 99% less often than Opus 5. Astra used them 88% less often than people did, and Gemini 3.1 Pro had almost stopped using them.

But the overall number of telltale patterns has mostly stayed the same, Graphite estimates. Druk told TechCrunch that models learn to drop their most obvious verbal habits, only for others to surface, with each version developing its own.

That persistence sits awkwardly beside companies’ claims that their models sound more human. When Anthropic released Opus 5.5, it said the model communicated more naturally than earlier versions; early users found its writing clearer and easier to read. OpenAI made similar claims for GPT-6 Sol and Luna, promising clearer prose, less jargon and fewer awkward turns of phrase.

I think the more interesting question is not whether labs can eliminate a particular phrase, but how well they can detect the next one. Druk doubts developers can remove these patterns entirely. His suggestion is that labs have less control over them than they assume: with models containing billions of parameters, they can test only a limited number of possibilities, leaving some habits unnoticed.

The dash may be easy to spot and suppress. The harder problem is that polishing away one recognizable tic does not necessarily make a model’s writing less recognizable.
