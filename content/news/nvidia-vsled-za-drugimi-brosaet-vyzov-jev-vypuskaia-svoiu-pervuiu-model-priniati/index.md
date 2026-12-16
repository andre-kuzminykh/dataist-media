---
lang: ru
title: Nvidia вслед за другими бросает вызов Jev, выпуская свою первую модель принятия решений с открытыми весами
teaser: Nvidia выпустила Nemotron 3.5 Decision — открытую настраиваемую модель с 8 млрд параметров для простых повторяющихся задач. Она рассчитана на быструю оценку решений и может работать вместе с ИИ-агентами. Модель можно бесплатно скачать на Hugging Face и дообучить на собственных данных; Nvidia также оптимизировала её для своей аппаратуры. Компания рассчитывает, что модель заинтересует разработчиков и бизнес, которым нужно открытое решение.
published_at: '2026-12-15T22:21:14.229753+00:00'
listed_at: '2026-12-15T22:21:31.425964+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/12/15/nvidia-is-latest-to-challenge-jev-with-its-first-open-weight-decision-model/
recent_note: Кстати, Nvidia уже [представила открытое семейство Nemotron 4](https://dataist.ai/news/nvidia-obedinilas-s-ii-laboratoriiami-i-kompaniiami-po-kiberbezopasnosti-chtoby/) для ИИ-агентов. Похоже, компания последовательно делает ставку на открытые модели — посмотрим, выберут ли их разработчики.
has_cover: true
cover_ref: 10390416546931577012
translation: /news/nvidia-joins-the-challenge-to-jev-with-its-first-open-weight-decision-model/
related:
- /news/tramp-otvergaet-ogranicheniia-na-ii-chtoby-zashchitit-genialnykh-geniev-a-veliko/
- /news/google-otkryla-fonovyi-computer-use-dlia-besplatnykh-polzovatelei-gemini-na-mac/
- /news/vyiasnilos-anb-vliialo-na-openai-i-anthropic-poka-razvorachivalas-vsia-eta-istor/
- /news/sem-printsipov-zakonov-o-nezavisimoi-otsenke-peredovykh-ii-modelei-vnutri-kompan/
- /news/novyi-vid-kiberataki-natselen-na-agentov-dlia-programmirovaniia/
- /news/stoit-li-biznesu-vybrat-deepseek-v4-1-flash-1214-ili-openai-gpt-6-3-astra-sravni/
- /news/openai-kompanii-chashche-ispolzuiut-ii-no-lidery-narashchivaiut-otryv-ot-ostalny/
- /news/google-research-v-2026-godu-smelye-voprosy-uskoriaiut-proryvy/
- /news/pomozhet-li-bolee-simpatichnyi-robot-bystree-privesti-fizicheskii-ii-v-doma/
- /news/ii-agenty-uviazli-v-rutine/
- /news/google-predstavila-lyria-4-muzykalnyi-analog-nano-banana-dostupnyi-biznesu/
- /news/anthropic-snova-otkazala-parlamentu-velikobritanii-zaprosivshemu-polnuiu-versiiu/
- /news/ii-khakerov-mozhno-otvlech-nepobedimoi-videoigroi-oni-uvlekaiutsia-i-zabyvaiut-o/
- /news/glava-google-deepmind-prizval-britanskoe-pravitelstvo-shire-primeniat-ii-v-oboro/
- /news/kling-ai-vypustila-kling-4-5-preview-model-generiruet-video-do-45-sekund-za-odin/
- /news/cnbc-pishet-o-polnostiu-avtonomnoi-redaktsii-s-edinstvennym-sotrudnikom-na-baze/
- /news/freebuff-privlek-15-mln-rasschityvaia-oplachivat-besplatnye-ii-instrumenty-rekla/
- /news/molodets-glava-ro-schitaet-chto-mindi-kaling-dolzhny-platit-za-razgovory-o-prepa/
- /news/muzhchina-poluchil-diplom-kolledzha-poruchiv-ii-agentu-vsiu-rabotu-i-upravliaia/
- /news/sozdanie-ustoichivykh-tablichnykh-bazovykh-modelei-adaptirovannykh-k-konkretnym/
---

## Для каких задач нужна модель

Модели для принятия решений используют как быстрые и недорогие альтернативы большим языковым моделям для простых, повторяющихся операций — например, оценки вероятности того или иного решения. Их часто подключают к ИИ-агентам.

Интерес к таким моделям вырос после того, как в сентябре стартап TypeSafe AI, основанный бывшим исследователем OpenAI, выпустил модель Jev и тем самым обозначил эту категорию. По данным за ноябрь, модели для принятия решений — в основном Jev — обеспечивали четверть всех запросов к моделям через ИИ Gateway компании Vercel, популярный сервис маршрутизации моделей для бизнеса и разработчиков.

Nemotron 3.5 Decision отличается от Jev открытыми весами: модель доступна на Hugging Face. Её также можно дообучить на собственных данных, чтобы повысить скорость и точность. Кроме того, Nvidia настроила модель для работы на собственном оборудовании.

```figure
src: fig_0.jpg
caption: "Пример задачи, с которой хорошо справляется модель принятия решений Nvidia Nemotron 3.5"
source: "Источник: [techcrunch.com](https://techcrunch.com/2026/12/15/nvidia-is-latest-to-challenge-jev-with-its-first-open-weight-decision-model/)"
```

## На рынке уже есть конкуренты

Nvidia — не единственная компания, которая пытается повторить успех Jev. Amazon тоже выпустила небольшую модель для принятия решений с открытыми весами. Microsoft и Google предлагают закрытые решения в своих облаках, а Cloudflare и Perplexity также выпускают свои модели.

Как крупный игрок в сфере ИИ, Nvidia может привлечь разработчиков и компании, которым нужна открытая модель. Компания заявляет, что Nemotron 3.5 Decision сочетает скорость и точность, проверяет безопасность перед действиями агента, а решения с низкой вероятностью передаёт более крупной модели или человеку.

Nvidia предоставляет примеры использования и инструкции по дообучению. Модель можно разместить в облаках Amazon, Google и Microsoft. Она также доступна на OpenRouter, Baseten, Lambda и других облачных платформах.

По данным Nvidia, модель уже используют CrowdStrike, Docusign, Factory, Harvey, Plurai, SAP, ServiceNow, Thoughtworks и Writer.

По оценке Dataist, открытые веса и возможность дообучения позволяют компаниям адаптировать модель под свои задачи, а настройка для оборудования Nvidia связывает её преимущества с инфраструктурой производителя. При этом заявленные скорость, точность и проверки безопасности — обещания компании, а передавать низковероятные решения для дополнительной проверки всё равно предстоит более крупной модели или человеку.
