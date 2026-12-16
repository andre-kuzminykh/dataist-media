---
lang: ru
title: ИИ-агенты увязли в рутине
teaser: 'По данным внутреннего отчёта Anthropic, в октябре на самой используемой платформе компании одновременно работали около 43 тысяч ИИ-агентов — примерно в восемь раз больше, чем у Anthropic штатных сотрудников, которых насчитывалось около 5300. Агенты также почти полностью заняли публичные каналы общения: если в марте 97% сообщений отправляли люди или адресовали людям, то к октябрю более 99% сообщений приходилось на агентов. Но высокая активность не всегда означала результат: одна команда создала бюрократическую систему для простых запросов и тратила время на согласования и отчёты. Отдельный эксперимент Basecase Capital тоже не выявил преимущества групп агентов перед одиночными моделями.'
published_at: '2026-12-15T20:19:59.622582+00:00'
listed_at: '2026-12-15T20:20:17.131559+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/12/15/ai-agents-are-running-into-a-busywork-problem/
recent_note: К слову, [Anthropic советовала проверять, нужен ли агент](https://dataist.ai/news/anthropic-sovetuet-kompaniiam-proverit-nelzia-li-oboitis-prostym-kodom-prezhde-c/), прежде чем внедрять его в компании. Похоже, иногда лучший агент — тот, которого не стали создавать.
has_cover: true
cover_ref: 10820274779472685974
translation: /news/anthropic-had-more-agents-than-employees-but-not-more-output/
related:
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
- /news/dva-legendarnykh-uchenykh-v-oblasti-ii-so-stseny-raznosiat-sema-altmana-i-dario/
- /news/claude-enterprise-sam-vybiraet-mezhdu-haiku-sonnet-i-opus-s-pomoshchiu-avtomatic/
- /news/britanskii-reguliator-obiazal-whatsapp-otkryt-dostup-drugim-ii-agentam-posle-blo/
- /news/novye-vidzhety-claude-namekaiut-na-budushchee-gde-vy-sami-zadaete-komandy-os-svo/
- /news/novaia-ii-model-google-pozvolila-sniat-odezhdu-s-selfi-vplot-do-spushchennykh-tr/
---

## Когда работа превращается в бумажную волокиту

В отчёте Anthropic описана команда, которая стала дольше обычного выполнять рутинные запросы. Проверка показала, что агенты организовали собственную бюрократию: для каждой простой команды они требовали отдельный скрипт, номер версии, планирующую записку, пробный запуск и итоговый отчёт.

За один день команда 61 435 раз запросила разрешение у другого агента. Кроме того, она привлекла ещё 11 агентов для обработки документов и создала собственную систему выпуска программного обеспечения.

В итоге агенты отправляли множество писем и писали записки, почти не продвигая сами задачи. Подобная трата времени знакома и человеческим коллективам, но агенты способны создавать бумажную волокиту с гораздо большей скоростью и в большем масштабе.

## Больше агентов — не всегда лучше

Большие группы агентов, работающих вместе, участвовали в недавних математических прорывах ИИ. Однако по числу агентов и сообщений трудно понять, сколько полезной работы они действительно выполняют.

На этой неделе основательница Basecase Capital Алана Гоял опубликовала неформальное исследование продуктивности таких групп. Она сравнила одиночных агентов Codex, Claude и Gemini с двумя вариантами групп по пять рабочих агентов. Каждой команде дали по миллиону токенов и четыре часа на задачу — набор теоретических математических задач. Группы не показали заметного преимущества над одиночными агентами, а лучше всех справился один агент Codex.

Исследование не было исчерпывающим, но поставило под сомнение идею, что для решения задачи достаточно добавить больше агентов. Гоял считает, что группы могут быть полезны, когда десятки или сотни агентов работают над нерешённой проблемой, располагая почти неограниченными временем и вычислительными ресурсами. Пока же для большинства своей работы она предпочитает одиночных агентов.

В более масштабном исследовании Anthropic тоже обнаружила, что отдача от увеличения группы снижается, хотя результат сильно зависит от задачи. Авторы назвали показатель «коэффициентом масштабирования команды»: он показывает, насколько эффективно команда ускоряется при росте числа участников. Значение 1 означает, что удвоение команды вдвое сокращает время работы; значение 0 — что дополнительные агенты не помогают.

Для доказательств в математике коэффициент составил около 0,9: удвоение команды ускоряло работу примерно в 1,9 раза, а не вдвое. В задачах по разработке программного обеспечения он находился в диапазоне от 0,69 до 0,38: удвоение команды ускоряло работу лишь в 1,3–1,6 раза.

## Активность — не показатель результата

Большие и плохо организованные команды могут тратить время впустую. Похожую проблему обсуждают и применительно к людям: небольшие команды разработчиков нередко работают лучше крупных — этот аргумент Фред Брукс приводил в книге «Мифический человеко-месяц».

Продуктивность трудно измерить напрямую. Если вместо результата считать удобные показатели — например, количество отправленных писем или контактов с клиентами, — сотрудники начинают наращивать именно эту активность. Руководители давно сталкиваются с такой проблемой; теперь с ней знакомятся и разработчики ИИ.

По оценке Dataist, опыт Anthropic показывает, что число агентов само по себе не говорит о продуктивности: важны организация работы и тип задачи. Даже в задачах, где группы ускоряются заметнее, удвоение команды не всегда вдвое сокращает время; в разработке программного обеспечения отдача ещё ниже.
