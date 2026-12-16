---
lang: ru
title: OpenAI добавит водяные знаки к текстам ChatGPT в ЕС, но для пользователей API по всему миру оставит их необязательными
teaser: 'OpenAI добавит к текстам ChatGPT невидимый водяной знак, чтобы выполнить требования ЕС к маркировке материалов, созданных ИИ. Технология textGrain встраивает статистический сигнал в выбор слов. В ближайшие недели маркировку включат для пользователей ChatGPT и Codex в Евросоюзе, а клиенты API по всему миру смогут подключать её по желанию. Водяные знаки также появятся в облачных сервисах партнёров, включая Microsoft Azure. OpenAI утверждает, что textGrain не ухудшает качество ответов, но признаёт: короткие и отредактированные тексты распознавать сложнее.'
published_at: '2026-10-05T18:14:16.803416+00:00'
listed_at: '2026-10-05T18:14:32.385561+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/openai-will-watermark-chatgpt-text-in-the-eu-but-makes-it-optional-for-api-users-worldwide/
has_cover: true
cover_ref: 11573853663773757005
translation: /news/openai-will-watermark-chatgpt-text-in-the-eu-not-its-global-api/
related:
- /news/hot-girl-hotline-dorogaia-ebbi-dlia-epokhi-ii/
- /news/ii-interviuer-hackerrank-pokazyvaet-kakimi-mogut-stat-sobesedovaniia-pri-prieme/
- /news/kak-dat-ii-agentam-dostup-k-znaniiam-kompanii/
- /news/anthropic-nezametno-stanovitsia-krupneishim-korporativnym-donorom-ssha-nakanune/
- /news/aleph-alpha-vypustila-kolibri-model-s-otkrytymi-vesami-v-podderzhku-tsifrovogo-s/
- /news/mask-priznal-pochemu-robotaksi-tesla-nelzia-doveriat-po-nocham/
- /news/issledovateli-otslezhivaiut-kitaiskii-flot-ii-agentov/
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
---

По сообщениям, Закон ЕС об ИИ требует от поставщиков ИИ обозначать созданный текст в машиночитаемом формате. OpenAI разработала для этого textGrain: технология добавляет невидимый статистический сигнал в выбор слов модели. Принцип похож на SynthID для текста от Claude, который использует открытую технологию Google.

В ближайшие недели OpenAI включит водяные знаки для пользователей ChatGPT и Codex в Евросоюзе. Для клиентов API по всему миру маркировка будет добровольной. Anthropic, напротив, обязательно маркирует тексты Claude во всём мире независимо от способа доступа к модели. Маркировка OpenAI также станет доступна через облачных партнёров, включая Microsoft Azure.

## Правки снижают точность обнаружения

OpenAI сообщает, что во внутренних испытаниях textGrain не уступала другим подходам и превосходила их, в том числе SynthID от Google. Компания также планирует открыть исходный код технологии, чтобы другие могли развивать её.

Результат обнаружения зависит от длины текста и его содержания. Если настроить детектор на долю ложных срабатываний в 1%, он выявляет водяной знак примерно в 95% отрывков о психологии длиной 400 токенов. Для текстов длиной 200 токенов этот показатель снижается примерно до 80%.

В математических текстах точность заметно ниже: как объясняет OpenAI, у модели меньше свободы при выборе слов. Более длинный текст может усилить статистический сигнал и облегчить обнаружение, но результат всё равно может зависеть от содержания. OpenAI не приводит данных, которые подтверждали бы это предположение.

```figure
src: fig_0.jpg
caption: "Обнаружение во многом зависит от длины текста и его тематики. В отрывках по психологии объёмом 400 токенов, то есть примерно 300 слов, детектор распознаёт около 94 процентов водяных знаков, а в отрывках по математике — лишь около 60 процентов"
source: "Источник: [the-decoder.com](https://the-decoder.com/openai-will-watermark-chatgpt-text-in-the-eu-but-makes-it-optional-for-api-users-worldwide/)"
```

Изменение текста тоже затрудняет обнаружение водяного знака. По данным OpenAI, замена всего 10% слов синонимами снижает точность для отрывков длиной 400 токенов примерно с 92% до 66%. Если заменить четверть слов, показатель падает до 17% — такой знак легко обойти. Эта уязвимость может сыграть OpenAI на руку: если её водяные знаки будет проще удалять, пользователи, не желающие раскрывать использование ChatGPT, могут перейти на модели с открытыми весами.

```figure
src: fig_1.jpg
caption: Даже незначительное редактирование резко снижает частоту обнаружения. Замена 25 процентов слов снижает её до уровня ниже 20 процентов даже в отрывках объёмом 400 токенов
source: "Источник: [the-decoder.com](https://the-decoder.com/openai-will-watermark-chatgpt-text-in-the-eu-but-makes-it-optional-for-api-users-worldwide/)"
```

В техническом отчёте подробно объясняется работа textGrain. Anthropic не публиковала данные о точности обнаружения водяного знака Claude, хотя утверждает, что система хорошо переносит правки.

OpenAI заявляет, что водяные знаки не ухудшают качество ответов. Компания приводит результаты испытаний своей передовой модели Astra: на восьми бенчмарках, включая GPQA Diamond, BrowseComp и DeepSWE, существенной разницы между режимами с маркировкой и без неё не обнаружили. Однако эти результаты не показывают, влияет ли технология на качество письма. Критики задавали похожий вопрос и о водяном знаке Claude.

По словам OpenAI, обнаруженный знак не показывает, сколько человеческого творчества или редактуры вложено в текст. Он также не устанавливает авторство и ответственность, не раскрывает личность пользователя и не подтверждает точность текста. Если водяной знак не найден, это тоже не доказывает, что текст написал человек: отрывок мог быть слишком коротким, отредактированным или переведённым, а также созданным моделью, которую детектор не поддерживает.

## Доступ к детектору пока ограничат

Сначала доступ к детектору textGrain получат только отдельные исследователи и профильные организации. Подать заявку можно через специальную форму. OpenAI будет предоставлять доступ в индивидуальном порядке в соответствии с Кодексом практики ЕС. Anthropic действует похожим образом со своим API для обнаружения водяных знаков.

Детектор сообщит только, обнаружил ли он водяной знак OpenAI. Он не будет определять пользователей или раскрывать их промты и переписки.

OpenAI ограничивает доступ, поскольку детектор может принять текст без маркировки за отмеченный или не заметить настоящий водяной знак. Компания намерена расширить доступ, когда сочтёт, что результаты можно ответственно интерпретировать. Когда именно это произойдёт, OpenAI не уточнила.

Существующие средства проверки изображений и аудио по-прежнему доступны всем: openai.com/verify и Content Provenance API.
