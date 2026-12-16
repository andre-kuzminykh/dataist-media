---
lang: ru
title: 'Anthropic: SDK MCP скачивают более 700 млн раз в месяц — компания расширяет протокол для автономных ИИ-агентов'
teaser: Anthropic сообщила, что инструменты разработчика для протокола MCP скачивают более 700 миллионов раз в месяц, а для Claude доступно свыше 10 000 MCP-подключений. Спустя два года после запуска компания расширяет протокол функциями для длительных фоновых задач, уточнения данных у пользователя и передачи файлов. Новые возможности призваны помочь ИИ-агентам взаимодействовать друг с другом и согласованнее выполнять рабочие процессы.
published_at: '2026-11-24T20:07:49.667587+00:00'
listed_at: '2026-11-24T20:07:59.951155+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/anthropic-tops-700-million-monthly-mcp-sdk-downloads-and-expands-the-protocol-for-more-autonomous-ai-agents/
has_cover: true
cover_ref: 9377151199135211600
translation: /news/anthropic-expands-mcp-for-autonomous-ai-agents/
related:
- /news/snowflake-izuchaet-kak-sotrudniki-szhigaiut-biudzhety-na-ii/
- /news/aktsii-anthropic-upali-nizhe-tseny-ipo-posle-zaiavleniia-o-reshenii-samoi-izvest/
- /news/velikobritaniia-preduprezhdaet-kiberataki-s-primeneniem-ii-obnazhaiut-mnogoletni/
- /news/rasprodazha-aktsii-tekhnologicheskikh-kompanii-vozobnovilas-a-eiforiia-iz-za-voz/
- /news/glava-novartis-ii-sokratit-razrabotku-lekarstv-na-chetyre-goda-no-ne-vylechit-vs/
- /news/meta-dobavila-ii-assistenta-muse-priamo-v-lichnye-soobshcheniia-instagram/
- /news/nemetskie-issledovateli-prizvali-pereosmyslit-informatiku-kak-nauku-o-kompiutera/
- /news/pochemu-investor-crusoe-delaet-stavku-na-solnechnuiu-energiiu-i-akkumuliatory-dl/
- /news/anthropic-ustroila-lovushku-chtoby-podtolknut-ii-agentov-k-narusheniiam/
- /news/dlia-data-tsentrov-stroiat-sobstvennye-gazovye-elektrostantsii/
- /news/ii-reshil-samuiu-znamenituiu-zadachu-matematiki-teper-liudiam-trudno-poniat-doka/
- /news/ne-zavodite-razgovor-ob-ii-esli-khotite-spokoino-otmetit-den-blagodareniia/
- /news/keit-bush-i-greis-dzhons-prizvali-vlasti-avstralii-ne-legalizovat-krazhu-proizve/
- /news/megaspeed-okazavshaiasia-v-tsentre-skandala-s-dzhensenom-khuangom-grozit-popast/
- /news/meta-zapuskaet-v-velikobritanii-muse-ii-agenta-kotoryi-sam-zakupit-rozhdestvensk/
- /news/dobitsia-khoroshego-rezultata-liuboi-tsenoi-kak-ii-ispytyvaet-oderzhimost-iuzhno/
- /news/supertake-privlekla-20-mln-chtoby-ii-agenty-prevrashchali-prognozy-o-rynke-v-por/
- /news/ii-rezhim-google-search-podkliuchaetsia-k-drive-i-wallet-chtoby-davat-bolee-pers/
- /news/amazon-pokupaet-ii-tekhnologiiu-decart-za-75-mlrd-nakanune-prodazhi-chipov-train/
- /news/openai-obnovila-chatgpt-on-nadezhnee-otvechaet-na-slozhnye-povsednevnye-voprosy/
---

## Задачи и уточнения без постоянного контроля

Функции Tasks и Elicitation стали общедоступными после открытого тестирования в октябре. Tasks позволяет серверу выполнять длительную работу в фоновом режиме и сообщать результат, когда он готов. С помощью Elicitation текущий процесс может приостановиться и запросить у пользователя конкретные недостающие сведения. Обе функции дают MCP-серверам больше самостоятельности.

```figure
src: fig_0.jpg
caption: "«Skills over MCP» (бета-версия) позволяет серверам предоставлять специализированные знания, адаптированные для пользователей или организаций, наряду с инструментами и ресурсами. Навыки загружаются только по мере необходимости и обновляются вместе с сервером"
source: "Источник: [the-decoder.com](https://the-decoder.com/anthropic-tops-700-million-monthly-mcp-sdk-downloads-and-expands-the-protocol-for-more-autonomous-ai-agents/)"
```

## Навыки и передача файлов

В открытом бета-тестировании находится Skills over MCP. Эта функция позволяет связывать инструменты серверов с навыками, которые помогают Claude выполнять длинные многоэтапные задачи. По данным Anthropic, навыки включают лучшие практики, пошаговые сценарии работы и инструкции, адаптированные под конкретную учётную запись пользователя или организации.

```figure
src: fig_1.jpg
caption: "С помощью «Tasks» Claude передаёт длительные задачи MCP-серверу, продолжает работать тем временем и получает результат, когда он готов"
source: "Источник: [the-decoder.com](https://the-decoder.com/anthropic-tops-700-million-monthly-mcp-sdk-downloads-and-expands-the-protocol-for-more-autonomous-ai-agents/)"
```

Anthropic также готовит поддержку загрузки файлов. После запуска Claude сможет напрямую передавать MCP-серверам PDF-файлы, таблицы и изображения. Компания планирует вскоре добавить эту возможность в Claude и Claude Code для подписчиков Pro, Max и Ultra, а также для подходящих клиентов Team и Enterprise.

## Техническая основа для масштабирования MCP

Новые функции опираются на технические изменения, которые Anthropic внедряла в течение последнего года. Tool Search сокращает потребление памяти во время активных диалогов: описания отдельных инструментов загружаются только тогда, когда они нужны. По данным компании, в конфигурациях с несколькими серверами это может снизить использование контекстного окна более чем на 85%.

Текущая спецификация MCP не требует постоянного хранения данных сеанса и работает во всех продуктах Claude. Anthropic стремится упростить разработку серверов и повысить надёжность их работы по мере роста нагрузки.

Для корпоративных клиентов компания выпустила Enterprise Managed Auth. Администраторы могут один раз одобрить поддерживаемые серверы, после чего сотрудники подключаются к ним автоматически. MCP Apps позволяет разработчикам встраивать полноценные интерфейсы в Claude — рядом с активным чатом или в полноэкранном режиме.

## Как развивался протокол

В ноябре 2024 года Anthropic представила Model Context Protocol — открытый стандарт, который даёт ИИ-помощникам единый способ доступа к рабочим инструментам, средам разработки и другим источникам данных. В марте 2025 года генеральный директор OpenAI Сэм Альтман объявил, что компания будет использовать стандарт конкурента в своих продуктах. В мае 2025 года OpenAI обновила Responses API, добавив поддержку удалённых MCP-серверов. В январе 2026 года исследователи Шанхайской лаборатории искусственного интеллекта представили Science Context Protocol (SCP), созданный по образцу MCP.

По оценке Dataist, Anthropic развивает MCP сразу в двух направлениях: упрощает подключение к инструментам и добавляет механизмы для длительной работы агентов без постоянного участия пользователя. При этом часть новых возможностей ещё не доступна всем: Skills over MCP остаётся в открытом бета-тестировании, а поддержку файлов компания только планирует запустить.
