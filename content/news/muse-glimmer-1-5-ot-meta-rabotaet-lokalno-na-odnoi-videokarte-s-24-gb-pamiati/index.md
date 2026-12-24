---
lang: ru
title: Muse Glimmer 1.5 от Meta работает локально на одной видеокарте с 24 ГБ памяти
teaser: 'Meta представила открытую модель Glimmer 1.5: она сохраняет архитектуру и 30 млрд параметров Glimmer 1.0, но лучше справляется с крупными задачами по программированию. По словам главного директора Meta по ИИ Александра Ванга, модель также решает задачи с более короткими цепочками рассуждений и реже обращается к инструментам. Glimmer 1.5 можно запускать локально: для этого нужна видеокарта как минимум с 24 ГБ видеопамяти или Mac с чипом M4 либо M5 и 32 ГБ памяти.'
published_at: '2026-12-19T10:07:39.059851+00:00'
listed_at: '2026-12-19T10:07:58.585201+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/metas-muse-glimmer-1-5-runs-locally-on-a-single-graphics-card-with-24gb-of-memory/
recent_note: К слову, Meta уже выпускала компактную [модель Muse Ember](https://dataist.ai/news/meta-vypustila-kompaktnuiu-zakrytuiu-model-muse-ember-1-1-i-vdvoe-snizila-stoimo/), но Glimmer делает ставку на локальный запуск. Похоже, компания всерьёз нацелилась на ИИ без облака.
has_cover: true
cover_ref: 11719675356458821031
translation: /news/metas-muse-glimmer-1-5-runs-locally-on-one-24-gb-graphics-card/
related:
- /news/gpt-6-3-astra-prevratila-500-v-kvindetsillion-dollarov-oboidia-lazeiku-v-biznes/
- /news/anthropic-rasshiriaet-ogranicheniia-na-ispolzovanie-claude-v-issledovaniiakh-ii/
- /news/investor-a16z-martin-kasado-o-tom-pochemu-ne-stoit-boiatsia-kiberapokalipsisa-iz/
- /news/eff-prizyvaet-google-dat-vsem-vozmozhnost-otkliuchat-ii-v-poiske-i-vypuskaet-ras/
- /news/pochemu-trebovanie-es-delitsia-poiskovymi-dannymi-stavit-pod-ugrozu-privatnost-p/
- /news/anthropic-khochet-zamedlit-razvitie-ii-uoll-strit-stavit-na-uskorenie/
- /news/gemini-nakhodit-matematicheskie-dokazatelstva/
- /news/nil-nanda-ukhodit-iz-google-deepmind-razrabotku-ii-nuzhno-zamedlit-uzhe-seichas/
- /news/microsoft-perenesla-perekhod-na-kvantovo-ustoichivoe-shifrovanie-na-konets-2027/
- /news/google-vypustila-gemini-helium-bystruiu-ii-model-dlia-povsednevnoi-raboty-i-ii-a/
- /news/banki-v-sostoianii-defcon-1-volna-razrushitelnykh-kiberatak-s-pomoshchiu-ii-nara/
- /news/za-predelami-uzkogo-mesta-bystraia-sborka-prototipov-ii-s-model-specializer/
- /news/openai-dobavila-v-chatgpt-videochat-v-realnom-vremeni/
- /news/ii-nuzhno-edinoe-upravlenie-a-ne-edinyi-interfeis/
- /news/parlament-velikobritanii-ne-spuskaet-anthropic-s-kriuchka-iz-za-zasekrechennogo/
- /news/anthropic-razvernula-vnutri-kompanii-tysiachi-ii-agentov-oni-sozdali-beznadezhny/
- /news/v-proshlom-godu-anthropic-vyplatila-sotrudnikam-v-velikobritanii-v-srednem-ps12/
- /news/issledovanie-podrostki-kotorye-polzuiutsia-uchebnymi-chat-botami-zametno-khuzhe/
- /news/lichnye-ii-agenty-ne-spravliaiutsia-s-sotsialnymi-situatsiiami-i-chestnostiu-v-t/
- /news/na-dario-amodei-tochat-nozhi/
---

## Запуск и контекстное окно

Минимальные требования относятся к версиям модели с 4-битной квантизацией. Для локального запуска подойдут, например, RTX 4090 или RX 7900 XTX. На компьютерах с 32 ГБ памяти, включая системы с RTX 5090 или Mac с таким объёмом памяти, Glimmer 1.5 поддерживает контекстное окно размером в 1 млн токенов. На видеокартах с 24 ГБ видеопамяти предел составляет 512 000 токенов.

Модель доступна на Hugging Face по лицензии Apache 2.0. Для запуска можно использовать инструмент Meta `muse-инференс` с GitHub, а также llama.cpp или vLLM. Дополнительные сведения Meta опубликовала в своём исследовательском блоге.

```figure
src: fig_0.jpg
source: "Источник: [the-decoder.com](https://the-decoder.com/metas-muse-glimmer-1-5-runs-locally-on-a-single-graphics-card-with-24gb-of-memory/)"
```

## Результаты тестов

В Intelligence Index v5.1 от Artificial Analysis Glimmer 1.5 набрала 31 балл. По этому показателю она опередила все другие открытые модели с числом параметров меньше 50 млрд, а также более крупные модели, включая Mistral Large 4. Особенно заметный прирост Meta отмечает в задачах программирования с участием ИИ-агентов.

```figure
src: fig_1.jpg
caption: "Muse Glimmer 1.5 превосходит Glimmer 1.0, Inkling 2 Mini и две модели Qwen почти во всех тестах на ИИ-агентов, программирование, мультимодальные возможности, многоязычную производительность и рассуждение. ScreenSpot Pro и AA-Omniscience v1.1 — единственные тесты, в которых другие модели показывают лучшие результаты"
source: "Источник: [the-decoder.com](https://the-decoder.com/metas-muse-glimmer-1-5-runs-locally-on-a-single-graphics-card-with-24gb-of-memory/)"
```

При этом у модели остаются трудности с фактическими знаниями. По данным Artificial Analysis, Glimmer 1.5 отказывается отвечать на 51% самых сложных вопросов теста. Это снижает долю галлюцинаций с 84% до 34%.

По оценке Dataist, Glimmer 1.5 сочетает локальный запуск на доступном для части пользователей оборудовании с большим контекстным окном и улучшениями в программировании. Однако результаты тестов также показывают ограничение: более низкая доля галлюцинаций достигается в том числе за счёт отказов отвечать на сложные вопросы.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/12/glimmer_demo.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/metas-muse-glimmer-1-5-runs-locally-on-a-single-graphics-card-with-24gb-of-memory/)"
```
