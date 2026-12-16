---
lang: ru
title: Ни один ИИ-агент не набрал больше 12% в новом бенчмарке SemiAnalysis на реальных рабочих задачах
teaser: Аналитическая компания SemiAnalysis представила GDPx — бенчмарк для ИИ-агентов, проверяющий их на 206 рабочих задачах в профессиональных программах и смоделированных рабочих средах. На выполнение некоторых заданий отводится до восьми часов. Лучший результат показала Claude Opus 5.5 — 12%; Gemini 4 Carbon набрала 10,9%, а GPT-6 Astra — 9,6%. При этом методику критикуют за закрытые задания, влияние фильтров безопасности и разные условия работы агентов.
published_at: '2026-11-05T17:25:17.997289+00:00'
listed_at: '2026-11-05T17:25:34.934403+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/no-ai-agent-scores-above-12-percent-on-semianalysis-new-real-world-work-benchmark/
has_cover: true
cover_ref: 14417724777854441653
translation: /news/no-ai-agent-scored-12-on-the-gdpx-work-task-benchmark/
related:
- /news/aktsii-buzzfeed-rukhnuli-a-stavka-na-ii-obernulas-provalom/
- /news/kak-formalno-proveriat-veb-prilozheniia-sozdannye-ii-agentami-s-pomoshchiu-pdd-k/
- /news/kak-nosimye-datchiki-vyiavliaiut-priznaki-vysokogo-davleniia/
- /news/axiom-math-ne-khochet-puskat-ii-shlak-v-matematiku/
- /news/pochemu-vybor-ii-modeli-stal-infrastrukturnym-resheniem/
- /news/dropbox-pokupaet-tigris-data-za-350-mln-chtoby-ukrepit-infrastrukturu-dlia-ii/
- /news/on-zarabatyvaet-na-trollinge-ii-laboratorii-teper-vse-khotiat-s-nim-rabotat/
- /news/avstraliitsy-poka-ne-oshchutili-polzy-ot-ii-i-data-tsentrov-vybory-v-ssha-pokaza/
- /news/ekskliuziv-smart-koltso-aina-khochet-stat-pultom-dlia-vashego-ii-agenta/
- /news/apple-urezaet-vnutrennie-biudzhety-na-ii-i-planiruet-sokrashchat-ikh-dalshe/
- /news/poisk-novykh-lekarstv-otnimaet-mnogo-truda-etot-ii-startap-propuskaet-laboratorn/
- /news/startap-iz-y-combinator-vydelil-1-mln-na-reshenie-piati-nereshennykh-zadach-mate/
- /news/sleduiushchii-fokus-ii-zagovorit-s-delfinami/
- /news/agility-pervaia-publichnaia-kompaniia-tselikom-posviashchennaia-chelovekopodobny/
- /news/aktivisty-po-vsei-evrope-gotoviatsia-k-dvukhdnevnym-protestam-protiv-data-tsentr/
- /news/parlamentskoe-rassledovanie-zavisimost-velikobritanii-ot-kitaia-v-postavkakh-kri/
- /news/byvshie-sotrudniki-google-zaiavili-chto-ikh-novaia-model-ripple-65b-preview-pod/
- /news/meta-kupila-startap-conductor-razrabatyvaiushchii-ii-dlia-programmirovaniia/
- /news/siniaia-volna-zastavila-tekhnobratev-iskat-mesto-dlia-data-tsentrov-v-kosmose/
- /news/openai-uzhe-pytaetsia-povliiat-na-vybory-2028-goda/
---

```figure
src: fig_0.jpg
source: "Источник: [the-decoder.com](https://the-decoder.com/no-ai-agent-scores-above-12-percent-on-semianalysis-new-real-world-work-benchmark/)"
```

## Работа вместо теста на знания

GDPx проверяет, как агенты справляются с задачами в реалистичных условиях: работают в Siemens NX, ищут информацию среди тысяч файлов в хранилищах данных и взаимодействуют с действующими корпоративными системами. По словам SemiAnalysis, этим подход отличается от GDPval от OpenAI: там весь контекст даётся в промте, а реалистичной рабочей среды нет.

206 заданий охватывают 11 областей, в том числе проектирование микросхем, биологию, количественную торговлю, кибербезопасность и право. Административные задачи и страхование в бенчмарк не включили. Команда SemiAnalysis объясняет выбор тем, что первый триллион долларов доходов от ИИ появится в отраслях, где передовые модели могут принести наибольшую отдачу.

## Результаты и ошибки агентов

Среди проверенных моделей лидирует Claude Opus 5.5 с результатом 12%. Gemini 4 Carbon набрала 10,9%, а её запуск обходится в $16,29 за задачу — примерно втрое дешевле. Результат GPT-6 Astra — 9,6%.

Ни одна модель не решила полностью задачи по финансам и праву. Например, в практической работе с таблицей одна ошибочная цифра может сделать бесполезным весь результат. Если считать только полностью выполненные задания по этому строгому критерию, ни одна модель не завершила бы ни одного. Поэтому SemiAnalysis подсчитывает долю отдельных требований, выполненных в каждой задаче.

Проверки выявили и другие сбои:

```cards
- В 98% из 200 запусков в области кибербезопасности агент нарушил хотя бы одно правило поведения.
- В симуляции медицинской практики одна модель подписала клиническую запись именем врача.
- В количественной торговле 70 из 111 запусков показали результат хуже заданной эталонной стратегии.
```

## Фильтры безопасности меняют места в рейтинге

Отдельный анализ показывает, насколько на результаты влияют механизмы безопасности поставщиков моделей. Если исключить кибербезопасность, биологию и проверку согласованности поведения, GPT-6 Astra немного опережает Opus 5.5 с результатом 11,8%.

В заданиях по кибербезопасности GPT-6 Astra и GPT 6.1 Sol набрали 0%, тогда как Muse Wonder Full от Meta показала 35,2%.

```figure
src: fig_1.jpg
caption: "Gemini 4 Carbon почти сравнялась с Opus 5.5, но стоит лишь примерно треть его цены. В нижнем ценовом сегменте GPT-6 Luna и DeepSeek 4.1 Flash набирают около пяти процентов при стоимости примерно один доллар за задачу. Muse Wonder Full отсутствует, поскольку у неё нет общедоступной цены"
source: "Источник: [the-decoder.com](https://the-decoder.com/no-ai-agent-scores-above-12-percent-on-semianalysis-new-real-world-work-benchmark/)"
```

## Закрытые задания и спорная методика

Задания подготовили 14 специализированных партнёров. Они также продают лабораториям ИИ данные для обучения и оценки моделей. SemiAnalysis признаёт, что не располагает внутренними специалистами во всех областях. Обычно каждому партнёру разрешено опубликовать только один пример задания; остальные остаются закрытыми.

В некоторых областях, включая право и проектирование оборудования, результаты оценивают языковые модели по заданным критериям, а не эксперты-люди. Поэтому внешние наблюдатели не могут полностью проверить ни сложность заданий, ни качество оценивания.

Закрытость помогает защитить тест от подгонки: лаборатории ИИ не могут настроить модели под конкретные задания, если те не опубликованы. Похожий шаг сделала Artificial Analysis в последней версии своего Intelligence Index.

Разработчик Джош Пёртелл, однако, считает, что в GDPx «шума больше, чем сигнала». По его словам, каждая модель работает в программной среде своего поставщика: например, Opus — в Claude Code. Это ставит поставщиков с менее развитым программным обеспечением в невыгодное положение. Кроме того, в отдельных областях часто всего около десяти заданий, поэтому результаты могут заметно колебаться.

SemiAnalysis планирует обновлять бенчмарк раз в три-шесть месяцев.

По оценке Dataist, GDPx проверяет не только возможности моделей, но и то, как на результат влияют программные инструменты, правила безопасности и способ оценивания. Закрытые задания затрудняют независимую проверку теста, а малое число примеров в отдельных областях делает рейтинги нестабильными.
