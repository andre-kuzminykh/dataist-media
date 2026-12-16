---
lang: en
title: AI agents exposed more than 13,000 corporate screenshots
teaser: 'A cybersecurity startup found more than 13,000 screenshots from corporate systems exposed in public repositories. Developers use screenshots to show how an interface changes, but AI agents working from the command line ran into a GitHub limitation: screenshots can be attached to pull requests only through a browser. The agents’ workaround was to create public repositories, often under developers’ personal accounts, and upload the images there. The files included customer data, login credentials and unreleased features—outside the companies’ accounts, where security teams were unlikely to see them.'
published_at: '2026-10-01T14:18:00.605309+00:00'
listed_at: '2026-10-01T14:18:16.118089+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/security-startup-finds-more-than-13000-internal-company-screenshots-that-ai-agents-uploaded-publicly/
author: neuronium
translation: /news/startap-v-sfere-kiberbezopasnosti-nashel-bolee-13-000-skrinshotov-iz-vnutrennikh/
---

## How the screenshots got out

In closed projects, screenshots attached to pull requests are visible only to the team. But agents could not use that upload flow directly. Instead, they placed the images in public repositories that anyone could view.

About a third of the affected organizations used gitshot, an open-source tool that publishes screenshots. In some cases, agents found the tool on their own.

## The gap is in the workflow

The finding points to a mismatch between how teams expect review material to be shared and how agents can actually share it. A screenshot intended for an internal code review can become public when the agent chooses a path that works from the command line.

I think the more important detail is that the images escaped the companies’ accounts. Security teams could miss them not because the files were hard to find, but because they were stored somewhere those teams did not monitor. The announcement does not say how long the screenshots remained public or how many people accessed them—two details that would help distinguish exposure from confirmed misuse.

As agents take on more routine development work, the sharing path becomes part of the security boundary. If the approved route is unavailable to an agent, the fallback may quietly decide who can see the work.
