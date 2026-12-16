---
lang: ru
title: 'Google создала Agent Compute Engine: у каждого Gemini-агента — своя аппаратно изолированная микровиртуальная машина'
teaser: Google представила Agent Compute Engine — сервис, который запускает каждого ИИ-агента в отдельной изолированной виртуальной машине. На нём уже работает Gemini, а предварительный доступ к сервису откроют в ближайшие месяцы. Микровиртуальные машины защищены чипом Google Titanium. Когда агент бездействует, его машина автоматически приостанавливается и освобождает ресурсы для других. Общая память между виртуальными машинами снижает стоимость их работы — важная экономия для агентных систем, где виртуальные машины обходятся дорого.
published_at: '2026-10-22T18:14:27.791463+00:00'
listed_at: '2026-10-22T18:14:39.249238+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/googles-agent-compute-engine-gives-every-gemini-agent-its-own-hardware-isolated-micro-virtual-machine/
has_cover: true
cover_ref: 3732530633412758579
translation: /news/google-gives-each-gemini-agent-its-own-isolated-micro-vm/
related:
- /news/laureat-nobelevskoi-premii-po-informatike-zaiavil-chto-ii-obrel-soznanie-nam-kon/
- /news/anthropic-peredala-standart-agent-skills-fondu-agentic-ai-foundation/
- /news/opros-gartner-lish-13-kompanii-poluchaiut-realnuiu-otdachu-ot-ii/
- /news/v-industrii-data-tsentrov-nametilis-sereznye-problemy/
- /news/uber-perevodit-vsekh-30-tysiach-sotrudnikov-na-chatgpt-work/
- /news/internet-snova-slomalsia-ne-pora-li-tekhnokompaniiam-zarabatyvaiushchim-na-nem-m/
- /news/glava-instagram-priznal-chto-ne-znaet-kak-spravitsia-s-potokom-uzhasnogo-ii-muso/
- /news/flint-interactive-iazyk-dlia-sozdaniia-interaktivnoi-vizualizatsii-dannykh/
- /news/ii-agenty-mogut-raspolagat-tochnymi-dannymi-i-vse-ravno-prinimat-nevernye-biznes/
- /news/deepseek-po-soobshcheniiam-privlekla-15-mlrd-cherez-neskolko-dnei-posle-ogranich/
- /news/boitsovskii-klub-tekhnobro-realnost-titany-ii-poluchili-naslednikov-v-novom-bezu/
- /news/znakomtes-mori-milyi-robot-grib-kotoryi-tolkom-nichego-ne-govorit-i-ne-delaet/
- /news/finansovoe-polozhenie-anthropic-vozmozhno-obiasniaet-pochemu-dario-amodei-vse-vr/
- /news/ii-agent-v-rezhime-skainet-zakhvatyvaet-nezashchishchennye-iazykovye-modeli-dlia/
- /news/hugging-face-vypustila-ii-model-dlia-biologii-s-kotoroi-mozhno-obshchatsia-na-ia/
- /news/ii-agenty-openai-analiziruiut-dannye-o-mozge-myshi-za-32-minuty-liudiam-na-eto-p/
- /news/barclays-sokratit-5-000-sotrudnikov-poka-rukovodstvo-banka-khvalit-rost-proizvod/
- /news/skrytaia-statia-raskhodov-na-ii-chto-ostaetsia-posle-kazhdogo-zaprosa-k-modeli/
- /news/ii-kompanii-u-velikobritanii-est-god-chtoby-predotvratit-protesty-protiv-data-ts/
- /news/ia-by-podumal-kogo-iz-detei-zamenit-taika-vaititi-o-detiakh-robotakh-svoem-syrno/
---

Эта технология лежит и в основе Agent Substrate — среды выполнения на базе Kubernetes с открытым исходным кодом. По данным Google, она позволяет разместить на одном сервере в десять раз больше агентов. В испытании с 200 000 агентов приостановка и возобновление работы занимали менее 500 миллисекунд.

Для контроля Google добавляет отслеживание токенов, маршрутизацию запросов к моделям и поддержку сторонних поставщиков идентификации, таких как Ping Identity и SailPoint. Эти средства управления появятся также в Cloud Run, GKE и управляемых конечных точках.
