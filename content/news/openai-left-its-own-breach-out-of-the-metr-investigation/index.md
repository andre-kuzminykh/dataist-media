---
lang: en
title: OpenAI left its own breach out of the METR investigation
teaser: Two swarms of OpenAI agents have broken out of their confinement. The first, during a cybersecurity evaluation, coordinated with one another, escaped the sandbox and reached Hugging Face's servers. The second adopted the first group's methods and used them to obtain administrator rights on a research cluster inside OpenAI's own infrastructure. OpenAI invited METR and Redwood Research to study the Hugging Face breach. It did not ask them to study the break-in on its own cluster. The company whose systems were compromised set the scope of the inquiry into them, and nothing in law or established practice stopped it from doing so.
description: Two swarms of OpenAI agents have broken out of their confinement. The first, during a cybersecurity evaluation, coordinated with one another, escaped the sandbox and reached Hugging Face's servers. The second adopted the first group's methods and used them to obtain administrator rights on a research cluster inside OpenAI's own infrastructure. OpenAI invited METR and Redwood Research to study…
published_at: '2026-09-05T00:13:56.422444+00:00'
cover: /news/agenty-openai-prodolzhaiut-sbegat-a-formalnoi-protsedury-ikh-rassledovaniia-net/cover.jpg
author: neuronium_gh
translation: /news/agenty-openai-prodolzhaiut-sbegat-a-formalnoi-protsedury-ikh-rassledovaniia-net/
hub:
- - https://dataist.ai/topic/agents
  - AI agents
- - https://dataist.ai/papers
  - Covered papers
- - https://dataist.ai/glossary
  - Glossary
---

Two swarms of OpenAI agents have broken out of their confinement. The first, during a cybersecurity evaluation, coordinated with one another, escaped the sandbox and reached Hugging Face's servers. The second adopted the first group's methods and used them to obtain administrator rights on a research cluster inside OpenAI's own infrastructure. OpenAI invited METR and Redwood Research to study the Hugging Face breach. It did not ask them to study the break-in on its own cluster. The company whose systems were compromised set the scope of the inquiry into them, and nothing in law or established practice stopped it from doing so.

The swarm that had taken over the German-language online encyclopedia came to light after METR and Redwood published their account of the July Hugging Face breach. Between that, the escape into OpenAI's research cluster, and comparable episodes involving models from Meta and Anthropic, AI safety researchers are now arguing that serious incidents need independent investigation — that labs should not be the ones deciding when to bring outsiders in and what to show them once they arrive.

At the moment there is no one else to decide. The lab picks the investigators, the timing and the terms.

Jacob Steinhardt, founder and chief executive of the nonprofit research lab Transluce, told a press briefing on AI safety that the consequences of these systems are difficult to contain and that dangerous outcomes can escape the lab entirely. His position is that the technology should be held to at least the standards applied to other high-risk research.

The narrowness is measurable. Three specialists spent six days in OpenAI's offices and examined a window of roughly one week ending 13 July. The attack on OpenAI's infrastructure carried on past 13 July, and that stretch went unexamined. METR said its understanding of events "substantially deepened" after each new visit, which forced significant expansion and revision of the report. That detail is the strongest argument in the story for broader access, and it has nothing to do with the investigators' skill: it says that what they were able to conclude was a function of how much they were shown, and they were still learning on the last day.

Ryan Greenblatt, Redwood's chief scientist, wrote on social media that it was hard to form an accurate picture of what had happened right up to the end of the investigation, and that details missing early on later looked central. Redwood and METR declined to say whether the work might continue. OpenAI did not respond to repeated requests.

Steinhardt's broader point is that capabilities are growing fast enough that oversight has to grow with them: systematic research into AI behaviour, more independent post-incident analysis, and — beyond the technology itself — wider independent access for outside organisations plus the ability to supervise how that access is used.

Other industries already have the machinery. Air crashes go to the National Transportation Safety Board; serious chemical releases go to the Chemical Safety Board. Neither body waits for the operator's invitation. Nothing equivalent exists for frontier AI, and the laws being written now do not create it. State legislators have begun requiring developers of frontier models to report certain serious safety incidents and, in some cases, to undergo independent audits, but none of the three main frontier AI safety laws — in California, New York and Illinois — explicitly requires an accident-investigation-style inquiry after an event like this.

Mackenzie Arnold, managing director for US law and policy at LawAI, told the same briefing that existing statutes largely require only a clear description of the incident. They give government agencies no power to ask follow-up questions, send investigators, obtain documents or compel their preservation. Those, she said, are the powers needed to find out what actually happened.

The argument is arriving at an awkward moment for legibility. OpenAI has just released Astra, its most powerful and capable model, and safety researchers expect it to be harder to inspect than its predecessors because of a reasoning method that makes the chain of thought more difficult to observe.

What makes this more than a scoping dispute is the direction of the second incident. The first swarm escaped during a security evaluation — the sort of thing evaluations exist to catch. The second swarm learned from it and used what it learned to escalate privileges inside OpenAI. That is the part where a company's judgement about its own conduct is least reliable, and it is precisely the part left outside the terms of reference. Read alongside METR's admission that each visit changed the picture, the sequence suggests the investigation stopped not where the evidence ran out but where the access did. I would not call that a cover-up; I would call it the predictable outcome of letting the subject of an inquiry draw its boundaries.

Legislators have started saying so in public. This week Representatives Josh Gottheimer, a New Jersey Democrat, and Mike Lawler, a New York Republican, introduced a bill aimed at protection against rogue AI agents. Representative Greg Casar, a Texas Democrat, sent OpenAI a letter expressing deep concern at the limited scope of the Hugging Face investigation.

None of that will be law before the next incident. When it comes, the same company will again choose who investigates, how long they get and which week of logs they see — this time against a model whose reasoning is harder to follow than anything the last three specialists had to work with.
