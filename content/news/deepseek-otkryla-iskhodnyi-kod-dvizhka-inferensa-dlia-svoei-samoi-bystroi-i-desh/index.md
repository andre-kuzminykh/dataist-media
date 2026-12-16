---
lang: ru
title: Deepseek открыла исходный код движка инференса для своей самой быстрой и дешёвой модели ИИ
teaser: 'Deepseek выложила в открытый доступ DeepInfer — собственный фреймворк инференса, который помогает модели V4.1-Flash быстро отвечать на запросы при высокой нагрузке. Код опубликован по лицензии Apache 2.0. Компания также выпускает инструмент deepseek-recipe, воспроизводящий обработку токенов в официальном API Deepseek: благодаря этому самостоятельно запущенные модели должны работать так же, как через API. Deepseek рассчитывает помочь сообществу снизить расходы на вычисления и энергопотребление. Одновременно релиз усиливает ценовое давление на OpenAI и Anthropic.'
published_at: '2026-10-20T21:13:32.678935+00:00'
listed_at: '2026-10-20T21:13:45.269385+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/deepseek-open-sources-the-inference-engine-that-powers-its-fastest-and-cheapest-ai-model/
has_cover: true
cover_ref: 1174384187180222992
translation: /news/deepseek-opens-its-v4-1-flash-inference-engine-to-developers/
related:
- /news/ii-agent-muse-ot-meta-slil-lichnuiu-perepisku-i-dokumenty-polzovatelei/
- /news/teper-v-chatgpt-mozhno-zashchitit-perepiski-kodom-ili-biometriei/
- /news/amerikantsy-seichas-vy-mozhete-osadit-tekhnobrooligarkhov/
- /news/openai-gpt-6-zametno-luchshe-spravliaetsia-so-starymi-iazykami-programmirovaniia/
- /news/krupnyi-zastroishchik-data-tsentrov-arendoval-plavuchuiu-tiurmu-dlia-rabochikh-p/
- /news/anthropic-usilila-zashchitu-claude-ot-atak-distilliatsii/
- /news/google-prisoedinilas-k-amazon-v-borbe-za-razrabotchikov-ii-prilozhenii-oplot-nvi/
- /news/elevenlabs-vypustila-dve-modeli-preobrazovaniia-rechi-v-rech-dlia-dialogov-s-ii/
- /news/claude-prolozhila-dlia-marsokhoda-pervyi-marshrut-na-marse-splanirovannyi-ii/
- /news/erik-shmidt-kak-soobshchaetsia-vladeet-primerno-vdvoe-menshei-dolei-anthropic-ch/
- /news/ia-tekhnicheskii-direktor-ii-vse-eshche-nuzhdaetsia-v-vashei-ekspertize/
- /news/sem-altman-kak-soobshchaetsia-predlozhil-tri-stsenariia-bezopasnosti-ii-odin-iz/
- /news/hugging-face-torchtpu-zapuskaem-pytorch-na-tpu-nativno/
- /news/project-deal-anthropic-proverila-kak-claude-vedet-sebia-na-vnutrennem-rynke/
- /news/muse-ot-meta-nabrala-10-mln-skachivanii-v-ssha-za-40-dnei-takoi-rubezh-pokorili/
- /news/mistral-ai-vypustila-voxtral-3-polnyi-stek-golosovykh-ii-agentov-kotorye-slushai/
- /news/altk-evolve-kak-obuchennaia-pamiat-vyvodit-model-bez-peredovykh-ii-vozmozhnostei/
- /news/stsenarii-budushchego-nashei-ekonomiki/
- /news/amulia-vishvanat-byvshaia-sotrudnitsa-nvidia-i-nyneshnii-venchurnyi-investor-fiz/
- /news/rasteniia-peredaiut-signaly-s-pomoshchiu-elektrichestva-startap-sozdal-ii-model/
---

## Как устроен DeepInfer

Инференс — это этап, на котором обученная модель обрабатывает запросы и генерирует ответы. DeepInfer — программное обеспечение для обслуживания моделей, которое позволяет V4.1-Flash отвечать быстро и в больших масштабах.

Фреймворк построен на основе vLLM. В него входят оптимизированные вычислительные ядра, распределённая обработка на нескольких чипах и ускоренные методы генерации текста. Код для будущих моделей Deepseek компания тоже будет выпускать в открытый доступ.

Отдельно Deepseek публикует `deepseek-recipe`. Инструмент повторяет обработку токенов в официальном API компании, чтобы модели на самостоятельно настроенной инфраструктуре работали так же, как при обращении через API.

## Давление на конкурентов

Модели Deepseek уже обходятся очень дёшево, а DeepInfer позволяет дополнительно снизить стоимость их запуска. Компания заявила в X, что хочет помочь сообществу уменьшить расходы на вычисления и энергопотребление, а также сделать ИИ доступнее.

Релиз усиливает ценовую конкуренцию для западных поставщиков, таких как OpenAI и Anthropic. На фоне соперничества Китая и США в сфере ИИ этот шаг может иметь и политическую мотивацию. Если западные ИИ-компании не достигнут целевых показателей роста, это создаст риски для экономики США и других стран.
