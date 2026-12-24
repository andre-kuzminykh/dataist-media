---
lang: ru
title: Gander от Tencent стремится не замолкать, работая в фоне
teaser: Tencent представила исследовательскую модель Gander, которая одновременно разговаривает с пользователем и выполняет сложные задачи в фоне. Модель обрабатывает речь, изображения и текст, может слушать и говорить одновременно, принимать перебивания в любой момент, задавать уточняющие вопросы и сообщать о ходе работы. В архитектуре Gander разговором управляет быстрый «мозжечок», а отдельный «мозг» решает более сложные задачи. На тестах модель реже перебивала пользователей, чем конкуренты, но уступила им по точности выполнения задач и показала слабые результаты в понимании видео и аудио. Tencent планирует открыть веса и данные обучения, а код уже доступен на GitHub.
published_at: '2026-09-20T16:08:09.327729+00:00'
listed_at: '2026-09-20T16:08:32.526057+00:00'
category: ai
score: 0.85
source: https://the-decoder.com/tencents-gander-aims-to-keep-talking-while-it-works-in-the-background/
has_cover: true
cover_ref: 6402685537025762962
translation: /news/tencents-gander-targets-the-gap-between-talking-and-doing/
robots: max-image-preview:large
related:
- /news/britanskii-startap-privlek-20-mln-chtoby-vossozdavat-kontserty-s-giperrealistich/
- /news/federalnyi-reestr-ssha-ulichili-v-ispolzovanii-kitaiskoi-ii-modeli-dlia-poiska-d/
- /news/krupneishii-proschet-trampa-kak-odin-sovetnik-napravil-grandioznuiu-paniku-vokru/
- /news/tsifrovye-ucheniki-s-realistichnymi-oshibkami-pomogaiut-ii-repetitoram-uchitsia/
- /news/belyi-dom-prikryvaet-ii-bum-semia-trampa-i-soiuzniki-bogateiut-pochti-bez-ograni/
- /news/runway-khochet-prevratit-generatsiiu-video-s-ii-v-upravliaemuiu-transliatsiiu-v/
- /news/prizyvy-zamedlit-razvitie-ii-opravdanny-no-krakh-puzyria-mozhet-stat-bolee-blizk/
- /news/muse-ot-meta-luchshe-sledit-za-mnoi-chem-pomogaet/
- /news/vsled-za-openai-anthropic-po-soobshcheniiam-tozhe-perenosit-ipo/
- /news/ezhednevnoe-ispolzovanie-ii-v-ssha-za-polgoda-vyroslo-bolee-chem-vdvoe/
- /news/pochemu-kitai-ne-soglashaetsia-s-preduprezhdeniiami-ssha-o-stremitelnom-razvitii/
- /news/vse-bolshe-avstraliitsev-dozhivut-do-90-s-lishnim-let-prodolzhitelnost-zhizni-vy/
- /news/korporativnyi-kod-i-protsessy-na-estestvennom-iazyke-g5-labs-schitaet-g5-vse-sde/
- /news/kakaia-ii-model-luchshe-dlia-dizaina-video-i-lipsinka-openart-arena-ranzhiruet-m/
- /news/salesforce-ii-agent-vypolniaet-93-brauzernykh-zadach-vmesto-435-bez-izmenenii-mo/
- /news/anthropic-svorachivaet-claude-cowork-v-chat-claude-i-zapuskaet-claude-docs-i-cla/
- /news/microsoft-vypustila-novyi-ii-pleibuk-dlia-biznesa-neozhidannyi-rov-uzhe-mozhet-b/
- /news/tramp-sozdast-ii-sily-dlia-kontrolia-ii-na-fone-strakha-pered-neupravliaemymi-ag/
- /news/anthropic-zapustila-claude-code-projects-vsegda-na-sviazi-pomnit-i-raspredeliaet/
- /news/avstraliia-pochti-ne-podgotovilas-k-ugrozam-ii-gde-blestiashchee-rukovodstvo-kog/
---

## Как работает Gander

Исследователи команды Hunyuan Speech в Tencent и нескольких университетов представили Gander как ИИ-модель, способную поддерживать разговор во время выполнения сложных задач. Согласно техническому отчёту, она одновременно принимает речь, изображения и текст.

Авторы отмечают, что современные голосовые помощники в основном общаются по очереди с пользователем. В обычном разговоре люди перебивают друг друга, быстро реагируют на сказанное и могут слушать собеседника, пока сами говорят. Gander должна поддерживать такой обмен: она непрерывно обрабатывает видео, речь и текст даже во время собственного ответа. Пользователь может вмешаться в любой момент, а модель — задать уточняющий вопрос или сообщить о ходе выполнения задачи без отдельной команды.

### Разговор продолжается, пока «мозг» работает

Быстрый диалог требует коротких ответов, а поиск файлов или написание кода — времени на планирование. По мнению исследователей, одной модели приходится выбирать между скоростью и способностью к рассуждению, поэтому Gander разделяет эти функции.

Архитектура получила названия по аналогии с анатомией человека:

```cards
- **«Мозжечок»** отвечает за разговор в реальном времени.
- **«Мозг»** занимается рассуждением и сложными задачами в фоне.
```

«Мозг» можно заменить агентскими системами вроде Codex или Claude Code, не переобучая разговорную модель. В тестах эту роль выполняла не названная в отчёте модель из семейства OpenAI GPT-5.6. По мере улучшения базовой модели должна улучшаться и вся система.

```figure
src: fig_0.jpg
caption: "Пока фоновый агент исправляет ошибку, пользователь может продолжать задавать вопросы и добавлять в задачу совместимость с Python 3.12"
source: "Источник: [the-decoder.com](https://the-decoder.com/tencents-gander-aims-to-keep-talking-while-it-works-in-the-background/)"
```

## Точность тайминга и задач

Gander делит разговор на отрезки по одной секунде. За это время «мозжечок» решает, нужно ли слушать, начинать говорить или остановиться, если пользователь перебил модель. Отдельный модуль для определения начала и конца речи не используется: модель хранит примерно последние две минуты разговора и опирается на этот контекст.

Поскольку отдельного бенчмарка для таких систем пока нет, исследователи использовали существующие тесты. В отчёте говорится, что на Full-Duplex-Bench v3, где голосовые помощники проверяют в разных сценариях, Gander показала лучший результат по таймингу.

Модель начинала говорить в подходящий момент во всех 100 сценариях. Пользователей она перебивала в 8% случаев — против 13,5% у GPT-Realtime и почти 48% у самого слабого конкурента. По данным отчёта, Gander использует сравнительно небольшую модель, но соперничает с коммерческими системами, включая GPT-Realtime, Gemini Live и Grok.

```facts cols=2
100 | сценариев с правильным началом ответа
8% | перебиваний Gander
13,5% | перебиваний GPT-Realtime
почти 48% | перебиваний самого слабого конкурента
```

```figure
src: fig_1.jpg
caption: "Gander реже прерывает пользователей, чем любая другая протестированная система, но точность выполнения задач у него немного ниже, чем у самого слабого конкурента"
source: "Источник: [the-decoder.com](https://the-decoder.com/tencents-gander-aims-to-keep-talking-while-it-works-in-the-background/)"
```

По точности выполнения задач Gander немного отстаёт. Исследователи связывают это отчасти с методикой теста: оценивается вся система целиком, поэтому ошибки распознавания речи и формирования ответа снижают общий результат. Когда «мозгу» напрямую передают текст, он набирает гораздо больше баллов.

Понимание видео и аудио также оказалось слабее. В одном из тестов Gander выступила хуже базовой модели. Исследователи объясняют это обучением, ориентированным прежде всего на плавный разговор, а не на точное восприятие. К таким задачам относятся подсчёт объектов и определение их положения на изображении.

## Tencent откроет веса и данные обучения

Согласно отчёту, Gander обучали примерно на 2,7 млн примеров. Часть из них учит модель молчать, если вокруг есть фоновый шум или никто в группе не обращается к ней.

Исследователи считают, что работа находится на ранней стадии. Пока неизвестно, как масштабировать Gander, а стандартного способа оценивать такие системы ещё нет.

Команда планирует опубликовать веса и данные обучения после завершения «процесса открытия исходного кода». Репозиторий с кодом уже появился на GitHub; на странице проекта размещены демки.

## Компании разделяют задачи между моделями

Gander появилась после июльского выпуска Tencent — открытой языковой модели Hy3, которая, как сообщалось, сократила отставание от конкурентов, особенно в задачах для ИИ-агентов. Hy3 уже работает в WorkBuddy, Yuanbao и WeChat.

Кроме того, Tencent ведёт переговоры о покупке крупнейшей доли в стартапе Manus, занимающемся ИИ-агентами. Это происходит после того, как Пекин заблокировал приобретение Manus компанией Meta. Tencent считает сделку подходящей для собственных планов, включая ИИ-агента, встроенного в WeChat.

Другие компании используют оркестраторы, которые распределяют задачи между разными моделями:

```cards
- OpenAI GPT-Live отделяет разговор от рассуждения: веб-поиск и задачи ИИ-агента передаются фоновой модели, пока диалог продолжается.
- Fugu от Sakana AI — отдельная языковая модель, вызывающая другие модели из расширяемого набора.
- OpenAI также тестирует проактивных ИИ-агентов, которые сами создают последующие задачи и связываются с пользователями без запроса.
```

Обработка перебиваний и задержки остаются практическими проблемами. Анализ Anthropic показал, что опытные пользователи перебивают Claude Code примерно в 9% рабочих шагов, а новички — примерно в 5%. Команды, создающие голосовых и текстовых ИИ-агентов для общения, особенно часто сообщают о проблемах с задержкой, говорится в обзоре.

```video outside
embed: "https://www.youtube-nocookie.com/embed/-HFTZaZkfEU"
title: видео
source: "Источник: [the-decoder.com](https://the-decoder.com/tencents-gander-aims-to-keep-talking-while-it-works-in-the-background/)"
```
