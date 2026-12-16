---
lang: ru
title: Первая ИИ-модель Elorian рассуждает с помощью изображений, а не только об изображениях
teaser: 'Стартап Elorian из Пало-Альто выпустил свою первую модель — Glimpse. Компания привлекла $55 млн на посевном раунде при оценке в $300 млн ещё до запуска продукта. Glimpse доступна в исследовательской версии через API, а доступ к чату пока открывают по списку ожидания. Модель не просто анализирует изображение один раз и описывает его словами: во время рассуждения она может приближать отдельные участки, выбирать кадры из видео и запускать код для измерений и сравнений. По данным Elorian, Glimpse превосходит GPT-6 Astra в анализе научных графиков и создании коротких описаний видео.'
published_at: '2026-10-16T16:11:33.735595+00:00'
listed_at: '2026-10-16T16:11:46.587129+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/10/16/elorians-first-ai-model-wants-to-reason-with-images-not-just-about-them/
has_cover: true
cover_ref: 5570195892382974401
translation: /news/elorians-glimpse-model-revisits-images-as-it-reasons/
related:
- /news/openai-dast-issledovatelskim-laboratoriiam-do-30-besplatnykh-mest-v-rosalind-aca/
- /news/mark-uolberg-o-tom-kak-pravilno-primeniat-ii-v-kino-i-pochemu-on-ne-protiv-tsifr/
- /news/mozhet-chat-botam-ne-stoit-govorit-ia-i-mne/
- /news/gemini-4-argon-blizhe-k-peredovym-modeliam-ii-chem-liubaia-model-google-za-posle/
- /news/interpretiruemost-ii-blizka-k-proryvu-novoe-esse-razdelilo-issledovatelei/
- /news/glava-replit-budushchee-raboty-samoupravliaemaia-kompaniia/
- /news/reflection-khochet-potesnit-kitaiskie-otkrytye-modeli-ne-desheviznoi-tokenov-a-i/
- /news/eksperty-po-ii-uzhe-gotoviatsia-k-kontsu-sveta-esli-ii-vyvedet-iz-stroia-vsiu-fi/
- /news/tokenizers-v1-izmerili-skorost-kodirovaniia-dekodirovaniia-i-masshtabirovaniia/
- /news/ii-devushki-voruiut-shutki-u-komikov-chtoby-nabrat-prosmotry-na-vozbuzhdaiushchi/
- /news/ii-ugrozhaet-demokratii-no-my-ne-bessilny-vot-kak-dat-otpor/
- /news/virusnyi-uspekh-cal-ai-obespechila-tselaia-armiia-infliuenserov-i-eto-okupilos/
- /news/google-khochet-chtoby-robotam-khvatalo-odnoi-modeli-ii-gemini-4-argon/
- /news/gpt-6-astra-reshaet-49-iz-50-zadach-po-fizike-za-240-za-kazhduiu/
- /news/zhiteli-otvergaiut-vyplatu-po-10-000-za-soglasie-razmestit-v-ikh-poselke-data-ts/
- /news/bluesky-rasshirila-vozmozhnosti-prilozheniia-attie-na-baze-ii-teper-v-nem-kazhdy/
- /news/muse-spark-open-otvet-meta-na-qwen-glm-i-kimi-v-gonke-otkrytykh-modelei-s-vesami/
- /news/bank-of-america-napravil-4-tysiachi-chelovek-ustraniat-uiazvimosti-naidennye-myt/
- /news/anthropic-rasskazala-o-nezavisimykh-otsenshchikakh/
- /news/flux-3-image-klein-ot-black-forest-labs-rabotaet-na-videokartakh-dlia-obychnykh/
---

Стартап считает, что современные модели ИИ, несмотря на умение работать с языком и кодом, всё ещё плохо «видят». Большинство мультимодальных моделей однократно преобразуют изображение в токены, а затем рассуждают о нём текстом — словно описывают фотографию по памяти. Glimpse может возвращаться к исходному материалу: во время рассуждения модель обрезает нужную область, извлекает отдельные кадры из видео или запускает код, чтобы что-то измерить или сравнить. Elorian называет этот механизм «визуальным черновиком». Его можно представить как приближение фотографии на телефоне, чтобы проверить, правильно ли вы что-то разглядели.

Генеральный директор Elorian Эндрю Дай, бывший исследователь Google DeepMind, задумался о том, что модели пока не умеют по-настоящему видеть, во время вечера настольных игр. В прошлом году он сфотографировал игру, в которую только что сыграл с друзьями, и спросил передовую модель, кто выигрывает. Та не смогла ответить.

Дай объяснил TechCrunch, что у каждой настольной игры свой визуальный язык, символы и значки. Взрослому человеку нетрудно разобраться в происходящем, даже если текста почти нет, но модели не могут интуитивно понять значение символов.

Дай также сравнил эту задачу со сборкой мебели IKEA: люди умеют собирать её по схемам без слов, и он задался вопросом, почему модели ИИ не справляются с тем же.

Идея возвращаться к изображению не нова: в 2025 году OpenAI добавила обрезку и приближение изображений во время рассуждения в модели серии o. Elorian утверждает, что построила вокруг этого принципа всю модель и сделала это недорого. По словам компании, Glimpse обучала небольшая команда, использовав несколько сотен графических процессоров. Модель существенно меньше передовых систем, с которыми её сравнивали на бенчмарках.

Glimpse стоит $0,60 за миллион входных токенов и $3 за миллион выходных. Это дешевле моделей среднего уровня, таких как Sonnet и Sol, но дороже лёгких моделей Haiku и Luna.

По результатам тестов Elorian, Glimpse превосходит даже GPT-6 Astra в рассуждениях по научным графикам и создании коротких описаний видео. На других задачах визуального рассуждения она показывает конкурентоспособные результаты.

Elorian вышла из скрытого режима шесть месяцев назад, одновременно объявив о раунде финансирования. Его совместно возглавили Striker Venture Partners, Menlo Ventures и Altimeter Capital; среди участников также были Nvidia и главный научный сотрудник Google Джефф Дин.

Сначала компания планирует работать с организациями, у которых много видеоданных: робототехническими компаниями, научными лабораториями, медиа- и творческими компаниями. В перспективе Elorian хочет перейти от анализа изображений к действиям: модель будет строить представление о сцене и выбирать, что делать, в том числе управлять роботами напрямую.

В следующем году компания намерена создать, по словам Дая, «лучшую в мире модель визуального рассуждения», которая будет лидировать во всех тестах на визуальное рассуждение.
