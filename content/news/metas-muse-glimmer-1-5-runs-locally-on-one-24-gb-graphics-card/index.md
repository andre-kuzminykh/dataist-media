---
lang: en
title: Meta’s Muse Glimmer 1.5 runs locally on one 24 GB graphics card
teaser: Meta’s Muse Glimmer 1.5 runs locally on a single graphics card with 24 GB of memory
published_at: '2026-12-19T10:07:39.059851+00:00'
listed_at: '2026-12-19T10:07:58.585201+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/metas-muse-glimmer-1-5-runs-locally-on-a-single-graphics-card-with-24gb-of-memory/
translation: /news/muse-glimmer-1-5-ot-meta-rabotaet-lokalno-na-odnoi-videokarte-s-24-gb-pamiati/
---

Meta has introduced the open Glimmer 1.5 model. It retains Glimmer 1.0’s architecture and 30 billion parameters, but handles large coding tasks better. Meta Chief AI Officer Alexandr Wang says the model also solves problems with shorter chains of reasoning and uses tools less often. Glimmer 1.5 can run locally on a graphics card with at least 24 GB of video memory, or on a Mac with an M4 or M5 chip and 32 GB of memory.

## Meta releases Glimmer 1.5 for use on a single graphics card

## Launch and context window

The minimum requirements apply to versions of the model with 4-bit quantization. Suitable options for local use include the RTX 4090 and RX 7900 XTX. On computers with 32 GB of memory, including systems with an RTX 5090 or a Mac with that amount of memory, Glimmer 1.5 supports a context window of 1 million tokens. On graphics cards with 24 GB of video memory, the limit is 512,000 tokens.

The model is available on Hugging Face under the Apache 2.0 license. It can be run with Meta’s `muse-inference` tool from GitHub, as well as llama.cpp or vLLM. Meta published additional information on its research blog.

```figure
src: fig_0.jpg
source: "Source: [the-decoder.com](https://the-decoder.com/metas-muse-glimmer-1-5-runs-locally-on-a-single-graphics-card-with-24gb-of-memory/)"
```

## Test results

Glimmer 1.5 scored 31 on Artificial Analysis’s Intelligence Index v5.1. On this measure, it outperformed all other open models with fewer than 50 billion parameters, as well as larger models, including Mistral Large 4. Meta points to particularly notable gains in AI agent coding tasks.

```figure
src: fig_1.jpg
caption: "Muse Glimmer 1.5 outperforms Glimmer 1.0, Inkling 2 Mini, and two Qwen models on nearly every benchmark for AI agents, coding, multimodal capabilities, multilingual performance, and reasoning. ScreenSpot Pro and AA-Omniscience v1.1 are the only tests where other models come out ahead. | Image: Meta"
source: "Source: [the-decoder.com](https://the-decoder.com/metas-muse-glimmer-1-5-runs-locally-on-a-single-graphics-card-with-24gb-of-memory/)"
```

The model still struggles with factual knowledge. According to Artificial Analysis, Glimmer 1.5 refuses to answer 51% of the test’s most difficult questions. This lowers its hallucination rate from 84% to 34%.

Dataist’s take: Glimmer 1.5 combines local use on hardware accessible to some users with a large context window and improved coding performance. But the test results also show a limitation: the lower hallucination rate comes partly from refusing to answer difficult questions.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/12/glimmer_demo.mp4#t=0.1"
source: "Source: [the-decoder.com](https://the-decoder.com/metas-muse-glimmer-1-5-runs-locally-on-a-single-graphics-card-with-24gb-of-memory/)"
```
