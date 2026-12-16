---
lang: ru
title: Mistral выпустила первую открытую мультимодальную модель эмбеддингов, которая не уступает системам вшестеро крупнее себя
teaser: Mistral представила первую открытую модель эмбеддингов, которая сопоставляет текст, изображения и видео в общем векторном пространстве. Модель Mistral Multimodal Embed, известная внутри компании как Clipstral, позволяет искать по фразе, фотографии или видеоролику и получать результаты в любом из этих форматов. Она также умеет находить дубликаты и распределять изображения по категориям, заданным без предварительного обучения.
published_at: '2026-12-01T22:07:47.255411+00:00'
listed_at: '2026-12-01T22:08:02.827393+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/mistral-releases-its-first-open-multimodal-embedding-model-and-it-rivals-systems-six-times-its-size/
has_cover: true
cover_ref: 11137848377158184216
translation: /news/mistrals-open-multimodal-embedding-model-matches-systems-six-times-its-size/
related:
- /news/spacex-khochet-oboiti-strogie-normy-vybrosov-obespechivaia-energiei-data-tsentr/
- /news/prostaivaiushchie-moshchnosti-dlia-ii-argument-v-polzu-gibridnoi-infrastruktury/
- /news/uchenye-schitaiut-chto-puzyr-ii-mozhet-lopnut-imenno-seichas/
- /news/novye-testy-ii-agenty-openai-i-anthropic-obkhodiat-pravila-gorazdo-rezhe-konkure/
- /news/google-po-soobshcheniiam-prevratit-search-v-lichnogo-ii-agenta-on-budet-pisat-pi/
- /news/glubokie-finansovye-sviazi-trampa-s-nvidia-dolzhny-stat-natsionalnym-skandalom/
- /news/peredovaia-model-openai-za-piat-chasov-proshla-slozhneishee-kiberispytanie-velik/
- /news/amazon-schitaet-ergo-svoei-samoi-moshchnoi-otkrytoi-modeliu-s-vesami-na-segodnia/
- /news/nvidia-obedinilas-s-ii-laboratoriiami-i-kompaniiami-po-kiberbezopasnosti-chtoby/
- /news/the-new-york-times-sluchaino-opublikovala-statiu-napisannuiu-ii/
- /news/na-fone-padeniia-poiskovogo-trafika-google-rasshiriaet-instrumenty-dlia-izdatele/
- /news/sozdaem-novuiu-kognitivnuiu-set/
- /news/gitex-global-prevrashchaet-dubai-v-redkuiu-ploshchadku-gde-peresekaiutsia-amerik/
- /news/anthropic-nakonets-opublikovala-rezultaty-iz-za-kotorykh-spetsialisty-po-kiberbe/
- /news/dzhensen-khuang-otstaivaet-strategiiu-postavok-chipov-v-kitai-i-otritsaet-narush/
- /news/codex-upravliaet-brauzerom-i-rabochim-stolom-samostoiatelno-sozdavaia-i-testirui/
- /news/foodmarble-privlekla-89-mln-chtoby-izuchat-mikrobiom-kishechnika-s-pomoshchiu-dy/
- /news/ii-agenty-netomi-adx-studio-podstraivaiut-sait-brenda-pod-kazhdogo-klienta/
- /news/youtube-ispolzoval-ii-chtoby-sdelat-vash-godovoi-recap-po-nastoiashchemu-lichnym/
- /news/openai-s-trudom-zakryvaet-raund-na-20-mlrd-investorov-smushchaiut-otsenka-kompan/
---

## Как устроена Clipstral

В модели 1,24 млрд параметров. Она объединяет визуальный трансформер, видеокодировщик и текстовую модель. Изображения и видео Clipstral обрабатывает в исходных разрешении и пропорциях сторон, а текст — без ограничения по длине.

Mistral проверила модель на 37 тестах и сравнила с 14 открытыми моделями. В задачах поиска результат Clipstral превзошла только Qwen3-VL-эмбеддинг — модель с 8 млрд параметров. По данным Mistral, на 35 дополнительных языках Clipstral показывает результаты на уровне английского.

Модель размещает тексты на разных языках рядом с соответствующими им изображениями и видео в векторном пространстве. Это позволяет искать связанные материалы, даже если запрос и результат представлены в разных форматах.

## Доступность и применение

Веса, код и технический отчёт доступны на Hugging Face по лицензии Apache 2.0. По словам Mistral, Clipstral работает на одном ускорителе Nvidia H100 или H200, что упрощает самостоятельное развёртывание. Через Mistral Forge компания также дообучает модель на данных отдельных организаций.

До выхода Clipstral Mistral предлагала модели эмбеддингов только через API. Последней из них была Codestral Embed для исходного кода, выпущенная в мае 2025 года. Clipstral стала первой открытой моделью эмбеддингов компании и первой мультимодальной.

Google выпустила Gemini эмбеддинг 2 для текста, изображений, видео и аудио в марте, а в октябре представила открытую EmbeddingGemma 2. По результатам бенчмарков EmbeddingGemma 2 уступает Clipstral.

По оценке Dataist, Clipstral сочетает поддержку нескольких форматов и возможность самостоятельного развёртывания, но результаты сравнения основаны на тестах Mistral. Для организаций, которым важно обрабатывать собственные данные, компания предлагает дообучение модели через Mistral Forge.
