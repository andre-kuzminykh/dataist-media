---
lang: en
title: Google’s EmbeddingGemma 2 brings local search to text, images and video
teaser: Google has released EmbeddingGemma 2, a compact model for searching text, images and video. It runs locally without an API key, with requests taking about 20–70 milliseconds in a browser using WebGPU. Google says the model outperforms competitors twice its size; its practical pitch is that developers can build search and retrieval features without sending data to external servers.
published_at: '2026-10-06T20:20:25.493645+00:00'
listed_at: '2026-10-06T20:20:47.630945+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/google-claims-embeddinggemma-2-outperforms-rival-embedding-models-twice-its-size/
author: neuronium
translation: /news/google-utverzhdaet-chto-embeddinggemma-2-prevoskhodit-konkurentov-vdvoe-krupnee/
---

```figure
src: fig_0.jpg
caption: "EmbeddingGemma 2 scores 78.68 on the Massive Text Embedding Benchmark (Code), a jump of nearly 10 points over its predecessor (68.76). That puts it on par with much larger models. | Image: Google"
source: "Source: [the-decoder.com](https://the-decoder.com/google-claims-embeddinggemma-2-outperforms-rival-embedding-models-twice-its-size/)"
```

## Small enough to run locally

EmbeddingGemma 2 needs about 191 MB of RAM. Google says it can reduce the storage needed for a local vector database by up to six times. For text-only tasks, a 270-million-parameter version is enough.

Paired with small open models such as Gemma 4, it can support offline applications with retrieval-augmented generation. The model weights are available on Hugging Face and Kaggle, alongside developer guidance and documentation.

## The claim that needs a benchmark

The size comparison is the headline claim, but the announcement provides no benchmark results in the material here. I think the more important test is whether the model’s retrieval quality holds up on real workloads, especially when it is asked to search across images and video as well as text.

Local execution changes the trade-off: developers can keep data on-device and avoid an API dependency, but they still need to establish whether the model is accurate enough for their use case. A 191 MB memory requirement and 20–70 millisecond requests make that evaluation easier to attempt in a browser; they do not answer it.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/10/gemma4_embedding_intro.mp4#t=0.1"
source: "Source: [the-decoder.com](https://the-decoder.com/google-claims-embeddinggemma-2-outperforms-rival-embedding-models-twice-its-size/)"
```
