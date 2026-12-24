---
lang: en
title: Anthropic’s OSS Scanner found 85,000 vulnerabilities, but only a quarter were fixed
teaser: Anthropic says its free OSS Scanner tool was used by 594 open-source projects from October through December 15. The scanner sent project maintainers 85,077 vulnerability reports; 25%—21,337—have been fixed. Most reports, 71,199, included a patch proposed by Claude, and vulnerabilities with proposed patches were about 40% more likely to be fixed within two weeks. The data suggests AI can help not only find bugs but also prepare fixes, though maintainers still cannot keep up with many of them.
published_at: '2026-12-22T18:07:39.582465+00:00'
listed_at: '2026-12-22T18:07:56.358582+00:00'
category: ai
score: 0.9
source: https://www.wired.com/story/theres-good-news-and-bad-news-in-anthropics-new-open-source-patch-report/
translation: /news/otchet-anthropic-ob-ispravleniiakh-v-otkrytom-po-khoroshie-i-plokhie-novosti/
---

## Which vulnerabilities get fixed

Of all the issues found, 12,253 reports—14%—were rated high or critical severity. According to Anthropic, project maintainers fixed 36% of the vulnerabilities in this group. That is more than the share fixed across all findings, but still less than half.

```figure
src: fig_0.mp4
source: "Source: [wired.com](https://www.wired.com/story/theres-good-news-and-bad-news-in-anthropics-new-open-source-patch-report/)"
```

Anthropic allows that some reports may have gone unfixed because maintainers considered the OSS Scanner findings inaccurate. But a spot check by an independent organization found that 99% of high- and critical-severity findings were valid and correctly rated. For medium-severity vulnerabilities, the figure was 94%.

## Patches help speed up fixes

Since October, Claude has prepared and reviewed at least one proposed patch for 84% of reports—71,199 out of 85,077. Vulnerabilities accompanied by such a proposal were about 40% more likely to be fixed within two weeks than findings in the same group without a patch.

Anthropic co-founder Ben Mann said models are getting better at finding vulnerabilities and drafting fixes. He said the company’s priority is to get patches to open-source maintainers before similar capabilities become available to attackers. Developers fixed more than 21,000 issues in two months, often with small teams of volunteers, Mann added.

## Why defenders struggle to keep up

Over the past year, AI tools have accelerated the discovery of vulnerabilities that attackers could exploit. Rapid bug detection gives developers and cybersecurity professionals a chance to fix issues before they cause problems. But automated discovery also creates a new burden: defenders receive too many findings in too short a time and cannot investigate them all.

Small open-source projects face particular challenges: they often lack people and funding. Other companies, including OpenAI, have also launched free support for these projects, but the ecosystem remains enormous. Anthropic’s statistics show progress on one front, but the overall state of software security remains mixed.

Jen Easterly, the former head of the US Cybersecurity and Infrastructure Security Agency, previously told WIRED that AI tools could help create more secure software and fix vulnerabilities automatically and faster. In the long run, this could support large-scale upgrades and protection of critical infrastructure. For now, developers and cybersecurity professionals are trying to handle the flow of vulnerabilities: faster discovery alone does not mean fixes will be ready in time.

Dataist's take: AI-proposed patches could help maintainers move faster from finding a bug to fixing it. But even with reports that are highly accurate, only a quarter of the vulnerabilities found have been fixed so far, and the flow of new findings remains a significant burden for projects with small teams.
