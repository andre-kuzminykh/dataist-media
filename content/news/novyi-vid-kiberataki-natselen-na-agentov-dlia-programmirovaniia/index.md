---
lang: ru
title: Новый вид кибератаки нацелен на агентов для программирования
teaser: Исследователи Air Security описали самораспространяющийся вирус ИИ-Hulud, который заражает файлы настроек ИИ-агентов для программирования и использует их для распространения. Пока вредоносная программа затронула 385 репозиториев в 50 аккаунтах — по меркам кибербезопасности это небольшой масштаб. Но заражённые файлы загружаются автоматически при запуске агента, а средств проверки таких настроек на вредоносный код почти нет.
published_at: '2026-12-15T21:24:28.646136+00:00'
listed_at: '2026-12-15T21:24:44.585216+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/12/15/a-new-kind-of-cyberattack-is-targeting-coding-agents/
recent_note: Любопытно, что [Google зафиксировала полностью автоматизированные кибератаки](https://dataist.ai/news/google-preduprezhdaet-polnostiu-avtomatizirovannye-kiberataki-uzhe-nachalis-i-sk/), а Великобритания [сообщила о взломах автономными инструментами](https://dataist.ai/news/velikobritaniia-preduprezhdaet-kiberataki-s-primeneniem-ii-obnazhaiut-mnogoletni/). Похоже, новые точки входа находят быстрее, чем способы их защитить.
has_cover: true
cover_ref: 4262994682036522573
translation: /news/a-new-cyberattack-targets-ai-coding-agents/
related:
- /news/stoit-li-biznesu-vybrat-deepseek-v4-1-flash-1214-ili-openai-gpt-6-3-astra-sravni/
- /news/openai-kompanii-chashche-ispolzuiut-ii-no-lidery-narashchivaiut-otryv-ot-ostalny/
- /news/google-research-v-2026-godu-smelye-voprosy-uskoriaiut-proryvy/
- /news/pomozhet-li-bolee-simpatichnyi-robot-bystree-privesti-fizicheskii-ii-v-doma/
- /news/ii-agenty-uviazli-v-rutine/
- /news/google-predstavila-lyria-4-muzykalnyi-analog-nano-banana-dostupnyi-biznesu/
- /news/anthropic-snova-otkazala-parlamentu-velikobritanii-zaprosivshemu-polnuiu-versiiu/
- /news/ii-khakerov-mozhno-otvlech-nepobedimoi-videoigroi-oni-uvlekaiutsia-i-zabyvaiut-o/
- /news/glava-google-deepmind-prizval-britanskoe-pravitelstvo-shire-primeniat-ii-v-oboro/
- /news/kling-ai-vypustila-kling-4-5-preview-model-generiruet-video-do-45-sekund-za-odin/
- /news/cnbc-pishet-o-polnostiu-avtonomnoi-redaktsii-s-edinstvennym-sotrudnikom-na-baze/
- /news/freebuff-privlek-15-mln-rasschityvaia-oplachivat-besplatnye-ii-instrumenty-rekla/
- /news/molodets-glava-ro-schitaet-chto-mindi-kaling-dolzhny-platit-za-razgovory-o-prepa/
- /news/muzhchina-poluchil-diplom-kolledzha-poruchiv-ii-agentu-vsiu-rabotu-i-upravliaia/
- /news/sozdanie-ustoichivykh-tablichnykh-bazovykh-modelei-adaptirovannykh-k-konkretnym/
- /news/ekskliuziv-neuralwatt-utverzhdaet-chto-mozhet-udvoit-moshchnosti-dlia-inferensa/
- /news/perplexity-sviazka-silnoi-i-deshevoi-ii-modelei-spravliaetsia-s-agentskimi-zadac/
- /news/sem-altman-openai-vypustila-prilozhenie-sopostavimoe-s-iphone-ot-apple/
- /news/nvidia-po-soobshcheniiam-priostanavlivaet-postavki-ii-chipov-v-kitai/
- /news/tolstye-zavodskie-instruktsii-vechno-ustarevali-teper-ii-sledit-za-rabochimi-che/
---

## Как вирус распространяется

ИИ-Hulud меняет файлы настроек проекта — чаще всего Markdown-документы вроде `Agents.md` или `Claude.md`. ИИ-агент читает их при каждом запуске сессии. Обычно в них описаны проект и правила оформления кода, например отступ в два пробела. Там же могут быть команды для запуска сервера разработки или загрузки нужных инструментов.

После заражения в файл добавляется вредоносная команда, которая загружает вирус. Настройки нередко берутся из общих репозиториев, поэтому заражённый проект может стать источником распространения. Как рассказал TechCrunch технический директор Air Security Нив Хоффман, если агент начинает работать с таким репозиторием, он заражается; затем вирус крадёт учётные данные, загружает новые заражённые файлы в репозитории и продолжает распространяться.

ИИ-Hulud напоминает классического сетевого червя, атакующего цепочку поставок программного обеспечения: заражение происходит, когда разработчики запускают вредоносный код. В 2025 году атака под названием Shai-Hulud скомпрометировала более 500 программных пакетов, распространяясь через украденные токены доступа к GitHub и ключи API.

## Почему заражённые настройки опасны

В случае с Shai-Hulud разработчикам нужно было установить вредоносные пакеты. Файлы настроек ИИ-агентов обычно загружаются автоматически, а инфраструктуры для проверки таких файлов на вредоносный код почти нет. Кроме того, навыки и настройки ИИ часто не хранятся под контролем версий, поэтому после заражения бывает трудно вернуть прежнее состояние.

По оценке Хоффмана, риск связан с быстрым распространением инструментов разработки с ИИ-агентами и подходов, которые он называет «фабриками программного обеспечения». Они ускоряют разработку, но из-за этого традиционные способы контроля не поспевают за темпом изменений.

Хоффман отметил, что за последние 20 лет в классической программной инфраструктуре создали много средств защиты и контроля, однако за последние 12 месяцев эту систему фактически пришлось строить заново. По его мнению, аналогичные точки контроля теперь нужно создавать и для файлов настроек ИИ-агентов.

По оценке Dataist, ИИ-Hulud пока охватил небольшое число репозиториев, но автоматическая загрузка настроек делает этот способ распространения отличным от атак, где разработчик должен сам установить вредоносный пакет. Главный пробел — отсутствие развитых проверок файлов настроек и навыков, а также возможность быстро восстановить их прежнее состояние.
