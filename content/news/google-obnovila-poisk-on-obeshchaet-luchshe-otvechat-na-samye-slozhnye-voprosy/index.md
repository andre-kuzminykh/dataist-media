---
lang: ru
title: 'Google обновила Поиск: он обещает лучше отвечать на самые сложные вопросы'
teaser: 'Google обновила Поиск с помощью модели Gemini 4 Hydrogen: она должна лучше разбирать сложные запросы, опечатки и вопросы из нескольких частей, а также показывать больше ссылок и наглядных ответов. Компания утверждает, что Hydrogen выполняет задачи в 2,5 раза быстрее предыдущей быстрой модели Gemini 3.8 Flash. Обновление распространяется на пользователей Поиска по всему миру; модель также появится в Google AI Studio, Gemini API, приложении Gemini и платных тарифах ИИ Pro и Ultra в платформе для разработки Antigravity.'
published_at: '2026-11-12T20:12:26.923862+00:00'
listed_at: '2026-11-12T20:12:41.867722+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/11/12/googles-latest-search-upgrade-promises-better-answers-to-your-most-complicated-questions/
has_cover: true
cover_ref: 14738745338459180493
translation: /news/gemini-4-hydrogen-speeds-up-complex-google-searches/
related:
- /news/sotrudniki-google-deepmind-privlekli-vlasti-velikobritanii-chtoby-usilit-borbu-z/
- /news/glava-hugging-face-obeshchaet-i-dalshe-borotsia-za-otkrytyi-ii-posle-ukhoda-dzhe/
- /news/pochemu-zamena-ii-modeli-otnimaet-nedeli-raboty/
- /news/dannye-openai-peredovye-modeli-skryvaiut-khod-myslei-potomu-chto-razrabotchiki-o/
- /news/milliardnye-poteri-softbank-mogli-okhladit-plany-ii-kompanii-na-gazovuiu-generat/
- /news/nhs-england-udalila-vvodiashchee-v-zabluzhdenie-utverzhdenie-chto-instrumenty-ii/
- /news/scribe-v3-live-ot-elevenlabs-uchityvaet-kontekst-razgovora-i-ne-daet-golosovym-a/
- /news/kiberataka-na-fireworks-ai-otkryla-khakeram-dostup-k-rasshifrovkam-chatov-klient/
- /news/rabotniki-v-ssha-zashchishchaiut-svoi-rabochie-mesta-ot-ii-i-pobezhdaiut/
- /news/deviat-koreiskikh-startapov-boriutsia-za-mesto-v-startup-battlefield-200-na-disr/
- /news/dzhensen-khuang-ukhodit-s-posta-generalnogo-direktora-nvidia/
- /news/avstraliiskii-zakonoproekt-obiazhet-razrabotchikov-peredovykh-ii-modelei-dopuska/
- /news/google-deepmind-pereshla-ot-prognozov-dlia-tselykh-tkanei-k-analizu-otdelnykh-ti/
- /news/google-zaprosila-dannye-spirit-airlines-no-bortprovodniki-nashli-sposob-otkazats/
- /news/menshe-rabochikh-chasov-i-vyshe-zarplaty-ili-bolshe-vygoraniia-i-slezhki-rabotod/
- /news/meta-teriaet-mnogoletnego-glavu-infrastrukturnogo-napravleniia/
- /news/inspektsiia-politsii-preduprezhdaet-oshibki-raspoznavaniia-lits-groziat-etniches/
- /news/raund-na-720-mln-daet-britanskoi-fractile-preimushchestvo-v-gonke-ii-chipov/
- /news/coreweave-finansiruet-rost-v-sfere-ii-avansami-klientov-i-bolee-korotkimi-kontra/
- /news/google-vkliuchilas-v-gonku-modelei-priniatiia-reshenii-gemini-decision-1-otseniv/
---

## Быстрая модель для разных задач

В Google разделяют роли своих моделей: передовые Gemini 4 Carbon и Gemini 4 Argon предназначены для сложных задач, требующих глубоких рассуждений, а Hydrogen — для быстрого выполнения разных рабочих процессов, в которых ИИ самостоятельно проходит несколько этапов.

Компания объясняет выпуск Hydrogen тем, что для каждой задачи не обязательно выбирать самую мощную модель: иногда достаточно более быстрой и дешёвой системы с хорошими способностями. По данным Google, Hydrogen в 2,5 раза быстрее Gemini 3.8 Flash. При этом на стандартном высоком уровне рассуждений новая модель превзошла более мощную Gemini 4 Argon в одном общем бенчмарке интеллекта — Artificial Analysis Intelligence Index.

У Hydrogen есть четыре уровня рассуждений: низкий, средний, высокий — он установлен по умолчанию, — и новый очень высокий уровень, обозначенный как «xhigh». Все они рассчитаны на более быстрое выполнение задач с меньшим количеством выходных токенов.

## Что изменится в Поиске

Hydrogen лучше определяет намерение пользователя и справляется с более тонкими и сложными запросами. Пользователи могут задавать вопросы в естественном порядке мыслей — в том числе состоящие из нескольких частей или содержащие очень конкретные требования. Модель также лучше разбирает трудные для понимания опечатки.

По словам Google, улучшенное следование инструкциям и более точный выбор инструментов помогают Hydrogen отвечать на каждую часть запроса. Благодаря продвинутым рассуждениям улучшается и механизм fan-out: он разбивает один промт пользователя на несколько поисковых запросов. Так люди могут находить сайты, которые иначе могли бы пропустить.

```figure
src: fig_0.jpg
source: "Источник: [techcrunch.com](https://techcrunch.com/2026/11/12/googles-latest-search-upgrade-promises-better-answers-to-your-most-complicated-questions/)"
```

```figure
src: fig_1.jpg
source: "Источник: [techcrunch.com](https://techcrunch.com/2026/11/12/googles-latest-search-upgrade-promises-better-answers-to-your-most-complicated-questions/)"
```

В режиме ИИ Google обещает чаще показывать изображения, структурированные ответы, таблицы сравнения и специально подобранные инструменты. Hydrogen также должен давать более точные ответы на всех языках, которые поддерживает режим ИИ.

## Применение вне поиска

Hydrogen может самостоятельно выполнять повседневные задачи — например, писать код, запускать тесты и проверять изменения в коде. Другой вариант — использовать её вместе с Carbon и Argon в рабочих процессах, где несколько моделей выполняют разные этапы.

В задачах из нескольких этапов, таких как глубокое исследование, анализ данных и навигация по большим кодовым базам, Hydrogen заняла пятое место в бенчмарках Agent Arena.

Помимо Поиска Google, модель будет доступна во всех тарифах Google AI Studio, через Gemini API и в приложении Gemini. Она также появится у платных подписчиков ИИ Pro и Ultra в платформе разработки Google Antigravity. Google сообщает, что обновление Поиска уже распространяется на пользователей по всему миру.

По оценке Dataist, Google использует Hydrogen, чтобы ускорить сложный поиск и чаще превращать ответы в наглядные материалы. При этом опубликованные показатели относятся к заявлениям компании и результатам конкретных бенчмарков: они не показывают, насколько хорошо модель справляется со всеми запросами в реальном использовании.
