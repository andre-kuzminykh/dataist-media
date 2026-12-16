---
lang: en
title: Cloudflare’s Clairic targets document extraction, not chat
teaser: Cloudflare has released Clairic, a model built to extract specified fields from documents in one pass rather than generate text token by token. The company says a workflow combining Clairic with decision model Clef and GLM-5.3 takes 19.3 seconds to process a customer complaint—compared with 61.7 seconds when GLM-5.3 handles all three steps, at nearly twice the cost. The pitch is not that Clairic replaces large language models, but that a narrower model can make a multi-model workflow faster and cheaper.
published_at: '2026-10-20T12:09:00.986563+00:00'
listed_at: '2026-10-20T12:09:13.149002+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/cloudflares-clairic-pulls-data-from-documents-faster-and-cheaper-than-llms/
author: neuronium
translation: /news/clairic-ot-cloudflare-izvlekaet-dannye-iz-dokumentov-bystree-i-deshevle-bolshikh/
---

## Extraction, not conversation

Developers specify the fields they need, and Clairic returns values in the requested format along with confidence scores. When a value is missing, it returns `null`.

```figure
src: fig_0.jpg
caption: "Clairic extracts values from unstructured text and is designed to work as one piece of a larger agent chain. | Image: Cloudflare"
source: "Source: [the-decoder.com](https://the-decoder.com/cloudflares-clairic-pulls-data-from-documents-faster-and-cheaper-than-llms/)"
```

Cloudflare’s example starts with a complaint email. Clairic extracts the order number, amount and description of the damage, then estimates the repair cost. Clef applies the company’s rules to choose between a refund and a repair. GLM-5.3 then drafts the customer response.

```compare
Clairic, Clef and GLM-5.3 | 19.3 seconds
GLM-5.3 for all steps | 61.7 seconds
```

The comparison is striking, but it is also a comparison between two different setups: a chain of specialized models and one model doing every step. Cloudflare says the chain costs nearly half as much, but does not give a price breakdown or explain how the result changes across different documents and workloads.

## A narrow model with a clear limit

Cloudflare expects Clairic to work in chains with large language models and other “system 1” models, such as Jev. That makes the product less a general-purpose alternative to an LLM than a component for jobs with clearly defined fields and outputs.

The company also says Clairic is not yet reliable at long chains of calculations, and recommends that developers handle those calculations in their own code. I think that limitation matters more than the headline speedup: the workflow still depends on careful task boundaries and software around the models. The announcement shows a potentially faster division of labor, but leaves open how much engineering it takes to make that division dependable.
