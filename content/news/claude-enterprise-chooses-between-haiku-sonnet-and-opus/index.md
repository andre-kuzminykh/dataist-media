---
lang: en
title: Claude Enterprise chooses between Haiku, Sonnet and Opus
teaser: Anthropic has added a beta Auto mode to Claude Enterprise. It analyzes the first message and selects a model and reasoning level for the chat. Simple tasks, such as correcting grammar, go to Haiku 5.5; everyday work goes to Sonnet 5.5; and multi-step or high-stakes tasks go to Opus 5.5. An administrator at an organization with access to the feature must enable Auto. After that, it becomes the default setting, though users can manually choose another model.
published_at: '2026-12-15T14:07:35.920493+00:00'
listed_at: '2026-12-15T14:07:57.085150+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/claude-enterprise-gets-an-automatic-model-router-that-picks-between-haiku-sonnet-and-opus/
translation: /news/claude-enterprise-sam-vybiraet-mezhdu-haiku-sonnet-i-opus-s-pomoshchiu-avtomatic/
---

## How automatic selection works

Usually, the model chosen for a chat is used until the conversation ends. If it is switched midway through, the entire conversation has to be processed again, at a higher cost.

According to Anthropic’s tests, overall spending stayed roughly the same with Auto enabled, though results varied by organization. Organizations that had Sonnet or Haiku as their default model generally paid a little more.

Auto is available only in the new interface, which combines chat and Cowork. Organizations with zero data retention, a HIPAA-ready configuration, or self-managed encryption keys cannot use it.

## OpenAI changes its approach to automatic selection

OpenAI has changed its approach to automatic model selection several times. In December 2025, the company removed the router it had added with GPT-5 for free users and $5 subscribers. In September 2026, automatic switching to reasoning mode became unavailable on Plus and Pro.

On Monday, OpenAI began restoring the feature for Plus, Pro, and Business. ChatGPT now automatically changes only the reasoning level; it does not choose a different model.

Dataist’s take: Auto in Claude Enterprise makes model selection easier, but does not remove access restrictions for organizations. The mode works only in the new interface and is unavailable with certain data-retention and encryption settings. Costs can also vary: in Anthropic’s tests, they depended on the organization and its previous default model.
