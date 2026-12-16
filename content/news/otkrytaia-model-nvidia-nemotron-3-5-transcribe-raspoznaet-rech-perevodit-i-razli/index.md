---
lang: ru
title: Открытая модель Nvidia Nemotron 3.5 Transcribe распознаёт речь, переводит и различает говорящих
teaser: Nvidia выпустила Nemotron 3.5 Transcribe — открытую модель, которая по текстовым инструкциям расшифровывает речь, переводит её и определяет говорящих. Она работает с 40 языками, обрабатывает записи длительностью до часа и, по данным компании, входит в число лидеров нескольких бенчмарков. В модели 30 млрд параметров, но на каждом шаге активны около 4 млрд — поэтому для работы достаточно одной видеокарты. Вместе с ней Nvidia представила набор данных Granary v2 с 844 000 часами аудио и инструменты для настройки модели под специализированные области.
published_at: '2026-10-29T04:11:26.084621+00:00'
listed_at: '2026-10-29T04:11:41.280938+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/nvidias-open-nemotron-3-5-transcribe-combines-transcription-translation-and-speaker-recognition/
has_cover: true
cover_ref: 1211123975837887824
translation: /news/nvidia-combines-transcription-and-speaker-id-in-nemotron-3-5/
related:
- /news/anthropic-pokhozhe-stanet-pervoi-kompaniei-kotoraia-vyidet-na-birzhu-preduprediv/
- /news/nvidia-podderzhala-indiiskii-startap-pomogaiushchii-kompaniiam-zapuskat-ii-model/
- /news/novyi-indeks-artificial-analysis-uvelichil-razryv-mezhdu-otkrytymi-i-zakrytymi-m/
- /news/rieltory-ilona-maska-zapugivaiut-mestnykh-zhitelei-chtoby-te-ne-sudilis-iz-za-og/
- /news/disruptive-privlekla-10-mlrd-v-fond-chtoby-sdelat-krupnye-stavki-kak-minimum-na/
- /news/google-deepmind-vypustila-gemini-4-carbon-vsego-cherez-dve-nedeli-posle-argon-mo/
- /news/zhenshchina-umerla-posle-togo-kak-chatgpt-ubedil-ee-snizit-dozu-naznachennogo-vr/
- /news/general-compute-privlekla-100-mln-v-raunde-serii-a-brosiv-vyzov-narrativu-o-krak/
- /news/salesforce-dopolniaet-agent-fabric-ii-proverkami-kotorye-otkliuchaiut-sboinykh-a/
- /news/google-otkryla-android-dlia-storonnikh-ii-agentov-i-predstavila-novye-api-gemini/
- /news/startap-sviazannyi-s-ilonom-maskom-utverzhdaet-chto-ego-ii-agenty-vzlomali-anthr/
- /news/pervye-rezultaty-kak-claude-uskoriaet-razrabotku-lekarstv/
- /news/laboratorii-peredovogo-ii-zaiavili-chto-ikh-modeli-oprovergli-gipotezu-eksponent/
- /news/nvidia-i-oracle-rasshiriaiut-oblachnuiu-infrastrukturu-vera-rubin-obeshchaia-eff/
- /news/claude-for-legal-avtomaticheski-proveriaet-istochniki-a-zatem-peredaet-fail-iuri/
- /news/vedushchii-issledovatel-bezopasnosti-ii-zaiavil-chto-perestal-kopit-na-pensiiu-p/
- /news/anthropic-rasshirila-partnerstvo-s-gsa-chtoby-predostavit-claude-vsem-urovniam-v/
- /news/genie-4-ot-google-dobavila-zvuk-bolee-realistichnye-miry-i-upravlenie-stsenoi-v/
- /news/novye-modeli-lfm3-ot-liquid-ai-perenosiat-brauzernykh-agentov-golosovye-komandy/
- /news/obzor-sten-zamka-na-prime-vyshel-pervyi-polnostiu-sozdannyi-ii-serial-razmazanna/
---

Обычная расшифровка не показывает, кто именно говорил, не переводит речь и может ошибаться в технических терминах. Nemotron 3.5 Transcribe объединяет эти задачи в одной модели и умеет отвечать на вопросы о содержании записи. Она расшифровывает речь на 40 языках, переводит 31 язык с английского и на английский, а также распознаёт говорящих в 13 языках. Модель обрабатывает записи длительностью до часа, в которых могут участвовать до восьми человек.

Пользователь задаёт результат с помощью простых текстовых инструкций. Одну и ту же запись встречи можно превратить в расшифровку с указанием говорящих, перевод на английский или краткое изложение принятых решений. В запрос можно добавить специальные термины — например, названия лекарств. Модель должна использовать их, только если они действительно прозвучали в записи.

## Точность и работа на одной видеокарте

В Nemotron 3.5 Transcribe 30 млрд параметров, но на каждом шаге обработки активны примерно 4 млрд. Поэтому модель работает на одной видеокарте Nvidia — от компактной DGX Spark до серверного оборудования для дата-центров. По данным Nvidia, на RTX PRO 6000 Blackwell Server Edition модель обрабатывает 100 часов аудио менее чем за три минуты при точности NVFP4.

```figure
src: fig_0.jpg
caption: "В сравнении Artificial Analysis Nemotron 3.5 Transcribe допускает едва ли больше ошибок, чем гораздо более крупная модель Voxtral Small от Mistral, используя при этом лишь малую часть вычислительных ресурсов"
source: "Источник: [the-decoder.com](https://the-decoder.com/nvidias-open-nemotron-3-5-transcribe-combines-transcription-translation-and-speaker-recognition/)"
```

В таблице лидеров Hugging Face English Open ASR модель занимает первое место среди открытых моделей: средняя доля ошибочно распознанных слов составляет 5,33%. В сравнении Artificial Analysis результат — 2,81%. Это близко к показателю лучшей открытой модели Voxtral Small — 2,77%, хотя у Nemotron на каждом шаге активно примерно в шесть раз меньше параметров. Nvidia также утверждает, что несколько широко используемых коммерческих сервисов распознавания речи показывают более слабые результаты.

```figure
src: fig_1.jpg
caption: В рейтинге Open ASR Leaderboard на Hugging Face Nemotron 3.5 Transcribe немного опережает открытые модели Alibaba и IBM
source: "Источник: [the-decoder.com](https://the-decoder.com/nvidias-open-nemotron-3-5-transcribe-combines-transcription-translation-and-speaker-recognition/)"
```

Наибольший отрыв от конкурентов модель показала в распознавании говорящих. В испытании VoiceArena сравнили 14 систем на разговорах, где участники иногда перебивали друг друга. Nemotron заняла первое место и пропустила меньше слов, чем остальные системы: доля пропусков составила 8,32% при медианном показателе около 31%.

```figure
src: fig_2.jpg
caption: "В сравнении VoiceArena Nemotron 3.5 Transcribe лучше всего определяет, кто что сказал, в английских разговорах, где собеседники перебивают друг друга. Чем ниже показатель, тем лучше"
source: "Источник: [the-decoder.com](https://the-decoder.com/nvidias-open-nemotron-3-5-transcribe-combines-transcription-translation-and-speaker-recognition/)"
```

В бенчмарке David AI, который оценивает определение говорящих на 21 языке, у модели оказалась наименьшая доля ошибок. Она немного опередила и отдельную модель Nvidia, предназначенную для этой задачи.

```figure
src: fig_3.jpg
caption: "В тесте David AI Nemotron 3.5 Transcribe надёжнее всего определяет текущего говорящего на 21 языке. Чем ниже показатель, тем лучше"
source: "Источник: [the-decoder.com](https://the-decoder.com/nvidias-open-nemotron-3-5-transcribe-combines-transcription-translation-and-speaker-recognition/)"
```

## Granary v2 и настройка под медицинскую речь

Вместе с моделью Nvidia выпускает набор данных Granary v2: около 844 000 часов речи на 48 языках. В предыдущей версии было примерно 643 000 часов на 25 языках. Для каждой записи предусмотрено несколько вариантов расшифровки. В одном сохраняются слова-паразиты вроде «э-э» и числа, записанные словами. Другой вариант очищен от слов-паразитов, а числа в нём записаны цифрами.

Nvidia также публикует инструменты, с помощью которых создала набор данных: разработчики могут применить их к собственным записям. При этом компания уточняет, что Granary v2 не полностью совпадает с данными, на которых обучали саму модель.

Nvidia проверила настройку модели под медицинскую тематику на записях индийских врачей и студентов-медиков. На полном бенчмарке более точный промт снизил долю ошибок с 30,8% до 23,8%. После дополнительного обучения показатель упал до 11,8%. В обучающих данных преимущественно использовалась синтетическая речь.

Для новых модели говорящих Nvidia отдельно приводит снижение ошибок с 22,44% до 12,17% — относительное улучшение на 45,8%. Настроенная модель обошла открытую медицинскую модель распознавания речи, у которой результат составил 13,79%. По данным Nvidia, весь процесс занял около 14 часов на одной видеокарте Nvidia GB300.

Настройка под медицинскую речь немного повысила долю ошибок на обычной английской речи. При этом медицинская версия точнее распознавала торговые названия лекарств. Nvidia рекомендует при создании собственных версий модели выделять не менее 100 настоящих проверенных записей для тестирования.

У базовой модели тоже есть ограничения: возможности зависят от языка, а функцию ответов на вопросы по аудио обучали на английском. Кроме того, модель рассчитана только на записанную речь. Nvidia советует выборочно проверять имена, смену говорящих и ответы на вопросы.

Модель и набор данных доступны на Hugging Face, там же есть демка. Для настройки Nvidia предлагает инструкции и расширение, которое позволяет ИИ-ассистенту для программирования запускать процесс обучения.

## Чем модель отличается от конкурентов

В сентябре Nvidia представила Nemotron 3 Diarization — отдельную модель для распознавания говорящих. Она различает до восьми участников, в том числе в разговорах в реальном времени, но для расшифровки речи требовалась другая модель, например Parakeet от Nvidia. Nemotron 3.5 Transcribe объединяет эти задачи и добавляет перевод и анализ аудио. Обрабатывать речь в реальном времени она не умеет.

Ранее Nvidia уже использовала набор данных Granary для мультимодальной модели Nemotron 3 Nano Omni.

Компании-конкуренты выбирают другие направления. Семейство Voxtral от Mistral тоже объединяет расшифровку речи и анализ аудио. В недавно анонсированной Voxtral 3 компания делает упор на голосовых ИИ-агентов, работающих в реальном времени.
