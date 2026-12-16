---
lang: en
title: Nvidia’s free diarization model trades buffer time for accuracy
teaser: 'Nvidia has released Nemotron 3 Diarization, a free 100-million-parameter model that identifies up to eight speakers in real time. Its strongest benchmark result comes with a trade-off: users can choose an audio buffer as short as 0.32 seconds, but shorter buffers generally reduce accuracy. The model leads VoiceArena’s Diarization-Bench with a 14.72% error rate, while its predecessor comparison points to a less demanding setting: at a 1.04-second buffer, it cuts errors by an average of 41% across eight test scenarios.'
published_at: '2026-09-27T11:10:39.325530+00:00'
listed_at: '2026-09-27T11:10:54.869335+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/nvidia-drops-a-free-100m-parameter-model-that-identifies-up-to-eight-speakers-in-real-time/
author: neuronium
translation: /news/nvidia-vypustila-besplatnuiu-model-na-100-mln-parametrov-kotoraia-v-realnom-vrem/
---

## The latency trade-off

Nemotron 3 Diarization offers four buffer settings, ranging from 30.4 seconds down to 0.32 seconds. The shorter the buffer, the faster the system can respond—but, as the source notes, accuracy generally falls.

That trade-off matters because the benchmark is unforgiving. Diarization-Bench counts both overlapping speech and even small timing errors when the speaker changes. Nemotron’s 14.72% error rate puts it ahead of the next-best system, at 19.3%.

```facts cols=2
14.72% | Nvidia error rate
19.3% | next system
```

## What the comparison does—and doesn’t—show

At a 1.04-second buffer, Nemotron 3 Diarization reduces errors by an average of 41% versus Streaming Sortformer, Nvidia’s previous model. That result spans eight test scenarios, but it does not establish how much accuracy the model gives up at its shortest buffer settings.

I think the headline result is less informative than the latency curve Nvidia hasn’t provided here: a leading benchmark score tells us where the model ranks, not what users should expect when they prioritize responsiveness. The useful question is how error rates change across the four buffer settings. Until that comparison is clear, the model’s real-time promise comes with a practical tension: the faster the response, the less certain the transcript’s speaker labels may be.
