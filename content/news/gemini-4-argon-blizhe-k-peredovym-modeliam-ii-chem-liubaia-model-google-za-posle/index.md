---
lang: ru
title: Gemini 4 Argon ближе к передовым моделям ИИ, чем любая модель Google за последние месяцы
teaser: Google DeepMind сообщила, что Gemini 4 Argon набрала 97,5% в бенчмарке ARC-AGI-3 при стоимости тестирования $4 800. Это второй результат выше 95% после OpenAI, однако он получен с помощью специальной системы тестирования, использующей функции API Google. В стандартном режиме показатель Argon падает до 49,8%. По оценкам Epoch AI, модель приблизилась к лидерам, но уступает им в математике и разработке программного обеспечения.
published_at: '2026-10-16T15:09:37.327904+00:00'
listed_at: '2026-10-16T15:09:48.507775+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/googles-gemini-4-argon-is-closer-to-the-ai-frontier-than-any-google-model-in-months/
has_cover: true
cover_ref: 1745553270050638281
translation: /news/gemini-4-argon-scores-97-5-on-arc-agi-3-with-a-caveat/
related:
- /news/interpretiruemost-ii-blizka-k-proryvu-novoe-esse-razdelilo-issledovatelei/
- /news/glava-replit-budushchee-raboty-samoupravliaemaia-kompaniia/
- /news/reflection-khochet-potesnit-kitaiskie-otkrytye-modeli-ne-desheviznoi-tokenov-a-i/
- /news/eksperty-po-ii-uzhe-gotoviatsia-k-kontsu-sveta-esli-ii-vyvedet-iz-stroia-vsiu-fi/
- /news/tokenizers-v1-izmerili-skorost-kodirovaniia-dekodirovaniia-i-masshtabirovaniia/
- /news/ii-devushki-voruiut-shutki-u-komikov-chtoby-nabrat-prosmotry-na-vozbuzhdaiushchi/
- /news/ii-ugrozhaet-demokratii-no-my-ne-bessilny-vot-kak-dat-otpor/
- /news/virusnyi-uspekh-cal-ai-obespechila-tselaia-armiia-infliuenserov-i-eto-okupilos/
- /news/google-khochet-chtoby-robotam-khvatalo-odnoi-modeli-ii-gemini-4-argon/
- /news/gpt-6-astra-reshaet-49-iz-50-zadach-po-fizike-za-240-za-kazhduiu/
- /news/zhiteli-otvergaiut-vyplatu-po-10-000-za-soglasie-razmestit-v-ikh-poselke-data-ts/
- /news/bluesky-rasshirila-vozmozhnosti-prilozheniia-attie-na-baze-ii-teper-v-nem-kazhdy/
- /news/muse-spark-open-otvet-meta-na-qwen-glm-i-kimi-v-gonke-otkrytykh-modelei-s-vesami/
- /news/bank-of-america-napravil-4-tysiachi-chelovek-ustraniat-uiazvimosti-naidennye-myt/
- /news/anthropic-rasskazala-o-nezavisimykh-otsenshchikakh/
- /news/flux-3-image-klein-ot-black-forest-labs-rabotaet-na-videokartakh-dlia-obychnykh/
- /news/google-zapustila-v-ssha-instrument-dlia-pokupok-universal-cart/
- /news/arcade-dev-novaia-sistema-podbora-instrumentov-snizhaet-raskhody-kompanii-na-vkh/
- /news/magnetar-podtverzhdaet-korrektnost-programm-dlia-vychislenii-obshchego-naznachen/
- /news/ii-agenty-poiaviatsia-v-avtomobiliakh-rivian/
---

## Результаты на ARC-AGI

В тестировании через Provider Adapter Harness, который использует специфичные для поставщика функции — сохранение рассуждений и уплотнение контекста, — Gemini 4 Argon набрала 97,5% на ARC-AGI-3. По данным ARC Prize, Google стала второй лабораторией после OpenAI, преодолевшей отметку 95% на бенчмарке, который считают одним из самых трудных для проверки общего решения задач. Выше результат только у GPT-6 Astra — 99,9%.

```figure
src: fig_0.jpg
caption: "В 25 общедоступных играх ARC-AGI-3 Gemini 4 Argon (жёлтый) и GPT-6 Astra (синий) оба потратили на 62 процента меньше ходов, чем базовый показатель человека (фиолетовый), и часто приближались к рекорду скоростного прохождения (красный)"
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-gemini-4-argon-is-closer-to-the-ai-frontier-than-any-google-model-in-months/)"
```

Как и Astra, Argon использовала на 62% меньше действий, чем человек, в 25 открытых играх. В трёх играх модель сравнялась с рекордом скоростного прохождения или превзошла его, а ещё в шести показала время не более чем на 10% хуже лучшего.

На предыдущих версиях бенчмарка Argon набрала 91,3% в ARC-AGI-2 при цене $0,32 за задачу и 98,5% в ARC-AGI-1 при цене $0,16 за задачу. Расчёт основан на начальной цене: $2 за миллион входных токенов и $10 за миллион выходных.

```figure
src: fig_1.jpg
caption: "В 25 общедоступных играх ARC-AGI-3 Gemini 4 Argon (жёлтый) и GPT-6 Astra (синий) оба потребовали на 62 процента меньше ходов, чем базовый показатель человека (фиолетовый), и часто приближались к рекорду скоростного прохождения (красный)"
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-gemini-4-argon-is-closer-to-the-ai-frontier-than-any-google-model-in-months/)"
```

## Результаты зависят от условий тестирования

В стандартном режиме Standard Harness, где между раундами разрешены только простые заметки, результат Argon при низком уровне рассуждений падает до 49,8%. Такое тестирование обошлось в $5 800. Разница связана с дискуссией, начавшейся в июле 2026 года: тогда GPT-5.6 Sol от OpenAI обошла Claude Opus 5 в ARC-AGI-3 при использовании двух настроек API.

В стандартной среде GPT-5.6 Sol набрала лишь 7,8%. После каждого действия система теряла внутренние рассуждения, а тестирование шло через старый интерфейс без новых функций API Claude. Поэтому Claude и GPT-5.6 проверяли в разных условиях.

Когда модель тестировали через Responses API самой OpenAI с функциями Retained рассуждение и интеллектуального уплотнения контекста Compaction, её результат вырос до 38,3%. Это оказалось выше, чем у Opus 5, — 30,2%. OpenAI заявила, что бенчмарки неизбежно проверяют и техническую среду. После этого сооснователь ARC Prize Франсуа Шолле разрешил использовать общие настройки API, доступные всем.

По словам тестировщиков, проблемы с API помешали Argon завершить все 55 игр в Standard Harness. При низком уровне рассуждений система прошла 42 игры и набрала 49,8%, при среднем — 46 игр и 46,3%. На максимальном уровне она завершила только 19 игр, поэтому ARC Prize не опубликовала результат. При этом опубликованные показатели охватывают все 55 игр: в них учтены и частичные баллы за прерванные попытки.

## Argon приблизилась к лидерам, но уступает в математике и программировании

За прогресс Google следил и исследовательский институт Epoch AI. Argon набрала 165 баллов по Epoch Capabilities Index (ECI), сравнявшись с Fable 5.1. Чуть выше оказались Opus 5.5 с 167 баллами и GPT-6 Astra со 166. ECI объединяет более 50 бенчмарков в единую шкалу способностей — похожим образом Artificial Analysis рассчитывает свой основной показатель.

Argon заметно опережает Gemini 3.8 Flash, получившую 157 баллов, и приближает Google к лидерам сильнее, чем любая модель компании со времени Gemini 3.1 Pro в феврале. Ранее такую тенденцию отмечали Artificial Analysis и Vals.ai.

```figure
src: fig_2.jpg
caption: "С результатом ECI в 165 баллов Google ближе к нынешнему передовому рубежу ИИ, который задают GPT-6 Astra (166) и Opus 5.5 (167), чем когда-либо со времён Gemini 3.1 Pro в феврале 2026 года"
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-gemini-4-argon-is-closer-to-the-ai-frontier-than-any-google-model-in-months/)"
```

Показатели Argon различаются по направлениям. По оценкам Epoch AI, модель лидирует в нескольких бенчмарках на знания, работу ИИ-агентов и зрение. Однако предварительные оценки ставят её на восьмое место по Math ECI и на шестое — по индексу разработки программного обеспечения (SWE ECI).
