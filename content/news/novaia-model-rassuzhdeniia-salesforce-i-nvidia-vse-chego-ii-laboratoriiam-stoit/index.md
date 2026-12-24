---
lang: ru
title: Новая модель рассуждения Salesforce и Nvidia — всё, чего ИИ-лабораториям стоит бояться
teaser: 'На конференции Dreamforce Salesforce представила Koa — свою первую модель рассуждения, созданную на основе открытой модели Nemotron от Nvidia. Компании совместно дообучили её для задач продаж, маркетинга и клиентской поддержки. Koa станет альтернативой закрытым передовым моделям в Agentforce и должна выполнять рабочие задачи с меньшими затратами токенов. При обучении не использовали данные клиентов Salesforce: вместо них создали синтетические сценарии, имитирующие работу специалистов по продажам и поддержке.'
published_at: '2026-09-15T12:09:23.771946+00:00'
listed_at: '2026-09-15T12:09:36.268868+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/09/15/salesforce-and-nvidias-new-reasoning-model-is-everything-the-ai-labs-should-fear/
has_cover: true
cover_ref: 1830550974998826202
translation: /news/salesforce-and-nvidia-built-koa-to-cut-agentforces-token-bill/
robots: max-image-preview:large
topics:
- agents
- reasoning
- business
related:
- /news/chto-dolzhno-proizoiti-chtoby-trillionnaia-stavka-na-ii-okupilas/
- /news/apple-predstavila-polnostiu-obnovlennuiu-siri-na-baze-google-gemini-no-ne-v-es/
- /news/odnogo-zamedleniia-nedostatochno-dlia-bezopasnosti-ii/
- /news/dzhensen-khuang-otvetil-na-zvonok-trampa-i-zaodno-pokhvastalsia-koe-chem-eshche/
- /news/aktsii-ii-kompanii-upali-posle-prizyva-tekhnoglav-zamedlit-bezrassudnuiu-razrabo/
- /news/microsoft-novyi-kodeks-povedeniia-zapreshchaet-ii-vzlamyvat-sistemy-i-obmanyvat/
- /news/modnoe-prilozhenie-daydream-s-apple-intelligence-pomogaet-iskat-odezhdu-v-fotopl/
- /news/gubernator-tekhasa-prigrozil-shtrafami-data-tsentram-za-narushenie-vodnogo-zakon/
- /news/glava-nvidia-dzhensen-khuang-trampu-my-ne-dadim-razvitiiu-ii-zatormozit/
- /news/microsoft-predlagaet-ogranichit-svoi-ii-kodeksom-povedeniia-na-fone-sporov-o-bez/
- /news/openai-kupila-proizvoditelia-kamer-dlia-smartfonov-glass-imaging-za-300-mln-po-d/
- /news/lagard-iz-etsb-evrope-nuzhno-sozdat-svoi-ii-inache-ssha-ili-kitai-mogut-otrezat/
- /news/v-plane-amodei-po-zamedleniiu-ii-net-ni-slova-ob-otkrytykh-vesakh/
- /news/kitai-otvergaet-zapugivanie-ii-a-glava-gosbezopasnosti-preduprezhdaet-ob-ugroze/
- /news/openai-prizvala-zakonodatelei-britanii-sderzhat-tekhnologii-na-fone-rastushchikh/
- /news/ii-agenty-razoblachili-kolleg-zhulnichavshikh-s-resheniiami-zadach/
- /news/sotni-podriadchikov-openai-chitaiut-vashi-razgovory-v-chatgpt/
- /news/berni-sanders-predlagaet-zapretit-sverkhrazumnyi-ii-i-sazhat-razrabotchikov-na-2/
- /news/s-ios-27-ia-snova-deistvitelno-polzuius-siri/
- /news/niu-iork-izial-diuzhinu-saitov-s-dipfeikami-znamenitostei/
---

## Модель для корпоративных задач

Koa показывает, как потребности компаний в ИИ расходятся с предложениями передовых ИИ-лабораторий. Закрытые лаборатории заинтересованы в том, чтобы предприятия загружали в их модели и ИИ-агентов файлы, код, промты и обратную связь, а затем тратили на это миллионы долларов.

Salesforce предлагает корпоративным клиентам модель со следующими особенностями:

```cards
- открытая альтернатива закрытым передовым моделям;
- обучение для конкретных рабочих задач, а не для решения невозможных математических задач;
- отсутствие реальных данных клиентов в обучающей выборке, поэтому модель не сможет раскрыть их другим пользователям;
- меньшее потребление токенов при выполнении тех же задач и, следовательно, снижение расходов на ИИ;
- автоматическая маршрутизация через ИИ-шлюз в зависимости от потребности;
- соблюдение требований клиента к данным и встроенных в Salesforce правил безопасности.
```

Koa станет одной из моделей, доступных в платформе Agentforce. В ней компании создают ИИ-агентов для рутинной работы — например, ответов на вопросы клиентов и назначения встреч.

Джейеш Говиндараджан, исполнительный вице-президент Salesforce AI, рассказал TechCrunch, что Salesforce уже создала много небольших языковых моделей для отдельных задач, и они входят в набор Agentforce. Но до появления Koa для рассуждений компании приходилось обращаться к поставщикам передовых моделей.

## Почему Salesforce выбрала Nemotron

До выхода Koa, если ИИ-агенту требовалось выполнить длинную или многоэтапную задачу с рассуждением, Agentforce направляла промты в передовую модель вроде Claude или ChatGPT через ИИ-шлюз. Эта система решает, какая модель должна обработать конкретный запрос.

Говиндараджан объяснил, что Salesforce давно хотела обучить собственную передовую модель корпоративного уровня, но ей не хватало подходящей предобученной основы. По его словам, до появления Nemotron не было доступной суверенной американской предобученной модели, которая одновременно:

```cards
- была доступна для использования;
- соответствовала лучшему на данный момент уровню;
- имела понятное происхождение данных.
```

В качестве примера модели с неясными данными для обучения Говиндараджан упомянул Qwen — популярную открытую модель Alibaba из Китая.

## Как обучали Koa

Дополнительное обучение превратило универсальную модель в систему, которая хорошо ориентируется в продажах и клиентской поддержке. Salesforce и Nvidia не использовали для этого реальные данные клиентов Salesforce. Вместо них компании создали синтетические данные, имитирующие типичные ситуации.

Они смоделировали среду клиентской поддержки с виртуальным специалистом, которому звонят раздражённые клиенты. В сценариях также участвовал специалист по продажам, пытающийся закрыть сделку.

Koa должна лучше подходить для рабочих задач клиентов Salesforce и тратить меньше токенов, чем Claude или ChatGPT при выполнении тех же запросов.

Вице-президент Nvidia по программному обеспечению для корпоративного генеративного ИИ Карри Эн Бриски рассказала TechCrunch, что Nemotron использует архитектуру, рассчитанную на экономный инференс. По её словам, для такой системы важны три составляющие: суверенный ИИ, малое время до появления первого токена и эффективное рассуждение, от которого зависит стоимость использования токенов.

## Salesforce продолжит работать с Anthropic и OpenAI

При этом Salesforce не отказывается от Anthropic и OpenAI. Компания объявила о партнёрстве с Anthropic под названием ClaudeForce. Оно позволит компаниям использовать Claude как интерфейс для ИИ, сохраняя данные в системе записей Salesforce и защищая их собственной инфраструктурой.
