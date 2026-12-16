---
lang: ru
title: Molmo 3 добавляет компактным моделям для работы с изображениями открытое понимание пространства в 3D
teaser: 'Allen Institute for ИИ выпустил Molmo 3 — открытую модель для анализа пространственных связей на изображениях. Доступны версии на 4 и 8 млрд параметров: институт опубликовал код, веса и обучающие данные. В тестах Molmo 3 оценивала расстояния до точек на изображении точнее Gemini 4 Argon, а её функция DoPoints показывает инструкции прямо на фотографии с помощью точек и стрелок. Модель также улучшила управление роботизированной рукой, особенно при выполнении сложных задач и переносе предметов.'
published_at: '2026-12-12T13:11:41.969149+00:00'
listed_at: '2026-12-12T13:11:55.875918+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/molmo-3-brings-open-source-3d-spatial-understanding-to-compact-vision-models/
has_cover: true
cover_ref: 41211110084316684
translation: /news/molmo-3-brings-open-3d-spatial-understanding-to-compact-models/
related:
- /news/sotsseti-zapolniaet-strannyi-ii-kontent-s-dzheki-lianom-ubitym-v-niu-iorkskom-me/
- /news/vse-bolshe-priznakov-togo-chto-ii-industriia-nesetsia-k-katastrofe/
- /news/whatsapp-zapuskaet-instrument-dlia-preduprezhdeniia-o-moshennichestve-kak-on-rab/
- /news/openai-po-soobshcheniiam-ne-vypolnila-pochti-vse-noiabrskie-tseli-no-vse-eshche/
- /news/pervye-otzyvy-o-pervom-polnostiu-sozdannom-ii-filme-v-kinoteatrakh-ssha-mrak/
- /news/novyi-proekt-soosnovatelia-zoox-robot-dostavshchik-meniaiushchii-formu/
- /news/dario-amodei-sovetuetsia-so-svoei-loshadiu-prinimaia-vazhnye-resheniia-dlia-anth/
- /news/pochti-vo-vsekh-stsenariiakh-iz-novoi-stati-anthropic-k-2029-godu-ii-sovershaet/
- /news/spacex-stroit-vokrug-data-tsentra-stenu-vysotoi-64-futa-prekratiatsia-li-zhaloby/
- /news/odin-strakhovshchik-tratit-na-ii-vdvoe-bolshe-chem-ekonomit-na-saas/
- /news/midjourney-vozvrashchaetsia-s-krupnym-obnovleniem-ii-generatora-izobrazhenii-do/
- /news/openai-vypustila-gpt-6-3-astra-s-nativnym-vospriiatiem-audio-i-video-i-rezhimom/
- /news/khakery-atakuiut-kompiutery-s-windows-cherez-opasneishuiu-uiazvimost/
- /news/komanda-qwen-predstavila-qwen-svg-ii-model-kotoraia-sozdaet-izobrazheniia-animat/
- /news/startap-v-dukhe-spacex-privlek-320-mln-na-okhlazhdenie-data-tsentrov/
- /news/data-tsentr-ilona-maska-v-tennessi-vybrasyvaet-shleif-zagriazneniia-vozdukha-zam/
- /news/10-let-ot-znakovoi-nauchnoi-raboty-do-milliona-obsledovanii-glaz-s-pomoshchiu-ii/
- /news/seks-narkotiki-i-dopusk-k-gostaine-chem-opasna-natsionalizatsiia-ii/
- /news/dolzhny-li-rukovoditeli-ii-kompanii-popadat-v-tiurmu-esli-ikh-tekhnologii-ispolz/
- /news/ii-vse-aktivnee-vnedriaiut-v-eko-no-pomogaet-li-on-neizvestno/
---

## Что умеет Molmo 3

Современные модели зрения обычно распознают объекты на фотографии, но могут ошибаться, когда нужно определить расстояние до предмета, направление поверхности или положение одной и той же точки при разных ракурсах камеры. Molmo 3 оценивает расстояния в метрах, определяет ориентацию поверхностей, сопоставляет точки между видами и распознаёт, если точка скрыта на одном из изображений.

По запросу модель может отметить объект точкой, обвести его контур или начертить вокруг него трёхмерную ограничивающую рамку. Контуры Molmo 3 строит без отдельной модели вроде SAM от Meta. Ai2 выпустил версии с 4 и 8 млрд параметров и вместе с кодом и весами открыл обучающие данные — это шире, чем типичный выпуск открытых весов у многих лабораторий.

## Как работают инструкции DoPoints

Функция DoPoints позволяет показывать на фотографии, как пользоваться устройством. Например, если дать Molmo 3 снимок дистиллятора воды и попросить объяснить порядок действий, модель последовательно отметит нужные детали — рукоятку или кнопку запуска. Стрелка или значок укажет, нужно ли удерживать, сдвигать, нажимать или тянуть элемент.

Для подготовки обучающих данных языковые модели составили инструкции, а 552 человека отметили на изображениях соответствующие места и движения.

```figure
src: fig_0.jpg
caption: "Для каждого этапа задачи DoPoints указывает, где действовать и в каком направлении двигаться"
source: "Источник: [the-decoder.com](https://the-decoder.com/molmo-3-brings-open-source-3d-spatial-understanding-to-compact-vision-models/)"
```

## Результаты на пространственных задачах

Согласно техническому отчёту Ai2, расстояния до отдельных точек на изображении Molmo 3 оценивает близко к истинному значению в 83% случаев. У Gemini 4 Argon этот показатель составляет 62%. Особенно заметно преимущество Molmo 3, когда нужно сопоставить точку на нескольких изображениях и оценить расстояние до неё: GPT-6 Astra значительно уступает на этой задаче.

В собственном бенчмарке Ai2 Molmo 3 немного опережает специализированную модель Metric3D v2 при определении ориентации поверхностей. Однако на устоявшихся бенчмарках, включая NYUv2, впереди остаются специализированные модели.

```figure
src: fig_1.jpg
caption: "При оценке расстояний до отдельных точек на изображении Molmo 3 значительно опережает крупные модели, доступные через API, и специализированную модель MoGe-2"
source: "Источник: [the-decoder.com](https://the-decoder.com/molmo-3-brings-open-source-3d-spatial-understanding-to-compact-vision-models/)"
```

Gemini 4 Argon по-прежнему лучше Molmo 3 отмечает объекты и вырезает их из изображений. Вопросы о пространственных отношениях Molmo 3 решает лучше других открытых моделей, хотя несколько коммерческих моделей показывают более высокие результаты. Даже версия на 4 млрд параметров превосходит гораздо более крупную Qwen3.8-27B в ответах на такие вопросы.

По данным Ai2, Molmo 3 сохранила общие способности предшественницы Molmo 2, но немного уступает ей при работе с длинными видео.

```figure
src: fig_2.jpg
caption: Gemini 4 Argon и SAM 3 по-прежнему лучше Molmo 3 справляются с вырезанием объектов из изображений
source: "Источник: [the-decoder.com](https://the-decoder.com/molmo-3-brings-open-source-3d-spatial-understanding-to-compact-vision-models/)"
```

## Molmo 3 в управлении роботами

Ai2 проверил Molmo 3 в роли основы для контроллера робота. В простых задачах в симуляции модель работает примерно на уровне моделей Qwen сопоставимого размера. В более сложных заданиях, где нужно лучше понимать пространственные отношения, роботы под управлением Molmo 3 добиваются успеха заметно чаще.

В испытаниях с физической роботизированной рукой версия MolmoBot на базе Molmo 3 надёжнее исходной модели захватывала и перемещала предметы.

```figure
src: fig_3.jpg
caption: "Контроллер робота на базе Molmo 3 гораздо чаще справляется со сложными задачами, чем контроллеры на базе моделей Qwen аналогичного размера"
source: "Источник: [the-decoder.com](https://the-decoder.com/molmo-3-brings-open-source-3d-spatial-understanding-to-compact-vision-models/)"
```

Веса и обучающие данные доступны на Hugging Face, код — на GitHub. Версию на 8 млрд параметров можно опробовать в Ai2 Playground.

Molmo 3 стала четвёртым и последним выпуском серии Ai2 Beyond the Model. Ранее в рамках серии вышла DR Tulu 2 — исследовательский агент, обучавшийся в миниатюрном интернете, который Ai2 создал самостоятельно. В марте институт представил MolmoBot — семейство робототехнических моделей, обученных исключительно в симуляции. Недавно GPT-6 Astra значительно опередила MolmoAct2 от Ai2 в задачах на столе на бенчмарке StationeryBench.

По оценке Dataist, Molmo 3 сочетает открытые обучающие данные с сильными результатами в отдельных пространственных задачах и робототехнике. При этом она не превосходит коммерческие модели во всех проверках: например, Gemini 4 Argon лучше выделяет объекты, а на устоявшихся бенчмарках впереди специализированные модели.
