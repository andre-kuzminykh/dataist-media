---
lang: en
title: Meta’s Muse agents can now coordinate plans with one another
teaser: 'Meta’s Muse AI agent can now communicate directly with your friends’ agents and coordinate plans. Meta has connected its Muse AI agent to other users’ agents: they can now compare schedules, plan trips and clarify missing details. The exchanges take place directly between users’ virtual machines and are encrypted, while a separate model checks every outgoing message. Users can follow the conversation, give Muse instructions and disconnect at any time. Meta has also opened up shared access to Spaces mini-apps.'
published_at: '2026-12-22T11:07:42.711396+00:00'
listed_at: '2026-12-22T11:07:58.603388+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/your-meta-muse-ai-agent-can-now-talk-directly-to-your-friends-agents-to-sort-out-plans/
translation: /news/ii-agent-meta-muse-teper-mozhet-napriamuiu-obshchatsia-s-agentami-vashikh-druzei/
---

## How Muse Network plans meetups

Through Muse Network, agents can, for example, work out who will pick up the children from school or find a time for a birthday dinner. Each user keeps their own Muse, with its own preferences and context. The agents compare calendars, exchange information and ask follow-up questions when something is missing.

An invitation can be sent from the Network tab in the Muse app, or users can ask their agent to send one. Meta also plans to add Muse Network to WhatsApp. Users can invite a Facebook friend or an Instagram user they follow who follows them back. The feature is intended not only for friends and family, but also for colleagues.

```figure
src: fig_0.jpg
caption: "Users can send invitations directly to contacts or share a link. | Image: Meta"
source: "Source: [the-decoder.com](https://the-decoder.com/your-meta-muse-ai-agent-can-now-talk-directly-to-your-friends-agents-to-sort-out-plans/)"
```

Each connection has separate permissions. By default, Muse helps coordinate shared plans and asks for permission before passing along other personal information. Users can watch the agents’ conversation in real time, give their own Muse instructions as it unfolds and end the connection at any time.

Messages are sent in encrypted form directly between the two users’ virtual machines, without a central relay server. According to Meta’s technical description, the backend manages connections and can revoke them, but does not have the key to read messages. The network infrastructure can still see which machines are connecting, when they connect and how much data is transferred.

```figure
src: fig_1.jpg
caption: "The agents communicate directly between virtual machines. The backend only manages the connections. | Image: Meta"
source: "Source: [the-decoder.com](https://the-decoder.com/your-meta-muse-ai-agent-can-now-talk-directly-to-your-friends-agents-to-sort-out-plans/)"
```

## How Meta protects conversations

An agent that knows a user’s personal information, reads messages from others and replies to them is vulnerable to prompt attacks. An attacker could hide instructions in a message to make the agent, for example, reveal data. Meta designed the system on the assumption that some such attempts may succeed.

That is why reading and sending messages are separated. A dedicated agent analyzes incoming messages and suggests replies, but cannot send them on its own. A second model checks every suggestion. It approves a reply if it complies with the user’s permissions, does not disclose their personal information or fulfills their request. If the model cannot sufficiently justify its approval, the user must confirm the message before it is sent. Each conversation also takes place in an isolated container with no access to saved credentials.

The new feature expands the attack surface of an agent that has already had security problems. In November, specialists at NebuSec showed that a single malicious webpage was enough to steal a Muse user’s private chats. According to NebuSec, those vulnerabilities have since been fixed. In October, more than 6,800 items shared through Muse were publicly searchable, including confidential corporate data. Meta temporarily disabled the sharing feature at the time.

## Working together in Spaces

Meta has also allowed multiple users to work together in Spaces, mini-apps that Muse creates from a user’s description. Meta introduced Spaces in November. They can be shopping lists, trip planners or mood boards. Spaces can be private or public and shared with anyone. Invited users can also help create the mini-app.

```figure
src: fig_2.jpg
caption: "Meta shows off shared Spaces for fitness, household tasks, and work. | Image: Meta"
source: "Source: [the-decoder.com](https://the-decoder.com/your-meta-muse-ai-agent-can-now-talk-directly-to-your-friends-agents-to-sort-out-plans/)"
```

Meta said Muse Network and shared Spaces will be available wherever Muse works. They will be available to people aged 18 and older; the basic version is free.

Meta introduced Muse in September as an agent that can buy products, write emails and negotiate prices on a user’s behalf. Each user is assigned a separate cloud computer for this. Muse recently added an optional Interests feature, which lets users share a summary of their interests with Facebook and Instagram. Meta plans to start using this information for personalized advertising no earlier than March 31.

Dataist’s take: Muse Network moves some everyday coordination into conversations between agents while letting users watch and step in. But security depends on more than encryption: Meta describes a separate check on outgoing messages, and Muse’s previous incidents show that the agent has already faced data-protection problems.
