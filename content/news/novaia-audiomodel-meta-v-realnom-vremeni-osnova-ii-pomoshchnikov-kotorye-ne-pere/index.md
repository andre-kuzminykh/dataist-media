---
lang: ru
title: Новая аудиомодель Meta в реальном времени — основа ИИ-помощников, которые не перестают слушать
teaser: Meta выпустила Muse Voice Transcribe — модель для распознавания речи в реальном времени. Она расшифровывает разговор, определяет границы предложений и различает до 20 говорящих без отдельных систем. Модель обрабатывает звук фрагментами по 80 миллисекунд и сама выбирает задержку для каждого слова. Она поддерживает более 70 языков, уже работает в Meta ИИ и доступна через Meta Model API. Стоимость составляет $0,18 в час — ниже, чем у OpenAI и ElevenLabs.
published_at: '2026-09-06T13:07:55.390659+00:00'
listed_at: '2026-09-06T13:08:31.557298+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/metas-new-real-time-audio-model-is-the-foundation-for-ai-assistants-that-never-stop-listening/
has_cover: true
cover_ref: 3014841271162689065
translation: /news/meta-prices-real-time-transcription-at-3-per-1-000-minutes/
robots: max-image-preview:large
topics:
- efficiency
- multimodal
related:
- /news/chat-boty-sozdali-ekho-kameru-dlia-odnogo-psikhiatriia-reshaet-sushchestvuet-li/
- /news/ia-otets-troikh-detei-izuchaiushchii-vliianie-ii-chto-roditeliam-nuzhno-znat/
- /news/moi-nedolgii-letnii-roman-s-siri-s-ii/
- /news/weathernext-3-ot-google-otkazalas-ot-fizicheskikh-simuliatsii-i-uchitsia-prognoz/
- /news/milliardery-vlivaiut-dengi-v-reklamu-o-tom-chto-data-tsentry-dlia-ii-polezny/
- /news/pochemu-kitai-strashilka-s-kotoroi-poklonniki-data-tsentrov-nikak-ne-rasstanutsi/
- /news/google-dobavila-v-prilozhenie-gemini-generatsiiu-muzyki-s-ii-na-novoi-modeli-lyr/
- /news/udalenie-ogranichenii-s-otkrytykh-ii-modelei-stalo-uslugoi-pod-kliuch/
- /news/the-seattle-times-i-newsday-stali-poslednimi-smi-podavshimi-v-sud-na-openai-i-mi/
- /news/otkliuchit-algoritmy-nedostatochno-tekhnogigantam-nuzhna-obiazannost-zabotitsia/
- /news/trevozhnaia-reklama-s-ii-zapolonila-sotsseti-pered-vyborami-v-viktorii-no-kto-za/
- /news/genesys-vykhodit-za-predely-kontakt-tsentra-chtoby-koordinirovat-agentnyi-ii/
- /news/artificial-analysis-pererabotala-intelligence-index-posle-skepsisa-k-otsenke-gpt/
- /news/openai-podtverzhdaet-intsident-s-viki-i-rabotaet-nad-sistemoi-bolee-polnogo-rask/
- /news/kogda-ii-obediniaetsia-s-kvantovymi-vychisleniiami/
- /news/kiberbezopasnost-v-2026-m-god-kogda-ii-stal-polem-boia-chto-dalshe/
- /news/anthropic-udeshevila-vychisleniia-dlia-ii-agentov-pered-vypuskom-fable-5-1/
- /news/turistov-spasli-posle-provalnogo-pokhoda-splanirovannogo-s-pomoshchiu-google-gem/
- /news/openai-vypustila-gpt-6-astra-posle-kureznogo-falstarta/
- /news/kak-siemens-vnedriaet-generativnyi-ii-na-proizvodstve/
---

## Что умеет Muse Voice Transcribe

Подразделение Meta Superintelligence Labs выпустило свою первую модель восприятия аудио в реальном времени. Она расшифровывает речь, различает говорящих и определяет границы предложений во время живого разговора.

Модель семейства Spark делит входящий звук на фрагменты по 80 миллисекунд. После каждого фрагмента она решает, продолжить ли прослушивание или вывести следующее слово в текст. Так модель определяет, сколько контекста собрать перед фиксацией расшифровки.

Чем дольше ожидание, тем выше точность, но тем больше задержка. По данным Meta, Muse Voice Transcribe меняет время ожидания для каждого слова в зависимости от его сложности: простые слова появляются быстрее, а сложные получают больше времени на обработку. Meta обучала это поведение с помощью обучения с подкреплением, одновременно поощряя низкую долю ошибок и короткую задержку.

```figure
src: fig_0.jpg
caption: "Адаптивная задержка смещает компромисс между скоростью и точностью, поскольку модель решает для каждого слова, как долго продолжать слушать"
source: "Источник: [the-decoder.com](https://the-decoder.com/metas-new-real-time-audio-model-is-the-foundation-for-ai-assistants-that-never-stop-listening/)"
```

## Разделение говорящих и границы предложений

Остальные функции Meta встроила в ту же модель, отказавшись от отдельных систем. При смене говорящего модель отмечает это в текущем тексте и присваивает каждому фрагменту идентификатор от A до Z. Границы предложений она обозначает там, где начинается и заканчивается каждая реплика. Оба навыка обучались одновременно с распознаванием речи.

Модель способна одновременно различать более 20 говорящих и обрабатывать записи длительностью свыше часа без последующей обработки. В демонстрации с восемью людьми в одной комнате система в реальном времени распределяла слова между отдельными участниками, сообщает Meta.

Meta утверждает, что обучила Muse Voice Transcribe более чем на 70 языках, а 25 из них проверила подробно. Модель также обрабатывает переключение языков, когда говорящий переходит с одного языка на другой в середине предложения. Подсказки о языке, ключевых словах и контексте могут дополнительно повысить точность, особенно при распознавании имён собственных вроде «Meta», «Muse» или «Menlo Park».

```figure
src: fig_1.jpg
caption: В тестировании Artificial Analysis от 1 сентября 2026 года Muse Voice Transcribe выдаёт наиболее точную окончательную расшифровку после обнаружения окончания речи
source: "Источник: [the-decoder.com](https://the-decoder.com/metas-new-real-time-audio-model-is-the-foundation-for-ai-assistants-that-never-stop-listening/)"
```

## Сравнение с другими моделями

Artificial Analysis подтвердил заявления Meta в независимой проверке. На английском языке Muse Voice Transcribe показала долю ошибок в словах 3,1% и задержку 0,16 секунды после окончания реплики. Результаты других систем:

```cards
- **ElevenLabs Scribe v2 Realtime** — 3,6% ошибок и 0,14 секунды задержки.
- **AssemblyAI Universal-3.5 Pro Realtime** — 4,0% ошибок.
- **Cartesia Ink-2** — 3,4% или 4,0% ошибок в зависимости от того, определяет ли модель конец реплики самостоятельно или использует внешнюю систему.
```

Конкуренция в этой области остаётся высокой. В мае OpenAI выпустила GPT-Realtime-Whisper для той же задачи, а в июле снизила цены на модели транскрибации.

Meta связывает выпуск модели с видением генерального директора Марка Цукерберга, который говорит о «персональном сверхинтеллекте». В постановочной демонстрации сотрудники Meta заявили, что надёжное распознавание речи станет основой для персональных ИИ-агентов, способных слушать реальные разговоры через очки с ИИ. В Германии недавно обсуждали запрет на очки Meta с камерами, однако Федеральное сетевое агентство Германии решило не продолжать разбирательство.

## Доступность

Muse Voice Transcribe уже используется для голосового ввода в Meta ИИ и Muse Code, а также доступна через Meta Model API. Попробовать её можно, удерживая клавишу `Fn` в любом приложении.

Meta установила цену ниже, чем у конкурентов:

```facts cols=2
$0,18 | час работы
$3 | 1 000 минут аудио
$4 | Cartesia Ink-2
$6,50 | ElevenLabs Scribe v2 Realtime и Deepgram Flux
```

```cards
- **Meta Muse Voice Transcribe** — $0,18 в час, или $3 за 1 000 минут аудио.
- **Cartesia Ink-2** — $4 за 1 000 минут.
- **ElevenLabs Scribe v2 Realtime** и **Deepgram Flux** — по $6,50 за 1 000 минут.
```

Это продолжение стратегии, которую Meta применяла с Muse Spark 1.1 и Muse Spark 1.2: компания конкурирует ценой, а не максимальными показателями качества. Meta не раскрыла количество параметров модели, объём обучающих данных и источники аудиоданных, а её веса выпускать не стала.

Летом 2025 года Meta реорганизовала ИИ-подразделение и объединила его под брендом Superintelligence Labs. Компания наняла ведущих исследователей из OpenAI, Google DeepMind и Apple, предлагая им пакеты вознаграждений до $300 млн на четыре года. Однако остались не все: некоторые специалисты вернулись в OpenAI всего через несколько недель.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/09/meta-muse-voice-transcribe.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/metas-new-real-time-audio-model-is-the-foundation-for-ai-assistants-that-never-stop-listening/)"
```
