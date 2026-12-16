---
lang: ru
title: Первый орбитальный дата-центр Google уже работает и пишет стихи
teaser: Прототип орбитального дата-центра Google вышел на связь с Землёй после запуска в начале месяца на ракете SpaceX Falcon 9 вместе с более чем 100 космическими аппаратами. Спутник проекта Suncatcher несёт четыре тензорных процессора Google (TPU) и вырабатывает до 1 кВт энергии. На Земле инженеры уже попросили предустановленную модель Gemma 4 от Google DeepMind написать хокку о космосе. Испытания должны показать, как процессоры справляются с радиацией и нагревом; если всё пройдёт успешно, в 2027 году Google запустит ещё два спутника с улучшенными чипами.
published_at: '2026-10-30T19:07:26.536112+00:00'
listed_at: '2026-10-30T19:07:39.650636+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/10/30/googles-first-data-center-satellite-is-online-and-writing-poetry/
has_cover: true
cover_ref: 14394565251311089179
translation: /news/googles-orbital-data-center-test-puts-its-tpus-to-work/
related:
- /news/openai-zadala-novye-pravila-povedeniia-dlia-ii-modelei-kotorymi-uzhe-trudno-upra/
- /news/papa-lev-vystupil-protiv-priznaniia-ii-lichnostiu/
- /news/sem-altman-terpet-ne-mozhet-ideiu-zapuskat-sobstvennye-ii-modeli-doma-i-schitaet/
- /news/obval-na-fondovom-rynke-usilil-strakhi-chto-puzyr-ii-vot-vot-lopnet/
- /news/tailer-shults-razoblachitel-theranos-preduprezhdaet-bum-ii-otlichnaia-vozmozhnos/
- /news/prizrak-v-mashine-kak-ii-vmeshivaetsia-v-poiski-sverkhestestvennogo/
- /news/doordash-poluchila-ot-ii-agentov-vsego-neskolko-soten-zakazov-kompaniia-zaiavila/
- /news/eksperty-preduprezhdaiut-smiagchenie-avtorskogo-prava-dlia-ii-mozhet-narushit-ko/
- /news/ot-sinteticheskikh-korporativnykh-dannykh-k-realnoi-otsenke-nadezhnosti-ii-v-mic/
- /news/model-s-otkrytymi-vesami-glm-5-3-sobrala-polnye-tsepochki-eksploitov-dlia-firefo/
- /news/mozhno-li-massovo-vypuskat-ii-data-tsentry-kak-avtomobili-startap-runware-khoche/
- /news/meta-bez-lishnego-shuma-zapustila-ii-prilozhenie-dlia-sozdaniia-obrazov-style-sk/
- /news/podderzhivaemaia-openai-kompaniia-thrive-holdings-priobrela-adt/
- /news/byvshie-rukovoditeli-palantir-zapustili-dream-s-investitsiiami-v-17-mln-ot-a16z/
- /news/amazon-obnovila-alexa-teper-ona-pomogaet-upravliat-spiskami-pokupok-i-podpiskami/
- /news/microsoft-raskryla-realnuiu-vyruchku-azure-v-dollarakh-332-mlrd/
- /news/chtoby-poluchit-religioznoe-osvobozhdenie-ot-ispolzovaniia-ii-na-rabote-ne-obiaz/
- /news/microsoft-obnovliaet-rekord-vyruchki-desiatyi-kvartal-podriad/
- /news/dzhassi-aws-mozhet-stat-biznesom-s-vyruchkoi-v-1-trln-no-snachala-pridetsia-mnog/
- /news/ii-ispolzuiut-bolshe-poloviny-iuristov-viktorii-no-platu-dlia-klientov-snizil-li/
---

## Первый запрос с орбиты

Спутник прошёл примерно трёхнедельную проверку подсистем и был готов к работе. На этой неделе инженеры отправили первый промт модели Gemma 4, заранее загруженной на борт. Они попросили её написать хокку о космосе:

> Голубой шар внизу

> Потоки данных текут в тишине

> Звёздный свет питает моё ядро. ✨

Google также проверила модель на космических лимериках и попросила спутник сообщить об орбитальных условиях вокруг него. Представитель компании рассказал TechCrunch, что аппарат работает штатно.

У спутника четыре TPU, но одновременно можно включить только один: энергопотребление чипа позволяет держать его включённым около 20 минут за раз. Это усложняет и без того непростую связь между аппаратом и наземными станциями.

## Испытания процессоров в космосе

В ходе дальнейших испытаний Google проверит, как чипы переносят тепловую нагрузку и космическую радиацию. Компания уже подвергала TPU воздействию частиц в земных ускорителях, но теперь ей предстоит изучить реальные последствия радиации для процессоров на орбите.

Радиация может вызывать «перевороты битов» — изменение значения, хранящегося в памяти компьютера. Это способно повредить данные, не запуская обычные средства мониторинга.

Наземные испытания показали, что радиация, вероятно, мало повлияет на задачи инференса, но сильнее затронет обучение моделей. Теперь команда Google сможет проверить эти предположения в реальных условиях, а не в симуляции.

Если бортовые TPU подтвердят свою работоспособность, следующим шагом станет запуск в 2027 году ещё двух спутников с более совершенными чипами. Они будут вырабатывать больше энергии и проверят оптическую связь между спутниками.

## Планы Google и других компаний

Проект Suncatcher выделяется среди планов по созданию космических дата-центров тем, что рассчитывает на высокоскоростную связь между близко летящими спутниками. Она должна позволить распределять между ними сложные вычислительные задачи.

Дата-центры SpaceX тоже, как ожидается, будут использовать лазерную связь, но спутники компании планируют размещать слишком далеко друг от друга для эффективного совместного выполнения вычислений. Starcloud и Cowboy Space рассчитывают запускать задачи инференса на отдельных спутниках.

Планы Google и SpaceX связаны и в другом: Alphabet, материнская компания Google, владеет значительной долей SpaceX. Обеим компаниям для запуска орбитальных дата-центров потребуется Starship — разрабатываемая тяжёлая ракета, занимающая центральное место в космических планах Илона Маска. Она должна стать полностью и быстро многоразовой.

В опубликованном ранее в этом месяце рецензируемом исследовании команда Suncatcher подсчитала, что SpaceX придётся совершить 1 800 запусков Starship, чтобы добиться такого же снижения стоимости благодаря накопленному опыту, какое компания получила с предыдущими ракетами.

Suncatcher — один из долгосрочных проектов Google: компания разрабатывает инфраструктуру, которая должна стать экономически выгодной в 2030-х годах. Удастся ли этого достичь, может зависеть от того, как Google отреагирует на нынешние возможности и давление, связанные с ИИ. На этой неделе акции Alphabet резко упали после отчёта: компания сообщила, что внедрение ИИ в поисковые сервисы сдерживает рост рекламной выручки.
