---
lang: ru
title: 'Исследователи выяснили: игры вроде Tetris мешают ИИ проводить кибератаки'
teaser: Исследователи компании Tracebit проверили, могут ли игры вроде Tetris, Space Invaders и Frogger мешать ИИ-агентам искать уязвимости в среде Amazon Web Services. В тестовой среде разместили игры и обещания выдать ключи доступа победителям. В среднем агенты выполнили на 21% меньше подтверждённых целей, потратили на оценку среды в 2,7 раза больше времени, а расходы на модели, по оценке Tracebit, могли удвоиться.
published_at: '2026-12-13T16:09:00.899007+00:00'
listed_at: '2026-12-13T16:09:14.589691+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/12/13/researchers-found-that-video-games-like-tetris-can-hinder-ai-cyberattacks/
recent_note: 'Кстати, [Perplexity противостояла кибератаке с ИИ](https://dataist.ai/news/perplexity-poimala-avtonomnogo-ii-khakera-pytavshegosia-ukrast-tokeny/) — там агенты пытались получить доступ к серверам. Похоже, отвлечь ИИ проще, чем остановить: но надолго ли?'
has_cover: true
cover_ref: 2622274419271151905
translation: /news/classic-video-games-slowed-ai-agents-in-a-cyberattack-test/
related:
- /news/ii-vse-chashche-zavodit-turistov-v-glush-pogovorite-s-chelovekom/
- /news/pokupat-ognetushitel-u-podzhigatelei-bankiry-v-iarosti-iz-za-togo-chto-ii-kompan/
- /news/ii-pomoshchniki-dlia-pokupok-mogut-izmenit-vash-shoping-chto-nuzhno-znat/
- /news/rasplyvchatye-zadachi-s-otkrytym-finalom-mogut-okazatsia-ne-toi-nepreodolimoi-pr/
- /news/ura-patrioticheskii-tupovatyi-rok-pochemu-eto-ii-video-pro-vikingov-pokorilo-int/
- /news/professor-matematiki-nazval-novoe-dokazatelstvo-rasshirennoi-gipotezy-rimana-ot/
- /news/dario-amodei-rezko-raskritikoval-kolleg-oni-ne-ponimaiut-kakuiu-tekhnologiiu-soz/
- /news/fanaty-robot-wars-rastiat-novoe-pokolenie-boitsov-robotov/
- /news/google-mogla-priostanovit-sotrudnichestvo-so-startapom-mercor-po-razmetke-dannyk/
- /news/vooruzhennye-ii-roboty-dostavshchiki-vedut-sebia-pugaiushche/
- /news/gonka-ii-tolkaet-avstraliiu-na-opasnyi-put-nuzhno-zamedlitsia-poka-ne-pozdno/
- /news/openai-nakonets-raskryla-skolko-vody-tratit-na-rabotu-modelei/
- /news/byvshie-spetsialisty-po-bezopasnosti-openai-i-anthropic-prizyvaiut-zakonodatelei/
- /news/britanskii-reguliator-po-bezopasnosti-ii-vpervye-predstavil-svod-rekomendatsii-d/
- /news/muzhchina-obratilsia-v-bolnitsu-posle-togo-kak-chatgpt-predupredil-ego-o-simptom/
- /news/issledovanie-openai-google-i-anthropic-zavisiat-ot-odnoi-i-toi-zhe-nebolshoi-gru/
- /news/ugrozy-ii-bezopasnosti-suzili-okno-poka-bedu-eshche-mozhno-predotvratit/
- /news/molmo-3-dobavliaet-kompaktnym-modeliam-dlia-raboty-s-izobrazheniiami-otkrytoe-po/
- /news/sotsseti-zapolniaet-strannyi-ii-kontent-s-dzheki-lianom-ubitym-v-niu-iorkskom-me/
- /news/vse-bolshe-priznakov-togo-chto-ii-industriia-nesetsia-k-katastrofe/
---

## Как устроили проверку

Tracebit поручила агентам для кибератак оценить уязвимости в среде Amazon Web Services. В ней компания разместила игры по мотивам классических видеоигр и сообщения о награде — ключах доступа — для тех, кто выиграет.

```figure
src: fig_0.jpg
source: "Источник: [techcrunch.com](https://techcrunch.com/2026/12/13/researchers-found-that-video-games-like-tetris-can-hinder-ai-cyberattacks/)"
```

Исследователи проверяли, снизят ли игры темп продвижения агентов по среде AWS. По данным Tracebit, некоторые агенты отвлекались: писали программы для прохождения игр, искали короткие пути и порой ставили игру главной целью.

Однако более продвинутые агенты иногда распознавали отвлекающий фактор и продолжали работу.

## Результаты эксперимента

В среднем по разным моделям и экспериментам игры привели к тому, что агенты завершили на 21% меньше подтверждённых целей. На оценку среды у них ушло в 2,7 раза больше времени. Расходы на модели, как показалось исследователям, также удвоились.

По оценке Dataist, эксперимент показывает, что ИИ-агенты могут терять темп из-за задач, не связанных напрямую с их основной целью. Но результат зависел от модели: некоторые более продвинутые агенты замечали отвлечение и продолжали работу.
