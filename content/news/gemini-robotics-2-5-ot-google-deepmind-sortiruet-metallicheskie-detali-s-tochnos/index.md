---
lang: ru
title: Gemini Robotics 2.5 от Google DeepMind сортирует металлические детали с точностью 96% в пилотном проекте Mercedes-Benz
teaser: Google DeepMind представила Gemini Robotics 2.5 — модель для управления роботами, которая обрабатывает изображения и языковые инструкции и превращает их в движения. В пилотном проекте на действующих производственных линиях Mercedes-Benz в Венгрии и Германии человекоподобный робот Apollo 2 от Apptronik сортировал металлические детали с заявленной успешностью 96%. По данным Google DeepMind, на разных задачах модель показывает результат на 30–100% выше, чем прежние собственные разработки компании, и выполняет задания на 20–30% быстрее.
published_at: '2026-11-10T17:22:43.216146+00:00'
listed_at: '2026-11-10T17:22:58.876296+00:00'
category: robotics
score: 0.9
source: https://the-decoder.com/google-deepminds-gemini-robotics-2-5-scores-96-percent-sorting-metal-parts-in-a-mercedes-benz-assembly-pilot/
has_cover: true
cover_ref: 5445337354284427749
translation: /news/google-deepminds-gemini-robotics-2-5-sorts-mercedes-benz-parts-with-96-accuracy/
related:
- /news/oplachivaite-hugging-face-hub-cherez-akkaunt-google-cloud/
- /news/bolshe-gpu-i-tokenov-ne-garantiruiut-luchshikh-rezultatov-ii-agentov/
- /news/anthropic-natselilas-na-otsenku-do-14-trln-pri-vykhode-na-birzhu/
- /news/modeli-dlia-priniatiia-reshenii-poiavilis-v-hugging-face/
- /news/google-gemini-4-carbon-stala-obshchedostupnoi-i-oboshla-claude-fable-5-2-i-opus/
- /news/vosem-stran-i-vedushchie-ii-laboratorii-dogovorilis-o-mekhanizmakh-otkliucheniia/
- /news/desiatki-tysiach-shkolnykh-avtobusov-s-ii-teper-avtomaticheski-shtrafuiut-vodite/
- /news/ring-izvestnaia-svoimi-dvernymi-videozvonkami-vypustila-domashnii-dron-i-robota/
- /news/adobe-dobavila-ii-funktsii-v-svoi-produkty-i-zapustila-mcp-protokol/
- /news/ii-proekty-tormoziat-iz-za-zatrat-a-ne-nekhvatki-vychislitelnykh-moshchnostei/
- /news/novaia-nastolnaia-os-na-linux-sozdana-dlia-tekh-kto-vserez-uvlechen-ii/
- /news/lish-odin-gorod-v-ssha-podderzhal-stroitelstvo-novogo-data-tsentra-i-prichina-mr/
- /news/rukovoditel-hugging-face-preduprezhdaet-kiberataki-mogut-sdelat-otkrytyi-ii-chut/
- /news/bez-raskadrovki-ia-kak-budto-stoiu-v-nizhnem-bele-na-tsentralnom-vokzale-kino-da/
- /news/anthropic-nachala-roud-shou-pered-planiruemym-ipo/
- /news/diskussiia-o-bezopasnosti-ii-zashla-ne-tuda-my-sprosili-10-ekspertov-chego-deist/
- /news/rezhim-chatgpt-dlia-podrostkov-mozhet-lishit-ikh-bazovoi-potrebnosti/
- /news/doloi-zashchitnye-ogranicheniia-znakomtes-s-buntariami-osvobozhdaiushchimi-chat/
- /news/podrostok-gotovivshii-terakt-v-sidnee-rasskazal-sudu-chto-radikalizirovalsia-onl/
- /news/novyi-ii-instrument-google-deepmind-dokazal-bezopasnost-protokola-signal/
---

Модель продолжает Gemini Robotics, представленную ранее в этом году для управления всем телом робота. Google DeepMind проверила новинку более чем на 200 задачах — среди них подача еды щипцами и работа с жидкостями при помощи пипетки. Gemini Robotics 2.5 рассчитана на разные платформы: помимо Apollo 2 с пятипалой кистью и 22 степенями свободы, модель поддерживает Franka Duo с параллельными двухпалыми захватами.

## Работа на линиях Mercedes-Benz

Google DeepMind проводила испытания вместе с Apptronik и Mercedes-Benz на заводах в Кечкемете, Венгрия, и Зиндельфингене, Германия. Apollo 2 комплектовал наборы деталей: выбирал металлические элементы из контейнеров и раскладывал их по лоткам в порядке, необходимом для сборки конкретного автомобиля.

Работу распределили между двумя моделями. Gemini Robotics ER следила за процессом, а Gemini Robotics 2.5 управляла кистями и руками робота. По данным Google DeepMind, Apollo 2 успешно выполнил 96% задач. Генеральный директор Apptronik Джефф Карденас сообщил, что за несколько недель дообучения модели заметно улучшились, а при переходе к производству Mercedes-Benz показали минимальное снижение результатов.

```facts cols=2
96% | успешность сортировки
200+ | задач в тестах
30–100% | рост успешности
20–30% | ускорение выполнения
```

## Безопасность и проверка на обход ограничений

Google DeepMind заявляет, что Gemini Robotics 2.5 управляет роботом в реальном времени и помогает ему обходить физические препятствия во время работы. В собственных испытаниях компании доля безопасно завершённых задач выросла на 33% при наличии препятствий и на 43% рядом с людьми.

Компания также опубликовала на Hugging Face открытый бенчмарк ASIMOV-Jailbreak. В нём собраны сотни промтов, которые маскируют небезопасные запросы в десятках сцен. Бенчмарк проверяет, удастся ли заставить модель управления роботом выполнить опасное действие. По данным Google DeepMind, Gemini 4 Argon показала устойчивость к таким попыткам на уровне 99,5%, тогда как результат её предшественницы Gemini Robotics ER 2 составил 82%.

## Симуляции для обучения роботов

При разработке Gemini Robotics 2.5 Google DeepMind использовала собственную языковую модель Gemini 4 Argon как симулятор. На основе реальной сцены с камеры Argon может создавать цифрового двойника и генерировать тысячи тренировочных запусков. Вместе с демонстрациями выполнения задач в реальном мире это должно помогать роботу быстрее приспосабливаться к новым сценам и предметам.

Argon также может анализировать видеозаписи ошибок, формулировать предположения об их причинах и проверять варианты исправлений сначала в симуляции, а затем на настоящем роботе. Google DeepMind сообщает, что Gemini Robotics 2.5 постепенно становится доступна партнёрам Agile, Apptronik и Mercedes-Benz.

По оценке Dataist, результаты на производственной линии показывают, как модели управления роботами переходят от отдельных испытаний к реальным рабочим процессам. Однако заявленные показатели исходят от Google DeepMind, а сведения о пилотном проекте не раскрывают, как робот справлялся с задачами за пределами описанного сценария сортировки.

```html outside
<figure class="vid"><div class="vid-box"><video controls preload="metadata" playsinline class="vid-player"><source src="https://dataist.ai/news/gemini-robotics-2-5-ot-google-deepmind-sortiruet-metallicheskie-detali-s-tochnos/vid_0.webm#t=0.1" type="video/webm"></video></div><p class="vid-src">Источник: <a href="https://the-decoder.com/google-deepminds-gemini-robotics-2-5-scores-96-percent-sorting-metal-parts-in-a-mercedes-benz-assembly-pilot/" target="_blank" rel="noopener nofollow">the-decoder.com</a></p></figure>
```
