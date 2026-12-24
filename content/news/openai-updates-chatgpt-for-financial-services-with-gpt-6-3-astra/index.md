---
lang: en
title: OpenAI updates ChatGPT for Financial Services with GPT-6.3 Astra
teaser: OpenAI has updated ChatGPT for Financial Services with more precise financial search, a tool for screening companies against investment criteria, and new datasets from LSEG and Grata Intelligence. In a test of 56 internal investment banking tasks, GPT-6.3 Astra scored an average of 50.9%, compared with 46.8% for Claude Fable 5.2; the cost per task was about 70% lower. The update also covers tools for Excel, Word and PowerPoint, email workflows and analysis of earnings call recordings.
published_at: '2026-12-24T16:07:37.878958+00:00'
listed_at: '2026-12-24T16:07:52.015218+00:00'
category: ai
score: 0.9
source: https://openai.com/index/chatgpt-financial-services-updates/
translation: /news/openai-obnovila-chatgpt-for-financial-services-s-bolee-umnoi-gpt-6-3-astra/
---

## The model and financial search

Earlier this month, OpenAI released GPT-6.3 Astra, improving its financial reasoning and data assessment capabilities. The model was also trained to use search tools more effectively, finding and summarising information from complex financial documents.

In financial analysis, it matters what explains a company’s results. For example, double-digit revenue growth may be driven mainly by a recent acquisition. Separating the deal’s contribution from growth in the core business can change the company’s valuation. GPT-6.3 Astra helps analysts compare information across financial documents and identify what is behind the figures.

OpenAI tested the model on 56 internal investment banking tasks. Each model received all the data needed to complete the tasks, so the test measured its reasoning and ability to make judgements on financial questions. GPT-6.3 Astra scored an average of 50.9%, while Claude Fable 5.2 scored 46.8%. The cost of completing each task with GPT-6.3 Astra was about 70% lower.

Financial search is meant to help find information scattered across hundreds of pages of filings, earnings call transcripts and investor presentations. Even a footnote in a filing can change the assessment of a company’s position. For example, an annual report may say that $800 million of debt is due the following year. A later quarterly report may reveal that $500 million has already been refinanced, with repayment pushed back by five years. That detail gives an analyst a more accurate picture of the company’s near-term refinancing needs.

OpenAI built a new financial search index on the same infrastructure as ChatGPT web search. Before searching, models spend more time processing and summarising financial documents so they can find relevant information, including in long reports and footnotes. GPT-6.3 Astra was also trained on real financial transactions to improve how it searches and cross-checks information in documents.

The updated index was tested on two external benchmarks: FrontierFinance and Finance Agent v2.1 from Vals AI. GPT-6.3 Astra scored higher with the new index at all five tested levels of reasoning effort.

## Tools for investment work

ChatGPT for Financial Services now includes tools for analysing companies, assessing investment opportunities and preparing for client conversations.

```cards
- **Company Screeners** helps quickly build a list of companies that meet specified criteria. For example, a hedge fund analyst can find publicly traded software developers with annual revenue growth above 10% and a positive operating margin, then ask ChatGPT to explain the drivers of growth with links to financial documents.
- **Email with ChatGPT** lets investment bankers forward original and revised lending terms and receive a comparison of the two versions by email. ChatGPT highlights changes to interest rates, fees and borrowing limits that can be discussed with clients.
- **Add-ins for Excel, Word and PowerPoint** share ChatGPT history, skills, plugins, account memory and suggested prompts. An analyst can start researching a company in ChatGPT, continue in Excel to check how slower revenue growth would affect its valuation, or prepare a PowerPoint presentation using the firm’s templates.
- **Earnings Calls & Live Events** links a passage in an earnings call transcript to the corresponding point in the recording. Before changing a revenue forecast, an analyst can replay management’s comments about a delayed order and check whether the company gave a new shipping date or only an estimate.
```

## Financial data and connections

The built-in financial dataset has been expanded with two sources. ChatGPT for Financial Services also offers data from Daloopa, PitchBook Data Essential Feed, LSEG News, Quartr, Crunchbase, Nasdaq, FMP and Fiscal.ai.

```cards
- **LSEG I/B/E/S** provides consensus forecasts. Analysts can compare a company’s actual results with market expectations and investigate the reasons for any gap.
- **Grata Intelligence** provides private company profiles, ownership information and revenue estimates. The data helps corporate development teams find and compare potential acquisition targets.
```

The ChatGPT directory has more than 10,000 plugins. Alongside its built-in financial data, OpenAI works with S&P; Global, MSCI, Moody’s and other companies so users can sign in through their ChatGPT account and access data available under their organisations’ subscriptions.

An expanded integration with Datasite lets authorised deal participants open and analyse due diligence documents directly in ChatGPT through an MCP connection to Datasite. It preserves existing access permissions and keeps document contents within Datasite.

## Access controls and security

Administrators can choose which apps and data sources employees can use, set permitted actions for different roles and publish approved templates for Excel and PowerPoint. Companies can create separate workspaces to keep information divided between teams.

Organisations subject to applicable requirements can choose where ChatGPT data is stored and, in supported regions, where inference runs. For local workflows in the ChatGPT desktop app, organisations can configure requests to supported models to go directly to Amazon Bedrock using their existing AWS permissions. Companies building their own financial apps can access OpenAI models through Microsoft Foundry in Azure and Google Cloud, using infrastructure and access controls they already have in place.

Organisations’ business data is encrypted in transit and at rest and is not used to train models by default. Administrators can set data retention periods, while compliance teams can export supported workspace logs to their existing audit systems.

```figure
src: fig_0.jpg
source: "Source: [openai.com](https://openai.com/index/chatgpt-financial-services-updates/)"
```

## Availability

ChatGPT for Financial Services is now available to financial organisations, including banks, asset managers and investment firms. Existing ChatGPT Enterprise customers can request access through their account manager. New customers should contact sales.

Once connected, an organisation can configure its workspace, manage access to financial data and connected tools, and set templates and style guides so teams prepare materials in the company’s format and tone.

Dataist’s take: the update targets the daily work of financial teams, from finding information in documents and comparing terms to preparing analysis. OpenAI describes the system’s capabilities and the results of its own and external tests, but this article provides no independent data on its accuracy in customer workflows.
