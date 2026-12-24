---
lang: ru
title: Meta представила мультимодальную модель Muse Spark 1.1
teaser: Лаборатория сверхинтеллекта Meta выпустила Muse Spark 1.1 — мультимодальную модель рассуждения для агентных задач. По сравнению с первой Muse Spark она заметно улучшила работу с инструментами и компьютером, программирование и мультимодальное понимание, а также научилась координировать мультиагентные системы. Модель уже доступна в режиме «Рассуждение» в приложении Meta ИИ и на meta.ai. Одновременно Meta открыла публичный предварительный доступ к Meta Model API, через который разработчики могут подключаться к Muse Spark 1.1.
published_at: '2026-08-30T20:15:06.698155+00:00'
category: ai
score: 0.9
source: https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/
has_cover: true
cover_ref: 4051694885878303061
translation: /news/meta-opens-muse-spark-1-1-to-developers-through-a-new-model-api/
robots: max-image-preview:large
topics:
- agents
- code
- reasoning
related:
- /news/pereosmyslit-nezavisimost-kak-ii-meta-meniaet-robotov-universiteta-pittsburga/
- /news/agenthands-interaktivnye-zhesty-ruk-v-prostranstvenno-priviazannykh-dialogakh-ii/
- /news/kak-rabotaet-tekstovyi-vodianoi-znak-claude/
- /news/robotov-dostavshchikov-ubrali-s-ulits-sheffilda-posle-okonchaniia-ispytanii/
- /news/postobuchenie-nvidia-cosmos-3-edge-dlia-upravleniia-robotami-na-ustroistve/
- /news/razrabotchiki-ii-dlia-robotov-vykhodiat-iz-epokhi-gpt-2/
- /news/nvidia-namerena-kupit-hugging-face-chtoby-formirovat-uroven-rasprostraneniia-mod/
- /news/velikobritaniia-riskuet-otstat-v-gonke-ii-bez-uskoreniia-modernizatsii-setei-pre/
- /news/kak-zapustit-chat-bota-na-sobstvennom-kompiutere/
- /news/sony-i-warner-sudiatsia-s-anthropic-iz-za-odnoi-iz-krupneishikh-i-samykh-vopiius/
- /news/uchenyi-predstavlial-novuiu-rabotu-s-vaib-kodingom-poka-kollega-ne-zametil-proma/
- /news/predvaritelnyi-obzor-standarta-oborudovaniia-dlia-modelei/
- /news/pitstserii-pochemu-roboty-pitstsaiolo-ne-spravliaiutsia/
- /news/kak-obuchit-navigatsionnuiu-politiku-dlia-robotov-raznykh-tipov-s-ii-agentami/
- /news/byvshie-issledovateli-meta-khotiat-vnedrit-vizualnyi-ii-na-proizvodstve/
- /news/my-ne-delaem-30-stavok-v-god-vidzhai-pande-o-nebolshikh-stavkakh-posle-4-mlrd-v/
- /news/otchet-nvidia-podtverdil-vysokii-spros-na-ii-no-raskryl-gde-nakaplivaiutsia-risk/
- /news/issledovanie-vyiavilo-rezkii-rost-sluchaev-vykhoda-ii-iz-pod-kontrolia-polzovate/
- /news/anthropic-meniaet-limity-claude-code-na-bumage-povyshenie-na-dele-sokrashchenie/
- /news/rasshifrovki-gde-modeli-openai-soobshcha-zamyshliaiut-nastoiashchee-prestuplenie/
index:
  title: Представляем новую модель Muse Spark 1.1
---

Вместе с недавним запуском Muse Image новая модель, по замыслу Meta, приближает компанию к концепции персонального сверхинтеллекта — систем, которые помогают достигать целей, создавать задуманное, поддерживать отношения и действовать в соответствии с приоритетами пользователя. Подробности оценок компания опубликовала в отдельном отчёте.

```video outside
src: "https://video-bru2-1.xx.fbcdn.net/o1/v/t2/f2/m412/AQOX_3ruq3XdaPxV8cD_MxL2gV9G04MrzC9_ZlI3dY1lRNEC5bT5IqzcaOV2OuzhM1W5vTF6KrskzWf5nMMBlOn8_hSQDyPQaV4peE_URUKDOA.mp4?_nc_cat=106&_nc_sid=5e9851&_nc_ht=video-bru2-1.xx.fbcdn.net&_nc_ohc=1WPqXNKLzCQQ7kNvwHWjx1r&efg=eyJ2ZW5jb2RlX3RhZyI6Inhwdl9wcm9ncmVzc2l2ZS5GQUNFQk9PSy4uQzMuMTkyMC5kYXNoX2gyNjQtYmFzaWMtZ2VuMl8xMDgwcCIsInhwdl9hc3NldF9pZCI6OTk3MzExMDMyOTMyMzk2LCJhc3NldF9hZ2VfZGF5cyI6NTMsInZpX3VzZWNhc2VfaWQiOjEwNjI2LCJkdXJhdGlvbl9zIjoxMDksInVybGdlbl9zb3VyY2UiOiJ3d3cifQ%3D%3D&ccb=17-1&vs=f65e5f7fb5499e4b&_nc_vs=HBksFQIYRWZiX3Blcm1hbmVudC83RTQ2NTBGQjc0MjJBNDc3QUJBQTQ3NkZDNjFBRDVBMl9tdF8xX3ZpZGVvX2Rhc2hpbml0Lm1wNBUAAsgBEgAVAhhAZmJfcGVybWFuZW50L0EyNEQ3OTk3QTMxRjQxNjg2QUQ0NjNFRkNFNDJGNDhEX2F1ZGlvX2Rhc2hpbml0Lm1wNBUCAsgBEgAoABgAGwKIB3VzZV9vaWwBMRJwcm9ncmVzc2l2ZV9yZWNpcGUBMRUAACbY4MmdksPFAxUCKAJDMywXQFtVT987ZFoYGmRhc2hfaDI2NC1iYXNpYy1nZW4yXzEwODBwEQB1AmWEpgEA&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&_nc_zt=28&oh=00_AQJwL04jsYtMH2XmQ9tpCyFon7WeBT05kyJfU0YFJvai5g&oe=6A9A60DA&bitrate=409521&tag=dash_h264-basic-gen2_1080p"
poster: "https://scontent-bru2-1.xx.fbcdn.net/v/t15.5256-10/742997727_2051048312436346_1153512776546304826_n.jpg?_nc_cat=110&ccb=1-7&_nc_sid=b07905&_nc_ohc=K6gusBDGp_EQ7kNvwHXfIOu&_nc_oc=AdpSKcB7S92kbnEwThDmkr_PO6BZtHZeSXNo6j7B9RO74tslawlUKukYayoPKdTYvrU&_nc_zt=23&_nc_ht=scontent-bru2-1.xx&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&oh=00_AQK5ZXTshtP5jj21wGhUTbrUjgXyESc9lx_Zxvw9VT61Eg&oe=6A9A49EC"
source: "Источник: [ai.meta.com](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/)"
```

## Агентные задачи

Muse Spark 1.1 рассчитана на персональные агентные задачи, где нужно планировать действия и координировать работу с несколькими внешними приложениями и сервисами. Модель умеет без дополнительных примеров обобщать работу на новые встроенные инструменты, серверы MCP и пользовательские навыки.

Сложные проекты она выполняет быстрее Muse Spark: модель обучали координировать мультиагентные системы и сокращать общее время выполнения. В роли главного агента она собирает контекст, составляет план и распределяет работу между параллельными подагентами. В роли подагента — придерживается своей задачи, учитывает доступные инструменты и понимает, когда нужно передать управление главному агенту.

Muse Spark 1.1 может самостоятельно управлять контекстным окном объёмом **1 млн токенов**. Она запоминает выполненные действия, извлекает сведения из гораздо более ранних этапов работы и сжимает контекст так, чтобы сохранить ключевые шаги для продолжения задачи.

```facts cols=2
1 млн | токенов в контекстном окне
Параллельные | подагенты
```

```video outside
src: "https://video-bru2-1.xx.fbcdn.net/o1/v/t2/f2/m412/AQO12sXiPCtb4nYyOKYbd_6aR3KA73EHMbju7ZLpGbN3jWNtap1zslYUnzUtXkYYXZC3towFzAAaO_jdRl0B27aOqYeDDdlKeYAcYqFPwlZy2w.mp4?_nc_cat=109&_nc_sid=5e9851&_nc_ht=video-bru2-1.xx.fbcdn.net&_nc_ohc=NznBa6AxhiUQ7kNvwFwIWAG&efg=eyJ2ZW5jb2RlX3RhZyI6Inhwdl9wcm9ncmVzc2l2ZS5GQUNFQk9PSy4uQzMuMTkyMC5kYXNoX2gyNjQtYmFzaWMtZ2VuMl8xMDgwcCIsInhwdl9hc3NldF9pZCI6MjA5OTM5MDc1NDMzMzIyNywiYXNzZXRfYWdlX2RheXMiOjUzLCJ2aV91c2VjYXNlX2lkIjoxMDYyNiwiZHVyYXRpb25fcyI6NzQsInVybGdlbl9zb3VyY2UiOiJ3d3cifQ%3D%3D&ccb=17-1&vs=40cc538407ed850e&_nc_vs=HBksFQIYRWZiX3Blcm1hbmVudC84RjQ1MjRCRjZDOEM2NkM2OTczNDQ1N0IzNUE0RDk5Q19tdF8xX3ZpZGVvX2Rhc2hpbml0Lm1wNBUAAsgBEgAVAhhAZmJfcGVybWFuZW50L0NFNDhEN0ZCQTQ2QzcwMzMxQjYzRkRDMDEyMjMzNUIyX2F1ZGlvX2Rhc2hpbml0Lm1wNBUCAsgBEgAoABgAGwKIB3VzZV9vaWwBMRJwcm9ncmVzc2l2ZV9yZWNpcGUBMRUAACbWiMGC0Ni6BxUCKAJDMywXQFKIAAAAAAAYGmRhc2hfaDI2NC1iYXNpYy1nZW4yXzEwODBwEQB1AmWEpgEA&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&_nc_zt=28&oh=00_AQJRcGmKVGbboPs0rgLgTki_KDvz5soj3ewtJPyq0XnebA&oe=6A9A4B93&bitrate=635794&tag=dash_h264-basic-gen2_1080p"
poster: "https://scontent-bru2-1.xx.fbcdn.net/v/t15.5256-10/743632818_1311024014433507_8835916666377948757_n.jpg?_nc_cat=104&ccb=1-7&_nc_sid=b07905&_nc_ohc=fC4lNNSNHM8Q7kNvwE0l4PZ&_nc_oc=AdorsiMxrwkYzq_4SfEJBllvN-cWawzYv9aj4lXfPtCRuewDLoaHdnOMXT5dFzdhyMw&_nc_zt=23&_nc_ht=scontent-bru2-1.xx&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&oh=00_AQLmzSIXWNWqbEwSEtbm2N7VtCgM1TWevmpz6hKLM259Cw&oe=6A9A5275"
source: "Источник: [ai.meta.com](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/)"
```

## Работа с компьютером

Модель справляется с рабочими процессами, которые проходят сразу в нескольких приложениях, когда информация в них меняется на ходу. Она сохраняет контекст во время продолжительных сессий, подстраивается под новые требования и осваивает незнакомые интерфейсы с минимальным участием человека.

Muse Spark 1.1 не просчитывает каждый шаг на рабочем столе отдельно. Она определяет, когда быстрее написать скрипт, а когда проще взаимодействовать с интерфейсом напрямую, а также может создавать группы действий для каждого этапа. В зависимости от ситуации модель пишет скрипты, нажимает элементы интерфейса или объединяет действия в пакеты.

В сценарии с организацией званого ужина модель сталкивается с новым контекстом уже во время заказа еды. Она замечает изменения в задаче и самостоятельно вносит необходимые обновления.

```video outside
src: "https://video-bru2-1.xx.fbcdn.net/o1/v/t2/f2/m412/AQNPq4qEiHzhxFVj3l0PySJJK-EGaHgtE2XSdJPkK4e1QCPpBEFy27NCOy1u3Pp8H4I4t-5M_t4oryHCpSPHAcTDqngEaLBHyhdqva_f2Bfg8Q.mp4?_nc_cat=107&_nc_sid=5e9851&_nc_ht=video-bru2-1.xx.fbcdn.net&_nc_ohc=Ap8NUqm8x4cQ7kNvwFtp7rF&efg=eyJ2ZW5jb2RlX3RhZyI6Inhwdl9wcm9ncmVzc2l2ZS5GQUNFQk9PSy4uQzMuMTkyMC5kYXNoX2gyNjQtYmFzaWMtZ2VuMl8xMDgwcCIsInhwdl9hc3NldF9pZCI6MTM4MjUzNDgzMDM4OTIzNSwiYXNzZXRfYWdlX2RheXMiOjUzLCJ2aV91c2VjYXNlX2lkIjoxMDYyNiwiZHVyYXRpb25fcyI6OTUsInVybGdlbl9zb3VyY2UiOiJ3d3cifQ%3D%3D&ccb=17-1&vs=94a28c6ee5638a63&_nc_vs=HBksFQIYRWZiX3Blcm1hbmVudC81NDRERTE5QTBCRDIzNzNGQjA2MkU1Nzg0OTM0RERBQV9tdF8xX3ZpZGVvX2Rhc2hpbml0Lm1wNBUAAsgBEgAVAhhAZmJfcGVybWFuZW50L0E4NDhEQ0M4NkVBRUJERkRBMkNFMzA5NjE4OEE5RkFGX2F1ZGlvX2Rhc2hpbml0Lm1wNBUCAsgBEgAoABgAGwKIB3VzZV9vaWwBMRJwcm9ncmVzc2l2ZV9yZWNpcGUBMRUAACbm36OXj9r0BBUCKAJDMywXQFfdT987ZFoYGmRhc2hfaDI2NC1iYXNpYy1nZW4yXzEwODBwEQB1AmWEpgEA&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&_nc_zt=28&oh=00_AQJ6dhhc27J8pKol0WbDB7U4VhDYQzYge1ta_qK3SXKURw&oe=6A9A7535&bitrate=556440&tag=dash_h264-basic-gen2_1080p"
poster: "https://scontent-bru2-1.xx.fbcdn.net/v/t15.5256-10/743118213_2070164470584140_1479919771579532235_n.jpg?_nc_cat=111&ccb=1-7&_nc_sid=b07905&_nc_ohc=P1U-ROn40jYQ7kNvwHdjgGy&_nc_oc=Adr7rVLQcegStadnnXUbl_V9ozFBUD-zBZfqSrO6s5kfDDvEfejYE9HGfr9kC3lFJKs&_nc_zt=23&_nc_ht=scontent-bru2-1.xx&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&oh=00_AQK9-B1mvSr4T99S4li1BbmFGgf3i2jOGblA3Po2BwK9yQ&oe=6A9A4C44"
source: "Источник: [ai.meta.com](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/)"
```

## Программирование

На реальных задачах с большими и сложными кодовыми базами Muse Spark 1.1 показала заметный прирост. Она умеет находить и исправлять сложные ошибки, добавлять функции в корпоративные системы и выполнять масштабные миграции кода. При создании веб-приложений и систем сквозного ответа на вопросы модель также существенно опережает первую Muse Spark.

Модель обучали плавно работать с разными средами запуска и справляться со сложными многошаговыми сценариями. Muse Spark 1.1 поддерживает распространённые возможности агентных инструментов для программирования: режим планирования, привязку к цели, делегирование подагентам и сжатие контекста.

В демонстрации OpenCode модель создаёт веб-приложение для чата, автоматически делает снимки экрана, находит видимые для пользователя ошибки, связывает их с соответствующими участками кода, исправляет проблему и проверяет результат. В этом процессе она объединяет программирование, мультимодальное понимание и вызов инструментов.

Разработчики и исследователи Meta уже используют Muse Spark 1.1 каждый день. На основном внутреннем бенчмарке программирования Meta модель заметно улучшила результат Muse Spark и сопоставима с ведущими альтернативами.

Исследователи также применяют её для автоматизации задач разработки и оценки моделей.

```figure
src: fig_0.jpg
caption: График масштабирования вычислений во время инференса для Muse Image
source: "Источник: [ai.meta.com](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/)"
```

В другой демонстрации, посвящённой DeepSWE и OpenCode, Muse Spark 1.1 проверяет себя на части заданий DeepSWE с разными уровнями рассуждения, а затем создаёт по результатам панель анализа.

```video outside
src: "https://video-bru2-1.xx.fbcdn.net/o1/v/t2/f2/m412/AQPngUirWseAuQWmHYIxg_pcua8iVY4VcYXrn45qHsP8la2K5bE0a-9XH282OX05zS8vB_MCvbSpcKFc4U9TCS1f8Q1XXjJDWnKTGvM1qvYuXw.mp4?_nc_cat=111&_nc_sid=5e9851&_nc_ht=video-bru2-1.xx.fbcdn.net&_nc_ohc=NLEIg50NG20Q7kNvwGTiuTQ&efg=eyJ2ZW5jb2RlX3RhZyI6Inhwdl9wcm9ncmVzc2l2ZS5GQUNFQk9PSy4uQzMuMTkyMC5kYXNoX2gyNjQtYmFzaWMtZ2VuMl8xMDgwcCIsInhwdl9hc3NldF9pZCI6MTAwODUyMjA3ODU1MDI1NywiYXNzZXRfYWdlX2RheXMiOjUyLCJ2aV91c2VjYXNlX2lkIjoxMDYyNiwiZHVyYXRpb25fcyI6MTA1LCJ1cmxnZW5fc291cmNlIjoid3d3In0%3D&ccb=17-1&vs=197de9114d35f64f&_nc_vs=HBksFQIYRWZiX3Blcm1hbmVudC9GMTQ0RDIwNkEwQTNDMEQ1NDk5MzUzQkUzNkU2RTQ4Ml9tdF8xX3ZpZGVvX2Rhc2hpbml0Lm1wNBUAAsgBEgAVAhhAZmJfcGVybWFuZW50Lzk4NDIzQUMyRDREQ0EwREEyREUxMkE5QUE2OUFGNDg2X2F1ZGlvX2Rhc2hpbml0Lm1wNBUCAsgBEgAoABgAGwKIB3VzZV9vaWwBMRJwcm9ncmVzc2l2ZV9yZWNpcGUBMRUAACbi4-uD28_KAxUCKAJDMywXQFpgAAAAAAAYGmRhc2hfaDI2NC1iYXNpYy1nZW4yXzEwODBwEQB1AmWEpgEA&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&_nc_zt=28&oh=00_AQJ-t29fTUERz2aNZF65MOhQ48nL4dyBm4YEoUIqDLL25g&oe=6A9A6B25&bitrate=922253&tag=dash_h264-basic-gen2_1080p"
poster: "https://scontent-bru2-1.xx.fbcdn.net/v/t15.5256-10/741719696_1201872165411641_4625783731183425866_n.jpg?_nc_cat=105&ccb=1-7&_nc_sid=b07905&_nc_ohc=DtPCgD-vekkQ7kNvwHOYcSF&_nc_oc=AdqHGxnHG3aw7y-a9eD3HU-zfwpBvTvM6kte81TYTTSqe-RSNyzG0SDH5p3F0h9p0v0&_nc_zt=23&_nc_ht=scontent-bru2-1.xx&_nc_gid=YzsRucuoUt7wrweS0yEdIw&_nc_ss=7820f&oh=00_AQLoFsyHeQrPCuwTyTkuNJt4RQZGZG8DNYVg2YBL1XduyQ&oe=6A9A72B1"
source: "Источник: [ai.meta.com](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/)"
```

## Мультимодальные возможности

Помимо программирования и агентных функций, Muse Spark 1.1 работает с визуальной информацией, мультимодальным рассуждением и инструментами. Она взаимодействует с реальным окружением и создаёт результаты, связанные с исходными данными. Среди её возможностей Meta выделяет генерацию артефактов из изображения в код, подробные описания изображений и видео, а также выполнение агентных процессов в мультимодальных сценариях.

Мультимодальные функции особенно полезны там, где восприятие и действие должны идти вместе. Модель анализирует изображение и звук, сохраняет детали на протяжении длительного рабочего процесса и использует их, когда действует за пользователя на компьютере.

В сценарии с Facebook Marketplace модель получает видео, снятое на смартфон, выбирает из него подходящие фотографии, анализирует товар, открывает браузер пользователя и самостоятельно создаёт объявление на Facebook Marketplace.

## Безопасность

До выпуска Meta провела расширенные проверки безопасности в соответствии с передовой системой масштабирования ИИ. Эта система определяет набор оценок, модели угроз и пороги, необходимые для развёртывания наиболее передовых моделей компании.

Проверки по всем категориям рисков для передовых моделей — химическим и биологическим угрозам, кибербезопасности и потере контроля — показали, что Muse Spark 1.1 остаётся в безопасных пределах. Модель устойчива к прямым попыткам взлома и косвенным атакам через недоверенные данные, внедрение запросов и атаки с использованием запроса разработчика.

По данным Meta, это также связано с более высокой устойчивостью к атакам, меньшим числом галлюцинаций и сниженной склонностью соглашаться с пользователем вопреки фактам. Полное описание мер безопасности опубликовано в отчёте об оценке Muse Spark 1.1.

## Meta Model API

Впервые разработчики могут начать работать с Muse Spark 1.1 через новый Meta Model API, который сейчас находится в стадии публичного предварительного доступа. Ранние партнёры Meta называют модель полноценной основой для ИИ-агентов: они отмечают работу с длинным контекстом, программирование и рассуждение, необходимые для масштабных агентных нагрузок.

Партнёры отдельно выделяют сочетание контекстного окна на миллион токенов, поддержки изображений, видео и PDF, встроенного поиска с цитатами, рассуждения, программирования, структурированного вывода и параллельного вызова инструментов. По их оценке, всё это собрано в совместимом с OpenAI наборе.

В Cline отметили, что Muse Spark подходит для агентного программирования: модель хорошо работает с инструментами, а её стоимость позволяет запускать реальные задачи по программированию в большом масштабе. Именно поэтому разработчики Cline получили к ней ранний доступ.

В Box сообщили, что на корпоративном наборе заданий компании Muse Spark показала возможности, сопоставимые с ведущими передовыми моделями. Там также отметили её работу со структурированными процедурными процессами в профессиональных услугах, государственном секторе и промышленности. Yashodha Bhavnani, вице-президент по продуктам ИИ в Box, назвала это подходящим вариантом для организаций.

Разработчик OpenClaw, в свою очередь, положительно оценил Muse Spark как модель для запуска ИИ-агентов, отдельно упомянув её скорость и возможности.

Meta сообщила, что продолжает обучать более производительные модели и позже расскажет о них подробнее.
