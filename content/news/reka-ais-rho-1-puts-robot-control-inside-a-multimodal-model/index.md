---
lang: en
title: Reka AI’s Rho-1 puts robot control inside a multimodal model
teaser: Reka AI has introduced Rho-1, a model that handles text, images and video while also controlling robots. Rather than routing each task to a separate system, it represents different data types as tokens in one context window. It can generate continuous video in real time and respond to new instructions without restarting—an approach that puts a shared model, rather than a collection of specialist tools, at the center of the system.
published_at: '2026-10-05T20:13:36.019432+00:00'
listed_at: '2026-10-05T20:13:51.483840+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/reka-ais-omni-model-rho-1-handles-text-images-video-and-robot-control-in-a-single-model/
author: neuronium
translation: /news/rho-1-ot-reka-ai-obediniaet-tekst-izobrazheniia-video-i-upravlenie-robotami-v-od/
---

## One model, two roles

The same weights that predict images from a camera are also used to control a robot’s movements. That is an ambitious pairing: perception and action share a model, rather than being described as separate components.

Robot-training data is scarce, so Reka AI built an inverse dynamics model to extract control signals from ordinary videos found online. Rho-1 was trained for about three months on 320 H100 GPUs.

```facts cols=2
320 | H100 GPUs
3 months | training
```

## The harder question

Reka AI has worked on multimodal models before. In April 2024, it introduced Reka Core, a language model that handled different data types and competed with GPT-4, Claude 3 and Gemini Ultra on benchmarks. Rho-1 arrives amid broader researcher interest in world models.

I think the more consequential claim is not that one model can process several kinds of input, but that its visual predictions can also drive robot movement. The announcement gives a training recipe and describes the architecture, but says little about how well Rho-1 controls robots in practice. Without that evidence, the shared weights are a compelling design choice, not yet proof that one model can reliably bridge seeing and acting.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/10/reka1_demo.mp4#t=0.1"
source: "Source: [the-decoder.com](https://the-decoder.com/reka-ais-omni-model-rho-1-handles-text-images-video-and-robot-control-in-a-single-model/)"
```
