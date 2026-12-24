---
lang: en
title: GPT-6 Astra scores 80% on IKEA assembly error benchmark
teaser: GPT-6 Astra can identify IKEA assembly mistakes with 80% accuracy on an Epoch AI benchmark, a sharp rise from the 28% recorded by Claude Opus 4.5 in November 2025. The result suggests that models are getting better at connecting a photo of a physical object to written instructions. But Astra takes three minutes to analyze each image, leaving a wide gap between spotting an assembly error in a test and helping someone fix one in real time.
published_at: '2026-09-26T10:12:45.101726+00:00'
listed_at: '2026-09-26T10:12:58.475237+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/openais-gpt-6-astra-can-now-tell-you-exactly-where-you-screwed-up-your-ikea-shelf/
author: neuronium
translation: /news/gpt-6-astra-ot-openai-teper-tochno-ukazhet-gde-vy-oshiblis-pri-sborke-mebeli-ike/
robots: max-image-preview:large
---

## What the benchmark measures

Epoch AI’s Furniture Assembly benchmark tests whether a model can inspect photos of three IKEA items assembled with deliberate mistakes, compare them with the instructions, and describe what went wrong.

```html
<ul class="list-disc pl-6 mb-6 md:mb-8 space-y-2 text-lg md:text-[21px] text-black/85 dark:text-white/85" style="font-family:Inter,sans-serif;line-height:1.75">
<li>GPT-6 Astra: 80%</li>
<li>Claude Fable 5.1: 70%</li>
<li>Claude Opus 5: 61%</li>
<li>Claude Opus 4.5, November 2025: 28%</li>
</ul>
```

Astra’s score is a substantial jump in ten months. The Chinese open models named in the report, including Kimi K3, trail the leaders by at least seven months.

## Accuracy is not the same as assistance

Three minutes per photo makes the result hard to apply during a live furniture build. The benchmark shows that a model can find and describe an error; it does not show how quickly or reliably it can guide someone through correcting one.

The researchers point to possible uses in car and appliance repair. GPT-6 Astra also performs well on visual tasks for robots, extending the relevance of this kind of perception beyond furniture.

I think the more important measure now is not another accuracy score, but whether a model can turn visual diagnosis into timely, usable guidance. At three minutes per image, Astra has demonstrated recognition, not real-time help.
