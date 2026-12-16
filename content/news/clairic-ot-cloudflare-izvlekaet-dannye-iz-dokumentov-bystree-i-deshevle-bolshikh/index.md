---
lang: ru
title: Clairic от Cloudflare извлекает данные из документов быстрее и дешевле больших языковых моделей (LLM)
teaser: Cloudflare представила Clairic — модель, которая, по заявлению компании, извлекает данные из документов быстрее и дешевле больших языковых моделей. Clairic доступна в предварительной версии на Workers AI, а её открытые веса должны появиться позже. Пользователь задаёт нужные поля, например номер заказа или сумму счёта, и получает значения в заданном формате с оценкой уверенности. Модель также выполняет простые расчёты, оценки и прогнозы.
published_at: '2026-10-20T12:09:00.986563+00:00'
listed_at: '2026-10-20T12:09:13.149002+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/cloudflares-clairic-pulls-data-from-documents-faster-and-cheaper-than-llms/
has_cover: true
cover_ref: 10129279246101012870
translation: /news/cloudflares-clairic-targets-document-extraction-not-chat/
related:
- /news/otter-ai-privlekla-320-mln-ot-fonda-rosta-general-catalyst-na-razvitie-servisa-d/
- /news/eksperty-obiasniaiut-chto-takoe-superintellekt-i-naskolko-my-blizki-k-ego-poiavl/
- /news/bekend-mps-v-pytorch-2-15/
- /news/v-gostiakh-u-novogo-gigantskogo-poluprovodnikovogo-kompleksa-samsung/
- /news/gollivudskie-ii-zvezdy-gotova-li-tekhnologiia-potesnit-akterov-iz-ploti-i-krovi/
- /news/ne-obmanyvaites-ii-kotoryi-dolzhen-byl-ekonomit-nashe-vremia-delaet-rovno-obratn/
- /news/khakery-vzlomali-opencode-i-potratili-dengi-s-ii-schetov-polzovatelei/
- /news/mamdani-federalnye-vlasti-otkazalis-zanimatsia-ii-on-prizval-zhitelei-niu-iorka/
- /news/tenstorrent-privlekla-15-mlrd-pri-otsenke-v-62-mlrd-chtoby-narastit-vypusk-ii-ch/
- /news/nscale-i-anthropic-po-soobshcheniiam-obsuzhdaiut-eshche-odnu-sdelku-na-45-mlrd-p/
- /news/fal-predstavila-flux-3-max-i-zaiavila-chto-model-generiruet-video-s-ii-v-22-raza/
- /news/vstroennye-otsenshchiki-ii-ne-stanut-prostym-resheniem-preduprezhdaet-glava-otde/
- /news/issledovanie-predpolagaet-novyi-ii-instrument-predskazyvaet-vyzhivaemost-pri-rak/
- /news/microsoft-ii-agenty-pokhozhi-na-insaiderskie-ugrozy-a-peredovym-modeliam-nelzia/
- /news/osnovatelnitsa-replika-spustia-12-let-sozdala-ii-assistenta-kotorogo-predstavila/
- /news/amazon-nanesla-nvidia-samyi-sereznyi-udar-vypustila-instrument-dlia-razrabotchik/
- /news/byvshego-inzhenera-openai-obviniaemogo-v-slezhke-za-rukovoditeliami-ostavili-pod/
- /news/tolan-privlekla-30-mln-na-razvitie-ii-kompanona-pomogaiushchego-spravliatsia-s-z/
- /news/internet-stanet-udobnee-dlia-ii-agentov-no-mozhet-ukhudshitsia-dlia-vsekh-ostaln/
- /news/minimax-m3-1-flash-pokazyvaet-tsenovoi-gonke-ii-v-kitae-ne-vidno-dna/
---

## Как работает Clairic

Пользователь перечисляет поля, которые нужно найти, а Clairic возвращает подходящие значения в нужном формате и указывает уверенность в результате. В отличие от языковых моделей, она не генерирует текст по одному токену, а обрабатывает все поля за один проход. Если значение отсутствует, модель выдаёт `null`.

```figure
src: fig_0.jpg
caption: Clairic извлекает значения из неструктурированного текста и предназначен для работы в качестве одного звена в более длинной цепочке агентов
source: "Источник: [the-decoder.com](https://the-decoder.com/cloudflares-clairic-pulls-data-from-documents-faster-and-cheaper-than-llms/)"
```

## Как Clairic работает вместе с другими моделями

Cloudflare планирует использовать Clairic в цепочках вместе с большими языковыми моделями и другими моделями «системы 1», например Jev. Допустим, компания получила письмо с жалобой: Clairic извлекает из него номер заказа, сумму и описание повреждения, а затем оценивает стоимость ремонта. Модель принятия решений Clef применяет правила компании и выбирает между возвратом денег и ремонтом. После этого GLM-5.3 составляет ответ клиенту.

По данным Cloudflare, вся цепочка занимает 19,3 секунды. Если поручить все три шага одной GLM-5.3, они займут 61,7 секунды, а стоимость будет почти вдвое выше.

Пока Clairic не всегда надёжно справляется с длинными цепочками вычислений. Cloudflare советует разработчикам выполнять такие расчёты в собственном коде.
