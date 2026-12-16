---
lang: ru
title: Обновление DeepSeek V4.1-Flash-1214 ускоряет работу агентов благодаря параллельному вызову инструментов и расширенному управлению компьютером
teaser: DeepSeek выпустила обновление открытой модели DeepSeek-V4.1-Flash — версию DeepSeek-V4.1-Flash-1214. Она может вызывать несколько инструментов одновременно, что должно сократить ожидание и ускорить выполнение задач; при этом общий объём ответов, по данным компании, почти не изменился. В некоторых бенчмарках модель показывает лучшие результаты за меньшее время, чем предшественница. Обновление доступно в веб-версии DeepSeek, приложении и через API, а веса опубликованы на Hugging Face и ModelScope под лицензией MIT.
published_at: '2026-12-14T16:12:02.355364+00:00'
listed_at: '2026-12-14T16:12:17.095643+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/deepseeks-v4-1-flash-1214-update-speeds-up-agents-with-parallel-tool-calls-and-expanded-computer-control/
has_cover: true
cover_ref: 99163634177679392
translation: /news/deepseek-speeds-up-its-agent-with-parallel-tool-calls/
related:
- /news/vyruchka-openai-za-chetvertyi-kvartal-katastrofa/
- /news/merriam-webster-nazval-agency-slovom-goda-na-fone-trevogi-iz-za-ii/
- /news/iuzhnaia-koreia-zapuskaet-besplatnyi-gosudarstvennyi-ii-servis-v-protivoves-chat/
- /news/ii-sotrudnik-ne-spravliaetsia-poprobuite-skazat-emu-ia-tebia-liubliu/
- /news/eto-bylo-nasilie-peris-khilton-vozglavila-borbu-s-pornograficheskimi-dipfeikami/
- /news/ii-spaset-redaktsii-ili-podorvet-doverie-v-zhurnalistike-poka-ne-reshili/
- /news/skandal-vokrug-dzhensena-khuanga-zrelo-godami-i-bez-trampa-ego-by-ne-sluchilos/
- /news/vracham-platiat-500-v-chas-za-sozdanie-ii-klonov-samikh-sebia/
- /news/chto-proizoshlo-kogda-ii-otrasl-shankhaia-rosla-bystree-chem-partiia-uspevala-za/
- /news/microsoft-vystupila-protiv-popytok-ogradit-ii-ot-obid-v-podkhode-anthropic-k-emo/
- /news/deviat-professii-v-sfere-ii-kotorye-mogut-opredelit-budushchee-raboty-v-2027-god/
- /news/v-nottingeme-zapustili-dostavku-edy-robotami/
- /news/stavim-na-kon-nashe-vyzhivanie-avstraliiskie-zelenye-trebuiut-srochno-ogranichit/
- /news/kak-dovesti-sgenerirovannyi-ii-kod-do-nadezhnosti-neobkhodimoi-dlia-prodakshena/
- /news/v-sleduiushchem-godu-apple-mozhet-vypustit-umnye-ochki-i-stolko-novykh-iphone/
- /news/posetiteli-sportzala-v-uzhase-obnaruzhena-kollektsiia-ii-niudsov-sozdannykh-po-z/
- /news/opros-anthropic-liudi-boiatsia-razuchitsia-dumat-samostoiatelno/
- /news/agentam-ne-nuzhno-davit-chtoby-vliiat-na-resheniia-liudei/
- /news/issledovateli-vyiasnili-igry-vrode-tetris-meshaiut-ii-provodit-kiberataki/
- /news/ii-vse-chashche-zavodit-turistov-v-glush-pogovorite-s-chelovekom/
---

## Скорость и результаты

DeepSeek-V4.1-Flash-1214 развивает модели DeepSeek-V4.1-Flash и DeepSeek-V4.1-Flash-1017. Главное изменение — параллельные вызовы инструментов: вместо последовательного выполнения модель может запускать несколько операций сразу, сокращая число промежуточных шагов и время ожидания.

Компания оценивает общую производительность модели как сопоставимую с открытыми моделями, которые во много раз крупнее. При этом DeepSeek признаёт, что обновление всё ещё уступает сравнимым закрытым моделям. В источнике также отмечается, что релиз вышел относительно поздно: OpenAI и Anthropic уже готовятся представить новое поколение моделей среднего класса, а в предыдущих выпусках DeepSeek быстрее сокращала разрыв. Автор задаётся вопросом, могли ли повлиять на это американские ограничения в отношении Китая.

Для оценки математических способностей использовался закрытый бенчмарк Университета Цинхуа на 65 задачах исследовательского уровня. В проверках агентов для программирования DeepSeek применяла Claude Code как среду для запуска и оценки. По данным компании, модель улучшила результаты на задачах по программированию DeepSWE v1.1 и продолжительных задачах Terminal-Bench 4.1, затратив на выполнение меньше времени.

```figure
src: fig_0.jpg
caption: "V4.1-Flash-1214 показывает более высокий показатель Pass@1 за меньшее время, чем его предшественник V4.1-Flash-1017, как на DeepSWE v1.1, так и на Terminal-Bench 4.1. По словам DeepSeek, это существенно улучшает компромисс между качеством и временем выполнения"
source: "Источник: [the-decoder.com](https://the-decoder.com/deepseeks-v4-1-flash-1214-update-speeds-up-agents-with-parallel-tool-calls-and-expanded-computer-control/)"
```

## Компьютерное управление и 3D-сцены

DeepSeek заявляет, что модель лучше справляется с продолжительным управлением компьютером. При подходящем фреймворке для агентов, необходимых разрешениях и чётких инструкциях она может считывать изображение с экрана, работать с компьютером в фоновом режиме и выполнять сложные задачи. Для настройки компания предлагает руководство.

В задачах по созданию 3D-сцен с помощью промтов модель, по словам DeepSeek, может восстанавливать сложные движущиеся сцены по видео и нескольким примерам.

Компания также сообщает об улучшении двух навыков, нужных для обучения собственных моделей: разработки ядер и проектирования фреймворков. DeepSeek связывает это с движением к моделям, способным улучшать себя, но подробностей в объявлении не приводит.

```figure
src: fig_1.jpg
caption: "DeepSeek-V4.1-Flash-1214 значительно превосходит своих предшественников V4.1-Flash-1017 и V4-Pro в обоих внутренних тестах самосовершенствования ИИ: Internal-RSI-Infra-Bench и Internal-Ascend-Kernel-Bench"
source: "Источник: [the-decoder.com](https://the-decoder.com/deepseeks-v4-1-flash-1214-update-speeds-up-agents-with-parallel-tool-calls-and-expanded-computer-control/)"
```

```video outside
src: "vid_0.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/deepseeks-v4-1-flash-1214-update-speeds-up-agents-with-parallel-tool-calls-and-expanded-computer-control/)"
```

## Библиотеки для производственного использования

Для использования в рабочих системах DeepSeek выпустила на GitHub Deepseek-recipe — набор библиотек на Rust с привязками для Python. Они преобразуют запросы из форматов Messages, Chat Completions и Responses API во внутренний формат диалога DeepSeek.

Библиотеки также кодируют промты или идентификаторы токенов для DeepSeek V4 и V4.1 и разбирают ответы модели. В их числе — шаги рассуждения, вызовы инструментов, изображения и параметры генерации. Запуск модели и инструментов, а также передача данных по HTTP остаются задачей приложения, которое вызывает библиотеки.

## Доступ к API и стоимость

В API модель называется `deepseek-flash`; способ её вызова не менялся. API по-прежнему принимает старые имена `deepseek-v4-flash` и `deepseek-v4-flash-vision-exp`, хотя соответствующие им модели сняты с поддержки. Теперь запросы с этими именами направляются к DeepSeek-V4.1-Flash-1214 по прежнему тарифу Flash.

По оценке Dataist, обновление сочетает ускорение за счёт параллельных вызовов инструментов с улучшениями в длительных компьютерных задачах и внутренних бенчмарках. Однако DeepSeek не раскрыла подробностей о прогрессе в самостоятельном улучшении моделей, а по собственным словам компании, новая версия всё ещё уступает сравнимым закрытым моделям.

```video outside
src: "vid_1.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/deepseeks-v4-1-flash-1214-update-speeds-up-agents-with-parallel-tool-calls-and-expanded-computer-control/)"
```
