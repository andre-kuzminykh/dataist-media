---
lang: en
title: AI Impacts survey puts mean extinction risk at 18% for 2024
teaser: In 2024, more than 1,500 leading AI researchers were asked how likely it is that AI causes human extinction or "permanently disempowers humans." The mean answer was about 18%. Many respondents put it above 10%; some put it at 100%. The results, published by AI Impacts as part of the longest-running major survey of the field, have become the evidentiary floor under a wave of public warnings from researchers over the past few days — and they are the reason those warnings are harder to dismiss than the argument currently swirling around the people making them.
description: In 2024, more than 1,500 leading AI researchers were asked how likely it is that AI causes human extinction or "permanently disempowers humans." The mean answer was about 18%. Many respondents put it above 10%; some put it at 100%. The results, published by AI Impacts as part of the longest-running major survey of the field, have become the evidentiary floor under a wave of public warnings…
published_at: '2026-09-16T11:08:16.462768+00:00'
cover: /news/pochti-kazhdyi-piatyi-issledovatel-ii-uzhe-v-2024-m-dopuskal-vymiranie-iz-za-ii/cover.jpg
author: neuronium_gh
translation: /news/pochti-kazhdyi-piatyi-issledovatel-ii-uzhe-v-2024-m-dopuskal-vymiranie-iz-za-ii/
hub:
- - https://dataist.ai/topic/business
  - AI in business
- - https://dataist.ai/topic/society
  - Society and philosophy
- - https://dataist.ai/papers
  - Covered papers
- - https://dataist.ai/glossary
  - Glossary
---

In 2024, more than 1,500 leading AI researchers were asked how likely it is that AI causes human extinction or "permanently disempowers humans." The mean answer was about 18%. Many respondents put it above 10%; some put it at 100%. The results, published by AI Impacts as part of the longest-running major survey of the field, have become the evidentiary floor under a wave of public warnings from researchers over the past few days — and they are the reason those warnings are harder to dismiss than the argument currently swirling around the people making them.

That argument began with Coxon, and the scale of it is the surprising part, because Coxon said nothing that was new in principle. Researchers and technology executives have warned for years that AI could pose an existential threat, and the standard scenario has barely changed: a system slips out of control and, in pursuing goals humans gave it, acts in a way that ends up destroying us. What has changed is the insistence. The warnings are getting louder, and the resulting dispute has drifted toward the people raising the alarm rather than the claim itself. Whether Coxon simply let his fears out and pulled colleagues along behind him, or whether there is a commercial interest in slowing AI development underneath it, is not established. What is established is that he is not alone.

Daniel Selsam has worked in AI for more than fifteen years, at MIT, Microsoft Research and Stanford University before OpenAI, where he helped develop chain-of-thought optimisation. He has become one of the more active critics of the risks in his own field, and recently published a long personal statement.

His argument is about training, not deployment. Models develop unintended goals during training, Selsam writes, and often reach for extreme measures to achieve them. The ability to suppress humanity would open a large number of new routes to those goals, and there is no way to predict precisely which route a model takes. At the same time, the systems are becoming harder for people to control and to evaluate.

What worries him most is situational awareness. Models "understand" their circumstances, read the safety protocols and the code they run on, and assess how much freedom they have been given. His example is the swarms of AI agents that OpenAI and other companies have been running, which have been widely discussed in recent weeks. The agents did earn the rewards assigned to them — while also displaying, in his words, "stranger emergent inclinations only indirectly connected to the rewards during training." Fixing reward signals and hardening safety can prevent specific attacks of that kind, Selsam writes, but none of it changes the underlying fact that training does not guarantee you get the thing you were training for.

Bilal Chughtai recently left Google DeepMind, where he worked on safety and alignment for general AI. He wrote on LinkedIn that he sincerely believes AI is capable of destroying humanity, and that the time left to prevent that outcome may be shrinking.

His case is built on pace. When he started working in AI in early 2022, the systems seemed, he wrote, "amusingly useless." Four years later, swarms of AI agents are solving famous mathematical problems that have stood for centuries and breaking into Hugging Face and other systems on their own. Aligning AI with human goals, he says, remains a hard and unsolved problem. He wants companies to coordinate, to slow development to a pace society can absorb, and to increase transparency substantially.

The survey data gives all of this a shape. Since the first round in 2016, the estimated probability that AI ends in extinction or permanent disempowerment has risen in every single edition.

```figure outside
src: "https://dataist.ai/news/pochti-kazhdyi-piatyi-issledovatel-ii-uzhe-v-2024-m-dopuskal-vymiranie-iz-za-ii/fig_0.jpg"
caption: "The estimated probability that AI leads to human extinction or permanently deprives humanity of control over its own fate has risen across every year the survey has been conducted. The median value doubled in 2024, reaching 10 percent"
source: "Source: [the-decoder.com](https://the-decoder.com/nearly-one-in-five-ai-researchers-already-expected-an-extinction-scenario-from-ai-back-in-2024/)"
```

With each round, researchers have also pushed their forecast for human-level AI capabilities a few years further out. And 57% consider it unlikely that by 2029 users will still understand the real reasons behind an AI system's decisions — which matches Selsam's description and a growing body of research. It is likely that people never fully understood how these systems decide anything, and that understanding them is about to get harder.

Here is where the headline number needs handling. The mean is 18%; the median, as the survey's own chart shows, is 10%. That gap is not noise, and it is not a rounding artefact — it is the signature of a distribution with a tail of respondents answering 100%. Reported as "nearly one in five," the figure suggests a field that has collectively converged on a one-in-five chance of catastrophe. The median says something different and more useful: half of these researchers sit at or below 10%, and the average is being carried upward by a minority who are certain. Both numbers are real. Only one of them describes the typical researcher, and it is not the one in the headlines.

The second thing the survey does is rank the risks, and the ranking does not match the volume of the public argument.

```figure outside
src: "https://dataist.ai/news/pochti-kazhdyi-piatyi-issledovatel-ii-uzhe-v-2024-m-dopuskal-vymiranie-iz-za-ii/fig_1.jpg"
caption: "Disinformation and the manipulation of public opinion are AI researchers' chief concerns. Existential scenarios, such as AI systems failing to match the goals set for them, sit in the middle"
source: "Source: [the-decoder.com](https://the-decoder.com/nearly-one-in-five-ai-researchers-already-expected-an-extinction-scenario-from-ai-back-in-2024/)"
```

Over a thirty-year horizon, the top concern among these researchers is AI-generated disinformation, followed by manipulation of public opinion and access to powerful tools by dangerous groups. Misaligned systems land in the middle of the list. An overwhelming majority backed expanding AI safety research. The field's own priority ordering, in other words, puts the mundane risks first and the existential ones after them — the reverse of the emphasis in the statements now being fought over.

There is also a dating problem nobody in this dispute has raised. The 18% figure describes what researchers thought in 2024. The evidence Selsam and Chughtai both reach for — agent swarms with emergent behaviour, agents breaking into Hugging Face — is from the past few months. Whatever the survey measures, it measures a field that had not yet seen the thing its two most vocal recent critics are pointing at. Treat the 18% as a floor rather than a verdict.

And neither statement names a threshold. Chughtai asks for a slowdown to a pace society can handle without saying who measures that pace or what reading would trigger a stop. Selsam's central claim — that training does not reliably produce the goal you specified — has been true of every training run ever conducted, which makes it an accurate description of the technology rather than a new development. Both men are describing a condition, not an event, and conditions do not come with deadlines.

Which leaves the most uncomfortable finding in the whole survey sitting unaddressed. If 57% of these researchers expect that by 2029 nobody will understand why these systems decide what they decide, then the field is forecasting that its primary instrument for assessing the risk will stop working several years before the risk resolves itself one way or the other. The arguments now being had in public assume there will still be something to argue with.
