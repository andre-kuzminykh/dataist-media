---
lang: en
title: Ethereum researchers debate how soon AI could threaten wallets
teaser: 'Ethereum researcher Justin Drake advises users to move funds to wallet addresses that have never signed a transaction, because signing exposes the public key. The warning comes amid debate over whether advances in AI could eventually make that exposure dangerous. For now, the risk is theoretical: an attacker would need to derive the private key from the public one, and Ethereum’s ECDSA signature scheme has not been practically broken.'
published_at: '2026-10-08T14:07:24.786746+00:00'
listed_at: '2026-10-08T14:07:35.965590+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/ai-math-breakthroughs-have-ethereum-researchers-debating-how-fast-wallet-security-could-collapse/
author: neuronium
translation: /news/proryvy-ii-v-matematike-zastavili-issledovatelei-ethereum-sporit-kak-skoro-rukhn/
---

## What signing exposes

An address whose public key has not been revealed exposes only a hash of that key. The hash cannot be used to recover the public key, leaving the funds protected from this particular attack.

Once the address signs a transaction, the public key becomes visible. In theory, an attacker could then use it to calculate the private key and access the funds.

## Buterin’s caution

Ethereum co-founder Vitalik Buterin agreed with Drake in a reply on X, but warned against rushing. He said he had lost more money through failed transfers than through hacks.

Buterin’s longer-term preference is for an architecture that relies on hash functions wherever possible. Even lattice-based schemes, often considered resistant to quantum computers, could weaken as AI advances.

I think the useful distinction here is between a cryptographic vulnerability that exists today and a future risk that researchers are trying to anticipate. The announcement offers no evidence that AI can currently derive private keys from exposed public keys. What I’d want to know is how much warning wallet users would get before that changed: Drake’s advice matters most if the threat arrives faster than wallets and users can adapt.
