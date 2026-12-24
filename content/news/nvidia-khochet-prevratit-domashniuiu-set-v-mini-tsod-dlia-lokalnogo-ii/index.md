---
lang: ru
title: Nvidia хочет превратить домашнюю сеть в мини-ЦОД для локального ИИ
teaser: 'Nvidia представила открытый инструмент PAIR (персональный маршрутизатор ИИ), который распределяет локальные ИИ-запросы между всеми доступными устройствами домашней сети. Виртуальный маршрутизатор работает между Ollama или LM Studio и компьютерами пользователя: ему не нужно менять ИИ-агентов или приложения, а вместо перегрузки одной видеокарты PAIR отправляет запросы на свободные машины и собирает результаты. В демонстрации система из трёх устройств выполнила задачу с пятью подагентами менее чем за 9 минут — против 18 минут на одном ноутбуке.'
published_at: '2026-09-04T08:37:44.695878+00:00'
listed_at: '2026-09-04T08:38:23.909880+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/nvidia-wants-your-home-network-to-work-like-a-mini-data-center-for-local-ai/
has_cover: true
cover_ref: 3071742005681466025
translation: /news/nvidias-pair-beta-pools-home-gpus-apple-m4-macs-included/
robots: max-image-preview:large
topics:
- agents
- vision
related:
- /news/za-neappetitnymi-meniu-sozdannymi-ii-problema-odinakovosti/
- /news/crusoe-po-soobshcheniiam-privlekla-3-mlrd-pri-otsenke-v-30-mlrd/
- /news/accel-po-soobshcheniiam-mozhet-vozglavit-raund-thinking-machines-na-1-mlrd-otsen/
- /news/abliteration-ai-stroit-biznes-na-sniatii-zashchitnykh-ogranichenii-s-ii/
- /news/perenos-obucheniia-dlia-genomnogo-prognozirovaniia-v-nedopredstavlennykh-populia/
- /news/toronto-blue-jays-vysmeiali-za-ii-khalturu-v-reklame-nestle-vydannuiu-za-rabotu/
- /news/sotni-chelovek-u-kholiruda-potrebovali-priostanovit-bum-data-tsentrov-v-shotland/
- /news/openai-otkazalas-ot-klienta-na-milliard-dollarov-chtoby-ne-sviazyvatsia-s-ilonom/
- /news/mir-pogruzilsia-v-khaos-chatgpt-claude-i-grok-vnezapno-rukhnuli-nakonets-to-ia-v/
- /news/ollie-rasschityvaet-chto-aktsent-na-privatnosti-pomozhet-emu-vyigrat-gonku-ii-po/
- /news/rubezh-konnektomiki-sostavlena-polnaia-karta-mozga-samtsa-plodovoi-mushki/
- /news/ii-sistemy-obrashchaiutsia-k-filosofam-i-uchenym-s-voprosami-o-sobstvennom-sozna/
- /news/novaia-pogodnaia-ii-model-google-zabyt-zont-bolshe-ne-opravdanie/
- /news/claude-fable-5-1-rasshifrovala-poslanie-roialistov-skrytoe-u-vsekh-na-vidu-s-165/
- /news/poka-ostalnaia-ekonomika-rushitsia-obem-deneg-khlynuvshikh-v-data-tsentry-porazh/
- /news/nvidia-podtverdila-pokupku-hugging-face-za-129-mlrd/
- /news/john-lewis-zapustit-na-youtube-tok-shou-chtoby-chashche-popadat-v-poisk-ii/
- /news/nvidia-rtx-spark-superchip-pervye-ii-pk-uzhe-poiavilis/
- /news/luchshii-sposob-issledovat-lunnye-kratery-gigantskii-robot-shar/
- /news/meta-s-muse-spark-1-3-podbiraetsia-k-vershine-i-obkhodit-konkurentov-po-tsene/
---

PAIR автоматически находит совместимые устройства в сети и защищает обмен данными между ними с помощью шифрования MTLS. Инструмент поддерживает:

```cards
- GeForce RTX 20-й серии и новее;
- рабочие станции RTX Pro;
- DGX Spark;
- компьютеры на чипах Apple, начиная с M4.
```

```video
embed: "https://www.youtube-nocookie.com/embed/GjGM-ZKQMa0"
title: "NVIDIA PAIR: демонстрация Hermes 5-Subagent"
caption: "NVIDIA PAIR: демонстрация Hermes 5-Subagent"
source: "Источник: [the-decoder.com](https://the-decoder.com/nvidia-wants-your-home-network-to-work-like-a-mini-data-center-for-local-ai/)"
```

Бета-версия PAIR доступна для Windows, macOS и Linux. Инструмент продолжает стратегию NVIDIA по более тесной интеграции открытых ИИ-инструментов с собственным оборудованием — такой же подход отражает покупка Hugging Face за $12,9 млрд.
