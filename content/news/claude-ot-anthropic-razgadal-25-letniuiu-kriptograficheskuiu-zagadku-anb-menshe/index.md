---
lang: ru
title: Claude от Anthropic разгадал 25-летнюю криптографическую загадку АНБ меньше чем за 30 минут
teaser: Claude от Anthropic меньше чем за 30 минут выяснил, откуда взялись начальные значения для некоторых криптографических кривых, стандартизированных NIST в 2000 году. Их предоставило АНБ без объяснений, что вызывало подозрения о возможных скрытых уязвимостях. Модель связала значения с генератором случайных чисел lrand48 и временными метками Unix за период с мая 1997-го по апрель 1998-го. По оценке Anthropic, разгадка снижает вероятность намеренно заложенных уязвимостей. Компания передаст премию в $36 864 группе Internet Security Research Group.
published_at: '2026-10-17T15:08:55.642613+00:00'
listed_at: '2026-10-17T15:09:08.762791+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/anthropics-claude-cracks-a-25-year-old-nsa-cryptography-mystery-in-under-30-minutes/
has_cover: true
cover_ref: 438451924093765122
translation: /news/claude-traces-the-nsas-cryptographic-values-to-a-c-random-number-generator/
related:
- /news/na-sobesedovanie-s-ii-muzhchina-prishel-so-svoim-ii-vertoletom-tot-otvechal-za-n/
- /news/za-kulisami-dolgoi-i-ozhestochennoi-borby-za-popytku-postroit-krupneishii-v-kali/
- /news/vliiatelnykh-leiboristov-trevozhit-moshch-ii-i-strakh-otstat-ot-obshchestva/
- /news/linda-dvoinik-i-ia-dostoinaia-agaty-kristi-zagadka-o-moshennike-prisvoivshem-moi/
- /news/deepseek-v4-1-flash-1017-obkhodit-bolee-krupnye-modeli-v-zadachakh-dlia-ii-agent/
- /news/ii-modeli-skryvaiut-oshibki-v-otchetakh-o-svoei-rabote-no-odna-fraza-v-zaprose-m/
- /news/pochemu-ii-poka-ne-gotov-razobratsia-v-khitrospleteniiakh-nashego-genoma/
- /news/matematiki-openai-ne-ponimaet-sobstvennogo-dokazatelstva-nave-stoksa/
- /news/gendirektor-replit-kompaniia-bolshe-ne-sotrudnichaet-s-anthropic/
- /news/gartner-k-2028-godu-agenty-podorozhaiut-v-piat-raz-dazhe-esli-tokeny-stanut-desh/
- /news/indiia-stala-ocherednoi-stranoi-soobshchivshei-o-samovolnykh-deistviiakh-ii-agen/
- /news/keti-zakhariiu-sviazali-so-startapom-po-dobyche-redkozemelnykh-metallov-s-ii-vse/
- /news/jev-stala-modeliu-ii-kotoruiu-v-vercel-vnedriali-bystree-vsekh/
- /news/kak-flesh-pamiat-sokrashchaet-bespoleznye-vychisleniia-na-gpu-iz-za-povtornogo-r/
- /news/chatgpt-prevratilsia-v-polnotsennogo-pomoshchnika-dlia-chrome-chitaet-otkrytye-v/
- /news/google-research-kak-ii-agentov-uchat-rabotat-s-biologicheskoi-realnostiu-osnova/
- /news/novyi-freimvork-uchit-ii-modeli-proveriat-i-ispravliat-rassuzhdeniia-drug-druga/
- /news/kitai-uzhestochaet-eksportnyi-kontrol-na-modeli-s-otkrytymi-vesami-i-23-kliuchev/
- /news/pervaia-ii-model-elorian-rassuzhdaet-s-pomoshchiu-izobrazhenii-a-ne-tolko-ob-izo/
- /news/openai-dast-issledovatelskim-laboratoriiam-do-30-besplatnykh-mest-v-rosalind-aca/
---

## Откуда взялись значения

В 2000 году NIST стандартизировал несколько кривых для ECDSA — наиболее распространённого фреймворка цифровых подписей на эллиптических кривых. Начальные значения, использованные для генерации параметров этих кривых, предоставило АНБ, но не объяснило, как они были созданы.

Неизвестное происхождение значений породило подозрения, что в параметры могли намеренно заложить уязвимости. Загадка привлекла внимание любителей криптографии, а за её разгадку назначили награду. Бывший сотрудник АНБ Джерри Солинас предполагал, что значения получены из хеша юмористической фразы, но эта версия оказалась неверной.

## Как Claude нашёл объяснение

Claude разгадал загадку меньше чем за 30 минут. Значения оказались связаны с `lrand48` — простым генератором случайных чисел на языке C. Его запускали с временной меткой Unix, попадающей в период с мая 1997-го по апрель 1998-го.

Модель заметила закономерность: `lrand48` выдаёт числа длиной только 31 бит, и у некоторых значений старшие биты систематически равны нулю. По оценке Anthropic, найденное объяснение делает менее вероятной версию о намеренно заложенных уязвимостях.

Anthropic передаст назначенную за разгадку премию — $36 864 — организации Internet Security Research Group.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/10/NIST_seeds.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/anthropics-claude-cracks-a-25-year-old-nsa-cryptography-mystery-in-under-30-minutes/)"
```
