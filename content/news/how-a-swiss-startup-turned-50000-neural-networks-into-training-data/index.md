---
lang: en
title: How a Swiss startup turned 50,000 neural networks into training data
teaser: Weight Space Labs, a startup based in St. Gallen, Switzerland, has introduced Theta, a model trained on the weights of 50,000 other neural networks. It can compress a network to roughly half its size and reconstruct it from the compressed representation, group models by function, and speed up the training of new networks. In one test, a small image-recognition model reached its target accuracy almost three times faster than with conventional training. However, reconstruction quality depends on Theta’s size, and its ability to create new models from text descriptions has yet to be demonstrated.
published_at: '2026-12-10T13:07:57.734016+00:00'
listed_at: '2026-12-10T13:08:10.406568+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/how-a-swiss-startup-turned-50000-neural-networks-into-training-data-for-a-single-ai-model/
translation: /news/kak-shveitsarskii-startap-prevratil-50-tysiach-neirosetei-v-obuchaiushchie-danny/
---

Theta analyzes weights — the numbers that encode what a neural network has learned. Weight Space Labs calls it the first foundation model for neural networks. The idea of a compressed representation is similar to how image generators such as Stable Diffusion work: instead of using individual pixels, they use a compressed space where small changes produce meaningful results. Theta creates such a space for neural-network parameters.

```figure
src: fig_0.jpg
caption: "Theta groups models by function, reconstructs compressed networks, and trains small networks faster. | Image: Weight Space Labs"
source: "Source: [the-decoder.com](https://the-decoder.com/how-a-swiss-startup-turned-50000-neural-networks-into-training-data-for-a-single-ai-model/)"
```

## Which models Theta was trained on

The team selected 50,000 models from more than three million listings on Hugging Face. It used its own scoring system, which took into account factors including download counts, likes, and documentation quality. The dataset included models for language, images, speech recognition, audio, time series, and reinforcement learning.

```figure
src: fig_1.jpg
caption: "Weight Space Labs selected 50,000 models from over three million Hugging Face uploads to train Theta. | Image: Weight Space Labs"
source: "Source: [the-decoder.com](https://the-decoder.com/how-a-swiss-startup-turned-50000-neural-networks-into-training-data-for-a-single-ai-model/)"
```

Very large language models were excluded: most of the models in the dataset had no more than 3 billion parameters. Theta itself was released in versions with 200 million, 1 billion, and 3 billion parameters. Training the largest version took about 10 days on a single server with eight Nvidia H100 GPUs.

Theta automatically groups models with similar functions: for example, language models end up in one group, while variants of the same base model are placed near one another. This could make it easier to find models on platforms such as Hugging Face and trace a model’s lineage.

```figure
src: fig_2.jpg
caption: "Without supervision, Theta sorts language, image, and audio models into separate clusters. | Image: Weight Space Labs"
source: "Source: [the-decoder.com](https://the-decoder.com/how-a-swiss-startup-turned-50000-neural-networks-into-training-data-for-a-single-ai-model/)"
```

## Accuracy depends on model size

Compression reduces a network’s performance. ResNet-50 normally classifies three out of four images correctly, but after processing by Theta it manages only three out of five. A few short fine-tuning steps bring accuracy back to about two-thirds. The team says the method also works on networks that were not in the training set, as well as on a small language model.

The two smaller versions of Theta produce unusable results on some image-recognition networks; the largest can reconstruct them at least partially. The developers say the comparison shows that scaling up Theta improves results more than training the same model for longer.

```figure
src: fig_3.jpg
caption: "Theta-3B performs best at both reconstruction and training. | Image: Weight Space Labs"
source: "Source: [the-decoder.com](https://the-decoder.com/how-a-swiss-startup-turned-50000-neural-networks-into-training-data-for-a-single-ai-model/)"
```

## Training in a compressed space

The team also used Theta to train new neural networks, although the model was not originally designed for that purpose. Instead of directly adjusting the weights, the researchers moved the network through Theta’s compressed space. A small image-recognition model reached its target result almost three times faster than with conventional training; the speedup was much more modest for two other networks.

The researchers then replaced Theta’s decoder with a random mapping. The small image-recognition model still trained faster than usual, while the other two trained more slowly.

For comparison, an agent based on Claude Opus 5.5 wrote the same network’s weights directly. It achieved less than half the target accuracy and used many times more computing resources.

```figure
src: fig_4.jpg
caption: "With Theta, the small image network hits its target nearly three times faster, while the language-model-written network falls well short. | Image: Weight Space Labs"
source: "Source: [the-decoder.com](https://the-decoder.com/how-a-swiss-startup-turned-50000-neural-networks-into-training-data-for-a-single-ai-model/)"
```

Weight Space Labs expects Theta eventually to be able to create working neural networks directly and largely eliminate conventional training. The model currently accepts a text description of the desired network, but the announcement provides no evidence that it can already generate new models. The team’s next step is to scale up Theta and fine-tune it to create models for specific datasets or compress large models into smaller specialized versions.

In early November, MIT researchers showed that OpenAI’s GPT-6 Astra can read and selectively rewrite the weights of other models. Weight Space Labs considers this approach too costly: a language model has to process every weight as text, which quickly adds up to millions of tokens for large networks. Theta processes the same amount of data with far less computing.

All three versions of Theta are available on Hugging Face, and code examples have been published on GitHub.

**Dataist’s take:** Theta offers a way to work with neural networks through a compressed representation of their weights, but its benefits have so far been demonstrated only in specific tests. Reconstruction can reduce accuracy, while generating new models remains a plan rather than a proven capability.
