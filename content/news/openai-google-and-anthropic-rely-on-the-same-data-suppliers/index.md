---
lang: en
title: OpenAI, Google and Anthropic rely on the same data suppliers
teaser: 'Research: OpenAI, Google and Anthropic rely on the same small group of data suppliers'
published_at: '2026-12-12T14:07:39.854497+00:00'
listed_at: '2026-12-12T14:07:57.771580+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/openai-google-and-anthropic-rely-on-the-same-small-group-of-data-suppliers-study-finds/
translation: /news/issledovanie-openai-google-i-anthropic-zavisiat-ot-odnoi-i-toi-zhe-nebolshoi-gru/
---

OpenAI, Google and Anthropic rely on a small group of companies that supply and prepare data for training models. Researchers examined 1,950 links between suppliers and 1,386 companies, comparing public reports, company disclosures and technical documents. They found more overlap than expected and warned that an outage or data corruption at a shared supplier could affect several competitors at once.

## OpenAI, Google and Anthropic use the same data suppliers

## Shared dependency

The researchers identified Scale AI and Mercor as the most vulnerable nodes — the largest individual suppliers in this network. If either company suffers an outage or someone alters its data, the consequences could affect several developers at the same time. Errors could spread further if models trained on corrupted data are reused.

```figure
src: fig_0.jpg
caption: "Leading AI developers such as OpenAI, Anthropic, Meta, and Google rely on a small group of shared data suppliers. Scale AI and Mercor are the biggest single points of failure. | Image: Zhao et al"
source: "Source: [the-decoder.com](https://the-decoder.com/openai-google-and-anthropic-rely-on-the-same-small-group-of-data-suppliers-study-finds/)"
```

The researchers also link the similarity of training data to AI models becoming increasingly alike.

## Two supplier markets

The supply network is divided largely along national lines and centers on companies in the United States and China. Companies in mainland China more often rely on local workers and domestic suppliers, or on firms they partly own. US developers are more likely to hire independent companies and workers abroad.

```figure
src: fig_1.jpg
caption: "US and Chinese AI companies rarely do business directly, and trade between them is asymmetric. US suppliers mainly sell Chinese buyers access to models, while Chinese companies mostly supply data or labor to US buyers. | Image: Zhao et al"
source: "Source: [the-decoder.com](https://the-decoder.com/openai-google-and-anthropic-rely-on-the-same-small-group-of-data-suppliers-study-finds/)"
```

Direct business ties between the US and Chinese sides are rare. US companies mainly sell Chinese buyers access to models, while Chinese suppliers provide US companies with data and data-preparation services.

```figure
src: fig_2.jpg
caption: "US AI buyers rely on workers around the world to prepare data, especially in India, the US, and Kenya. Buyers based in China, by contrast, rely almost exclusively on domestic workers. | Image: Zhao et al"
source: "Source: [the-decoder.com](https://the-decoder.com/openai-google-and-anthropic-rely-on-the-same-small-group-of-data-suppliers-study-finds/)"
```

Dataist's take: shared suppliers connect competing companies and create common points of risk — a data problem at one contractor can reach beyond a single developer. The study also suggests that reliance on the same data can make models more similar.
