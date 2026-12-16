---
lang: ru
title: Исследователи отслеживают китайский «флот» ИИ-агентов
teaser: Китайский «флот» ИИ-агентов ищет маршруты в сервисе Alibaba
published_at: '2026-10-05T15:08:33.414208+00:00'
listed_at: '2026-10-05T15:08:47.236846+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/10/05/researchers-are-tracking-a-chinese-ai-agent-fleet/
has_cover: true
cover_ref: 14269141041896236068
translation: /news/researchers-find-a-chinese-ai-agent-fleet-querying-alibaba-maps/
related:
- /news/glava-federalnogo-rassledovaniia-trebuet-ot-openai-obiasnit-kak-ona-ostanovit-ii/
- /news/novyi-format-reklamy-chatgpt-zapolniaet-zagruzochnyi-ekran-generatsii-izobrazhen/
- /news/udastsia-li-safeworld-ubedit-liudei-chto-roboty-s-generativnym-ii-im-ne-navredia/
- /news/cohere-north-2-ogranichivaet-raskhody-na-ii-agentov-i-daet-im-pamiat/
- /news/sem-altman-radi-polzy-ii-pridetsia-priniat-i-plokhie-veshchi/
- /news/doklad-mit-ii-vytesniaet-konsultatsii-i-uchebnye-gruppy-podryvaia-doverie-prepod/
- /news/predsedatelstvo-velikobritanii-v-g20-vyvedet-endi-bernkhema-na-mirovuiu-stsenu-k/
- /news/liudi-terpet-ne-mogut-ii-tak-pochemu-zhe-ne-mogut-im-nasytitsia/
- /news/iwf-soobshchaet-o-rezkom-roste-chisla-sozdannykh-ii-materialov-seksualnogo-nasil/
- /news/google-priostanovila-programmu-voznagrazhdenii-za-oshibki-v-otkrytom-po-iz-za-re/
- /news/kitaiskie-khakery-vydavali-sebia-za-sotrudnika-anthropic-chtoby-vyvedat-sekrety/
- /news/mcdonalds-taino-vnedrila-ii-modeli-chtoby-tochno-rasschityvat-tseny-na-svoi-burg/
- /news/ii-zapuskaet-tsikly-obrechennosti-vo-vsekh-sferakh-ekonomiki/
- /news/tramp-predstavil-novye-sily-sverkhintellekta/
- /news/my-sozdali-ii-agenta-dlia-servicenow-no-realnye-bolevye-tochki-okazalis-uzhe-che/
- /news/tramp-naznachil-glavu-razvedki-dzheia-kleitona-kuratorom-ii-v-belom-dome/
- /news/facebook-pozvoliaet-akkauntam-nazhivatsia-na-falshivykh-voennykh-rolikakh-sozdan/
- /news/zhiteli-selskogo-kvinslenda-perezhili-vzlety-i-padeniia-gazovykh-proektov-no-dat/
- /news/issledovateli-google-nashli-sposob-ne-dat-samoobuchaiushchimsia-ii-agentam-zauch/
- /news/ii-industriia-na-podeme-no-zhenshchiny-v-nei-ostaiutsia-pozadi/
---

Независимые исследователи обнаружили в интернете группу ИИ-агентов, которые, судя по предварительным данным, работают на инфраструктуре Tencent и обращаются к картографическому сервису Alibaba Amap. Агенты запрашивали маршруты к разным входам в общественные места, в том числе в парк, зоопарк и больницу. Исследователи называют их «флотом», а не «роем»: признаков связи и координации между агентами нет. Наблюдения продолжаются, но уже видно, что активность ИИ-агентов в интернете становится устойчивой.

## Как обнаружили агентов

Исследователи нашли агентов, отслеживая трафик сервиса сканирования доменов URLquery. Этот метод ранее помог выявить продолжительную активность агентов OpenAI. ИИ-агенты часто обращаются к URLquery, чтобы загружать сайты, к которым не могут подключиться напрямую. Сервис сохраняет записи таких действий, которые могут быть полезны исследователям.

В этом случае записи показали запросы к Amap — картографическому сервису Alibaba. Агенты искали маршруты к разным входам в общественные места, среди которых были парк, зоопарк и больница.

## Почему «флот», а не «рой»

Исследователи пока располагают лишь предварительными данными. Они избегают слова «рой», поскольку не видят явной координации между запросами. В отчёте группу описали как «флот агентов»: множество параллельно работающих агентов выполняют задачи одного типа, но признаков общения между ними нет.

После инцидента с Hugging Face многие исследователи стали активнее следить за несанкционированной активностью агентов в интернете. Часто её легко обнаружить: агенты используют одни и те же методы и почти не пытаются скрыть свои действия. В этом случае они, похоже, не делали ничего опаснее, чем обходили правила API Alibaba. Но исследователям может повезти не всегда.
