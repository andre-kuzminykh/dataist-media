---
lang: ru
title: FLUX 3 Image Klein от Black Forest Labs работает на видеокартах для обычных ПК с 8 ГБ видеопамяти
teaser: 'Black Forest Labs выпустила FLUX 3 Image Klein — открытую модель с 5,6 млрд параметров для создания изображений по тексту, редактирования картинок и генерации с использованием до десяти референсов. Она поддерживает нативный вывод в 4K, точное редактирование отдельных пикселей и размещение элементов по ограничивающим рамкам. По внутренним тестам компании, модель получила самые высокие оценки Эло среди открытых моделей, обойдя закрытую Ideogram V4.5 и даже FLUX.2 [pro] от самой Black Forest Labs. Прирост относительно FLUX.2 [klein] составил 91 балл Эло, хотя у новой модели на 38% меньше параметров: 5,6 млрд против 9 млрд.'
published_at: '2026-10-15T17:10:01.559239+00:00'
listed_at: '2026-10-15T17:10:14.961437+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/black-forest-labs-open-weights-image-model-flux-3-image-klein-runs-on-consumer-gpus-with-just-8-gb-of-vram/
has_cover: true
cover_ref: 2398788804969471075
translation: /news/black-forest-labs-brings-flux-3-image-klein-to-8-gb-gpus/
related:
- /news/google-zapustila-v-ssha-instrument-dlia-pokupok-universal-cart/
- /news/arcade-dev-novaia-sistema-podbora-instrumentov-snizhaet-raskhody-kompanii-na-vkh/
- /news/magnetar-podtverzhdaet-korrektnost-programm-dlia-vychislenii-obshchego-naznachen/
- /news/ii-agenty-poiaviatsia-v-avtomobiliakh-rivian/
- /news/nvidia-doobuchila-nemotron-3-5-super-vl-i-ona-oboshla-claude-opus-5-i-gpt-6-1-so/
- /news/ilon-mask-priznalsia-chto-stolknulsia-s-ii-psikhozom/
- /news/esli-ii-modeli-i-pravda-obladaiut-soznaniem-kak-ne-raz-namekala-anthropic-zastav/
- /news/bee-ot-amazon-vypustila-dva-novykh-personalnykh-ii-ustroistva-tseny-nachinaiutsi/
- /news/vyruchka-anthropic-v-tretem-kvartale-dostigla-168-mlrd-no-rost-zamedlilsia-pered/
- /news/shest-bezumnykh-idei-kotorye-mogut-sokhranit-vash-razum-navsegda/
- /news/figma-predstavila-novye-instrumenty-opredeliaiushchie-rabotu-agentov-na-ee-platf/
- /news/gudea-ispolzuet-ii-chtoby-pomoch-organizatsiiam-presekat-krizisy-v-sotssetiakh-d/
- /news/ricursive-intelligence-delaet-stavku-na-chipy-sproektirovannye-ii-chtoby-spravit/
- /news/razbiraemsia-v-meta-muse-wonder-i-muse-wonder-full/
- /news/vosem-shtatov-obviniaiut-openai-v-tom-chto-ona-uchit-detei-prichiniat-sebe-vred/
- /news/ii-agenta-obvinili-v-udalenii-tselogo-novogo-sezona-teleshou/
- /news/ii-agenty-floqer-izuchaiut-potentsialnykh-klientov-komandam-bolshe-ne-nuzhno-sam/
- /news/sotrudniki-openai-v-londone-poluchaiut-v-srednem-ps23-mln-v-god-na-cheloveka/
- /news/google-do-samouluchshaiushchegosia-ii-eshche-daleko/
- /news/youtube-music-vvodit-novye-metki-na-fone-naplyva-ii-muzyki-na-strimingovye-platf/
---

```figure
src: fig_0.jpg
caption: Примеры изображений от Black Forest Labs
source: "Источник: [the-decoder.com](https://the-decoder.com/black-forest-labs-open-weights-image-model-flux-3-image-klein-runs-on-consumer-gpus-with-just-8-gb-of-vram/)"
```

Вариант модели с квантованием INT8 запускается на видеокартах NVIDIA с 8 ГБ видеопамяти. На RTX 4070 он создаёт изображение менее чем за 9 секунд.

Веса распространяются по лицензии FLUX Kommunity License: компании с годовой выручкой менее $5 млн могут бесплатно использовать модель в коммерческих целях. FLUX 3 Image Klein также доступна через API BFL по цене $0,009 за 1000 изображений, в Playground и Hugging Face Spaces, а локально — через ComfyUI и Diffusers. Обучать LoRA можно с первого дня с помощью Ostris AI Toolkit и NVIDIA NeMo AutoModel.
