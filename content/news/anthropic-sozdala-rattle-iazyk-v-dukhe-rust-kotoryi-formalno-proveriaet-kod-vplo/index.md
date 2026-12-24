---
lang: ru
title: Anthropic создала Rattle — язык в духе Rust, который формально проверяет код вплоть до машинных инструкций
teaser: Anthropic выпустила Rattle — язык программирования в духе Rust, который позволяет математически доказывать корректность кода вплоть до машинных инструкций. Исследовательская версия уже доступна на GitHub. Проект показывает, как сохранять безопасность программ, если большую часть кода пишут модели ИИ. Rattle автоматически проверяет спецификации и доказательства, которые разработчики или ИИ-модели создают вместе с программой. Компания также рассчитывает, что после небольших изменений пересборка будет занимать меньше 100 миллисекунд, а отладочные сборки будут компилироваться в 10 раз быстрее, чем в Rust.
published_at: '2026-12-19T15:11:26.082600+00:00'
listed_at: '2026-12-19T15:11:38.743738+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/anthropic-built-rattle-a-rust-inspired-language-that-formally-verifies-code-down-to-machine-level/
has_cover: true
cover_ref: 14714329587523103300
translation: /news/anthropic-introduces-rattle-a-language-with-mathematical-code-verification/
related:
- /news/povsemestnaia-slezhka-i-moshchnyi-ii-stremitelno-sozdaiut-totalnuiu-sistemu-nabl/
- /news/v-san-frantsisko-golodaiushchii-u-ofisa-anthropic-vstupaet-v-chetvertuiu-nedeliu/
- /news/sovershenno-nevinovnyi-muzhchina-boitsia-chto-ego-ubiut-v-tiurme-ego-arestovali/
- /news/eto-ia-no-ne-ia-mozhet-li-ii-davat-khoroshie-sovety-po-krasote/
- /news/vot-kak-na-samom-dele-mozhet-proizoiti-krizis-ii-kotorogo-tak-boiatsia/
- /news/vselennaia-diuny-nenavidit-oruzhie-s-ii-i-nam-vsem-stoit-ego-nenavidet/
- /news/muse-glimmer-1-5-ot-meta-rabotaet-lokalno-na-odnoi-videokarte-s-24-gb-pamiati/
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
---

## Как работает проверка

В основе Rattle лежит система AnTT. Разработчики или работающие с ними модели ИИ записывают спецификации и доказательства корректности рядом с кодом, а язык проверяет их автоматически.

При небольших изменениях Rattle должен пересобирать только затронутые части программы и укладываться в 100 миллисекунд. Для отладочных сборок Anthropic заявляет скорость компиляции в 10 раз выше, чем у Rust.

## Демки и возможности

Вместе с языком Anthropic выпустила две демки:

```cards
- Быстрый инструмент для сжатия данных.
- Формальную модель процессора, способную загружать Linux и запускать Doom.
```

В Rattle также входят Agent Skills — специализированные руководства, призванные помогать всё более способным моделям ИИ формализовать сложные доказательства.

## Ограничения проекта

Anthropic может не продолжить разработку Rattle. Компания считает, что даже в таком случае проект создаёт полезную основу для дальнейшей работы.

Язык пока не готов к использованию в производстве: он не проходил аудит безопасности и имеет известные пробелы. В частности, Rattle предполагает, что в процессоре и ядре Linux нет ошибок. Есть и ограничение на нижнем уровне: для сборки самого Rattle по-прежнему требуется непроверенная цепочка инструментов Rust.

По оценке Dataist, Rattle показывает подход к проверке программ, написанных с участием моделей ИИ, но его собственная сборка пока зависит от непроверенных инструментов. Отсутствие аудита и допущения об исправности процессора и ядра Linux не позволяют считать язык готовым к производственному применению.
