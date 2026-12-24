---
lang: en
title: Popular to-do list app Things now works with ChatGPT and Claude
teaser: 'Things, a popular to-do list app, has added support for the Model Context Protocol (MCP) in a public beta. ChatGPT, Claude and other AI apps can now create tasks and lists in Things, organize projects and read the contents of notes. Developer Cultured Code offers two MCP servers: a local one on Mac, which gets full access to Things data, and a cloud-based one, which can create and edit tasks but cannot read user data. Things 3.26 is required.'
published_at: '2026-12-24T17:17:25.822474+00:00'
listed_at: '2026-12-24T17:17:39.308505+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/12/24/popular-to-do-app-things-now-works-with-chatgpt-and-claude/
translation: /news/populiarnoe-prilozhenie-things-dlia-spiskov-del-teper-rabotaet-s-chatgpt-i-claud/
---

## What you can ask AI to do

People use Things to manage to-do lists and checklists, plan their day or week, and set reminders. After connecting MCP, users can ask AI to create tasks and lists, organize projects with headings and notes, and keep track of their schedules and completed tasks. AI apps will also be able to retrieve the contents of current notes and lists from Things.

MCP support extends Things’ AI integration beyond Siri, which the app began supporting in September. Cultured Code has released two MCP servers, which differ in how they work and what data they can access:

```cards
- **Local server** runs on Mac, connects Things to AI apps and gives them full access to user data.
- **Cloud server** lets users create tasks and projects through mobile AI apps, including ChatGPT, Claude and Grok. It cannot read Things data: the server only adds information while the user is interacting with an AI assistant.
```

The cloud server also works with AI agents. For example, ChatGPT’s Dot can add items to lists and create tasks in the background.

## How to connect and what’s happening in other apps

To use either server, update Things to version 3.26 and follow the setup instructions for a local or cloud connection. Once set up, the cloud server will be available in the user’s preferred AI app across all their devices.

The integration reflects a broader trend: productivity and planning apps are opening access to third-party AI agents so users can manage their work from the AI apps they already use. Todoist is developing its own Todoist Assist features while also supporting MCP. Notion, Asana and ClickUp also support MCP.

Dataist’s take: the two-server setup draws different boundaries around access. The local option gives AI access to all Things data, while the cloud option is limited to creating and editing. Users should consider what information they are willing to share with an AI app when choosing how to connect.
