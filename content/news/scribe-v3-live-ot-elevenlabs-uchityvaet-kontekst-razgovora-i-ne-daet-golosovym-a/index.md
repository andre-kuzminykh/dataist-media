---
lang: ru
title: Scribe v3 Live от ElevenLabs учитывает контекст разговора и не даёт голосовым агентам перебивать собеседника на полуслове
teaser: 'ElevenLabs представила Scribe v3 и Scribe v3 Live — модели распознавания речи для записанных файлов и работы в реальном времени. Они рассчитаны на сложную звуковую среду: например, разговоры с перекрывающимися репликами и фоновым шумом. По данным Artificial Analysis, Scribe v3 входит в число самых точных моделей транскрибации, но уступает конкурентам по скорости и цене. Scribe v3 Live анализирует ход разговора, чтобы голосовые агенты не перебивали собеседника во время короткой паузы. Обе модели доступны через ElevenAPI и ElevenAgents.'
published_at: '2026-11-12T15:18:12.511751+00:00'
listed_at: '2026-11-12T15:18:25.250394+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/elevenlabs-scribe-v3-live-uses-conversational-context-to-stop-voice-agents-from-cutting-off-callers-mid-sentence/
has_cover: true
cover_ref: 36628953572131464
translation: /news/elevenlabs-releases-speech-models-for-files-and-voice-agents/
related:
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
- /news/raskhody-kompanii-ssha-na-ii-v-oktiabre-dostigli-novogo-maksimuma-no-rost-zamedl/
- /news/nosimye-ustroistva-pomogut-otsenivat-serdechno-sosudistye-pochechnye-i-metabolic/
- /news/anthropic-ii-sokrashchaet-preimushchestvo-nvidia-v-cuda-perekhod-na-chipy-amd-za/
- /news/deepl-khochet-chtoby-sinkhronnyi-perevod-nakonets-peredaval-sarkazm-i-smeny-nast/
- /news/startap-khochet-borotsia-s-biologicheskim-oruzhiem-na-osnove-ii-s-pomoshchiu-ii/
- /news/stavka-openai-na-korporativnye-prodazhi-dovela-kvartalnuiu-vyruchku-do-10-mlrd-n/
- /news/novyi-ii-agent-databricks-govorit-gendirektoru-ali-godsi-vsiu-pravdu-bez-prikras/
---

## Точность и скорость

Scribe v3 предназначена для заранее записанного аудио, а Scribe v3 Live — для приложений с низкой задержкой, работающих в реальном времени. ElevenLabs заявляет, что новая Scribe v3 примерно на 25% реже ошибается в словах, чем предыдущая версия, и поддерживает 102 языка. Компания также отмечает значительное улучшение точности для немецкого языка. Распознавание того, кто и когда говорит, стало надёжнее в больших группах, а Scribe v3 Live впервые позволяет применять эту функцию в реальном времени.

По результатам независимого бенчмарка Artificial Analysis, Scribe v3 точнее моделей Microsoft, Mistral, xAI, Google и OpenAI. Впереди неё оказалась только предварительная версия модели Alibaba.

```figure
src: fig_0.jpg
caption: "Scribe v3 — самая точная модель в тесте Artificial Analysis, но несколько уступает в скорости. Её эталонная цена — 3,33 доллара за 1 000 минут (не показана)"
source: "Источник: [the-decoder.com](https://the-decoder.com/elevenlabs-scribe-v3-live-uses-conversational-context-to-stop-voice-agents-from-cutting-off-callers-mid-sentence/)"
```

Для тех, кому нужно быстро и недорого обрабатывать большие объёмы аудио, результаты менее привлекательны: по скорости и стоимости ElevenLabs находится примерно в середине рейтинга. Модели Microsoft и xAI работают во много раз быстрее, ошибаются лишь немного чаще и обходятся примерно вдвое дешевле.

Бенчмарк учитывает только ошибки в словах при обработке записей. Он не оценивает распознавание говорящих, работу с редкими языками и поведение Scribe v3 Live в реальном времени — преимущества, на которые указывает ElevenLabs.

## Как Scribe v3 Live избегает перебиваний

Голосовые агенты часто ориентируются на фиксированные таймеры пауз. Из-за этого они могут начать говорить, пока собеседник ещё не закончил: например, когда тот ненадолго замолчал, чтобы подумать, или медленно диктует последовательность цифр. Scribe v3 Live сопоставляет аудиосигнал с контекстом разговора и определяет, действительно ли человек закончил фразу.

Разработчики могут заранее загрузить в модели тысячи специализированных терминов — например, названия брендов или лекарств, — чтобы снизить вероятность ошибок в профессиональной лексике. Правила оформления чисел и дат задаются обычным языком, а многоязычный режим обрабатывает смену языка посреди фразы. Корпоративным клиентам доступны изолированные серверы в ЕС и режим без хранения данных: он должен удалять данные сразу после каждого запроса.

## Новые партнёрства ElevenLabs

Параллельно с выпуском моделей ElevenLabs расширяет корпоративное направление. В рамках расширенного партнёрства с Nvidia компания внедряет в ElevenAgents открытую языковую модель Nemotron 3.5 Super VL, получает дополнительные вычислительные мощности на оборудовании Nvidia и разрабатывает локальное голосовое управление для роботов. Кроме того, ElevenLabs запустила телефонного агента для системы общественного здравоохранения Польши.

Компания также объявила о сотрудничестве с консалтинговой фирмой McKinsey, расширении партнёрской программы для системных интеграторов и запуске собственного маркетплейса. В нём готовых голосовых агентов предлагают такие компании, как Salesforce, IBM и Zendesk.

По оценке Dataist, Scribe v3 Live нацелен на конкретную проблему голосовых агентов — преждевременное завершение реплики пользователя. Но опубликованный бенчмарк не проверяет работу модели в реальном времени, поэтому её точность в этой ситуации нельзя сопоставить с конкурентами по приведённым данным. Для обработки больших объёмов записей компромисс между скоростью, стоимостью и точностью также остаётся существенным.
