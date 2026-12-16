---
lang: en
title: GPT-6.2 Astra proves a theorem and devises its own proof method
teaser: OpenAI said GPT-6.2 Astra built a formal proof of the 2006 Smoktunowicz theorem without human assistance during the run. A machine can verify it; according to Vals AI, it is the first known proof of the theorem written in Lean. The model chose its own approach because Mathlib, a mathematical library, lacked key foundations of the original proof. On the Autoform-Hard test, Astra solved 49 of 56 problems, taking first place ahead of GPT-6.2 Sol and Claude Fable 5.2, which each solved 48.
published_at: '2026-11-23T13:07:42.564043+00:00'
listed_at: '2026-11-23T13:07:52.081299+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/gpt-6-2-astra-solved-a-math-theorem-no-other-ai-could-crack-then-invented-its-own-proof-strategy/
author: dataist_x_photo
translation: /news/gpt-6-2-astra-dokazala-teoremu-kotoruiu-ne-smogla-reshit-ni-odna-drugaia-ii-mode/
---

## GPT-6.2 Astra proves a mathematical theorem and develops a new method

The Smoktunowicz theorem describes how a mathematical system grows when its basic elements are multiplied: growth is either slow or fast, with no in-between. Instead of following the approach used in published proofs, Astra used “capacity,” a measure from existing research that estimates the minimum number of elements added at each computational step.

```figure
src: fig_0.jpg
caption: "GPT-6.2 Astra built its proof around \"capacity,\" a metric that behaves like the edge of a graph. | Image: Vals AI"
source: "Source: [the-decoder.com](https://the-decoder.com/gpt-6-2-astra-solved-a-math-theorem-no-other-ai-could-crack-then-invented-its-own-proof-strategy/)"
```

## The Autoform-Hard test

Autoform-Hard is part of Meta FAIR’s AutoformBench, assembled by Vals. It contains 56 problems, five of which were corrected. In Meta’s study, ten models failed to solve these problems within the allotted budget.

Astra tried to stop after 47 minutes, having spent $8, but the system rejected the attempt to finish: unsolved attempts could not be submitted until spending reached $20. The model then spent nine minutes without entering code as it worked out a different strategy. At the 94-minute mark, it produced a proof 1,800 lines long; total spending was $21.58.

```cards
- **GPT-6.2 Astra** — 49 problems solved.
- **GPT-6.2 Sol** — 48 problems.
- **Claude Fable 5.2** — 48 problems.
```

Dataist’s take: the result shows that the model can not only write a verifiable proof but also choose a method different from the one published. However, Astra was tested on a specific set of 56 problems, and its success on that test alone says nothing about its performance beyond it.
