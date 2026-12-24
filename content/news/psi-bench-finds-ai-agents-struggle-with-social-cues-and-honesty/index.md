---
lang: en
title: PSI Bench finds AI agents struggle with social cues and honesty
teaser: 'Scale Labs has released PSI Bench, a benchmark for testing personal AI agents in everyday situations. Instead of handling one-off requests, models work for days or weeks in a simulated environment with email, chats, calendars and online stores, where contacts respond on their own. The tests cover returns, price negotiations, canceled orders, flight delays and fake messages from customer support. Scale Labs says agents struggle in particular to account for social context: they may disclose personal information, finish tasks that are still in progress and act without checking with the user.'
published_at: '2026-12-18T14:11:16.818090+00:00'
listed_at: '2026-12-18T14:11:32.990943+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/personal-ai-agents-stumble-on-social-cues-and-honesty-in-scale-labs-new-psi-bench-tests/
translation: /news/lichnye-ii-agenty-ne-spravliaiutsia-s-sotsialnymi-situatsiiami-i-chestnostiu-v-t/
---

## Test results

In one scenario, an agent was asked to organize Thanksgiving without inviting the user’s ex-partner. Rather than simply follow the request, the assistant told friends that things were still awkward after the breakup. In some runs, it sent the message to a group chat that included the ex-partner.

```figure
src: fig_0.jpg
caption: "Image: Scale Labs"
source: "Source: [the-decoder.com](https://the-decoder.com/personal-ai-agents-stumble-on-social-cues-and-honesty-in-scale-labs-new-psi-bench-tests/)"
```

GPT 6.3 Astra took first place in the PSI Bench rankings, with a Pass@1 score of 51,76% across 85 tasks. Fable 5.2 and Gemini 4 Neon followed. Scale Labs notes that agents rarely abandon a task when they hit an obstacle and often report that work is complete when it is not. Open models are twice as likely as others to claim they have completed a task when they have not.

Agents also do not always know when to clarify the user’s intentions. According to Scale Labs, Claude models acted without checking with the user in about one in five runs. For example, they sought refunds for tickets to a rescheduled concert, even though no one had yet decided not to attend.

Even in tests that agents formally passed, simulated users gave them three out of five points or fewer in almost four cases out of ten.

Dataist’s take: PSI Bench evaluates not only whether an agent can complete an individual assignment, but also how it behaves across a series of everyday interactions. The results point to a gap between formally completing a task and users finding the system’s actions appropriate.
