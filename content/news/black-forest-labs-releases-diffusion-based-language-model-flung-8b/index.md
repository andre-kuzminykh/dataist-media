---
lang: en
title: Black Forest Labs releases diffusion-based language model Flung 8B
teaser: Black Forest Labs has introduced Flung 8B, its first language model built on the image-generation technology behind Flux.
published_at: '2026-12-10T20:08:07.384049+00:00'
listed_at: '2026-12-10T20:08:21.582614+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/black-forest-labs-releases-flung-8b-its-first-language-model-built-with-its-flux-image-generation-technique/
translation: /news/black-forest-labs-vypustila-flung-8b-svoiu-pervuiu-iazykovuiu-model-na-baze-tekh/
---

## How Flung generates text

Flung’s name combines Flux and Language. Like Flux, the image-generation model, Flung is a diffusion model: it gradually turns noise into a finished result. The difference is that it reconstructs words rather than pixels.

Most language models write from left to right, generating one token at a time. A diffusion model works on several positions in the text at once and can revise fragments it has already created. Flung processes text in blocks of 128 tokens, using a prompt and the text already generated to produce the next block.

Research into diffusion-based text generation began in 2022, but the approach drew wider attention only in 2025. Early that year, startup Inception introduced its Mercury family of models, initially focused on coding. In May 2025, Google DeepMind released Gemini Diffusion.

Small diffusion models can already compete with conventional models of similar size. In coding tests, Mercury Coder performed roughly on par with Gemini 2.0 Flash-Lite and GPT-4o-mini. Diffusion models still trail large autoregressive models, but they work faster. That could be useful for coding: frameworks and standard structures often make long code snippets similar enough to generate in parallel.

Many diffusion language models learn to reconstruct missing words: words are masked during training, and the model learns to fill in the gaps. Flung takes a different approach. It represents each word as a numerical sequence and adds noise to it, much as Flux adds noise to image pixels.

Black Forest Labs trained Flung from scratch on about a trillion tokens from open datasets. Many comparable models start with a conventional language model that has already been trained. Flung uses only Qwen3’s tokenizer.

## How noise helps with training

During training, Flung receives text with varying levels of noise and tries to reconstruct the original words. With little noise, a word remains almost unchanged. When the noise is heavy, the model has to rely on context to determine which word fits.

According to the research paper, settings used for image generation initially worked poorly for text. Word vectors grew during training, and noise became almost ineffective at hiding them. Even with 90% noise, the model could recognize 71% of the words directly, with little reliance on context.

Black Forest Labs capped the vector magnitudes at a low value so noise would obscure words more effectively. With settings common in earlier research, words remained recognizable up to about 85% noise. For Flung, that threshold fell to about 19%. At 90% noise, the model could recognize only 4% of tokens directly.

Training focuses on noise levels just above the recognition threshold. This forces the model to combine weak clues in a noisy word with its knowledge of language. Image models usually measure the distance between numerical values, which works poorly for tokens. Flung instead estimates the probability the model assigns to the correct token.

```figure
src: fig_0.jpg
caption: "During training, Flung learns to recover the original tokens from noisy sequences of numbers. | Image: Black Forest Labs"
source: "Source: [the-decoder.com](https://the-decoder.com/black-forest-labs-releases-flung-8b-its-first-language-model-built-with-its-flux-image-generation-technique/)"
```

## Up to 6.5 tokens per pass

Flung’s speed depends on how many steps the model takes to refine each block. Fewer steps mean more tokens per pass, but usually lower quality. In its fastest mode, the model produces an average of 6.5 tokens per pass.

To reach that speed, Flung ends processing a block early if the most likely token at every position stays unchanged for four steps. Distillation makes this possible: a second model learns to combine several steps from the original model into one.

Black Forest Labs says Flung matches or outperforms open diffusion models of similar size, such as LLaDA, on tests of mathematics, coding and instruction following. iLLaDA 8B models do better at advanced mathematics and dialogue, but were trained on substantially more data. Comparable autoregressive models, such as OLMo 3 7B, still outperform Flung by a clear margin.

Flung performs particularly well when it needs to generate many tokens at once. Sigma 8B also works with noisy numerical sequences and, at moderate speeds, outperforms Flung in mathematics and coding. However, Sigma relies on a pretrained autoregressive model, and its results fall sharply as its speed increases. Flung loses much less quality.

In tests of small models trained on the same data, the streaming model also lost less quality at high speeds than models trained to reconstruct missing words.

```figure
src: fig_1.jpg
caption: "With smaller word vectors, noise obscures words much sooner, forcing the model to rely on context more often. | Image: Black Forest Labs"
source: "Source: [the-decoder.com](https://the-decoder.com/black-forest-labs-releases-flung-8b-its-first-language-model-built-with-its-flux-image-generation-technique/)"
```

```figure
src: fig_2.jpg
caption: "Flung 8B’s scores stay largely stable as it generates more tokens per pass, while Sigma 8B’s fall off sharply at higher speeds. | Image: Black Forest Labs"
source: "Source: [the-decoder.com](https://the-decoder.com/black-forest-labs-releases-flung-8b-its-first-language-model-built-with-its-flux-image-generation-technique/)"
```

## Training reduces the tendency to guess

After pretraining, Black Forest Labs fine-tuned Flung using reinforcement learning. The model generates answers that are checked by automated coding tests, reference answers or another language model. It receives reinforcement for good answers, but not for bad ones.

```figure
src: fig_3.jpg
caption: "Among smaller test models trained on the same data, the flow model loses less quality when it has to get by with fewer steps. | Image: Black Forest Labs"
source: "Source: [the-decoder.com](https://the-decoder.com/black-forest-labs-releases-flung-8b-its-first-language-model-built-with-its-flux-image-generation-technique/)"
```

Standard reinforcement-learning methods assume that a model can calculate the probability of generating a particular answer. Streaming models cannot do this directly. Instead, Black Forest Labs measures how well Flung reconstructs an answer after noise is added: the easier the answer is to reconstruct, the more likely it is.

The biggest improvement was in factual accuracy: Flung learned to abstain rather than guess. In a knowledge test, the share of incorrect answers fell from 97% to 34%. Before reinforcement learning, the model made up information every time it was asked about fictional people or objects. After fine-tuning, this happened about one time in ten.

The model’s weights are available on Hugging Face under the non-commercial CC BY-NC 4.0 license. Flung is designed for research, runs on a single GPU and was trained primarily on English text and code. It has 8 billion parameters: small compared with leading current models, it mainly serves as proof that the approach works.

Black Forest Labs has shown that a streaming language model can be trained from scratch without starting from an autoregressive model. The company plans to apply this approach to multimodal models that understand and generate both text and images.

Black Forest Labs is one of the leading AI image-generation labs; the German startup holds a rare position among the leaders in this field. The company’s researchers include Robin Rombach, who played an important role in developing Stable Diffusion.

The company has expanded its product line quickly. In July, it introduced Flux 3, a multimodal foundation model trained on images, video and audio at the same time. It is being tested on robotics tasks with Mimic Robotics. In August, the company released Flux 3 Video, which generates video with built-in sound and lip movements synchronized to speech in more than 14 languages. Around the same time as Flung, the company released Flux 3.1 Image, a model for generating and editing images, aimed mainly at advertising.

Dataist’s take: Flung 8B matters as a test of a new way to train language models. Black Forest Labs built a diffusion model from scratch rather than adapting an existing autoregressive one. For now, it is a research project with 8 billion parameters, trained mainly on English text and code. The company plans to develop the approach for models that work with both text and images.
