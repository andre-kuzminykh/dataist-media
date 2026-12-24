---
lang: ru
title: 'Pixel 11 Pro XL: Video Boost незаметно урезает 4K60 до 30 кадров/с'
teaser: Pixel 11 Pro и Pro XL получили запись HDR-видео в 4K с частотой 60 кадров в секунду, но фирменная технология улучшения видео отключает этот режим во время обработки. При включённом улучшении видео смартфон сначала записывает видео максимум в 30 кадров в секунду, а затем добавляет недостающие кадры алгоритмически. Поэтому возвращаемый файл действительно выглядит как 4K60, но половина кадров в нём создана программно. Если вам нужна настоящая запись 4K HDR при 60 кадрах в секунду, улучшение видео придётся отключить.
published_at: '2026-08-31T07:37:49.373337+00:00'
listed_at: '2026-08-31T07:38:25.176304+00:00'
category: ai
score: 0.8
source: https://www.forbes.com/sites/paulmonckton/2026/08/29/pixel-11-pro-xl-video-boost-4k60-hdr-frame-rate/?ss=ai
has_cover: true
cover_ref: 304241193234522273
translation: /news/pixel-11-pro-xl-video-boost-records-4k60-as-30-fps-plus-interpolation/
robots: max-image-preview:large
topics:
- vision
related:
- /news/vstraivaite-fizicheskii-ii-v-sushchestvuiushchie-prilozheniia-biblioteki-nvidia/
- /news/investitsii-v-ii-tsody-k-2030-godu-mogut-dostich-7-trln-kto-vyigraet/
- /news/bill-geits-obiavil-sebia-pervym-v-istorii-chelovekom-obespokoennym-posledstviiam/
- /news/ii-persony-issleduiut-psikhologicheskuiu-osnovu-shkaly-osoznannosti-langera/
- /news/glavnyi-redaktor-wsj-odobril-teksty-s-ii-ii-fakt-sovremennoi-zhizni-povorot-dlia/
- /news/ii-sekretari-vrachei-putaiut-nazvaniia-lekarstv-i-diagnozy-preduprezhdaet-nhs-wa/
- /news/kak-doobuchat-modeli-avtonomnogo-vozhdeniia-v-zamknutom-konture-s-nvidia-alpamay/
- /news/kakie-navyki-raboty-s-ii-rabotodateli-deistvitelno-ishchut-v-2026-godu/
- /news/samyi-modnyi-klub-niu-iorka-ob-umnykh-ochkakh-pronesete-pozhiznennyi-ban/
- /news/ii-i-uravnenie-dikoi-prirody/
- /news/snachala-nemnogo-stranno-robot-pomogaet-provodit-medosmotry-v-nhs/
- /news/predobucheny-voobrazhat-doobucheny-deistvovat-rastsvet-modelei-mira-i-deistvii/
- /news/sem-altman-i-meta-priznali-problemu-ii-fdes-ee-reshaiut/
- /news/rassleduem-tri-realnykh-intsidenta-v-nashikh-kiberispytaniiakh/
- /news/nvidia-halos-dlia-robototekhniki-polnyi-stek-funktsionalnoi-bezopasnosti-fiziche/
- /news/kak-aetna-uproshchaet-zdravookhranenie-s-pomoshchiu-ii/
- /news/razrabatyvaite-navyki-gumanoidnykh-robotov-ot-nachala-do-kontsa-s-nvidia-isaac-g/
- /news/tri-neizmennykh-slova-kotorye-pomogli-cerebras-gromko-vyiti-na-birzhu/
- /news/mama-razezzhaiushchaia-po-rabote-sozdala-ii-klona-chtoby-sostavit-kompaniiu-synu/
- /news/u-fable-5-uluchshili-zashchitnye-mekhanizmy/
---

---

## Что происходит с 4K60

Серия Pixel 11 Pro впервые получила запись 4K HDR с частотой 60 кадров в секунду. Это даёт более плавное движение и позволяет воспроизводить видео в замедлении 2× при стандартных 30 кадрах в секунду. Пользователи Pixel ждали такую возможность давно: iPhone поддерживает её ещё со времён iPhone 12 Pro.

При этом модели Pixel с приставкой Pro умеют работать с улучшением видео — технологией на базе ИИ, которая записывает видео в специальном формате, а затем обрабатывает его в облаке, чтобы получить максимально высокое качество от Google. Подход оказался достаточно эффективным: в отдельных тестах Dxomark поставила Pixel 11 Pro XL выше iPhone 17 Pro.

Но при записи 4K60 с включённым HDR и последующей активации улучшения видео частота кадров незаметно снижается до 30 кадров в секунду ещё до отправки видео на серверы Google. Компания заявляет, что на Pixel 11 Pro используется тот же процесс обработки видео, что и на Pixel 10 Pro XL. Его предел при записи 4K HDR — 30 кадров в секунду.

```compare
Обычная запись | настоящие 60 кадров в секунду
Улучшение видео | 30 кадров + интерполяция
```

В итоге режим 4K60 HDR на Pixel 11 Pro фактически не используется при работе улучшения видео. Часть информации о движении теряется ещё во время съёмки и восстановить её потом невозможно. Готовый файл всё равно содержит 60 кадров в секунду, как и на Pixel 10 Pro, но половина из них сгенерирована алгоритмом, а не снята камерой.

## Проверка на экране 120 Гц

Это удалось проверить с помощью таймера на экране с частотой 120 Гц. В стандартном режиме Pixel 11 Pro XL каждый кадр записи 4K60 HDR показывал новое значение времени. В итоговом ролике после улучшения видео каждое значение повторялось в двух соседних кадрах: промежуточные показания отсутствовали, потому что камера их не записала.

Представитель Google подтвердил это по электронной почте. По его словам, поддержка 60 кадров в секунду в улучшении видео с самого начала реализуется по схеме «30 кадров в секунду плюс интерполяция». Дополнительные кадры создаются во время облачной обработки, причём используется тот же процесс, что и при выборе 4K60 с улучшением видео на Pixel 10 Pro XL.

Проверялись только версии Pixel Pro с обозначением XL, хотя в документации Google обе модели рассматриваются одинаково с точки зрения работы улучшения видео.

## Что скрывает интерфейс камеры

Снижение частоты кадров не показывается пользователю во время съёмки. На страницах поддержки Google действительно сказано, что улучшение видео может динамически уменьшать частоту кадров в зависимости от сцены и движений камеры. Однако в проведённых тестах запись ни разу не превышала 30 кадров в секунду.

Выбор 4K60 HDR при включённом улучшении видео в приложении камеры не сообщает, с какими параметрами фактически ведётся запись. Google также не объяснила, почему установила ограничение в 30 кадров в секунду на Pixel 11 Pro XL.

На рекламной странице улучшения видео компания пишет, что «мощные алгоритмы ИИ» убирают шум, стабилизируют движение и корректируют экспозицию и цвет. Интерполяция кадров при этом не упоминается.

Качество итогового видео с интерполированными кадрами при этом остаётся высоким. Но движение в нём может быть менее точным, чем в обычной настоящей записи 60 кадров в секунду. Особенно это заметно, если вы собираетесь использовать ролик для замедленного воспроизведения.

Пока для настоящей записи 4K60 HDR нужно отключать улучшение видео.
