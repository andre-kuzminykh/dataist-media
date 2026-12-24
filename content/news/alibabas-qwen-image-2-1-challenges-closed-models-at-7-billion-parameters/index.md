---
lang: en
title: Alibaba’s Qwen-Image-2.1 challenges closed models at 7 billion parameters
teaser: Alibaba’s Qwen team has published Qwen-Image-2.1, a 7-billion-parameter image model it says outperforms closed alternatives. The model generates and edits RGBA images, handles up to 10 reference images at once, and supports local edits through circles, masks or drawn marks. That combination makes the release notable not just for its model size, but for putting a fairly broad image workflow on hardware such as an RTX 3090.
published_at: '2026-09-20T17:08:00.923397+00:00'
listed_at: '2026-09-20T17:08:18.213722+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/alibabas-open-weight-qwen-image-2-1-claims-to-beat-closed-models-in-image-generation-with-just-7-billion-parameters/
author: neuronium
translation: /news/alibaba-otkrytaia-qwen-image-2-1-prevoskhodit-zakrytye-modeli-pri-7-mlrd-paramet/
robots: max-image-preview:large
---

## What the model can do

Qwen-Image-2.1 works natively with transparent layers. Users can separate objects from their backgrounds and change text without flattening the image first.

It supports up to 10 reference images simultaneously, including for:

```cards
- Group portraits
- Virtual clothing try-ons
- Interior design
```

For local editing, users can identify the target area with a circle, mask or hand-drawn mark.

The Qwen team says architectural changes and KV-cache reuse speed up inference, particularly when several reference images are involved.

```facts cols=3
7 billion | parameters
10 | reference images
RTX 3090 | supported GPU
```

## The open release has a boundary

Qwen-Image-2.1 is available through Hugging Face, GitHub and Model Scope, with a demo hosted on Hugging Face as well.

The more important detail is the license. The research license prohibits commercial use, so companies must contact Qwen for a separate commercial license.

I think that makes the release more compelling as a research tool than as an immediately deployable product. The model is accessible, its feature set is broad, and the claimed advantage over closed models is attention-grabbing—but the announcement leaves the commercial path outside the release itself.
