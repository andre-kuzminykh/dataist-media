---
lang: en
title: OpenAI and Google use AI to uncover a critical PHP flaw
teaser: 'OpenAI says GPT-5.6 Sol and Google’s Gemini 4 Argon helped uncover a critical PHP vulnerability affecting millions of websites. Wiz says Gemini 4 Argon was especially useful across the work: finding the flaw, developing exploits, building attack-detection tools and checking the fix. The case shows how AI can compress both sides of vulnerability research—and why a flaw that was once hard to exploit may become a practical target at scale.'
published_at: '2026-10-21T20:11:13.492978+00:00'
listed_at: '2026-10-21T20:11:30.461078+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/openais-gpt-5-6-sol-and-gemini-4-argon-discovered-the-critical-php-vulnerability-affecting-millions-of-websites/
author: neuronium
translation: /news/gpt-5-6-sol-ot-openai-i-gemini-4-argon-ot-google-nashli-kriticheskuiu-uiazvimost/
---

## From one PHP setup to many

An exploit built for a specific PHP installation used to require substantial adaptation before it could work across other versions and configurations. Wiz says large language models can automate that work, adjusting exploits to different PHP versions, configurations and memory layouts.

That changes the practical reach of a vulnerability. A flaw that was difficult to exploit on one system can become easier to adapt across many systems.

The fix took two months and involved five stages. PHP developers, Wiz, Cloudflare and US government bodies, including CISA and the White House, took part. OpenAI presents the process as a framework that could be repeated for future AI-assisted cybersecurity discoveries.

## The question beyond the discovery

OpenAI expects the number of discoveries on the scale of PHP2Shell to rise sharply in the coming months. It also warns that the same AI capabilities that help researchers find vulnerabilities could help attackers.

I think the most important claim here is not that AI found a flaw, but that it can make exploit adaptation less labor-intensive. That could widen the pool of systems exposed to a known vulnerability. The announcement says the fix was checked, but offers little detail on how the detection tools performed or how widely the repaired versions have been adopted.

If AI makes vulnerability research faster, the advantage will depend not only on who finds a flaw first, but on whether defenders can distribute and verify a fix before the same capabilities reach attackers.
