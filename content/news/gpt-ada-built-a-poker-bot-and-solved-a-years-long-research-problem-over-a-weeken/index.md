---
lang: en
title: GPT-Ada built a poker bot and solved a years-long research problem over a weekend
teaser: GPT-Ada, an OpenAI model from the Voyager program, independently built a bot for heads-up no-limit Texas hold’em in 48 hours. OpenAI researcher Noam Brown said the model was given no instructions on how to solve the task. While working, it also found a way to choose bet sizes automatically—a problem Brown had worked on unsuccessfully for six years as part of his doctoral research. Even a simplified CPU-based version of the bot beat GTO Wizard v3, a poker training program.
published_at: '2026-12-21T19:07:44.049599+00:00'
listed_at: '2026-12-21T19:07:59.831411+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/openais-gpt-ada-solves-a-research-problem-that-stumped-an-expert-for-years/
translation: /news/gpt-ada-ot-openai-reshila-zadachu-nad-kotoroi-ekspert-bezuspeshno-bilsia-godami/
---

## How GPT-Ada chose bet sizes

Poker bots usually consider only a few preset bet sizes to save computing resources. GPT-Ada automated the selection: it used gradients from the bot’s value network, which estimates expected winnings, and optimized the set of bet sizes to analyze.

```figure
src: fig_0.jpg
caption: "Over 50,000 hands, OpenAI's poker bot Tidal7c steadily built up its winnings against GTO Wizard v2, beating it by 2.1 bb/100, according to Noam Brown. | Image: via Noam Brown"
source: "Source: [the-decoder.com](https://the-decoder.com/openais-gpt-ada-solves-a-research-problem-that-stumped-an-expert-for-years/)"
```

In tests, a simplified CPU-based version of the new bot beat GTO Wizard v3, a poker training program. The bot itself was built for heads-up no-limit Texas hold’em.

## Noam Brown’s experience

Brown is one of OpenAI’s leading reasoning researchers and contributed to a breakthrough involving the o-series models. He previously developed Libratus and Pluribus, the first poker AIs to beat professional players. He also worked on Meta’s AI for the game Diplomacy, called CICERO.

Brown considers the new bot the strongest yet for this poker format. As recently as January, GPT-5.2 and Opus 4.5 could not handle even simpler parts of the task.

The researcher compares GPT-Ada’s current ability to conduct scientific work with language models’ mathematical abilities at the start of the year. He believes it is possible, and perhaps even likely, that AI research will follow a trajectory similar to AI in mathematics.

**Dataist's take:** What stands out about this work is GPT-Ada’s ability not only to build a bot but also to independently solve a research problem Brown had worked on for six years. However, conclusions about the development of AI research are still based on a single documented example.
