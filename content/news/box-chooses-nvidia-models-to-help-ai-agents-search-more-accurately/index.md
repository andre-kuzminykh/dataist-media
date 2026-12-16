---
lang: en
title: Box chooses Nvidia models to help AI agents search more accurately
teaser: 'At its developer conference, Box introduced Box Content Retrieval, a content search system that will use Nvidia Nemotron embedding models. The company says this will help AI agents find relevant passages in documents faster: queries will be four times faster, produce 20% fewer errors and require 90% fewer tokens. The feature will be available early next year to all Box customers on the Enterprise Advance plan.'
published_at: '2026-11-05T21:08:39.988501+00:00'
listed_at: '2026-11-05T21:08:51.438555+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/11/05/box-taps-nvidias-nemotron-for-new-agent-first-content-retrieval-system/
author: dataist_x_photo
translation: /news/box-vybrala-nvidia-nemotron-dlia-novoi-sistemy-poiska-po-soderzhimomu-rasschitan/
---

Box chooses Nvidia models to help AI agents search more accurately

## How Box Content Retrieval works

Instead of reading entire documents, an agent will receive passages that best match its query or task. Box CEO Aaron Levie said this should make search results more relevant to agents.

The system uses Nvidia’s Nemotron Embed project, which includes open embedding models for automated search. These models process data using large language models so agents can use it more effectively. TechCrunch reports that major labs often pay little attention to this class of models. But search has become one of Nvidia’s open-project priorities: in July, a new version of Nemotron took first place in the RTEB benchmark, which evaluates search quality.

```facts cols=3
4x | faster
20% | fewer errors
90% | fewer tokens
```

## Search by meaning and permissions

Box expects the system to be especially useful alongside active agents. The company gives lawyers as an example: they will be able to find relevant contract clauses and precedents more easily. Nemotron embeddings account not only for keywords but also for related concepts. Search can therefore find material on similar legal topics even when documents use different wording or language.

Nemotron models are available for free, but Box Content Retrieval also relies on Box’s existing metadata and permission settings. That makes the system difficult to reproduce from scratch. Levie said five technologies are combined in a single application programming interface.

Dataist’s take: Box combines Nvidia’s open models with its own metadata and access controls, so the result depends on more than embedding quality. The stated gains in speed, accuracy and token use are Nvidia’s expectations; the launch timing is known only in broad terms: early next year.
