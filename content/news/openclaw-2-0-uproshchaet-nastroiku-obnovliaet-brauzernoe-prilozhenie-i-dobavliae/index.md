---
lang: ru
title: OpenClaw 2.0 упрощает настройку, обновляет браузерное приложение и добавляет общие сессии
teaser: Фонд OpenClaw выпустил версию 2.0 своей открытой платформы ИИ — крупнейшее обновление проекта с более чем 16 000 запросов на добавление изменений. В релиз вошли упрощённая первоначальная настройка, заново собранное браузерное приложение и общие облачные сессии для совместной работы. OpenClaw теперь сама находит на компьютере подписки ChatGPT и Claude, ключи API и локальные модели, а затем сразу открывает чат, где можно продолжить настройку, возобновить работу или следить за задачами в реальном времени.
published_at: '2026-08-31T11:07:50.070622+00:00'
listed_at: '2026-08-31T11:08:37.414290+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/openclaw-2-0-brings-simplified-setup-a-rebuilt-browser-app-and-multiplayer-sessions/
has_cover: true
cover_ref: 13377531035949570454
translation: /news/openclaw-2-0-adds-shared-cloud-sessions-and-rented-machine-runs/
robots: max-image-preview:large
topics: []
related:
- /news/znaete-kto-terpet-ne-mozhet-ii-strakhovye-uregulirovshchiki/
- /news/pustye-polki-ili-poteriannye-kliuchi-uzkoe-mesto-izvlechenie-faktov/
- /news/sony-music-warner-protiv-anthropic-naglaia-kampaniia-po-krazhe-intellektualnoi-s/
- /news/onlyfans-i-obuchenie-ii-pochemu-pokoleniiu-z-vse-ravno-otkuda-u-nas-dengi/
- /news/za-predelami-imt-otsenka-kardiometabolicheskogo-riska-po-foto-so-smartfona/
- /news/caterpillar-vnedriaet-ii-opiraias-na-opyt-avtomatizatsii-gornykh-rabot/
- /news/glava-banka-anglii-predupredil-g20-ii-mozhet-vyzvat-mirovoi-ekonomicheskii-spad/
- /news/openai-i-konkurenty-zakupaiut-desiatki-tysiach-mac-mini-dlia-obucheniia-kompiute/
- /news/kak-dannye-o-peremeshcheniiakh-pomogaiut-iazykovym-modeliam-glubzhe-ponimat-mest/
- /news/realnost-rushit-khaip-vokrug-gumanoidnykh-robotov/
- /news/vzglianite-na-top-100-zhurnala-time-v-sfere-ii/
- /news/ii-instrument-rasstavliaet-po-prioritetu-kandidatov-v-biomarkery-po-dannym-nosim/
- /news/ne-podpustit-kitai-k-oblachnoi-banke-s-pechenem/
- /news/glucofm-bazovaia-model-dlia-nepreryvnogo-monitoringa-gliukozy/
- /news/pixel-11-pro-xl-video-boost-nezametno-urezaet-4k60-do-30-kadrov-s/
- /news/vstraivaite-fizicheskii-ii-v-sushchestvuiushchie-prilozheniia-biblioteki-nvidia/
- /news/investitsii-v-ii-tsody-k-2030-godu-mogut-dostich-7-trln-kto-vyigraet/
- /news/bill-geits-obiavil-sebia-pervym-v-istorii-chelovekom-obespokoennym-posledstviiam/
- /news/ii-persony-issleduiut-psikhologicheskuiu-osnovu-shkaly-osoznannosti-langera/
- /news/glavnyi-redaktor-wsj-odobril-teksty-s-ii-ii-fakt-sovremennoi-zhizni-povorot-dlia/
---

---

## Упрощённая настройка

Раньше пользователям приходилось вручную проходить множество шагов конфигурации. Теперь OpenClaw обнаруживает уже доступные ресурсы на компьютере и использует их при первом запуске. Остальные параметры можно изменить позже прямо в разговоре с помощником.

В чате появился компактный индикатор состояния **Лента сессии**. Он показывает ход активной сессии: оценки, прогресс плана и запросы на добавление изменений. Рядом работает встроенная дополнительная ветка, где можно задавать вопросы о текущей сессии, не прерывая работу ИИ-агента. Согласно документации, шлюз загружает для этого ограниченный снимок состояния сессии и обращается к отдельной вспомогательной модели.

## Совместные облачные сессии

Функция **Общие облачные сессии** позволяет нескольким пользователям работать над одними задачами. Участников команды можно подключать к уже идущей работе или назначать им задачи вместе с контекстом. В OpenClaw говорят, что собственная команда уже использует эту возможность при разработке OpenClaw.

Сессии запускаются в трёх местах:

```chips
локальный шлюз | собственное оборудование | арендованные машины
```

По умолчанию работа идёт на локальном шлюзе. Пользователь также может подключить своё оборудование через команду \`openclaw connect\` в режиме **Сопряжённые устройства** или запустить сессию на одноразовой арендованной машине через инструмент подготовки Crabbox. Он поддерживает такие платформы, как AWS и Hetzner. Учётные данные поставщика, как уточняется в документации, всегда остаются на шлюзе и не передаются на удалённую машину.

Помимо этих трёх изменений, в списке обновлений указаны доработки сообщений, памяти, навыков, поддержки моделей, автоматизации, нативных приложений, расширений и безопасности. Все изменения доступны в журнале релиза, а исходный код проекта опубликован на GitHub.
