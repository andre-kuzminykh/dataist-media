---
lang: en
title: Kimi K3.2 Flash matches Pro on benchmarks but uses far more tokens
teaser: Moonshot has introduced Kimi K3.2 Flash, a compact language model for everyday tasks designed to be fast and inexpensive. Artificial Analysis gives it 43 points on the Intelligence Index v5.1, matching Kimi K3.1 Pro, but Moonshot still recommends Pro for complex tasks. Flash handles text, images and video, but responds only in text; its context window is one million tokens. At the same time, the model uses an average of 277,000 output tokens per task — 3.4 times as many as K3.1 Pro.
published_at: '2026-12-22T17:07:41.968481+00:00'
listed_at: '2026-12-22T17:08:03.074520+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/moonshots-kimi-k3-2-flash-matches-pro-in-benchmarks-but-burns-through-far-more-tokens/
translation: /news/kimi-k3-2-flash-sravnialas-s-pro-v-benchmarkakh-no-tratit-namnogo-bolshe-tokenov/
---

## Comparable results, with caveats

Moonshot says users asked for a cheaper alternative after Kimi K3 launched. But the company does not promise that Flash can handle every task as well as Pro: Moonshot considers Kimi K3.1 Pro better suited to complex work, and says Flash trails other leading models too.

On Artificial Analysis’ Intelligence Index v5.1, Flash scored 43 points, matching Kimi K3.1 Pro. MiniMax M4 in Max mode scored the same; Deepseek V4.1 Flash 1214 in Max mode scored 38. Despite the matching score, Moonshot still recommends Pro for complex tasks.

```figure
src: fig_0.jpg
caption: "Kimi K3.2 Flash goes head-to-head with Deepseek V4.1-Flash-1214, MiniMax M4, GPT 6.2 Sol, and Claude Opus 5.5 on coding, agentic, reasoning, and knowledge tests. Blue highlights mark wins for K3.2 Flash, while gray highlights mark wins for its rivals. | Image: Moonshot"
source: "Source: [the-decoder.com](https://the-decoder.com/moonshots-kimi-k3-2-flash-matches-pro-in-benchmarks-but-burns-through-far-more-tokens/)"
```

On AA-Briefcase, a benchmark of multi-step office and research tasks, the model scored 1,747 Elo points — slightly below GPT-6.3 Astra’s 1,750. Its score on GDP.pdf was 49%. In physics and coding tests, Flash outperformed its predecessor: FrontierPhysics doubled to 10%, while FrontierCode-AA 2.0 rose by five percentage points to 30%.

```figure
src: fig_1.jpg
caption: "Kimi K3.2 Flash scores 43 points on the Artificial Analysis Intelligence Index v5.1, tying Kimi K3.1 Pro and MiniMax-M4. An arrow points from the Pro model to the new Flash model. | Image: Artificial Analysis"
source: "Source: [the-decoder.com](https://the-decoder.com/moonshots-kimi-k3-2-flash-matches-pro-in-benchmarks-but-burns-through-far-more-tokens/)"
```

Kimi K3.2 Flash generates an average of 277,000 output tokens per task. That is 3.4 times as many as Kimi K3.1 Pro and one of the highest figures among models in the Intelligence Index v5.1.

Moonshot recommends Flash for processing documents, extracting information and classification at high volumes, as well as for speed-sensitive tasks such as real-time assistants and browser automation. For AI agent workflows, the company suggests splitting the work: Kimi K3.1 Pro breaks down the task, plans the work and checks the result, while several Flash instances investigate code, make changes or run tests in parallel.

## Pricing and limitations

Moonshot announced API pricing of $0.30 per million input tokens and $1.20 per million output tokens. Cached input tokens will cost $0.006 per million — 98% less than regular input tokens. However, Flash’s high token use could significantly reduce the savings on complex tasks.

The company also warns that the model tends to answer at greater length than necessary: asked to write one sentence, it may produce an entire essay. Moonshot recommends specifying the desired length or format in the prompt. In Max mode, the highest reasoning setting, the model may overthink the task.

Another limitation is that Flash may sometimes browse files and folders beyond the scope of the task. Moonshot recommends setting clear rules in the prompt and using additional safeguards: an isolated software environment, restricted directory permissions or manual confirmation of actions. Simply asking the model not to open inappropriate files is not enough, especially in an enterprise setting.

## Where the model is available

Kimi K3.2 Flash is being rolled out on Kimi.ai, in mobile apps for iOS, Android and HarmonyOS, and in the Kimi Work desktop app for Windows and macOS. The model will also be available in the Kimi Code development environment, where users can select it with the `/model` command. Moonshot says access may become available to all users within 12 hours.

In the coming weeks, the company plans to open access through the Kimi API platform and release the model weights. Moonshot will announce the license when it publishes the weights.

**Dataist's take:** The benchmark results show that Flash can compete with Pro on some measures, but they do not override Moonshot’s recommendation for complex tasks. Low input-token prices also do not guarantee low costs: high output-token use affects the total. For enterprise adoption, one further limitation remains — the risk that the model accesses files beyond the scope of its task.
