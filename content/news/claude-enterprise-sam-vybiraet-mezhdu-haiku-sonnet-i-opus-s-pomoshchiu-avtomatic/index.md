---
lang: ru
title: Claude Enterprise сам выбирает между Haiku, Sonnet и Opus с помощью автоматического маршрутизатора моделей
teaser: 'Anthropic добавила в Claude Enterprise бета-режим Auto: он анализирует первое сообщение и выбирает модель и уровень рассуждений для чата. Простые задачи, например исправление грамматики, направляются в Haiku 5.5, повседневная работа — в Sonnet 5.5, а многошаговые или ответственные задачи — в Opus 5.5. Администратор организации, которой доступна функция, должен включить Auto; после этого режим становится настройкой по умолчанию, хотя пользователи могут вручную выбрать другую модель.'
published_at: '2026-12-15T14:07:35.920493+00:00'
listed_at: '2026-12-15T14:07:57.085150+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/claude-enterprise-gets-an-automatic-model-router-that-picks-between-haiku-sonnet-and-opus/
recent_note: К слову, недавно советовали использовать Claude для повторяющихся рабочих задач — например, [искать медленные процессы и связывать сервисы](https://dataist.ai/news/5-zaprosov-k-claude-kotorye-vdvoe-sokratiat-vashu-rabochuiu-nagruzku/). Теперь часть выбора модель может взять на себя. Кажется, удобство здесь упирается в настройки организации.
has_cover: true
cover_ref: 8132460017217267760
translation: /news/claude-enterprise-chooses-between-haiku-sonnet-and-opus/
related:
- /news/britanskii-reguliator-obiazal-whatsapp-otkryt-dostup-drugim-ii-agentam-posle-blo/
- /news/novye-vidzhety-claude-namekaiut-na-budushchee-gde-vy-sami-zadaete-komandy-os-svo/
- /news/novaia-ii-model-google-pozvolila-sniat-odezhdu-s-selfi-vplot-do-spushchennykh-tr/
- /news/ii-nauchil-robotov-dumat-teper-im-nuzhno-nauchitsia-dvigatsia/
- /news/bernem-planiruet-vnedrit-ii-vo-vse-gosuslugi-i-otrasli-ekonomiki-velikobritanii/
- /news/oracle-ne-obrashchaet-vnimaniia-na-skeptikov-i-zaiavliaet-chto-polnostiu-profina/
- /news/reklama-v-generativnom-poiske-prineset-229-mlrd-v-2027-godu/
- /news/kara-privlekla-82-mln-chtoby-okhlazhdat-chipy-dlia-ii-iskusstvennymi-almazami/
- /news/veteran-google-uvolilsia-v-znak-protesta-i-opublikoval-priamoe-pismo-obiasnivshe/
- /news/apple-v-poslednem-obnovlenii-po-ne-budet-siri-recap-i-live-rewind/
- /news/seed3d-3-0-ot-bytedance-sozdaet-3d-obekty-s-geometriei-4k-i-teksturami-8k/
- /news/perplexity-privlekla-finansirovanie-pri-otsenke-v-35-mlrd-pri-uchastii-nvidia/
- /news/kak-analiz-dnk-i-ii-mogut-pomoch-raskryt-ubiistvo-dzhonbenet-remsi/
- /news/krestnyi-otets-ii-preduprezhdaet-gotovtes-k-krakhu-bankov/
- /news/apple-dobavila-chatgpt-gemini-i-claude-v-homeview-teper-siri-ne-odinoka/
- /news/openai-predstavila-skydive-golosovogo-agenta-kotoryi-nepreryvno-upravliaet-vsem/
- /news/openai-vstraivaet-agentskii-rezhim-work-v-obychnyi-chat-chatgpt/
- /news/kitai-vdrug-vserez-vstrevozhilsia-iz-za-ii/
- /news/esli-bernem-proignoriruet-ii-zakhvat-rynka-truda-on-privedet-nas-ot-neoliberaliz/
- /news/kak-ii-meniaet-sposoby-zarabotka-roznichnykh-setei-richard-kestenbaum/
---

## Как работает автоматический выбор

Обычно модель, выбранная для чата, используется до конца переписки. Если переключить её на середине разговора, обработка всей беседы начинается заново и обходится дороже.

По результатам тестов Anthropic, общие расходы при включённом Auto оставались примерно на прежнем уровне, но менялись от организации к организации. Те, у кого по умолчанию стояли Sonnet или Haiku, как правило, платили немного больше.

Auto доступен только в новом интерфейсе, который объединяет чат и Cowork. Им не могут пользоваться организации с нулевым хранением данных, конфигурацией, подготовленной для HIPAA, или самостоятельно управляемыми ключами шифрования.

## OpenAI меняет подход к автоматическому выбору

OpenAI несколько раз меняла решение об автоматическом подборе моделей. В декабре 2025 года компания убрала маршрутизатор, добавленный с GPT-5 для бесплатных пользователей и подписчиков за $5. В сентябре 2026 года автоматическое переключение на режим рассуждений стало недоступно в Plus и Pro.

В понедельник OpenAI начала возвращать эту возможность для Plus, Pro и Business. Теперь ChatGPT автоматически меняет только уровень рассуждений, но не выбирает другую модель.

По оценке Dataist, Auto в Claude Enterprise упрощает выбор модели, но не избавляет организации от ограничений по доступу: режим работает только в новом интерфейсе и недоступен при некоторых настройках хранения данных и шифрования. Расходы тоже могут различаться — в тестах Anthropic они зависели от организации и прежней модели по умолчанию.
