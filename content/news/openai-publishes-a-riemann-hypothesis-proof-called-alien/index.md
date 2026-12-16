---
lang: en
title: OpenAI publishes a Riemann hypothesis proof called alien
teaser: 'OpenAI published 12 new manuscripts with mathematical results, including a purported proof of the extended Riemann hypothesis. The work spans about 150 pages and relies on two other AI-generated papers: one is more than 200 pages long, the other 100. Mathematics professor Abhishek Saha called the proof unlike familiar human mathematics. MIT mathematician Andrew Sutherland independently checked OpenAI’s machine-readable proofs in Lean: the Riemann hypothesis proof passed all the tests he ran.'
published_at: '2026-12-13T12:08:48.123938+00:00'
listed_at: '2026-12-13T12:09:04.039550+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/math-professor-calls-openais-new-extended-riemann-hypothesis-proof-a-psychedelic-dream-conjured-up-by-a-superhuman-ai/
translation: /news/professor-matematiki-nazval-novoe-dokazatelstvo-rasshirennoi-gipotezy-rimana-ot/
---

## What was checked

Saha compared OpenAI’s approach with Levent Alpöge’s proof, prepared with the help of Claude. In his view, OpenAI’s work moves beyond the familiar foundations of number theory and appears to use a new mathematical theory developed by OpenAI’s models while working on other papers about computational complexity. Saha finds it difficult to determine how much Alpöge’s work influenced this approach. He described the proof’s style as highly unusual.

Sutherland used Claude Code to separately check OpenAI’s machine-readable proofs in Lean. Along with the extended Riemann hypothesis, several versions of the abc conjecture passed: the classical version and one with explicit bounds. Another claim failed a comparison test because its auxiliary lemma differed.

However, these checks confirm only the claims as written in Lean. As Sutherland notes in his verification log, it still needs to be established whether those claims accurately match OpenAI’s statements in the manuscripts.

## Mathematicians struggle to keep up with new proofs

OpenAI’s release came amid a stream of claims about AI-assisted proofs. In early December, Anthropic mathematician Levent Alpöge said that, with a colleague and extensive use of Claude, he had solved several major problems in number theory, including the extended Riemann hypothesis.

Unlike OpenAI, Alpöge has not yet presented proofs for his claims. Instead, he posted 41 uncompiled Lean files, each ending with the word `sorry`—a marker for a missing proof. Even after Alpöge’s proof of the Riemann hypothesis was formally checked in November, the Clay Mathematics Institute said formal correctness alone was not enough: detailed human understanding of the proof and careful review were also needed.

Experts also criticized Alpöge’s unpolished code, published without a conventional scientific paper, as well as an earlier OpenAI release, when the company published more than 700 AI-generated manuscripts that were difficult to understand. Mathematicians said scientific standards require people to be able to follow a proof before a problem can be considered solved. OpenAI’s 12 new papers have widened the gap: researchers are still just beginning to work through the earlier results.

Dataist's take: Lean verification helps establish the formal correctness of the claims as written, but it does not by itself confirm that they match the manuscripts’ conclusions or that mathematicians can understand them. In this case, verifying the code and understanding the proof remain separate tasks.
