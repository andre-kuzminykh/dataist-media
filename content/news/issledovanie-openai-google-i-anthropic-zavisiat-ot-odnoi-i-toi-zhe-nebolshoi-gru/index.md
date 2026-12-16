---
lang: ru
title: 'Исследование: OpenAI, Google и Anthropic зависят от одной и той же небольшой группы поставщиков данных'
teaser: 'OpenAI, Google и Anthropic зависят от небольшой группы компаний, которые поставляют и подготавливают данные для обучения моделей. Исследователи изучили 1 950 связей между поставщиками и 1 386 компаниями, сопоставив открытые отчёты, раскрытия компаний и технические документы. Они обнаружили больше пересечений, чем ожидали, и предупредили: сбой или порча данных у общего поставщика может затронуть сразу нескольких конкурентов.'
published_at: '2026-12-12T14:07:39.854497+00:00'
listed_at: '2026-12-12T14:07:57.771580+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/openai-google-and-anthropic-rely-on-the-same-small-group-of-data-suppliers-study-finds/
recent_note: Кстати, [OpenAI ограничила независимых оценщиков](https://dataist.ai/news/openai-ogranichila-nezavisimykh-otsenshchikov-zaiavil-rukovoditel-apollo-researc/) — теперь выясняется, что у конкурентов есть общие уязвимости и за пределами самих моделей. Похоже, риски цепочки поставок недооценивают.
has_cover: true
cover_ref: 10851025926747327799
translation: /news/openai-google-and-anthropic-rely-on-the-same-data-suppliers/
related:
- /news/ugrozy-ii-bezopasnosti-suzili-okno-poka-bedu-eshche-mozhno-predotvratit/
- /news/molmo-3-dobavliaet-kompaktnym-modeliam-dlia-raboty-s-izobrazheniiami-otkrytoe-po/
- /news/sotsseti-zapolniaet-strannyi-ii-kontent-s-dzheki-lianom-ubitym-v-niu-iorkskom-me/
- /news/vse-bolshe-priznakov-togo-chto-ii-industriia-nesetsia-k-katastrofe/
- /news/whatsapp-zapuskaet-instrument-dlia-preduprezhdeniia-o-moshennichestve-kak-on-rab/
- /news/openai-po-soobshcheniiam-ne-vypolnila-pochti-vse-noiabrskie-tseli-no-vse-eshche/
- /news/pervye-otzyvy-o-pervom-polnostiu-sozdannom-ii-filme-v-kinoteatrakh-ssha-mrak/
- /news/novyi-proekt-soosnovatelia-zoox-robot-dostavshchik-meniaiushchii-formu/
- /news/dario-amodei-sovetuetsia-so-svoei-loshadiu-prinimaia-vazhnye-resheniia-dlia-anth/
- /news/pochti-vo-vsekh-stsenariiakh-iz-novoi-stati-anthropic-k-2029-godu-ii-sovershaet/
- /news/spacex-stroit-vokrug-data-tsentra-stenu-vysotoi-64-futa-prekratiatsia-li-zhaloby/
- /news/odin-strakhovshchik-tratit-na-ii-vdvoe-bolshe-chem-ekonomit-na-saas/
- /news/midjourney-vozvrashchaetsia-s-krupnym-obnovleniem-ii-generatora-izobrazhenii-do/
- /news/openai-vypustila-gpt-6-3-astra-s-nativnym-vospriiatiem-audio-i-video-i-rezhimom/
- /news/khakery-atakuiut-kompiutery-s-windows-cherez-opasneishuiu-uiazvimost/
- /news/komanda-qwen-predstavila-qwen-svg-ii-model-kotoraia-sozdaet-izobrazheniia-animat/
- /news/startap-v-dukhe-spacex-privlek-320-mln-na-okhlazhdenie-data-tsentrov/
- /news/data-tsentr-ilona-maska-v-tennessi-vybrasyvaet-shleif-zagriazneniia-vozdukha-zam/
- /news/10-let-ot-znakovoi-nauchnoi-raboty-do-milliona-obsledovanii-glaz-s-pomoshchiu-ii/
- /news/seks-narkotiki-i-dopusk-k-gostaine-chem-opasna-natsionalizatsiia-ii/
---

## Общая зависимость

Наиболее уязвимыми узлами авторы исследования назвали Scale AI и Mercor — крупнейших отдельных поставщиков в этой сети. Если у одной из таких компаний произойдёт сбой или кто-то изменит данные, последствия могут одновременно затронуть нескольких разработчиков. Ошибки способны распространиться дальше, если модели, обученные на испорченных данных, будут использовать повторно.

```figure
src: fig_0.jpg
caption: "Ведущие разработчики ИИ, такие как OpenAI, Anthropic, Meta и Google, полагаются на небольшую группу общих поставщиков данных. Scale AI и Mercor — крупнейшие единичные точки отказа"
source: "Источник: [the-decoder.com](https://the-decoder.com/openai-google-and-anthropic-rely-on-the-same-small-group-of-data-suppliers-study-finds/)"
```

Исследователи также связывают сходство обучающих данных с тем, что модели ИИ становятся всё более похожими друг на друга.

## Два рынка поставщиков

Сеть поставок разделена преимущественно по национальному признаку и сосредоточена вокруг компаний из США и Китая. Компании материкового Китая чаще полагаются на местных работников и собственных поставщиков или на фирмы, которыми владеют частично. Разработчики из США чаще нанимают независимые компании и работников за рубежом.

```figure
src: fig_1.jpg
caption: "Американские и китайские компании в сфере ИИ редко ведут дела напрямую, а торговля между ними асимметрична. Американские поставщики в основном продают китайским покупателям доступ к моделям, тогда как китайские компании преимущественно предоставляют американским покупателям данные или рабочую силу"
source: "Источник: [the-decoder.com](https://the-decoder.com/openai-google-and-anthropic-rely-on-the-same-small-group-of-data-suppliers-study-finds/)"
```

Прямые деловые связи между американской и китайской сторонами редки. Компании из США в основном продают китайским покупателям доступ к моделям, а китайские поставщики предоставляют американским компаниям данные и услуги по их подготовке.

```figure
src: fig_2.jpg
caption: "Американские покупатели услуг в сфере ИИ полагаются на работников по всему миру, которые подготавливают данные, особенно в Индии, США и Кении. Покупатели из Китая, напротив, полагаются почти исключительно на местных работников"
source: "Источник: [the-decoder.com](https://the-decoder.com/openai-google-and-anthropic-rely-on-the-same-small-group-of-data-suppliers-study-finds/)"
```

По оценке Dataist, общие поставщики связывают конкурирующие компании и создают для них общие точки риска: проблема с данными у одного подрядчика может выйти за пределы одного разработчика. Исследование также указывает, что зависимость от одних и тех же данных может усиливать сходство моделей.
