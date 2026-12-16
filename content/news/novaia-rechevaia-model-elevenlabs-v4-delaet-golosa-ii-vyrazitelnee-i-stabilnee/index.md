---
lang: ru
title: Новая речевая модель ElevenLabs v4 делает голоса ИИ выразительнее и стабильнее
teaser: 'ElevenLabs выпустила модель синтеза речи Eleven v4: она точнее выполняет указания по подаче и сохраняет звучание голосов на протяжении длинных записей. Модель поддерживает более 90 языков, клонирует голоса и обрабатывает до 10 000 символов за запрос. Для голосовых ИИ-агентов компания также представила Eleven v4 Turbo: версия начинает говорить примерно через 150 миллисекунд, что, по данным ElevenLabs, быстрее конкурирующих моделей.'
published_at: '2026-09-29T15:14:37.421393+00:00'
listed_at: '2026-09-29T15:14:51.531056+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/elevenlabs-new-v4-speech-model-makes-ai-voices-more-expressive-and-consistent/
has_cover: true
cover_ref: 3973698622235396571
translation: /news/elevenlabs-releases-v4-and-turbo-for-expressive-faster-speech/
related:
- /news/reco-privlekla-55-mln-na-fone-naplyva-startapov-zashchishchaiushchikh-ii-agentov/
- /news/microsoft-research-predstavila-quine-ii-sistemu-dlia-izucheniia-slozhnykh-protse/
- /news/marissa-maier-delaet-stavku-na-to-chto-fotoplenka-rasskazhet-o-vashei-zhizni-bol/
- /news/google-ai-overviews-podskazal-zhenshchine-okhotitsia-na-milykh-melkikh-ptits-vne/
- /news/khvatit-stydit-liudei-za-ispolzovanie-ii-pora-obediniatsia-chtoby-ne-dat-ii-sdel/
- /news/timnit-gebru-schitaet-chto-ekzistentsialnoi-ugrozy-ot-ii-net/
- /news/gpt-6-1-astra-slishkom-sklonna-k-obmanu-chtoby-vypuskat-ee-openai-poshla-na-samy/
- /news/dannye-pokazyvaiut-ii-unichtozhil-rabochie-mesta-v-kreativnykh-otrasliakh/
- /news/openai-snova-otkryla-tarif-pro-za-200-no-vdvoe-sokratila-kredity-api-i-podtalkiv/
- /news/ii-bum-zakhvatil-klimaticheskuiu-nedeliu-i-rady-etomu-ne-vse/
- /news/manus-2-0-pozvoliaet-redaktirovat-video-zapuskat-mnogopolzovatelskie-igry-i-udal/
- /news/dario-amodei-iz-anthropic-stal-geroem-parodii-v-saturday-night-live/
- /news/google-zakryvaet-gems-v-gemini-i-perevodit-pomoshchnikov-v-format-navykov/
- /news/v-prospekte-anthropic-ubytki-rost-i-preduprezhdenie-ii-kompanii-mozhet-pogubit-c/
- /news/meta-zapuskaet-korporativnuiu-ii-platformu-i-naznachaet-glavu-mongodb-rukovodit/
- /news/strakhovyi-startap-outmarket-privlek-345-mln-vsego-cherez-neskolko-mesiatsev-pos/
- /news/openai-izvinilas-za-vzlom-sistem-medicare-i-drugikh-gosvedomstv-avstralii-i-obes/
- /news/dipfeik-golosa-obmanul-ee-dedushku-i-osnovatelnitsa-brosilas-deistvovat/
- /news/peak-xv-uvelichila-posevnye-investitsii-cherez-surge-do-5-mln-i-predstavila-nabo/
- /news/openai-otkazalas-vypuskat-novuiu-model-posle-problem-s-bezopasnostiu-na-vnutrenn/
---

Eleven v4 надёжнее предыдущей версии воспроизводит смех, шёпот и звуки вроде хлопка двери. Архитектура модели также легла в основу Turbo — варианта для голосовых ИИ-агентов, которым важно отвечать в реальном времени. Выпущенная чуть больше года назад Eleven v3 уже поддерживала аудиометки, но следовала им менее точно.

## Более последовательное звучание

По словам ElevenLabs, новая архитектура анализирует тон, темп и контекст сценария. Пользователь может задавать подачу с помощью тегов или обычных фраз, а произношение имён и технических терминов — уточнять фонетической записью. Компания утверждает, что управление произношением стало надёжнее. Рассказчики и персонажи должны сохранять единое звучание на протяжении всей записи, даже если пользователь несколько раз перегенерирует отдельные реплики.

```figure
src: fig_0.jpg
caption: "Теги в сценарии позволяют пользователям задавать эмоции, паузы и звуковые эффекты для каждой реплики"
source: "Источник: [the-decoder.com](https://the-decoder.com/elevenlabs-new-v4-speech-model-makes-ai-voices-more-expressive-and-consistent/)"
```

Eleven v4 обрабатывает до 10 000 символов за запрос — это примерно десять минут аудио. Длинные произведения, например аудиокниги, создаются из нескольких частей; при переходе между ними должны сохраняться темп и манера речи. В диалогах говорящие на базе ИИ учитывают контекст всей сцены, а не произносят каждую реплику отдельно от остальных.

Модель поддерживает более 90 языков — в Eleven v3 их было около 70. Клонированные голоса должны говорить на других языках с естественным для них акцентом и не возвращаться со временем к исходному. В Eleven v4 снова доступны профессиональные клоны голоса, которых не было в v3. Для функции Instant Voice Clone достаточно десяти секунд аудио.

## Turbo ускоряет выразительные голоса

ElevenLabs также выпускает ускоренную версию v4 для работы в реальном времени — например, в звонках клиентской поддержки или в диалогах с игровыми персонажами. По словам компании, раньше разработчикам голосовых ИИ-агентов приходилось выбирать между скоростью и выразительностью; v4 Turbo должна обеспечить и то и другое.

В тестах ElevenLabs Turbo начинает выдавать слышимую речь через 150 миллисекунд. Для сравнения, Cartesia Sonic 3.6 требуется 262 миллисекунды, а GPT-4o mini TTS от OpenAI — 814 миллисекунд. ElevenLabs оптимизировала Turbo совместно со своей платформой ElevenAgents.

```figure
src: fig_1.jpg
caption: "По результатам тестов ElevenLabs, Eleven v4 Turbo начинает генерировать речь гораздо быстрее протестированных конкурирующих моделей"
source: "Источник: [the-decoder.com](https://the-decoder.com/elevenlabs-new-v4-speech-model-makes-ai-voices-more-expressive-and-consistent/)"
```

В рейтинге Provider Voice Arena от Artificial Analysis Eleven v4 опережает Cartesia Sonic 3.6 и Gemini 3.8 Flash TTS от Google. В бенчмарке произношения модель набрала 91,7%, тогда как результат v3 составлял 85,6%. В слепых тестах ElevenLabs примерно три четверти слушателей предпочли v4 моделям Cartesia, Inworld и Google.

```figure
src: fig_2.jpg
caption: "В слепых тестах компании слушатели оценили Eleven v4 как более выразительную в 65–81% сравнений — в зависимости от конкурента"
source: "Источник: [the-decoder.com](https://the-decoder.com/elevenlabs-new-v4-speech-model-makes-ai-voices-more-expressive-and-consistent/)"
```

Более качественное клонирование делает v4 пригодной для дубляжа: ElevenLabs предлагает использовать голос актёра на всех поддерживаемых языках. Компания лицензирует голоса у их владельцев. Актёры озвучивания могут разместить в библиотеке ElevenLabs обученный клон своего голоса и получать деньги, когда его используют платящие клиенты. Через отдельную площадку ElevenLabs уже предлагает, например, голоса знаменитостей, в том числе Майкла Кейна.

## Временное снижение цен

Стандартная цена API составляет 80 долларов за миллион символов для v4 и 40 долларов для Turbo. До 12 октября тарифы снижены до 22 и 11 долларов соответственно. По данным ElevenLabs, подписчики тарифа Creator за 22 доллара в месяц и выше могут две недели пользоваться v4 в ElevenCreative без доплаты. Лимит использования равен двойному объёму месячных кредитов. По данным Artificial Analysis, Sonic 3.6 стоит 49 долларов за миллион символов, а Gemini 3.8 Flash TTS — 16,49 доллара.

Обе модели уже доступны в ElevenAgents и ElevenCreative, а также через API. Согласно документации ElevenLabs, по умолчанию данные клиентов хранятся в США. Корпоративные клиенты могут выбрать изолированное хранение в ЕС, Индии или Сингапуре, однако часть обработки данных может проходить за пределами выбранного региона. В ЕС клиенты могут оставить обработку API внутри региона, включив режим без хранения данных.

В середине сентября ElevenLabs также выпустила модель Music 2.5 для создания более насыщенных песен с естественным звучанием.

```video outside
embed: "https://www.youtube-nocookie.com/embed/th_tXR2QQ6U"
title: видео
source: "Источник: [the-decoder.com](https://the-decoder.com/elevenlabs-new-v4-speech-model-makes-ai-voices-more-expressive-and-consistent/)"
```
