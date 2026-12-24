---
lang: ru
title: Популярное приложение Things для списков дел теперь работает с ChatGPT и Claude
teaser: 'Приложение для списков дел Things добавило поддержку Model Context Protocol (MCP) в публичной бета-версии. Теперь ChatGPT, Claude и другие ИИ-приложения могут создавать в Things задачи и списки, упорядочивать проекты и читать содержимое заметок. Разработчик Cultured Code предлагает два MCP-сервера: локальный на Mac, который получает полный доступ к данным Things, и облачный — для создания и редактирования задач, но без чтения данных пользователя. Для подключения нужна Things 3.26.'
published_at: '2026-12-24T17:17:25.822474+00:00'
listed_at: '2026-12-24T17:17:39.308505+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/12/24/popular-to-do-app-things-now-works-with-chatgpt-and-claude/
has_cover: true
cover_ref: 296306188372566112
translation: /news/popular-to-do-list-app-things-now-works-with-chatgpt-and-claude/
related:
- /news/mind-uiazvimye-liudi-vse-chashche-ishchut-podderzhki-u-ii-chatbotov-nuzhna-kampa/
- /news/anthropic-sozdala-instrumenty-dlia-biblioteki-zolotogo-fonda-matematiki/
- /news/openai-obnovila-podkhod-k-kartam-bezopasnosti-issledovatelskikh-rabot/
- /news/pochemu-tekhnologii-v-etom-godu-sveli-nas-s-uma/
- /news/kak-vladeltsam-malogo-biznesa-zalozhit-v-biudzhet-ii-agentov-na-2027-god/
- /news/rukovoditeli-podseli-na-ii-chatboty-silnee-chem-vy-dumali/
- /news/smozhet-li-claude-otkryt-temnuiu-materiiu-net-no-ochen-pomozhet/
- /news/openai-obnovila-chatgpt-for-financial-services-s-bolee-umnoi-gpt-6-3-astra/
- /news/10-trendov-ii-opredelivshikh-2026-god-i-izmenivshikh-tekhnologicheskuiu-otrasl/
- /news/kak-boris-cherny-sozdatel-claude-code-izmenil-podkhod-k-rabote-s-sobstvennym-ins/
- /news/google-vnedriaet-kontrol-bezopasnosti-ii-agentov-v-realnom-vremeni/
- /news/ozhivliaia-miry/
- /news/priznaki-masshtabnogo-otpora-ii-stanoviatsia-vse-zametnee/
- /news/gumanoidnye-roboty-otkhodiat-ot-khodby-na-dvukh-nogakh/
- /news/anthropic-trebuet-ot-soiskatelei-grantov-claude-otkazatsia-ot-pretenzii-iz-za-ne/
- /news/pomozhet-li-perenos-data-tsentrov-v-more-izbezhat-vreda-kotoryi-oni-nanosiat-na/
- /news/v-kremnievoi-doline-pereosmyslivaiut-dukhovnost-i-nachinaiut-s-papy-rimskogo/
- /news/god-kogda-internet-perestal-trevozhitsia-i-poliubil-falshivyi-kontent/
- /news/ii-vyzyvaet-u-liudei-ostryi-pristup-shoka-ot-budushchego/
- /news/matematiki-prizyvaiut-boikotirovat-issledovatelia-anthropic-iz-za-millionov-potr/
---

## Какие задачи можно поручить ИИ

Things используют, чтобы вести списки дел и контрольные перечни, планировать день или неделю и устанавливать напоминания. После подключения MCP пользователь сможет просить ИИ создавать задачи и списки, организовывать проекты с помощью заголовков и заметок, а также следить за расписанием и выполнением дел. ИИ-приложения также смогут обращаться к Things за содержимым текущих заметок и списков.

Поддержка MCP расширяет интеграцию Things с ИИ за пределы Siri: её приложение начало поддерживать в сентябре. Cultured Code выпустила два MCP-сервера, которые отличаются способом работы и доступом к данным:

```cards
- **Локальный сервер** запускается на Mac, открывает Things для ИИ-приложений и предоставляет им полный доступ к данным пользователя.
- **Облачный сервер** позволяет создавать задачи и проекты через мобильные ИИ-приложения, в том числе ChatGPT, Claude и Grok. Читать данные Things он не может: сервер только вносит информацию, пока пользователь общается с ИИ-помощником.
```

Облачный сервер также работает с ИИ-агентами. Например, Dot от ChatGPT может добавлять пункты в списки и задачи в фоновом режиме.

## Как подключить и что происходит в других приложениях

Чтобы воспользоваться любым из серверов, нужно обновить Things до версии 3.26 и выполнить инструкции по настройке локального или облачного подключения. После настройки облачный сервер будет доступен в предпочитаемом ИИ-приложении пользователя на всех его устройствах.

Интеграция отражает более широкую тенденцию: приложения для работы и планирования открывают доступ сторонним ИИ-агентам, чтобы пользователи могли управлять делами из привычных ИИ-приложений. Todoist развивает собственные функции Todoist Assist и одновременно поддерживает MCP. MCP также поддерживают Notion, Asana и ClickUp.

По оценке Dataist, разделение серверов задаёт разные границы доступа: локальный вариант открывает ИИ все данные Things, облачный ограничен созданием и редактированием. Поэтому при выборе способа подключения важно учитывать, какие сведения пользователь готов предоставить ИИ-приложению.
