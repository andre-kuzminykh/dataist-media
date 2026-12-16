---
lang: en
title: OpenAI’s GPT-6.1 Sol scores 86.6% on COBOL migration
teaser: 'OpenAI says GPT-6 models perform better than their predecessors on two tests involving older programming languages and code migration. The results are striking on the COBOL benchmark: GPT-6.1 Sol reaches 86.6% accuracy at low reasoning, compared with 5.4% for GPT-5.6 Sol. But the tests measure narrow tasks, not whether the models can safely replace the people maintaining legacy systems.'
published_at: '2026-10-20T20:15:00.048125+00:00'
listed_at: '2026-10-20T20:15:13.402989+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/openai-says-gpt-6-is-much-better-with-legacy-programming-languages-such-as-cobol-and-fortran/
author: neuronium
translation: /news/openai-gpt-6-zametno-luchshe-spravliaetsia-so-starymi-iazykami-programmirovaniia/
---

## Two tests, different signals

OpenAI built the benchmarks to measure model progress. MultiLangBench asks models to create a SQLite-compatible database engine from scratch across 20 programming languages.

At the highest reasoning level, GPT-6 Astra passes an average of 87.4% of the tests. GPT-5.6 Terra scores about 38%.

```figure
src: fig_0.jpg
caption: "Average test pass rate on MultiLangBench across 20 programming languages. GPT-6 Astra and GPT-6.1 Sol both reach about 87 percent, while older models like GPT-5.6 Terra top out at around 38 percent. | Image: OpenAI"
source: "Source: [the-decoder.com](https://the-decoder.com/openai-says-gpt-6-is-much-better-with-legacy-programming-languages-such-as-cobol-and-fortran/)"
```

GPT-6 Luna scores 40.3%, slightly above GPT-5.6 Terra’s 37.9%, at significantly lower cost. That comparison makes the benchmark more than a raw capability result: for this task, the newer model’s small score gain comes with a price advantage.

## COBOL migration is the sharper result

The COBOL migration benchmark asks models to translate COBOL into C++, Java, Kotlin, Python or Rust. GPT-6.1 Sol reaches 86.6% accuracy at low reasoning; GPT-5.6 Sol scores 5.4%. Raising the reasoning level lifts GPT-6.1 Sol to 97.9%.

I think the gap is more compelling than the headline’s broad claim about older languages. It shows a dramatic improvement on one migration task, but the announcement gives no detail on how the benchmark handles code that compiles yet behaves differently, or how representative its examples are of real legacy systems. That is the harder test: high benchmark accuracy matters only if it carries over to software that organizations still depend on.
