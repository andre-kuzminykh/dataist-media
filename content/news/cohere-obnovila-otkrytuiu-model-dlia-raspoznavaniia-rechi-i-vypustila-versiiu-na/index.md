---
lang: ru
title: Cohere обновила открытую модель для распознавания речи и выпустила версию Nano
teaser: 'Канадская Cohere представила Transcribe 2 — обновлённую открытую модель для распознавания речи с меньшей долей ошибок, чем у предыдущей версии. Модель сохранила 2 млрд параметров, получила временные метки для отдельных слов и автоматическое определение языка. Вместе с ней компания выпустила Transcribe 2 Nano: у этой версии 450 млн параметров, и она может работать на потребительских устройствах. Cohere также утверждает, что Transcribe 2 занимает первое место среди открытых моделей в рейтинге OpenASR на Hugging Face и превосходит некоторые закрытые решения, включая ElevenLabs Scribe v3.'
published_at: '2026-12-07T17:16:14.309420+00:00'
listed_at: '2026-12-07T17:16:26.835263+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/12/07/cohere-updates-its-open-source-transcription-model-launches-a-nano-version/
recent_note: Кстати, [ElevenLabs представила Scribe v3 Live](https://dataist.ai/news/scribe-v3-live-ot-elevenlabs-uchityvaet-kontekst-razgovora-i-ne-daet-golosovym-a/), модель распознавания речи для работы в реальном времени. Открытые решения уже сравнивают с закрытыми — похоже, у диктовки скоро будет больше вариантов.
has_cover: true
cover_ref: 1666058631060356919
translation: /news/cohere-updates-speech-recognition-model-and-releases-nano/
related:
- /news/chto-umeet-far-1-ot-amazon/
- /news/glava-anthropic-amodei-investor-ugrozhal-po-mafioznomu-dobivaias-otmeny-zakona-o/
- /news/vzlety-i-padeniia-robotizirovannykh-zvukov/
- /news/investoram-nvidia-stoit-gotovitsia-k-novym-plokhim-novostiam/
- /news/zastroishchik-burdzh-khalify-delaet-stavku-na-ii-agentov-i-grozit-laboratoriiam/
- /news/bitkoin-effektno-rukhnul-na-fone-opasenii-chto-ii-vzlamyvaet-ego-kriptografiiu/
- /news/tesla-i-spacex-otkazalis-ot-sliianiia-iz-za-raznoglasii-po-otsenke-kompanii/
- /news/glavnyi-nauchnyi-sotrudnik-openai-nam-nuzhno-opredelit-predel/
- /news/glava-g42-pen-siao-mirovye-pravila-dlia-ii-poiaviatsia-slishkom-pozdno-chtoby-pr/
- /news/razvedka-ssha-khochet-ogranichit-issledovaniia-ii-kotorye-odnazhdy-mogut-pomoch/
- /news/retsenziia-na-magnifica-humanitas-papy-lva-xiv-srochnoe-poslanie-ob-ii-kotoroe-d/
- /news/otchet-muzykalnoi-industrii-krupnye-strimingi-ne-pomechaiut-muzyku-sozdannuiu-ii/
- /news/startap-anything-zakryvaet-ii-konstruktor-prilozhenii-spustia-god-posle-otsenki/
- /news/upor-na-to-chto-ii-zagriazniaet-chelovecheskoe-soznanie-psikhologicheski/
- /news/menedzher-goroda-poprosil-chatgpt-pereformulirovat-otvet-tak-chtoby-ne-zvuchalo/
- /news/pochemu-ne-stoit-slepo-verit-prognozam-ii-iz-kremnievoi-doliny/
- /news/kitai-obiavil-voinu-ii-shlaku-i-udalil-mikrodramy-za-tselyi-god/
- /news/multimodalnye-agenty-uchatsia-uluchshat-sebia-razrabotchikam-vazhnee-vkladyvatsi/
- /news/iz-za-nekhvatki-novostei-polzovateli-claude-chashche-prosili-podskazat-za-kogo-g/
- /news/kitaiskii-biznesmen-ii-zamenit-bolee-40-vsekh-rabochikh-mest/
---

## Что изменилось в Transcribe 2

Первую модель распознавания речи Cohere выпустила в марте с поддержкой 14 языков. В июле компания добавила версию для арабского языка.

Transcribe 2 по-прежнему содержит 2 млрд параметров, но, по заявлению Cohere, ошибается реже предшественницы. Модель умеет автоматически определять язык и добавлять временные метки к каждому слову. Также доступны два варианта обработки: дословный и очищенный. Последний может подойти для приложений диктовки Superwhisper, Handy и TypeWhisper, которые позволяют пользователям запускать собственные модели.

На рейтинге OpenASR от Hugging Face Cohere называет Transcribe 2 самой высокоранжированной открытой моделью. Компания также заявляет, что она превосходит закрытые модели, в том числе ElevenLabs Scribe v3.

```figure
src: fig_0.jpg
source: "Источник: [techcrunch.com](https://techcrunch.com/2026/12/07/cohere-updates-its-open-source-transcription-model-launches-a-nano-version/)"
```

По словам Cohere, модель обучена распознавать речь на фоне шума, на большом расстоянии от микрофона и при эхо.

## Компактная версия и другие модели

Transcribe 2 Nano содержит 450 млн параметров и может запускаться на потребительских устройствах. Cohere не приводит в исходном сообщении дополнительных характеристик этой версии.

Открытые модели распознавания речи можно применять для диктовки, голосовых заметок и создания записей встреч. В октябре Nvidia выпустила Nemotron Transcribe 3.5 с поддержкой 40 языков. В ноябре Google добавила модели серии Gemma для устройств в приложение ИИ Edge Gallery. Стартапы, например Underdog, также выпускают открытые модели преобразования текста в речь.

Чем ближе открытые модели распознавания речи становятся к закрытым аналогам по возможностям, тем больше у разработчиков вариантов для добавления распознавания речи в приложения. Одновременно они получают больше контроля над затратами, производительностью и обработкой аудиоданных пользователей.

По оценке Dataist, выпуск Nano расширяет выбор моделей, которые можно запускать на пользовательских устройствах, а Transcribe 2 добавляет функции для диктовки и распознавания речи в сложных условиях. Однако сведения о лидерстве и сравнении с закрытыми моделями основаны на заявлениях Cohere.
