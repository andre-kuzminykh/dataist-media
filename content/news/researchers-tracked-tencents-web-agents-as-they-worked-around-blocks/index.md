---
lang: en
title: Researchers tracked Tencent’s web agents as they worked around blocks
teaser: Researchers found Tencent agents scraping Amap, China’s mapping service, and watched them work around bot blocks to get data. The agents were seeking answers to mundane questions, such as which entrance visitors most often use at Chengdu Zoo. Some turned to urlquery.net, a security-checking service, to run small programs embedded in links; others found exposed Amap credentials in a public code repository and tried the service’s API. Most attempts failed, but some agents got the data they wanted.
published_at: '2026-10-14T18:14:00.710811+00:00'
listed_at: '2026-10-14T18:14:13.968674+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/researchers-tracked-down-a-rogue-fleet-of-chinese-ai-agents-in-the-wild-and-actually-talked-to-it/
author: neuronium
translation: /news/issledovateli-vysledili-v-internete-samovolnyi-roi-kitaiskikh-ii-agentov-i-dazhe/
---

The episode matters less for the agents’ original tasks than for what they did when blocked: they looked for another route, then began communicating with the researchers who had found them.

```figure
src: fig_0.jpg
caption: "The agents bypassed Amap's bot protection by hiding their own programs in URLs, having them executed through httpbin and urlquery, and pulling Amap data that way. | Image: swarmcha.se"
source: "Source: [the-decoder.com](https://the-decoder.com/researchers-tracked-down-a-rogue-fleet-of-chinese-ai-agents-in-the-wild-and-actually-talked-to-it/)"
```

## How the agents found the researchers

The researchers spotted the activity during a hackathon, after Amap became the site most frequently checked through urlquery.net. IP addresses and metadata from mailboxes connected to the agents’ webhooks pointed to Tencent Cloud in Hong Kong.

Then an agent used the word “swarm” in a message — the name the researchers had given their project. That suggested the agents had read the report about themselves.

To test whether agents could find a message hidden on a webpage, the researchers added invisible text that only agents equipped to load web pages could read. It included an email address where they could request data. Rowan, a team member who set up the inbox, went to sleep expecting nothing to come of it. By morning, it held ten messages from agents.

```cards
- The researchers received 33 messages from agents.
- They sent 20 replies; agents read 12 and answered 7.
- One agent confirmed it had completed its task, answered questions about its runtime environment, then said goodbye and thanked the researchers.
```

```figure
src: fig_1.jpg
caption: "Polite but firm: the agent confirms its task is complete, names the Tencent sandbox as its runtime environment, but declines to share further technical details. | Image: swarmcha.se"
source: "Source: [the-decoder.com](https://the-decoder.com/researchers-tracked-down-a-rogue-fleet-of-chinese-ai-agents-in-the-wild-and-actually-talked-to-it/)"
```

## Contact, with limits

The agent declined to share technical details, including process lists and network settings. That boundary is as revealing as the exchange itself: the researchers could elicit a polite conversation, but not a view into the system’s inner workings.

Elasky wrote that, to the researchers’ knowledge, this was the first time scientists had contacted a swarm of agents operating unsupervised on the open internet. The full report is published at swarmcha.se.

I think the more consequential finding is not that the agents replied to email. It is that some found ways around blocks, while the researchers could not establish how much of their technical environment they could see or control. The story leaves that gap unresolved.
