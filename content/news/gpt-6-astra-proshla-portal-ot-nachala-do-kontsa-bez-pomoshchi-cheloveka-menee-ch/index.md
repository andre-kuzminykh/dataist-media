---
lang: ru
title: GPT-6 Astra прошла Portal от начала до конца без помощи человека менее чем за 24 часа
teaser: GPT-6 Astra самостоятельно прошла Portal от начала до конца и дошла до финальных титров без помощи человека после постановки исходной цели. Забег занял около 23 часов 43 минут. Использование токенов обошлось бы минимум в $570 по обычному тарифу Astra, хотя разработчик cozyblaze применил подписку Codex за $200. Модель управляла игрой через MCP и изменённый SourcePauseTool, который ставит Portal на паузу, пока ИИ принимает решение.
published_at: '2026-09-07T18:07:31.522118+00:00'
listed_at: '2026-09-07T18:07:53.585653+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/gpt-6-astra-beat-portal-start-to-finish-without-human-help-in-under-24-hours/
has_cover: true
cover_ref: 15218690416384092065
translation: /news/gpt-6-astra-finishes-portal-unaided-one-paused-frame-at-a-time/
robots: max-image-preview:large
topics:
- code
- society
related:
- /news/ii-rasshifrovki-vovse-ne-ekonomiat-vracham-vremia/
- /news/chatgpt-otvoeval-555-veb-trafika-a-kambek-gemini-skhodit-na-net/
- /news/gpt-6-stala-dostupna-v-pesochnitse-openai/
- /news/istoriia-s-neupravliaemym-ii-ne-prosto-preduprezhdaiushchii-vystrel-ili-reklamny/
- /news/rabochie-bastuiut-protiv-gumanoidnykh-robotov-i-eto-lish-nachalo/
- /news/nedoverie-k-palantir-mozhet-povliiat-na-issledovaniia-nhs-ministr-zdravookhranen/
- /news/v-ubs-navyki-raboty-s-ii-stali-obiazatelnym-usloviem-pri-naime/
- /news/arkhitektor-britanskoi-ii-politiki-ushel-posle-opasenii-konflikta-interesov-s-an/
- /news/qwen-drive-1-0-obiasniaet-pochemu-tormozit-no-ee-obiasneniia-mogut-raskhoditsia/
- /news/kak-ii-unichtozhil-tseluiu-industriiu-v-nairobi/
- /news/teper-etot-robot-vozmet-u-vas-krov/
- /news/raskhody-biznesa-na-ii-okupaemost-ne-dokazana/
- /news/openai-soobshchaet-ob-ii-nauchnykh-stazherakh-i-preduprezhdaet-o-sobstvennom-tem/
- /news/data-tsentr-poimali-na-polive-roskoshnogo-gazona-poka-sosediam-ogranichili-poliv/
- /news/izvrashchentsy-v-otchaianii-meta-udalenno-prevrashchaet-ikh-umnye-ochki-v-kirpic/
- /news/sheptat-zhaloby-v-telefon-vozmozhno-budushchee-otzyvov-klientov/
- /news/dizaineram-ne-stoit-boiatsia-chto-ii-ikh-zamenit-schitaiut-lidery-otrasli/
- /news/avtory-otbivaiutsia-izdateli-i-agenty-pretenduiut-na-doliu-vyplat-anthropic/
- /news/novaia-ii-zubnaia-shchetka-dyson-vedet-videonabliudenie-u-vas-vo-rtu/
- /news/startap-trevisa-kalanika-atoms-mozhet-vyiti-na-rynok-robotaksi/
---

## Как модель управляла игрой

Во время каждой паузы ИИ-агент получает снимки экрана, видит положение персонажа и угол камеры, выбирает нужные действия, после чего игра продолжается. Из записи убрали все эти паузы.

```video
embed: "https://www.youtube-nocookie.com/embed/g5u2y0BwRJ0"
title: видео
source: "Источник: [the-decoder.com](https://the-decoder.com/gpt-6-astra-beat-portal-start-to-finish-without-human-help-in-under-24-hours/)"
```

Код и документация опубликованы на GitHub. Cozyblaze напомнил, что в 2016 году OpenAI поставила цель научить одного агента решать самые разные игры. Проблемы всё ещё остаются, но самостоятельное прохождение целой игры показывает небольшую часть того замысла. По словам разработчика, GPT-6 Astra — «худшая модель, которую мы когда-либо получим».
