---
lang: en
title: Meta opens Muse Spark 1.1 to developers through a new model API
teaser: Meta has released Muse Spark 1.1, a multimodal model built for agentic work, and opened it to outside developers for the first time through a new Meta Model API now in public preview. The model manages a one-million-token context window on its own, runs as either the lead agent or a subagent inside parallel multi-agent setups, and operates a computer by switching between writing scripts and clicking through interfaces. Meta frames it, alongside the recent Muse Image launch, as a step toward what the company calls personal superintelligence — systems that help users reach goals, build what they have in mind, maintain relationships and act on their priorities. Evaluation details are published in a separate report.
description: Meta has released Muse Spark 1.1, a multimodal model built for agentic work, and opened it to outside developers for the first time through a new Meta Model API now in public preview. The model manages a one-million-token context window on its own, runs as either the lead agent or a subagent inside parallel multi-agent setups, and operates a computer by switching between writing scripts and…
published_at: '2026-08-30T20:15:06.698155+00:00'
cover: /news/predstavliaem-novuiu-model-muse-spark-1-1/cover.jpg
author: neuronium_gh
translation: /news/predstavliaem-novuiu-model-muse-spark-1-1/
hub:
- - https://dataist.ai/topic/agents
  - AI agents
- - https://dataist.ai/topic/code
  - AI for coding
- - https://dataist.ai/topic/reasoning
  - Reasoning
- - https://dataist.ai/papers
  - Covered papers
- - https://dataist.ai/glossary
  - Glossary
---

Meta has released Muse Spark 1.1, a multimodal model built for agentic work, and opened it to outside developers for the first time through a new Meta Model API now in public preview. The model manages a one-million-token context window on its own, runs as either the lead agent or a subagent inside parallel multi-agent setups, and operates a computer by switching between writing scripts and clicking through interfaces. Meta frames it, alongside the recent Muse Image launch, as a step toward what the company calls personal superintelligence — systems that help users reach goals, build what they have in mind, maintain relationships and act on their priorities. Evaluation details are published in a separate report.

```video outside
src: "https://video-bru2-1.xx.fbcdn.net/o1/v/t2/f2/m412/AQOX_3ruq3XdaPxV8cD_MxL2gV9G04MrzC9_ZlI3dY1lRNEC5bT5IqzcaOV2OuzhM1W5vTF6KrskzWf5nMMBlOn8_hSQDyPQaV4peE_URUKDOA.mp4?_nc_cat=106&_nc_sid=5e9851&_nc_ht=video-bru2-1.xx.fbcdn.net&_nc_ohc=1WPqXNKLzCQQ7kNvwHWjx1r&efg=eyJ2ZW5jb2RlX3RhZyI6Inhwdl9wcm9ncmVzc2l2ZS5GQUNFQk9PSy4uQzMuMTkyMC5kYXNoX2gyNjQtYmFzaWMtZ2VuMl8xMDgwcCIsInhwdl9hc3NldF9pZCI6OTk3MzExMDMyOTMyMzk2LCJhc3NldF9hZ2VfZGF5cyI6NTMsInZpX3VzZWNhc2VfaWQiOjEwNjI2LCJkdXJhdGlvbl9zIjoxMDksInVybGdlbl9zb3VyY2UiOiJ3d3cifQ%3D%3D&ccb=17-1&vs=f65e5f7fb5499e4b&_nc_vs=HBksFQIYRWZiX3Blcm1hbmVudC83RTQ2NTBGQjc0MjJBNDc3QUJBQTQ3NkZDNjFBRDVBMl9tdF8xX3ZpZGVvX2Rhc2hpbml0Lm1wNBUAAsgBEgAVAhhAZmJfcGVybWFuZW50L0EyNEQ3OTk3QTMxRjQxNjg2QUQ0NjNFRkNFNDJGNDhEX2F1ZGlvX2Rhc2hpbml0Lm1wNBUCAsgBEgAoABgAGwKIB3VzZV9vaWwBMRJwcm9ncmVzc2l2ZV9yZWNpcGUBMRUAACbY4MmdksPFAxUCKAJDMywXQFtVT987ZFoYGmRhc2hfaDI2NC1iYXNpYy1nZW4yXzEwODBwEQB1AmWEpgEA&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&_nc_zt=28&oh=00_AQJwL04jsYtMH2XmQ9tpCyFon7WeBT05kyJfU0YFJvai5g&oe=6A9A60DA&bitrate=409521&tag=dash_h264-basic-gen2_1080p"
poster: "https://scontent-bru2-1.xx.fbcdn.net/v/t15.5256-10/742997727_2051048312436346_1153512776546304826_n.jpg?_nc_cat=110&ccb=1-7&_nc_sid=b07905&_nc_ohc=K6gusBDGp_EQ7kNvwHXfIOu&_nc_oc=AdpSKcB7S92kbnEwThDmkr_PO6BZtHZeSXNo6j7B9RO74tslawlUKukYayoPKdTYvrU&_nc_zt=23&_nc_ht=scontent-bru2-1.xx&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&oh=00_AQK5ZXTshtP5jj21wGhUTbrUjgXyESc9lx_Zxvw9VT61Eg&oe=6A9A49EC"
source: "Source: [ai.meta.com](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/)"
```

The agentic claims are the centre of the release. Muse Spark 1.1 is aimed at personal agentic tasks that require planning across several external applications and services, and Meta says it generalises to unfamiliar built-in tools, MCP servers and custom skills without being shown examples first. On complex projects it finishes faster than Muse Spark, which Meta attributes to training specifically on multi-agent coordination and on reducing total execution time. As the lead agent it assembles context, writes a plan and splits work across parallel subagents; as a subagent it stays inside its assigned task, accounts for the tools it has, and recognises when to hand control back up.

The context window is self-managed rather than merely large. The model records what it has already done, pulls details back from much earlier stages of a task, and compacts its own context to keep the steps it needs to continue.

```video outside
src: "https://video-bru2-1.xx.fbcdn.net/o1/v/t2/f2/m412/AQO12sXiPCtb4nYyOKYbd_6aR3KA73EHMbju7ZLpGbN3jWNtap1zslYUnzUtXkYYXZC3towFzAAaO_jdRl0B27aOqYeDDdlKeYAcYqFPwlZy2w.mp4?_nc_cat=109&_nc_sid=5e9851&_nc_ht=video-bru2-1.xx.fbcdn.net&_nc_ohc=NznBa6AxhiUQ7kNvwFwIWAG&efg=eyJ2ZW5jb2RlX3RhZyI6Inhwdl9wcm9ncmVzc2l2ZS5GQUNFQk9PSy4uQzMuMTkyMC5kYXNoX2gyNjQtYmFzaWMtZ2VuMl8xMDgwcCIsInhwdl9hc3NldF9pZCI6MjA5OTM5MDc1NDMzMzIyNywiYXNzZXRfYWdlX2RheXMiOjUzLCJ2aV91c2VjYXNlX2lkIjoxMDYyNiwiZHVyYXRpb25fcyI6NzQsInVybGdlbl9zb3VyY2UiOiJ3d3cifQ%3D%3D&ccb=17-1&vs=40cc538407ed850e&_nc_vs=HBksFQIYRWZiX3Blcm1hbmVudC84RjQ1MjRCRjZDOEM2NkM2OTczNDQ1N0IzNUE0RDk5Q19tdF8xX3ZpZGVvX2Rhc2hpbml0Lm1wNBUAAsgBEgAVAhhAZmJfcGVybWFuZW50L0NFNDhEN0ZCQTQ2QzcwMzMxQjYzRkRDMDEyMjMzNUIyX2F1ZGlvX2Rhc2hpbml0Lm1wNBUCAsgBEgAoABgAGwKIB3VzZV9vaWwBMRJwcm9ncmVzc2l2ZV9yZWNpcGUBMRUAACbWiMGC0Ni6BxUCKAJDMywXQFKIAAAAAAAYGmRhc2hfaDI2NC1iYXNpYy1nZW4yXzEwODBwEQB1AmWEpgEA&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&_nc_zt=28&oh=00_AQJRcGmKVGbboPs0rgLgTki_KDvz5soj3ewtJPyq0XnebA&oe=6A9A4B93&bitrate=635794&tag=dash_h264-basic-gen2_1080p"
poster: "https://scontent-bru2-1.xx.fbcdn.net/v/t15.5256-10/743632818_1311024014433507_8835916666377948757_n.jpg?_nc_cat=104&ccb=1-7&_nc_sid=b07905&_nc_ohc=fC4lNNSNHM8Q7kNvwE0l4PZ&_nc_oc=AdorsiMxrwkYzq_4SfEJBllvN-cWawzYv9aj4lXfPtCRuewDLoaHdnOMXT5dFzdhyMw&_nc_zt=23&_nc_ht=scontent-bru2-1.xx&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&oh=00_AQLmzSIXWNWqbEwSEtbm2N7VtCgM1TWevmpz6hKLM259Cw&oe=6A9A5275"
source: "Source: [ai.meta.com](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/)"
```

On the desktop, Meta says the model handles workflows that run across several applications at once while the information inside them changes mid-task. It holds context through long sessions, adjusts when requirements shift, and learns unfamiliar interfaces with minimal human input. It does not reason about every desktop action in isolation — it decides when writing a script is faster than driving the UI, and it can group actions into batches for each stage of a job. In one scenario, organising a dinner party, the model encounters new information while placing a food order, notices the task has changed and updates its own plan.

```video outside
src: "https://video-bru2-1.xx.fbcdn.net/o1/v/t2/f2/m412/AQNPq4qEiHzhxFVj3l0PySJJK-EGaHgtE2XSdJPkK4e1QCPpBEFy27NCOy1u3Pp8H4I4t-5M_t4oryHCpSPHAcTDqngEaLBHyhdqva_f2Bfg8Q.mp4?_nc_cat=107&_nc_sid=5e9851&_nc_ht=video-bru2-1.xx.fbcdn.net&_nc_ohc=Ap8NUqm8x4cQ7kNvwFtp7rF&efg=eyJ2ZW5jb2RlX3RhZyI6Inhwdl9wcm9ncmVzc2l2ZS5GQUNFQk9PSy4uQzMuMTkyMC5kYXNoX2gyNjQtYmFzaWMtZ2VuMl8xMDgwcCIsInhwdl9hc3NldF9pZCI6MTM4MjUzNDgzMDM4OTIzNSwiYXNzZXRfYWdlX2RheXMiOjUzLCJ2aV91c2VjYXNlX2lkIjoxMDYyNiwiZHVyYXRpb25fcyI6OTUsInVybGdlbl9zb3VyY2UiOiJ3d3cifQ%3D%3D&ccb=17-1&vs=94a28c6ee5638a63&_nc_vs=HBksFQIYRWZiX3Blcm1hbmVudC81NDRERTE5QTBCRDIzNzNGQjA2MkU1Nzg0OTM0RERBQV9tdF8xX3ZpZGVvX2Rhc2hpbml0Lm1wNBUAAsgBEgAVAhhAZmJfcGVybWFuZW50L0E4NDhEQ0M4NkVBRUJERkRBMkNFMzA5NjE4OEE5RkFGX2F1ZGlvX2Rhc2hpbml0Lm1wNBUCAsgBEgAoABgAGwKIB3VzZV9vaWwBMRJwcm9ncmVzc2l2ZV9yZWNpcGUBMRUAACbm36OXj9r0BBUCKAJDMywXQFfdT987ZFoYGmRhc2hfaDI2NC1iYXNpYy1nZW4yXzEwODBwEQB1AmWEpgEA&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&_nc_zt=28&oh=00_AQJ6dhhc27J8pKol0WbDB7U4VhDYQzYge1ta_qK3SXKURw&oe=6A9A7535&bitrate=556440&tag=dash_h264-basic-gen2_1080p"
poster: "https://scontent-bru2-1.xx.fbcdn.net/v/t15.5256-10/743118213_2070164470584140_1479919771579532235_n.jpg?_nc_cat=111&ccb=1-7&_nc_sid=b07905&_nc_ohc=P1U-ROn40jYQ7kNvwHdjgGy&_nc_oc=Adr7rVLQcegStadnnXUbl_V9ozFBUD-zBZfqSrO6s5kfDDvEfejYE9HGfr9kC3lFJKs&_nc_zt=23&_nc_ht=scontent-bru2-1.xx&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&oh=00_AQK9-B1mvSr4T99S4li1BbmFGgf3i2jOGblA3Po2BwK9yQ&oe=6A9A4C44"
source: "Source: [ai.meta.com](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/)"
```

Coding is where Meta reports the clearest gain. The company cites real work on large, complex codebases: finding and fixing difficult bugs, adding features to enterprise systems, running large code migrations. On building web applications and end-to-end question-answering systems, it says the model is substantially ahead of the first Muse Spark. It was trained to move between different runtimes and to hold together long multi-step scenarios, and it supports the features agentic coding tools now expect — plan mode, goal anchoring, delegation to subagents, context compaction.

In an OpenCode demo the model builds a chat web application, takes screenshots of it automatically, spots user-visible bugs, traces them to the responsible code, fixes them and verifies the result — coding, multimodal perception and tool calls in one loop.

Meta's own developers and researchers use Muse Spark 1.1 daily, and on the company's main internal coding benchmark it improves markedly on Muse Spark and is, in Meta's words, comparable to leading alternatives. Researchers also use it to automate development work and model evaluation.

```figure outside
src: "https://dataist.ai/news/predstavliaem-novuiu-model-muse-spark-1-1/fig_0.jpg"
caption: Inference-time compute scaling chart for Muse Image
source: "Source: [ai.meta.com](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/)"
```

A second demo, built around DeepSWE and OpenCode, has the model evaluate itself on a subset of DeepSWE tasks at several reasoning levels and then assemble an analysis dashboard from the results.

```video outside
src: "https://video-bru2-1.xx.fbcdn.net/o1/v/t2/f2/m412/AQPngUirWseAuQWmHYIxg_pcua8iVY4VcYXrn45qHsP8la2K5bE0a-9XH282OX05zS8vB_MCvbSpcKFc4U9TCS1f8Q1XXjJDWnKTGvM1qvYuXw.mp4?_nc_cat=111&_nc_sid=5e9851&_nc_ht=video-bru2-1.xx.fbcdn.net&_nc_ohc=NLEIg50NG20Q7kNvwGTiuTQ&efg=eyJ2ZW5jb2RlX3RhZyI6Inhwdl9wcm9ncmVzc2l2ZS5GQUNFQk9PSy4uQzMuMTkyMC5kYXNoX2gyNjQtYmFzaWMtZ2VuMl8xMDgwcCIsInhwdl9hc3NldF9pZCI6MTAwODUyMjA3ODU1MDI1NywiYXNzZXRfYWdlX2RheXMiOjUyLCJ2aV91c2VjYXNlX2lkIjoxMDYyNiwiZHVyYXRpb25fcyI6MTA1LCJ1cmxnZW5fc291cmNlIjoid3d3In0%3D&ccb=17-1&vs=197de9114d35f64f&_nc_vs=HBksFQIYRWZiX3Blcm1hbmVudC9GMTQ0RDIwNkEwQTNDMEQ1NDk5MzUzQkUzNkU2RTQ4Ml9tdF8xX3ZpZGVvX2Rhc2hpbml0Lm1wNBUAAsgBEgAVAhhAZmJfcGVybWFuZW50Lzk4NDIzQUMyRDREQ0EwREEyREUxMkE5QUE2OUFGNDg2X2F1ZGlvX2Rhc2hpbml0Lm1wNBUCAsgBEgAoABgAGwKIB3VzZV9vaWwBMRJwcm9ncmVzc2l2ZV9yZWNpcGUBMRUAACbi4-uD28_KAxUCKAJDMywXQFpgAAAAAAAYGmRhc2hfaDI2NC1iYXNpYy1nZW4yXzEwODBwEQB1AmWEpgEA&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&_nc_zt=28&oh=00_AQJ-t29fTUERz2aNZF65MOhQ48nL4dyBm4YEoUIqDLL25g&oe=6A9A6B25&bitrate=922253&tag=dash_h264-basic-gen2_1080p"
poster: "https://scontent-bru2-1.xx.fbcdn.net/v/t15.5256-10/741719696_1201872165411641_4625783731183425866_n.jpg?_nc_cat=105&ccb=1-7&_nc_sid=b07905&_nc_ohc=DtPCgD-vekkQ7kNvwHOYcSF&_nc_oc=AdqHGxnHG3aw7y-a9eD3HU-zfwpBvTvM6kte81TYTTSqe-RSNyzG0SDH5p3F0h9p0v0&_nc_zt=23&_nc_ht=scontent-bru2-1.xx&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&oh=00_AQLoFsyHeQrPCuwTyTkuNJt4RQZGZG8DNYVg2YBL1XduyQ&oe=6A9A72B1"
source: "Source: [ai.meta.com](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/)"
```

The multimodal side covers visual understanding, multimodal reasoning and tool use, with outputs tied back to the source material: image-to-code artifact generation, detailed descriptions of images and video, and agentic workflows in multimodal settings. Meta's argument is that this matters most where perception and action have to happen together — the model reads an image and audio, keeps the details through a long workflow, and uses them when acting on the user's computer. The demonstration is a Facebook Marketplace listing: the model takes a phone video, selects usable stills from it, analyses the item, opens the user's browser and posts the listing itself.

Before release, Meta ran extended safety testing under its frontier AI scaling framework, which sets the evaluations, threat models and thresholds required to deploy the company's most capable models. Across the frontier risk categories — chemical and biological, cybersecurity, and loss of control — the company says Muse Spark 1.1 stays within safe limits. It also reports resistance to direct jailbreaks and to indirect attacks through untrusted data, prompt injection and developer-prompt attacks, plus fewer hallucinations and less tendency to agree with a user against the facts. The full account is in the evaluation report.

Early API partners describe it as a viable foundation for agents. They single out the combination of a million-token window, image, video and PDF input, built-in search with citations, reasoning, coding, structured output and parallel tool calls, delivered through an OpenAI-compatible interface. Cline, whose developers were given early access, says Muse Spark works well with tools and is cheap enough to run real coding tasks at scale. Box says that on its internal enterprise task set Muse Spark performed comparably to leading frontier models, and highlighted structured procedural workflows in professional services, the public sector and industry; Yashodha Bhavnani, Box's VP of AI products, called it a fit for organisations. The developer of OpenClaw praised its speed and capability for running agents.

Read the announcement for hard numbers and it thins out quickly. The one figure in it is the million-token context window, which is now table stakes rather than a differentiator. Every comparative claim — better than Muse Spark, comparable to leading alternatives — rests on Meta's own internal coding benchmark, with no competitor named and no score given. The detailed evaluations exist in a separate report, but the announcement itself is built on demos and partner testimonials, and demos are chosen by the vendor. That is a defensible way to launch a point release. It is not a way to establish where a model sits against Gemini, Claude or GPT, and the framing around personal superintelligence is doing work the benchmarks are not.

The gap the release is quietest about is price. Cline's endorsement is explicitly economic — the model is cheap enough to run real coding work at volume — and for agentic workloads that burn a million tokens of context per task, cost per token is the entire product decision, not a footnote to it. Meta named no price. Publishing a partner quote about affordability while withholding the rate card is a choice, and it usually means the rate card is not final.

Meta says it is already training more capable models and will say more later. That is the tell: a company presenting version 1.1 as movement toward personal superintelligence, while pointing developers at a public-preview API and asking them to build agent infrastructure on a model it has already begun replacing.
