---
lang: en
title: OpenAI shows AI’s potential to optimize itself, a concern Anthropic raised
teaser: OpenAI reports that its models wrote a compute kernel for the Kimi K3 language model in 28 hours, targeting Etched’s specialized chip, whose architecture they had never encountered before. The models used technical documentation for the hardware that was not part of their training data. OpenAI estimates that the code reached 97% of the operation’s projected performance ceiling. In other tests, the models increased Kimi K3’s input-processing throughput by 14.2% and sped up Deepseek-V3.1’s output generation by 27–116%, depending on the number of parallel requests.
published_at: '2026-12-20T14:07:36.831200+00:00'
listed_at: '2026-12-20T14:07:49.403835+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/openai-shows-the-ai-self-optimization-potential-anthropic-warned-about/
translation: /news/openai-pokazyvaet-potentsial-samooptimizatsii-ii-o-kotorom-preduprezhdala-anthro/
---

```figure
src: fig_0.jpg
caption: "OpenAI's models steadily raised per-chip input processing throughput for Kimi K3 2.8T on Etched chips by 14.21 percent, improving on a version experts had already optimized while keeping cosine similarity above 0.999. | Image: OpenAI"
source: "Source: [the-decoder.com](https://the-decoder.com/openai-shows-the-ai-self-optimization-potential-anthropic-warned-about/)"
```

Etched is developing Sohu, a specialized ASIC designed for models based on transformer architectures. Unlike Nvidia GPUs, which can handle a broad range of tasks, Sohu is built for one: running models such as GPT and Kimi K3.

## Optimizing for Sohu

In the first test, OpenAI’s models and Etched created a compute kernel for Kimi K3 in 28 hours. The kernel performs a single operation on the chip. According to OpenAI, it reached 97% of the estimated performance ceiling for that operation.

In other tests, the models improved systems that had already been optimized for Etched chips:

```cards
- For Kimi K3, input-processing throughput on a single chip increased by 14.2% over 30 hours. The comparison was with a version jointly optimized by specialists and AI.
- For Deepseek-V3.1, output generation sped up by 27–116%. The result depended on the number of requests processed in parallel.
```

## AI speeds up AI development

The results show the feedback loop Anthropic warned about: AI speeds up work on AI itself. This is one reason Anthropic limits external users’ ability to apply its models to similar tasks. The justification for those limits remains disputed; meanwhile, the source notes, AI is already accelerating its own development.

Dataist’s take: OpenAI’s results show that models can help optimize software even for unfamiliar hardware, using its technical documentation. But the reported figures apply to specific operations and Etched chips; the source does not say how well this approach would work with other architectures.
