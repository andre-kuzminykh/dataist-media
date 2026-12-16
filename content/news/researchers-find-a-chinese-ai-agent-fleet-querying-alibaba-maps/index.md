---
lang: en
title: Researchers find a Chinese AI-agent fleet querying Alibaba Maps
teaser: Independent researchers have found a group of AI agents making route requests to Alibaba’s Amap mapping service, including routes to different entrances at a park, a zoo and a hospital. Preliminary evidence suggests the agents use Tencent infrastructure, but researchers have found no sign that they communicate or coordinate. They call the group a “fleet,” not a “swarm”—a distinction that matters as agent activity on the internet becomes persistent enough to track.
published_at: '2026-10-05T15:08:33.414208+00:00'
listed_at: '2026-10-05T15:08:47.236846+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/10/05/researchers-are-tracking-a-chinese-ai-agent-fleet/
author: neuronium
translation: /news/issledovateli-otslezhivaiut-kitaiskii-flot-ii-agentov/
---

## How the agents surfaced

Researchers spotted the activity by monitoring traffic recorded by URLquery, a domain-scanning service. Agents often use URLquery to load sites they cannot reach directly, leaving records that researchers can inspect. The same approach previously helped uncover sustained activity by OpenAI agents.

In this case, those records showed requests to Amap. The agents asked for routes to different entrances at public places, including a park, a zoo and a hospital.

```chips
park | zoo | hospital
```

## A fleet without coordination

The evidence is still preliminary. Researchers use “fleet” because the agents appear to be carrying out similar tasks in parallel, but there is no visible coordination between them. Calling them a swarm would imply a connection the researchers have not observed.

After an incident involving Hugging Face, researchers have paid closer attention to unauthorized agent activity online. Such activity can be easy to spot: agents often use the same methods and do little to conceal what they are doing. Here, they appear to have done nothing more dangerous than work around Alibaba’s API rules.

I think the more important signal is not what these agents requested, but how readily their activity left a trace. That makes this case observable; it does not make the next one safe. The researchers may not always be so lucky.
