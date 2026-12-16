---
lang: en
title: Anthropic says new safeguards cut Claude reasoning theft by 90–99%
teaser: Anthropic says it has cut the theft of Claude’s reasoning traces by 90–99% using new access controls and automated detection. The company named Chinese firms Zhipu and Moonshot among those behind what it calls industrial-scale distillation attacks. The measures have already led to tens of thousands of account bans, but Anthropic says legitimate users have been caught in the process too.
published_at: '2026-10-13T11:07:28.485078+00:00'
listed_at: '2026-10-13T11:07:39.351389+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/anthropic-says-it-cut-claude-reasoning-token-theft-by-up-to-99-in-fight-against-industrial-scale-distillation/
author: neuronium
translation: /news/anthropic-mery-zashchity-sokratili-krazhu-tokenov-rassuzhdenii-claude-do-99-v-bo/
---

```figure
src: fig_0.jpg
caption: "According to Anthropic, successful extraction attempts dropped sharply | Image: Anthropic"
source: "Source: [the-decoder.com](https://the-decoder.com/anthropic-says-it-cut-claude-reasoning-token-theft-by-up-to-99-in-fight-against-industrial-scale-distillation/)"
```

## What Anthropic changed

Anthropic now limits access to Claude’s internal reasoning steps and uses a classifier to detect attempts to extract data. Accounts flagged by the system are blocked automatically.

The company says Zhipu extracted capabilities from leading US models in cybersecurity for its GLM-5.3 model. It also alleges that Moonshot secretly routed requests through Claude. Anthropic warns that stolen capabilities could end up in foreign military and surveillance systems.

## A large claimed reduction, with a cost

Anthropic says the measures reduced theft by 90–99% and that it has blocked tens of thousands of accounts. It is urging other AI developers to adopt similar protections, while acknowledging that legitimate users are also being blocked.

I think the percentage is less informative than what it leaves unreported: Anthropic gives no baseline for how much reasoning data was being extracted, or how it measured the reduction. The scale of the bans suggests the controls are being applied broadly, but the company’s own admission about false positives points to a trade-off that other developers would inherit if they copy the approach.

The unresolved tension is whether providers can protect model capabilities without making access less reliable for ordinary users.
