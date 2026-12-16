---
lang: ru
title: OpenAI значительно усложнила извлечение внутренних рассуждений своих новейших ИИ-моделей атакующими
teaser: OpenAI усилила защиту внутренних рассуждений GPT-6.2 Astra и GPT-6.2 Sol. В автоматизированных внутренних тестах доля атак, извлекавших защищённые рассуждения из предыдущих запросов, снизилась с 54,0% для GPT-6 Astra до 0,2% для GPT-6.2 Astra. Успешность атак на текущие запросы упала с 22,9% до 0,9%. Некоторые улучшения компания также внедряет в GPT-6 Astra.
published_at: '2026-11-20T21:09:13.862528+00:00'
listed_at: '2026-11-20T21:09:28.279093+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/openai-makes-it-much-harder-for-attackers-to-extract-how-its-latest-ai-models-think/
has_cover: true
cover_ref: 10546102401853118886
translation: /news/openai-cuts-gpt-6-2-reasoning-attack-success-rate-to-0-2/
related:
- /news/federalnye-vlasti-ssha-rassleduiut-problemy-s-bukhgalterskoi-otchetnostiu-nvidia/
- /news/lozh-dzhensena-khuanga-vstrevozhila-sovet-nvidia-eshche-do-ego-otstavki/
- /news/signal-blokiruet-skrinshoty-na-ios-27-i-android-chtoby-ii-agenty-ne-chitali-lich/
- /news/matematik-anthropic-utverzhdaet-chto-dokazal-gipotezu-rimana-s-pomoshchiu-claude/
- /news/zabudte-o-robotakh-buntariakh-po-nastoiashchemu-nas-dolzhny-pugat-tekhnomilliard/
- /news/samyi-nepravilno-poniatyi-grafik-v-sfere-ii-poluchil-krupnoe-obnovlenie/
- /news/chipy-vyderzhat-usloviia-kosmosa-a-vyderzhit-li-ikh-finansirovanie/
- /news/doch-dzhensena-khuanga-tozhe-rabotaet-v-nvidia-po-soobshcheniiam-ona-krichit-na/
- /news/rasprodazha-tekhaktsii-mozhet-usilitsia-prezhde-chem-poiavitsia-povod-pokupat/
- /news/nvidia-vkladyvaet-ne-menee-500-mln-v-diffuzionnye-modeli-inception-chtoby-usilit/
- /news/analiz-bloomberg-vakansii-v-kitae-dlia-rabotnikov-pod-vliianiem-ii-stalo-sokrash/
- /news/stavka-google-na-ii-oborachivaetsia-gromkim-provalom/
- /news/google-obnovila-glavnuiu-stranitsu-eshche-silnee-prevrativ-poisk-v-ii-servis-otv/
- /news/byvshii-predsedatel-sec-geri-gensler-ii-uzhe-v-puzyre-kotoryi-lopnet-i-obernetsi/
- /news/anthropic-zavershila-ipo-i-parallelnoe-chastnoe-razmeshchenie-banki-polnostiu-vy/
- /news/sem-osnovatelei-anthropic-zarabotali-pochti-2-mlrd-na-rekordnom-ipo/
- /news/ii-vzimaet-skrytyi-kognitivnyi-nalog-s-samykh-nizkooplachivaemykh-rabotnikov/
- /news/collective-wisdom-v-hermes-agent-prevrashchaet-lichnuiu-ii-khitrost-sotrudnika-v/
- /news/mirovye-fondovye-rynki-padaiut-ipo-anthropic-ne-ostanovilo-rasprodazhu-aktsii-ii/
- /news/ii-agent-meta-muse-putaet-perepiski-i-mozhet-raskryvat-lichnye-dannye-soobshchae/
---

## Два уровня защиты

Для отдельных запросов OpenAI использует целевое обучение, фильтры входящих и исходящих сообщений и вызовов инструментов, а также ограничения API. Они не позволяют более старым моделям читать защищённые рассуждения.

Против скоординированных кампаний компания блокирует от нескольких тысяч до десятков тысяч аккаунтов в неделю.

Проценты успешных атак получены в ходе адаптивного тестирования методом «чёрного ящика» против GPT-6 Astra и GPT-6.2 Astra. Результаты объединяют данные по шести моделям атакующих; чем ниже показатель, тем лучше защита.

```compare
Предыдущие запросы | 54,0% → 0,2%
Текущие запросы | 22,9% → 0,9%
```

## Anthropic тоже блокирует атаки

Anthropic борется с систематическими атаками для дистилляции моделей и также еженедельно блокирует десятки тысяч аккаунтов, чтобы пресечь кражу внутренних рассуждений. По сообщениям, компания добивается успеха в 90–99% таких случаев. Anthropic призвала индустрию и представителей власти координировать ответ на эти атаки.

По оценке Dataist, показатели OpenAI показывают, что защита зависит одновременно от технических ограничений и блокировки аккаунтов. Однако в источнике не уточняется, как результаты тестов соотносятся с реальными атаками и какие улучшения получит GPT-6 Astra.
