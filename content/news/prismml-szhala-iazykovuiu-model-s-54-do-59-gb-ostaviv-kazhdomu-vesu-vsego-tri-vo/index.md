---
lang: ru
title: PrismML сжала языковую модель с 54 до 5,9 ГБ, оставив каждому весу всего три возможных значения
teaser: PrismML уменьшила языковую модель с 54 до 5,9 ГБ
published_at: '2026-11-25T12:07:56.851695+00:00'
listed_at: '2026-11-25T12:08:17.181891+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/prismml-squeezes-an-agent-based-coding-model-with-27-billion-parameters-into-5-9-gb/
has_cover: true
cover_ref: 614893961350536226
translation: /news/prismml-shrank-a-language-model-from-54-to-5-9-gb/
related:
- /news/komanda-mit-vyiasnila-nerealistichnye-dannye-dlia-obucheniia-povyshaiut-tochnost/
- /news/ii-peregruzhaet-amerikanskie-sistemy-dostupa-k-publichnym-dokumentam/
- /news/vse-prevratilos-v-nastoiashchii-bardak-sotrudniki-meta-obespokoeny-perekhodom-na/
- /news/u-resheniia-est-svoia-istoriia-sokhraniat-li-ee-ii-konspekty-vstrech/
- /news/maple-privlekla-53-mln-na-ii-produkty-kotorye-zashchishchaiut-dannye-dazhe-ot-sa/
- /news/walmart-i-meta-dostaviat-skidki-k-chernoi-piatnitse-v-ii-agent-muse/
- /news/dazhe-luchshie-ii-agenty-ne-spravliaiutsia-s-povsednevnymi-zadachami/
- /news/zonnenfeld-iz-ielia-nvidia-vredit-promyshlennomu-potentsialu-ssha-a-ne-ukrepliae/
- /news/albaneze-obrechen-net-no-mir-pogruzilsia-v-khaos-i-emu-predstoit-razobratsia-so/
- /news/soavtor-openai-o1-noam-braun-sovetuet-perspektivnym-studentam-brosit-uchebu-ii-z/
- /news/tidal-zapretit-i-udalit-milliony-ii-trekov-na-fone-nashestviia-muzykalnogo-ii-mu/
- /news/pinterest-pozvolit-roditeliam-ogranichivat-ii-kontent-v-lente-podrostkov/
- /news/ii-agenty-proveriaiut-sobstvennyi-kod/
- /news/anthropic-sdk-mcp-skachivaiut-bolee-700-mln-raz-v-mesiats-kompaniia-rasshiriaet/
- /news/snowflake-izuchaet-kak-sotrudniki-szhigaiut-biudzhety-na-ii/
- /news/aktsii-anthropic-upali-nizhe-tseny-ipo-posle-zaiavleniia-o-reshenii-samoi-izvest/
- /news/velikobritaniia-preduprezhdaet-kiberataki-s-primeneniem-ii-obnazhaiut-mnogoletni/
- /news/rasprodazha-aktsii-tekhnologicheskikh-kompanii-vozobnovilas-a-eiforiia-iz-za-voz/
- /news/glava-novartis-ii-sokratit-razrabotku-lekarstv-na-chetyre-goda-no-ne-vylechit-vs/
- /news/meta-dobavila-ii-assistenta-muse-priamo-v-lichnye-soobshcheniia-instagram/
---

Стартап PrismML выпустил Ternary Bonsai 2.5 27B — обновлённую версию языковой модели на основе Qwen3.8-27B. Она занимает 5,9 ГБ памяти, хотя при хранении весов в обычном 16-битном формате потребовала бы около 54 ГБ. Сжатие достигается троичной квантизацией: каждый вес принимает только одно из трёх значений — −1, 0 или +1. Новую версию настроили на более надёжную работу с задачами, где ИИ-агент долго и многократно обращается к инструментам.

## Результаты на бенчмарках

Bonsai 2.5 требует меньше проходов и токенов, чем Bonsai 2, и реже зацикливается или уходит в затяжные рассуждения. На SWE-bench Verified результат вырос с 60,8 до 75,6%. Базовая модель Qwen набрала 80,6%.

На бенчмарке AppWorld, который проверяет работу ИИ-агентов, результат Bonsai поднялся с 51,2 до 90,5% — почти до уровня исходной модели. На LiveCodeBench v6 новая версия показала результат немного ниже, чем предшественница.

## Скорость и доступность

На видеокарте RTX 4090 модель генерирует около 204 токенов в секунду при использовании многотокенного предсказания. Веса распространяются по лицензии Apache 2.0. Модель запускается через llama.cpp на видеокартах Nvidia и Intel, а на Mac, iPhone и iPad — через MLX.

PrismML выросла из исследовательской группы Калифорнийского технологического института. Среди инвесторов компании — Khosla Ventures, Google и Samsung. Первую модель Bonsai 27B стартап представил в июле: она была построена на более старой модели Qwen. Самая компактная версия требовала менее 4 ГБ памяти и могла запускаться непосредственно на iPhone.

По оценке Dataist, результаты показывают, что сильное сжатие не обязательно исключает высокие показатели на агентных бенчмарках: Bonsai 2.5 приблизилась к исходной Qwen на AppWorld и SWE-bench Verified. Однако на LiveCodeBench v6 новая версия уступила предшественнице, поэтому одного набора тестов недостаточно, чтобы судить о её пригодности для всех задач.

```video outside
embed: "https://player.vimeo.com/video/1249622614"
title: видео
source: "Источник: [the-decoder.com](https://the-decoder.com/prismml-squeezes-an-agent-based-coding-model-with-27-billion-parameters-into-5-9-gb/)"
```
