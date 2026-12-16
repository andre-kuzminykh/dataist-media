---
lang: en
title: OpenAI's Codex lands on Dell servers, outside Azure
teaser: 'OpenAI is putting Codex on servers it does not run. Under a partnership announced with Dell, the coding agent — used by more than 4 million developers every week for code review, test coverage, incident response and analysis of large repositories — will run inside customer-owned infrastructure, wired into Dell''s data platform for AI. For a company whose commercial architecture has been built around cloud inference and a close relationship with Azure, that is a structural change, not a feature. It gives OpenAI a consistent way to deliver products into infrastructure the buyer controls, and it gives Dell something more valuable: a claim to be the neutral channel through which frontier models reach the enterprise data center.'
description: OpenAI is putting Codex on servers it does not run. Under a partnership announced with Dell, the coding agent — used by more than 4 million developers every week for code review, test coverage, incident response and analysis of large repositories — will run inside customer-owned infrastructure, wired into Dell's data platform for AI. For a company whose commercial architecture has been built…
published_at: '2026-08-31T02:38:02.704431+00:00'
cover: /news/dell-stanovitsia-lokalnym-kanalom-openai-dlia-peredovykh-modelei/cover.jpg
author: neuronium_gh
translation: /news/dell-stanovitsia-lokalnym-kanalom-openai-dlia-peredovykh-modelei/
hub:
- - https://dataist.ai/topic/agents
  - AI agents
- - https://dataist.ai/topic/code
  - AI for coding
- - https://dataist.ai/papers
  - Covered papers
- - https://dataist.ai/glossary
  - Glossary
---

OpenAI is putting Codex on servers it does not run. Under a partnership announced with Dell, the coding agent — used by more than 4 million developers every week for code review, test coverage, incident response and analysis of large repositories — will run inside customer-owned infrastructure, wired into Dell's data platform for AI. For a company whose commercial architecture has been built around cloud inference and a close relationship with Azure, that is a structural change, not a feature. It gives OpenAI a consistent way to deliver products into infrastructure the buyer controls, and it gives Dell something more valuable: a claim to be the neutral channel through which frontier models reach the enterprise data center.

The technical shape is straightforward. Codex connects to Dell's data platform for AI, the software layer many Dell customers already use to store, organize and govern corporate data in their own facilities. That lets the agent work directly against codebases, internal documentation, business systems and operational data without any of it leaving the building. The two companies will also explore integration with the Dell AI Factory, the rack-scale reference architecture Dell says more than 5,000 customers have deployed — covering Codex, ChatGPT Enterprise and other OpenAI products reached through the API.

Both companies are describing the partnership as broader than a developer tool. The pitch to executives covers agent workflows for preparing reports, routing feedback, qualifying leads, handling follow-ups and coordinating actions across business systems — framed as a first step toward general-purpose enterprise agents running next to company data rather than as a narrow product for engineering teams.

The commercial argument underneath is token economics. John Siegal, senior vice president of Dell's client group, said a single developer can burn 1 billion tokens in 24 hours, producing a cloud bill of $3,400. Dell claims the agentic desktop systems it also introduced at the event can cut costs like that by as much as 87% over two years.

The reason those bills surprise buyers is that agents do not behave like chatbots. They take actions on their own, retry operations that fail, and consume tokens across long workflows that procurement never budgeted for. Public cloud pricing was designed for more predictable inference and handles that pattern badly. The bet Dell and OpenAI are making is that a meaningful share of agentic work moves to fixed-cost infrastructure once the cloud math stops working.

Data control is the second driver. Gartner forecasts global spending on sovereign cloud infrastructure as a service will reach $80 billion in 2026, up 35.6% year over year, with the growth concentrated in Europe, the Middle East, Africa and mature Asia-Pacific markets. Companies in regulated industries cannot push their own source code and customer data through a third-party SaaS endpoint without elaborate contractual work. Running Codex on Dell hardware changes that calculation.

Microsoft and AWS both offer hybrid paths for foundation models, but through different channels. Microsoft is extending Azure Local and Foundry Local to support OpenAI's gpt-oss open models and disconnected environments, while its own hardware partners remain the customer's primary route to on-premises deployment. AWS offers Anthropic's Claude through Amazon Bedrock and the recently launched Claude Platform on AWS, but its local strategy still runs through Outposts and Bedrock-linked hybrid arrangements rather than turnkey deployment of a model on the customer's own servers.

Dell's collection is wider than either. Alongside Codex sit Gemini 3 Flash via Google Distributed Cloud on Dell, Palantir's Foundry and AIP moving on-premises through Dell, and a set of open models through Dell's Hugging Face integration. No competitor — not HPE, not Lenovo, not Supermicro — currently offers that breadth of model-developer partnerships for local deployment.

Here is what I think this is actually about, and it is not the $3,400 developer. That figure comes from the company selling the alternative, and the 87% saving attached to it belongs to Dell's desktop systems, not to the AI Factory racks Codex would run in — two different products, quoted in the same breath. The durable news is that OpenAI now has a route into enterprise racks that does not require the buyer to sign an Azure contract. For large Dell accounts that have already standardized on Dell infrastructure and have no appetite for adding a hyperscaler agreement on top, that is the whole pitch. OpenAI is loosening the coupling between its products and one cloud, and it is doing so through a hardware vendor rather than by building the channel itself.

What the announcement is quiet about is everything an engineer would need to plan a deployment. Neither company has published reference architectures. There is no account of how Codex authenticates into internal repositories, how telemetry is handled when the agent runs inside customer infrastructure, or what compliance attestations apply to data processed by OpenAI software that never leaves a Dell rack. That last one is the hardest and the most load-bearing: the sovereignty argument only holds if the answer is written down somewhere. Pricing for the combined solution has not been announced either. Many of the products and integrations shown are due during 2026, some shipping immediately and the rest later.

Performance is the other unresolved question. Cloud Codex runs on the same infrastructure OpenAI uses for every paying customer. Local versions will depend on the GPUs a company bought and the network it operates, so latency and throughput could vary considerably with the configuration of an AI Factory rack. Early adopters will have to verify that the on-premises version matches what their developers are used to in the cloud.

Read this as a signal about how AI gets procured, not as something to buy this quarter. Two practical moves follow. If you already run Codex or ChatGPT Enterprise, audit the last 30 days of spend: token consumption in agentic workflows can hold steady for months and then jump sharply when new automations go live, and the trend line tells you whether hybrid infrastructure belongs in the next budget cycle. And whoever owns your AI platform should now decide, explicitly, where local agents fit in the architecture. Most companies assumed AI would live only in the cloud because that was the only option available. Codex on Dell, Gemini on Dell and Palantir on Dell make that an assumption worth re-testing; the answer may still be the cloud, but as a decision rather than a default.

The thing to watch for is the first named Fortune 500 deployment. The technical capability is credible, the implementation difficulty is unknown, and nobody has published a workload mix, a latency number or a total cost of ownership yet. Until someone does, the on-premises frontier model is a procurement option with no price and no reference customer — which is a description of a strategy in progress, not a product.
