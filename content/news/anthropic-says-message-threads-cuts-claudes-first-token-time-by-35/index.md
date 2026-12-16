---
lang: en
title: Anthropic says Message Threads cuts Claude’s first-token time by 35%
teaser: 'Anthropic says Message Threads cuts time to first token by 35% in long conversations with Claude. The feature keeps conversation history in encrypted memory between requests, then deletes it after five minutes of inactivity. It changes how quickly a reply begins, not how much context Claude processes: the model still reads the full conversation, so token use stays the same. Message Threads is available on the Claude platform and through AWS, Microsoft Foundry and Google Cloud.'
published_at: '2026-11-03T13:07:54.003796+00:00'
listed_at: '2026-11-03T13:08:06.946528+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/anthropics-message-threads-cut-time-to-first-token-by-35-percent-for-long-conversations/
author: neuronium
translation: /news/message-threads-ot-anthropic-sokrashchaet-vremia-do-pervogo-tokena-na-35-v-dlinn/
---

## Faster starts, unchanged context

Anthropic sees the feature helping coding and computer-use agents, along with workflows that process large numbers of documents or images. Those are settings where a conversation can grow long and each request may otherwise wait on the history before Claude starts responding.

The 35% figure is about time to first token, not total response time. The announcement does not say how the improvement was measured, or whether it holds across different conversation lengths and workloads.

## The trade-off is still there

The encrypted history lasts only between requests and is removed after five minutes without activity. But storage is not the same as context reduction: Claude still reads the entire conversation, and token consumption does not change.

I think that makes Message Threads an infrastructure improvement, not a way to make long-running agent work cheaper. The unanswered question is how much of the wait comes from loading the history versus generating the response; without that breakdown, 35% is useful, but hard to translate into a workflow-level gain.
