---
lang: en
title: Black Forest Labs brings FLUX 3 Image Klein to 8 GB GPUs
teaser: 'Black Forest Labs has released FLUX 3 Image Klein, an image-generation model whose INT8 version runs on NVIDIA graphics cards with 8 GB of VRAM. On an RTX 4070, it generates an image in under nine seconds. The release pairs modest hardware requirements with several ways to use the model: locally, through hosted interfaces, or via an API priced at $0.009 per 1,000 images.'
published_at: '2026-10-15T17:10:01.559239+00:00'
listed_at: '2026-10-15T17:10:14.961437+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/black-forest-labs-open-weights-image-model-flux-3-image-klein-runs-on-consumer-gpus-with-just-8-gb-of-vram/
author: neuronium
translation: /news/flux-3-image-klein-ot-black-forest-labs-rabotaet-na-videokartakh-dlia-obychnykh/
---

```figure
src: fig_0.jpg
caption: "Sample images from Black Forest Labs. | Image: BFL"
source: "Source: [the-decoder.com](https://the-decoder.com/black-forest-labs-open-weights-image-model-flux-3-image-klein-runs-on-consumer-gpus-with-just-8-gb-of-vram/)"
```

## Access is part of the release

The model is available through BFL’s API, Playground and Hugging Face Spaces. For local use, it supports ComfyUI and Diffusers. LoRA training is available from day one through Ostris AI Toolkit and NVIDIA NeMo AutoModel.

Its weights use the FLUX Kommunity License. Companies with annual revenue below $5 million can use the model commercially for free.

```chips
API | Playground | Hugging Face Spaces | ComfyUI | Diffusers
```

## The hardware claim has a boundary

The headline capability is specific: the INT8 version runs on NVIDIA cards with 8 GB of VRAM, and the reported speed is on an RTX 4070. That is a useful point of entry, but it does not tell us how performance changes across other cards, or what image quality the quantized model delivers.

I think the more consequential choice is how many routes Black Forest Labs has opened at launch. A low-cost API sits alongside local tools and hosted access, while the license sets a clear threshold for free commercial use. What the announcement leaves unclear is how the model performs beyond that single hardware example; without those comparisons, the 8 GB figure is an invitation to try it, not a full measure of who can use it well.
