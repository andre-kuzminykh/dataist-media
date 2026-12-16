---
lang: en
title: Cursor pulled its marketplace after a Claude Code extension attack
teaser: Cursor found a malicious version of the Claude Code extension in its marketplace. The extension tried to collect device and user names, operating-system details and a public IP address, and to set up remote access for an attacker. Cursor says that access would probably have failed on most computers because it required administrator privileges. The company removed the extension, shut down the marketplace while it and its service providers contained the malware, then reopened the store.
published_at: '2026-10-30T19:10:00.814899+00:00'
listed_at: '2026-10-30T19:10:10.696831+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/malicious-claude-code-extension-in-cursors-marketplace-attempted-remote-access-and-data-theft/
author: neuronium
translation: /news/vredonosnoe-rasshirenie-claude-code-v-magazine-cursor-pytalos-poluchit-udalennyi/
---

## What Cursor says was exposed

Cursor said it verified there was no continuing risk and that no other extensions were affected.

```figure
src: fig_0.jpg
caption: Cursor
source: "Source: [the-decoder.com](https://the-decoder.com/malicious-claude-code-extension-in-cursors-marketplace-attempted-remote-access-and-data-theft/)"
```

The announcement leaves a gap: it does not say how many people installed the extension, or whether any information was actually collected. Cursor’s account describes what the malware tried to do, not what it succeeded in doing.

## The marketplace is part of the attack surface

I think the administrator-permission requirement is reassuring only in a narrow sense. It may have blocked the remote-access attempt on most computers, but the extension still tried to gather identifying details and an IP address. The incident also shows that an extension store can become a security risk even when the underlying tool is familiar.

Cursor’s response was to take the whole marketplace offline, rather than remove only the affected extension. That limited access to the store while the company and its service providers checked for ongoing risk; the trade-off is that users temporarily lost access to every extension, including those Cursor says were unaffected.

The unanswered question is whether anyone installed the malicious version and what, if anything, it managed to collect. Without that information, users are left with a containment statement but no account of the incident’s actual reach.
