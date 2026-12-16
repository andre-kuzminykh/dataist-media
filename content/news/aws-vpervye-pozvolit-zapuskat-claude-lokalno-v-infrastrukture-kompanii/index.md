---
lang: ru
title: AWS впервые позволит запускать Claude локально, в инфраструктуре компаний
teaser: 'AWS и Anthropic объявили на конференции AWS re:Invent, что корпоративные клиенты впервые смогут запускать Claude в собственных дата-центрах. Доступ к модели обеспечат сервисы AWS AI Factories и Bedrock. AWS также представила Claude Managed Agents for Amazon Bedrock: он позволит компаниям запускать ИИ-агентов на базе Claude в своей инфраструктуре AWS. Для защиты данных системы используют Nitro v7 — оборудование Amazon изолирует рабочие нагрузки от AWS и Anthropic.'
published_at: '2026-12-02T19:15:08.412447+00:00'
listed_at: '2026-12-02T19:15:40.209821+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/12/02/aws-is-making-anthropic-claude-available-on-premises-for-the-first-time/
recent_note: Недавно AWS [запустила ИИ-ботов Kiro](https://dataist.ai/news/aws-zapustila-ii-botov-kiro-s-pamiatiu-dlia-povtoriaiushchikhsia-zadach-razrabot/) для повторяющихся задач разработки.
has_cover: true
cover_ref: 3906334234262317110
translation: /news/aws-lets-customers-run-claude-in-their-own-data-centers/
related:
- /news/google-predstavila-gemini-4-live-i-live-translate-golosovye-modeli-v-tri-raza-de/
- /news/gendirektor-sonar-tarik-shaukat-ii-fabrikam-po-prezhnemu-nuzhna-pomoshch-liudei/
- /news/iz-za-pravil-premii-pridumannykh-do-epokhi-ii-clay-mathematics-institute-ne-znae/
- /news/politiki-speshno-dobivaiutsia-zapreta-kompaniiam-obuchat-ii-na-vashei-rabochei-p/
- /news/mnogie-populiarnye-prilozheniia-dlia-sozdaniia-dipfeikov-s-obnazhenkoi-po-prezhn/
- /news/amazon-razrabatyvaet-sobstvennye-bolee-bystrye-ii-chipy-no-vse-ravno-planiruet-d/
- /news/motional-zapustila-bespilotnye-poezdki-v-las-vegase/
- /news/anthropic-soobshchila-fbr-o-shutke-polzovatelia-claude-pro-bombu-k-ego-kvartire/
- /news/byvshii-issledovatel-openai-sverkhrazumnyi-ii-vot-vot-obestsenit-zoloto/
- /news/openai-dobavila-agenta-dots-v-chatgpt-plus/
- /news/khaker-dzhordzh-khotts-ii-uzhe-umnee-nego-i-v-blizhaishee-vremia-ne-rasteriaet-p/
- /news/eva-bench-vykhodit-na-drugie-iazyki-chego-ne-pokazyvaiut-rezultaty-na-angliiskom/
- /news/sequoia-index-i-bessemer-vlozhili-75-mln-v-ora-chtoby-podgotovit-veb-k-ii-agenta/
- /news/jio-ambani-natselilas-na-amerikanskii-rynok-korporativnogo-ii-s-sovmestnym-predp/
- /news/novaia-ii-model-google-deepmind-kartiruet-aktivnye-geny-cheloveka-i-predskazyvae/
- /news/u-ii-stolko-problem-vozmozhno-lokalnyi-ii-reshit-ikh-vse/
- /news/patsientam-nhs-v-anglii-predlozhat-ii-test-predskazyvaiushchii-infarkt-za-desiat/
- /news/teper-s-claude-mozhno-obshchatsia-golosom-cherez-apple-watch/
- /news/kogda-to-stoivshaia-bolshe-1-mlrd-obankrotivshaiasia-character-ai-gotova-prodat/
- /news/meta-nachala-prodavat-nosimoe-ii-ustroistvo-muse-charm/
---

## Как работает ИИ Factories

ИИ Factories — сервис AWS, который раньше назывался частным облаком. Он предоставляет управляемую систему для работы с ИИ и необходимую инфраструктуру, размещённые в дата-центре заказчика. В неё входят собственные ИИ-чипы AWS Trainium и/или графические процессоры Nvidia, а также сетевые компоненты, хранилища, базы данных и другие сервисы AWS, которые иначе компания использовала бы в облаке.

Организации, работающие с особо чувствительными данными, получают доступ к облачным сервисам AWS, не деля физическую инфраструктуру с другими клиентами. Заказчик предоставляет помещение дата-центра и электропитание, а Amazon поставляет и обслуживает остальное.

Claude станет доступна через ИИ Factories и Bedrock. Отдельный сервис Claude Managed Agents for Amazon Bedrock позволит компаниям запускать агентов на базе Claude внутри собственной инфраструктуры AWS.

## Что защищает Nitro v7

Для работы этих систем используется новая версия оборудования Amazon — Nitro v7. Она изолирует рабочие нагрузки: поставщик модели и AWS не могут получить доступ к данным компании, включая промты, ответы модели и загруженные файлы.

Таким образом, Amazon и Anthropic не смогут собирать так называемый «контекстный след» — данные взаимодействия с моделью — и использовать его для собственных задач, например для обучения новых моделей или создания конкурирующих продуктов. По словам Amazon, Nitro v7 стала одной из причин, по которым Anthropic согласилась впервые развернуть Claude в дата-центрах заказчиков.

## Зачем это Anthropic

Компании всё чаще выбирают модели с открытыми весами, которые можно запускать на собственном оборудовании, не полагаясь на закрытую ИИ-лабораторию. Размещение Claude через ИИ Factories позволяет Anthropic предложить закрытую модель организациям, которые иначе могли бы не использовать её: в частности, крупным компаниям с жёсткими требованиями к регулированию и безопасности.

По оценке Dataist, Nitro v7 снимает одно из ключевых препятствий для использования Claude в чувствительной инфраструктуре: доступ к модели сочетается с изоляцией данных от AWS и Anthropic. При этом Anthropic получает возможность предлагать закрытую модель компаниям, которые всё чаще разворачивают модели на собственном оборудовании.
