---
lang: ru
title: Google утверждает, что EmbeddingGemma 2 превосходит конкурентов вдвое крупнее по размеру
teaser: Google представила EmbeddingGemma 2 — открытую модель, которая превращает текст, изображения, видео, аудио и код в числовые векторы. Так проще находить похожий контент и сравнивать его. В модели 740 млн параметров; Google утверждает, что это самая компактная модель такого типа и что на бенчмарках мультимодальных эмбеддингов она превосходит конкурирующие модели размером до двух раз больше.
published_at: '2026-10-06T20:20:25.493645+00:00'
listed_at: '2026-10-06T20:20:47.630945+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/google-claims-embeddinggemma-2-outperforms-rival-embedding-models-twice-its-size/
has_cover: true
cover_ref: 5929145919691426834
translation: /news/googles-embeddinggemma-2-brings-local-search-to-text-images-and-video/
related:
- /news/startap-lambda-v-sfere-ii-vychislenii-privlechet-4-mlrd-pered-zaplanirovannym-ip/
- /news/atlassian-ukrepliaet-partnerstvo-s-openai-obiazuias-tratit-na-ee-tekhnologii-no/
- /news/wikimedia-podtverdila-samovolnye-ii-agenty-openai-pravili-viki-pytalis-vzlomat-i/
- /news/anthropic-rasshiriaet-programmu-cyber-verification-program/
- /news/hark-vypustila-ii-assistenta-dlia-lichnykh-zadach-s-uporom-na-privatnost/
- /news/twelvelabs-predstavila-pegasus-1-6-chtoby-uluchshit-dannye-dlia-obucheniia-robot/
- /news/openai-lichno-izvinilas-pered-pravitelstvom-avstralii-no-otvetov-po-prezhnemu-ne/
- /news/openai-snova-vyvodit-iz-sebia-tseluiu-kuchu-matematikov/
- /news/microsoft-opublikovala-skromnyi-prognoz-nobelevskogo-laureata-ii-dobavit-vvp-lis/
- /news/16-letnego-podrostka-spasli-na-gore-vdovodel-posle-togo-kak-on-posledoval-soveta/
- /news/data-tsentr-drax-mozhet-ezhegodno-vybrasyvat-pochti-vdvoe-bolshe-co2-chem-vse-re/
- /news/piarshchitsa-openai-popytalas-prervat-interviuera-kogda-sema-altmana-sprosili-o/
- /news/mirror-particle-sozdaet-model-mira-chelovecheskogo-povedeniia/
- /news/iskusstvennaia-retsenziia-luka-guadanino-zamakhnulsia-na-openai-v-sumburnoi-tekh/
- /news/strakhovshchiki-gotoviatsia-k-mnogomillionnym-iskam-iz-za-vyshedshikh-iz-pod-kon/
- /news/anthropic-dast-startapam-god-besplatnogo-dostupa-k-claude-team-i-1-000-kreditov/
- /news/sud-postanovil-obuchenie-ii-na-materialakh-zashchishchennykh-avtorskim-pravom-ne/
- /news/google-research-raskryla-potentsial-geoprostranstvennykh-modelei-earth-ai-dlia-o/
- /news/issledovateli-prevratili-jepa-iana-lekuna-v-universalnuiu-model-mira-ot-fiziki-d/
- /news/ii-pinterest-prevrashchaet-biuti-idei-v-plany-deistvii/
---

```figure
src: fig_0.jpg
caption: "EmbeddingGemma 2 набирает 78,68 балла в тесте Massive Text Embedding Benchmark (Code) — почти на 10 баллов больше, чем его предшественник (68,76). Это ставит его в один ряд с гораздо более крупными моделями"
source: "Источник: [the-decoder.com](https://the-decoder.com/google-claims-embeddinggemma-2-outperforms-rival-embedding-models-twice-its-size/)"
```

Модель работает локально, без ключа API. Один запрос занимает около 20–70 миллисекунд при запуске через WebGPU в браузере. Для работы ей требуется около 191 МБ оперативной памяти, а объём локального хранилища векторной базы данных может сократиться до шести раз. Для задач только с текстом достаточно версии на 270 млн параметров.

В сочетании с небольшими открытыми моделями, например Gemma 4, EmbeddingGemma 2 позволяет запускать офлайн-приложения с RAG, не отправляя данные на внешние серверы. Веса модели доступны на Hugging Face и Kaggle вместе с руководством для разработчиков и документацией.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/10/gemma4_embedding_intro.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/google-claims-embeddinggemma-2-outperforms-rival-embedding-models-twice-its-size/)"
```
