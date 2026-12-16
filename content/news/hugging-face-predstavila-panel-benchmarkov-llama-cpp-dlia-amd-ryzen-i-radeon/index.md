---
lang: ru
title: Hugging Face представила панель бенчмарков llama.cpp для AMD Ryzen и Radeon
teaser: 'На Hugging Face появился открытый бенчмарк llama.cpp для процессоров AMD Ryzen и видеокарт Radeon. Панель показывает скорость обработки входных токенов и генерации текста для разных сборок llama.cpp, моделей и форматов квантования. Данные и сценарии тестирования доступны публично: результаты можно сравнивать между сборками, изучать производительность локального инференса и использовать для собственных графиков.'
published_at: '2026-11-26T12:07:53.233945+00:00'
listed_at: '2026-11-26T12:08:11.528387+00:00'
category: ai
score: 0.8
source: https://huggingface.co/blog/ggml-org/llamacpp-amd-bench
has_cover: true
cover_ref: 2328742921636501921
translation: /news/hugging-face-launches-llama-cpp-benchmark-for-ryzen-and-radeon/
related:
- /news/britanskii-finansovyi-reguliator-pozhalovalsia-meta-otkazalas-predostavit-muse-d/
- /news/novoe-pokolenie-bionicheskikh-ruk-uzhe-zdes-i-oni-umeiut-chuvstvovat/
- /news/desiatki-del-v-anglii-i-uelse-v-2026-godu-zatronulo-neraskrytoe-ispolzovanie-ii/
- /news/s-p-rassmatrivaet-vozmozhnost-ponizit-reiting-nvidia-iz-za-slabogo-upravleniia-i/
- /news/glava-anthropic-dario-amodei-doverit-ii-upravlenie-obshchestvom-plokhaia-ideia/
- /news/ogranicheniia-ssha-na-dostup-k-chipam-i-borba-s-distilliatsiei-po-soobshcheniiam/
- /news/openai-posle-obedineniia-chat-i-work-samye-aktivnye-polzovateli-chatgpt-mogut-by/
- /news/openai-khochet-zasluzhit-doverie-kompanii-k-rabote-s-chuvstvitelnymi-dannymi-obe/
- /news/gde-uchenye-provodiat-granitsu-dlia-ii-agentov/
- /news/genprokurory-shtatov-vystupili-protiv-planov-character-ai-prodat-lichnye-perepis/
- /news/google-research-otsenila-naskolko-ii-assistenty-umeiut-rassuzhdat-o-sotsialnykh/
- /news/niu-iork-zapretil-igrushki-s-ii-v-tom-chisle-obshchaiushchiesia-s-detmi-cherez-i/
- /news/amazon-i-meta-vedut-peregovory-chtoby-razblokirovat-ii-agenta-muse-v-internet-ma/
- /news/kak-darpa-predlozhila-komandam-podkliuchit-robotov-k-sortirovke-postradavshikh-p/
- /news/slishkom-iskusstvenno-ii-pomozhet-vernut-golos-dzhona-motsona-v-futbolnyi-simuli/
- /news/issledovanie-anthropic-slozhnee-vsego-vnedriat-ii-na-rabote-ne-iz-za-obucheniia/
- /news/microsoft-obiavila-krasnyi-kod-posle-masshtabnogo-sboia-i-rasschityvaet-chto-bol/
- /news/eidan-odin-iz-tysiach-studentov-kotorym-prikhoditsia-ustno-zashchishchat-diplomn/
- /news/ii-agenty-upravliaiut-chastiu-vychislenii-deepmind-dlia-eksperimentov-s-gemini-n/
- /news/paralleli-mezhdu-nvidia-i-enron-stanoviatsia-po-nastoiashchemu-strannymi/
---

## Что показывает панель

В боковой панели Configuration можно выбрать оборудование, модель и сборку llama.cpp. Сейчас доступны Radeon 8060S (gfx1151) и Radeon AI Pro R9700S (gfx1201).

Во вкладке Overview графики сравнивают форматы квантования для выбранных оборудования, модели и сборки. Build history показывает результаты PP512 и TG128 во всех записанных сборках для выбранных параметров. Во вкладке Context scaling можно проследить, как меняется скорость генерации токенов при увеличении уже имеющегося контекста.

В бенчмарке два отдельных теста, оба измеряются в токенах в секунду. PP512 проверяет обработку 512 входных токенов без генерации, а TG128 — генерацию 128 токенов без предварительного контекста. В обоих случаях тест начинается с глубины контекста `n_depth=0`, а на графиках показана средняя скорость `avg_ts`. Это типовые нагрузки для сравнения; вкладка Context scaling дополнительно показывает скорость генерации при растущем контексте.

```chips
PP512 | TG128 | Context scaling
```

## Как проводят тесты

Проверяют готовые исполняемые файлы, распространяемые через `llama-install.sh` — проект сборки и установки, связанный с llama.app. Публичные процессы тестирования для gfx1151 и gfx1201 запускаются еженедельно. Они используют стандартные тесты утилиты `llama-bench`, с включённым и выключенным Flash Attention; для каждой конфигурации выполняют 10 повторов.

Список моделей меняется. Сейчас в нём есть Inkling 2 Mini, Qwen, Gemma, gpt-oss и модели LFM. Набор охватывает плотные архитектуры и архитектуры со смесью экспертов. Среди доступных форматов GGUF — Q4_K_M, Q8_0, другие варианты квантования, а также форматы с более высокой точностью BF16 и F16.

## Как изучить и использовать результаты

Панель получает данные напрямую из общедоступного хранилища `ggml-org/install.sh-benches-data` на Hugging Face. Ссылка на источник рядом с заголовком графика открывает папку выбранных сборки, оборудования и модели.

Стандартные результаты хранятся в файлах вида `<build>/<hardware>/<model>/<quant>.jsonl`. Для тестов с изменением контекста используется файл `<quant>-tg.jsonl` в той же папке. Эти данные можно изучать, строить по ним собственные графики и сопоставлять с результатами локального запуска.

Команда AMD предоставила тестовую инфраструктуру и помогла проверить настройку. Авторы панели предлагают сообщать, какие модели и сценарии нагрузки стоит добавить.

По оценке Dataist, открытая структура результатов позволяет проверять не только итоговые цифры, но и устройство самих тестов. При этом панель охватывает конкретные модели, сборки и конфигурации оборудования: её результаты полезны для сравнения внутри этого набора, но не дают универсальной оценки производительности AMD.
