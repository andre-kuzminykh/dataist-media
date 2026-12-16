---
lang: en
title: 1Password lets AI agents log in without seeing passwords
teaser: 1Password is giving AI agents a way to log in to accounts on a user’s behalf without seeing the passwords themselves. The service asks users to approve an agent’s login attempt, then supplies the credentials for it. That puts 1Password between an agent and the accounts it can act on—a timely pitch as banks are starting to detect agents operating inside customer accounts.
published_at: '2026-10-22T19:25:18.096700+00:00'
listed_at: '2026-10-22T19:25:31.302933+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/10/22/1password-launches-a-way-for-ai-agents-to-log-in-on-your-behalf-without-seeing-your-password/
author: neuronium
translation: /news/1password-pozvoliaet-ii-agentam-vkhodit-v-akkaunty-ot-vashego-imeni-ne-vidia-par/
---

## Access without handing over secrets

The flow links the agent, the user and 1Password. When an agent tries to sign in, it sends 1Password a unique digital key to confirm its identity. The user gets a notification and can approve the attempt. 1Password then enters the credentials, allowing the agent to carry out the task.

Users can choose Claude Duet from Anthropic, Dots, ChatGPT Work from OpenAI, Grok Bot, Muse from Meta, or agents from startup Town, which is developing an AI assistant. 1Password says it is working with other organizations to expand the service.

The company’s blog warns that giving an agent a password or another secret is a common way to grant access, but a copy could remain outside the user’s control. 1Password says its service lets people delegate tasks while keeping control of passwords and other data the agent needs.

## Banks are already seeing agents

On the day the service launched, Axios reported that US banks had started detecting agents operating in customers’ accounts. That does not necessarily mean agents are moving money without permission or taking over accounts. It reflects people increasingly allowing automated services to act for them, including on financial matters.

The problem is that most banks cannot tell whether an agent’s action was requested by the customer. Bankers who spoke with Axios called the situation frightening. A Chase representative also told the outlet that customers should not share their usernames and passwords with anyone.

**I think 1Password is addressing the right weakness: an agent may need authority to act, but it should not need a copy of the secret that grants that authority.** The announcement leaves the harder question open: how does a user know what an approved agent will do after it gets access? Without that clarity, keeping the password hidden may limit exposure without making delegation itself safe.
