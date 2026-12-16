---
lang: ru
title: Amazon разрабатывает собственные, более быстрые ИИ-чипы, но всё равно планирует добавить 2 млн процессоров Nvidia к концу 2028 года
teaser: 'На конференции re:Invent 2026 Amazon Web Services (AWS) представила Trainium3SR — систему из двух чипов для ускорения генерации ответов ИИ. По данным компании, модель Amazon Ergo сможет выдавать на ней до 2200 токенов в секунду против более 400 на Trainium3. При этом AWS намерена развернуть ещё 2 млн графических процессоров Nvidia к концу 2028 года: собственные чипы не заменяют оборудование Nvidia, спрос на которое, по словам гендиректора AWS Мэтта Гармана, остаётся высоким. Amazon также представила открытую модель Ergo с 1,1 трлн параметров для программирования и сложных бизнес-задач.'
published_at: '2026-12-02T17:07:43.817735+00:00'
listed_at: '2026-12-02T17:07:58.207009+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/amazon-is-building-its-own-faster-ai-chips-while-still-planning-to-add-two-million-nvidia-processors-by-late-2028/
recent_note: Недавно Amazon представила открытую модель [Ergo для программирования и сложных задач](https://dataist.ai/news/amazon-schitaet-ergo-svoei-samoi-moshchnoi-otkrytoi-modeliu-s-vesami-na-segodnia/).
has_cover: true
cover_ref: 1087221933572277406
translation: /news/amazon-builds-faster-ai-chips-while-adding-2-million-nvidia-gpus/
related:
- /news/motional-zapustila-bespilotnye-poezdki-v-las-vegase/
- /news/anthropic-soobshchila-fbr-o-shutke-polzovatelia-claude-pro-bombu-k-ego-kvartire/
- /news/byvshii-issledovatel-openai-sverkhrazumnyi-ii-vot-vot-obestsenit-zoloto/
- /news/openai-dobavila-agenta-dots-v-chatgpt-plus/
- /news/khaker-dzhordzh-khotts-ii-uzhe-umnee-nego-i-v-blizhaishee-vremia-ne-rasteriaet-p/
- /news/eva-bench-vykhodit-na-drugie-iazyki-chego-ne-pokazyvaiut-rezultaty-na-angliiskom/
- /news/sequoia-index-i-bessemer-vlozhili-75-mln-v-ora-chtoby-podgotovit-veb-k-ii-agenta/
- /news/jio-ambani-natselilas-na-amerikanskii-rynok-korporativnogo-ii-s-sovmestnym-predp/
- /news/novaia-ii-model-google-deepmind-kartiruet-aktivnye-geny-cheloveka-i-predskazyvae/
- /news/u-ii-stolko-problem-vozmozhno-lokalnyi-ii-reshit-ikh-vse/
- /news/patsientam-nhs-v-anglii-predlozhat-ii-test-predskazyvaiushchii-infarkt-za-desiat/
- /news/teper-s-claude-mozhno-obshchatsia-golosom-cherez-apple-watch/
- /news/kogda-to-stoivshaia-bolshe-1-mlrd-obankrotivshaiasia-character-ai-gotova-prodat/
- /news/meta-nachala-prodavat-nosimoe-ii-ustroistvo-muse-charm/
- /news/roditeli-v-ssha-podali-na-google-v-sud-trebuia-ubrat-gemini-iz-shkol/
- /news/kontrabanda-arenda-i-zapasy-kak-kitai-obkhodit-zapret-na-ii-chipy-i-pochemu-oni/
- /news/sudia-v-ssha-otchital-advokata-kotoryi-pochti-polnostiu-polagalsia-na-ii-v-realn/
- /news/mistral-vypustila-pervuiu-otkrytuiu-multimodalnuiu-model-embeddingov-kotoraia-ne/
- /news/spacex-khochet-oboiti-strogie-normy-vybrosov-obespechivaia-energiei-data-tsentr/
- /news/prostaivaiushchie-moshchnosti-dlia-ii-argument-v-polzu-gibridnoi-infrastruktury/
---

## Как устроена Trainium3SR

Система объединяет уже существующий Trainium3 и новый специализированный чип SRAM с быстрой встроенной памятью. Они связаны высокоскоростной сетью и управляются через единый комплект средств разработки.

Чипы разделяют две стадии генерации ответа языковой моделью. Trainium3 выполняет предварительную обработку: анализирует весь промт пользователя. Затем чип SRAM отвечает за декодирование — модель генерирует ответ по одному токену. Для каждого нового токена нужно считывать веса модели из памяти. AWS объясняет ускорение тем, что SRAM работает быстрее обычной памяти.

На Trainium3 модель Ergo генерирует более 400 токенов в секунду; с Trainium3SR Amazon ожидает скорость до 2200 токенов в секунду. Сначала система будет доступна в ограниченном предварительном запуске под названием Ergo Turbo. В ближайшие месяцы AWS рассчитывает нарастить её мощность, а позднее ускорить с её помощью и модели других разработчиков.

```facts cols=2
Более 400 токенов в секунду | Ergo на Trainium3
До 2200 токенов в секунду | ожидаемая скорость на Trainium3SR
```

Разработка ориентирована на задачи, в которых ИИ-агенты часами выполняют сложную работу. В таких процессах скорость и стоимость могут стать столь же важными, как общие возможности модели. Главный директор AWS по ИИ и технологиям Мэтт Вуд считает, что ускорение повышает качество результатов: ИИ-агенты работают циклами — генерируют варианты, проверяют их и дорабатывают, — поэтому более быстрая модель за то же время может решить более сложную задачу.

## Зачем AWS продолжает закупать GPU Nvidia

Развитие собственных чипов не означает, что AWS отказывается от Nvidia. Гарман объяснил план развернуть ещё 2 млн графических процессоров сохраняющимся высоким спросом. По его словам, у AWS уже крупнейший в мире парк GPU Nvidia. Какое поколение чипов войдёт в новую поставку, компания не уточнила.

Объявление прозвучало одновременно с запуском новых экземпляров и AWS UltraServers на архитектуре Nvidia Vera Rubin.

AWS конкурирует с Microsoft и другими поставщиками, предлагая бизнесу более быстрые и дешёвые решения на базе ИИ. У Amazon есть преимущество перед разработчиками, которые выпускают только модели: компания может бесплатно распространять веса собственных моделей и зарабатывать на их запуске в AWS. Amazon также проектирует модели и чипы совместно, поэтому её облачная платформа может оставаться привлекательной, даже если клиенты способны запускать модели в другом месте.

По оценке Dataist, Amazon одновременно развивает собственную аппаратную платформу и расширяет инфраструктуру Nvidia — компания отвечает и на запрос на быстрый инференс, и на текущий спрос клиентов на GPU. Насколько Trainium3SR сможет ускорять модели других разработчиков, пока неясно: AWS говорит о такой возможности как о будущем направлении.

```video outside
embed: "https://www.youtube-nocookie.com/embed/Q4zmoZfJdEs"
title: видео
source: "Источник: [the-decoder.com](https://the-decoder.com/amazon-is-building-its-own-faster-ai-chips-while-still-planning-to-add-two-million-nvidia-processors-by-late-2028/)"
```
