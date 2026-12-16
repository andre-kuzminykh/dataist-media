---
lang: en
title: Claude traces the NSA’s cryptographic values to a C random-number generator
teaser: Claude connected a set of unexplained cryptographic values supplied by the NSA to a simple random-number generator, solving a puzzle that had lasted 25 years. The values were used to generate parameters for elliptic curves standardized by NIST in 2000. The answer took less than 30 minutes to find, and Anthropic says it makes deliberate weaknesses in the curves less likely.
published_at: '2026-10-17T15:08:55.642613+00:00'
listed_at: '2026-10-17T15:09:08.762791+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/anthropics-claude-cracks-a-25-year-old-nsa-cryptography-mystery-in-under-30-minutes/
author: neuronium
translation: /news/claude-ot-anthropic-razgadal-25-letniuiu-kriptograficheskuiu-zagadku-anb-menshe/
---

## The trail in the values

The NSA supplied the initial values but never explained how it had produced them. That silence left room for suspicions that the curve parameters had been deliberately weakened, and the puzzle drew the attention of cryptography enthusiasts.

Former NSA employee Jerry Solinas proposed that the values came from the hash of a humorous phrase. That explanation was wrong.

## A small generator, a narrow window

Claude traced the values to `lrand48`, a simple random-number generator in C. It had been run with a Unix timestamp from May 1997 to April 1998.

The clue was in the output: `lrand48` produces only 31-bit numbers, and some of the unexplained values consistently had zeroes in their highest bits.

Anthropic estimates that this explanation makes intentional weaknesses less likely. It will give the $36 864 prize for solving the puzzle to the Internet Security Research Group.

I think the speed is striking, but the result is still an explanation of how the values could have been generated, not a record of the original process. The announcement does not say whether independent researchers have verified the reconstruction. That distinction matters: a plausible origin can ease suspicion without settling what happened inside the NSA.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/10/NIST_seeds.mp4#t=0.1"
source: "Source: [the-decoder.com](https://the-decoder.com/anthropics-claude-cracks-a-25-year-old-nsa-cryptography-mystery-in-under-30-minutes/)"
```
