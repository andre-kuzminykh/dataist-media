---
lang: ru
title: 'OpenAI запустила Decisions API: он сводит сложную оценку к ответу «да», «нет» или выбору одного варианта'
teaser: 'OpenAI представила два обновления своей API-платформы. Новый Decisions API оценивает текст и изображения — или их сочетание — примерно в десять раз быстрее, чем Responses API. Сервис доступен в открытой бета-версии, общий запуск ожидается позднее. Пока API работает только с gpt-6-luna: миллион входных токенов стоит $0,10, выходные токены бесплатны. Одновременно OpenAI сократила число платных тарифных уровней с пяти до трёх.'
published_at: '2026-10-07T16:26:35.668327+00:00'
listed_at: '2026-10-07T16:26:51.921832+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/openai-launches-decisions-api-that-reduces-complex-evaluations-to-yes-no-or-pick-one/
has_cover: true
cover_ref: 14479191881263141000
translation: /news/openai-launches-decisions-api-and-cuts-paid-plans-to-three/
related:
- /news/muzhchina-priznalsia-chto-emu-stalo-stydno-kogda-ii-agent-vylozhil-v-rabochii-sl/
- /news/agent-lightning-v1-0-legkii-freimvork-dlia-agentnogo-obucheniia-s-podkrepleniem/
- /news/pentagon-rasschityvaet-uskorit-zakupki-ii-dlia-tsepochki-porazheniia-s-pomoshchi/
- /news/otstavnoi-polkovnik-vvs-preduprezhdaet-zhizn-riadom-s-data-tsentrami-opasna-vas/
- /news/novyi-sait-google-raspoznaet-sozdannye-ii-izobrazheniia-video-i-audio-s-pomoshch/
- /news/avstraliia-stroit-vse-bolshe-zhilia-no-ne-tormozit-li-bum-data-tsentrov-stroiku/
- /news/tetcherizm-cherez-walkman-kulturologicheskie-issledovaniia-stiuarta-kholla-v-bri/
- /news/mcdonalds-obvinili-v-narushenii-antimonopolnykh-zakonov-iz-za-ii-instrumenta-dli/
- /news/openai-khochet-poruchit-svoemu-novomu-agentu-vsiu-vashu-zhizn-moi-priznalsia-mne/
- /news/proverka-vyiavila-chatgpt-for-teens-ot-openai-nebezopasnaia-nerazberikha/
- /news/vasha-sleduiushchaia-liubimaia-kniga-mozhet-poluchit-znak-organicheskaia/
- /news/dostatochno-li-regulirovaniia-chtoby-ii-ne-unichtozhil-chelovechestvo/
- /news/teper-claude-mozhno-otkryt-priamo-v-google-docs-sheets-i-slides-i-naoborot-faily/
- /news/sem-altman-milliarder-prosit-ne-boiatsia-ii-riski-dostaiutsia-nam-dengi-emu/
- /news/glavnoe-prepiatstvie-dlia-ii-agentov-saity-kotorye-ne-puskaiut-ikh-vnutr/
- /news/byvshie-inzhenery-ramp-privlekli-20-mln-na-platformu-melius-posle-otkaza-ot-perv/
- /news/qualcomm-protiv-arm-prodolzhenie-istorii-spor-ne-tolko-o-litsenziiakh/
- /news/avstraliiskii-reguliator-po-zashchite-dannykh-nachal-rassledovanie-kompanii-iz-k/
- /news/moment-energy-i-morskie-konteinery-nabitye-starymi-batareiami-elektromobilei/
- /news/libreoffice-otsutstvie-ii-stanovitsia-preimushchestvom-programmy/
---

## Как работает Decisions API

API поддерживает три типа ответов:

```cards
- вероятности для вариантов «да» и «нет»;
- выбор из заранее заданных категорий;
- оценки по шкале.
```

В OpenAI приводят такие примеры применения: обнаружение повреждений на фотографиях, автоматическая маршрутизация обращений клиентов и классификация документов. API поддерживает режим без хранения данных и использование, соответствующее требованиям HIPAA, в США и Европе.

Decisions API, вероятно, стал ответом OpenAI на небольшой всплеск интереса к «моделям принятия решений», который Джев запустил в середине сентября.

## Новые уровни API

OpenAI сократила число платных уровней с пяти до трёх: Build, Launch и Grow. Организация автоматически переходит на следующий уровень, когда общая сумма купленных кредитов достигает установленного порога. Месячные лимиты использования составляют $500, $5 000 и $200 000.
