---
lang: ru
title: Новый ИИ определяет по скану мозга, о чём вы думаете
teaser: Исследователи создали ИИ, который по снимкам мозга определяет, на что смотрел человек, и восстанавливает изображение с заметным сходством с оригиналом. Пока для этого нужны дорогие аппараты фМРТ и точные сканы, но сама технология вызывает вопросы о приватности мыслей. Она может помочь людям с параличом, которым трудно общаться, однако в будущем похожие методы теоретически можно будет применить к носимым ЭЭГ-устройствам и извлекать данные о мозговой активности без согласия человека.
published_at: '2026-10-07T17:13:44.250143+00:00'
listed_at: '2026-10-07T17:13:58.000889+00:00'
category: ai
score: 0.8
source: https://futurism.com/health-medicine/new-ai-thinking-about-brain-scan
has_cover: true
cover_ref: 2988589983195363641
translation: /news/a-brain-scan-ai-reconstructs-images-but-access-is-the-bigger-question/
related:
- /news/meta-vnedriaet-ii-instrumenty-dlia-poiska-reklamy-skrytno-vedushchei-k-materiala/
- /news/openai-zapustila-decisions-api-on-svodit-slozhnuiu-otsenku-k-otvetu-da-net-ili-v/
- /news/muzhchina-priznalsia-chto-emu-stalo-stydno-kogda-ii-agent-vylozhil-v-rabochii-sl/
- /news/agent-lightning-v1-0-legkii-freimvork-dlia-agentnogo-obucheniia-s-podkrepleniem/
- /news/pentagon-rasschityvaet-uskorit-zakupki-ii-dlia-tsepochki-porazheniia-s-pomoshchi/
- /news/otstavnoi-polkovnik-vvs-preduprezhdaet-zhizn-riadom-s-data-tsentrami-opasna-vas/
- /news/novyi-sait-google-raspoznaet-sozdannye-ii-izobrazheniia-video-i-audio-s-pomoshch/
- /news/avstraliia-stroit-vse-bolshe-zhilia-no-ne-tormozit-li-bum-data-tsentrov-stroiku/
- /news/tetcherizm-cherez-walkman-kulturologicheskie-issledovaniia-stiuarta-kholla-v-bri/
- /news/mcdonalds-obvinili-v-narushenii-antimonopolnykh-zakonov-iz-za-ii-instrumenta-dli/
- /news/openai-khochet-poruchit-svoemu-novomu-agentu-vsiu-vashu-zhizn-moi-priznalsia-mne/
- /news/proverka-vyiavila-chatgpt-for-teens-ot-openai-nebezopasnaia-nerazberikha/
- /news/vasha-sleduiushchaia-liubimaia-kniga-mozhet-poluchit-znak-organicheskaia/
- /news/dostatochno-li-regulirovaniia-chtoby-ii-ne-unichtozhil-chelovechestvo/
- /news/teper-claude-mozhno-otkryt-priamo-v-google-docs-sheets-i-slides-i-naoborot-faily/
- /news/sem-altman-milliarder-prosit-ne-boiatsia-ii-riski-dostaiutsia-nam-dengi-emu/
- /news/glavnoe-prepiatstvie-dlia-ii-agentov-saity-kotorye-ne-puskaiut-ikh-vnutr/
- /news/byvshie-inzhenery-ramp-privlekli-20-mln-na-platformu-melius-posle-otkaza-ot-perv/
- /news/qualcomm-protiv-arm-prodolzhenie-istorii-spor-ne-tolko-o-litsenziiakh/
- /news/avstraliiskii-reguliator-po-zashchite-dannykh-nachal-rassledovanie-kompanii-iz-k/
---

## Как работает декодер

«Результаты кажутся очень впечатляющими», — рассказал MIT Technology Review нейробиолог Томми Спраг из Калифорнийского университета в Санта-Барбаре. По его словам, если информацию о мыслях можно будет незаметно извлекать, научная фантастика последних 150 лет однажды может стать реальностью — и это вызывает беспокойство.

Это не первое исследование, в котором изображения восстанавливают по снимкам мозга. Но, по словам Михала Ирани из Института науки Вейцмана, чья команда создала новый инструмент, их метод позволяет точнее передать то, что человек представлял.

Работу недавно представили на двух конференциях. Исследователи обучили модель ИИ на открытом наборе снимков мозга восьми участников: им показывали тысячи изображений. Команда выбрала сканы с более высоким разрешением, чем в прежних исследованиях: они позволяли различать участки мозга размером до одного кубического миллиметра нейронов.

Получившийся «декодер мозга» состоял из двух частей: одна предсказывала структуру изображения, другая — его содержание. Вместе они помогали модели генерации изображений на основе диффузии воссоздать то, что видел человек.

## Как расширили набор данных

Для улучшения модели нужны дополнительные данные, но подходящих снимков мозга было мало. Исследователи решили обучить другую модель, работающую в обратном направлении: она предсказывала мозговую активность по изображению, на которое смотрит человек.

Эта модель-кодировщик создавала множество предполагаемых снимков мозга для каждого изображения. Затем декодер использовал синтетический снимок, чтобы восстановить картинку. Исследователи повторяли этот процесс, пока результат всё больше не начинал походить на оригинал. Благодаря этому модель можно было обучать на изображениях, которые участникам не показывали во время сканирования мозга.

Метод работает не всегда. Ирани рассказал журналу, что однажды инструмент восстановил собаку в ванне как козу в ванне.

## Потенциальная польза и риски

Технология может помочь людям с параличом, которые не могут общаться обычным способом. Пока для неё нужны высокоточные снимки мозга, сделанные на крупных и дорогих аппаратах фМРТ.

Если применить те же методы к носимому ЭЭГ-устройству, это стало бы «переломным моментом», считает Марчелло Иенка — нейробиолог и философ из Мюнхенского технического университета. Такие устройства можно настроить под мозговую активность конкретного человека, поэтому компания теоретически могла бы извлекать данные без его согласия.

Иенка подчеркнул, что считает исследование добросовестным, но, по его мнению, эту технологию также очевидно можно приспособить для коммерческого использования, проблемного с этической и общественной точки зрения.
