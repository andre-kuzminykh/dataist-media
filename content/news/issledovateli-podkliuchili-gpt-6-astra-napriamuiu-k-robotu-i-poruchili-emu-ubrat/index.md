---
lang: ru
title: Исследователи подключили GPT-6 Astra напрямую к роботу и поручили ему убрать незнакомую кухню
teaser: Исследователи из Стэнфорда и Калифорнийского технологического института создали HomeBody — систему, с которой робот Unitree G1 может самостоятельно осваиваться на незнакомой кухне, наводить порядок и доставать вещи из ящиков. В системе GPT-6 Astra напрямую управляет роботом и обращается к библиотеке навыков. Разработка стала ещё одной проверкой того, как модель справляется с задачами в робототехнике.
published_at: '2026-09-27T12:11:05.443780+00:00'
listed_at: '2026-09-27T12:11:23.246035+00:00'
category: robotics
score: 0.8
source: https://the-decoder.com/researchers-plug-gpt-6-astra-directly-into-a-robot-and-let-it-clean-up-an-unfamiliar-kitchen/
has_cover: true
cover_ref: 13253503614998698712
translation: /news/gpt-6-astra-controls-a-robot-in-an-unfamiliar-kitchen/
related:
- /news/demokratiia-zastala-vrasplokh-kremnievykh-magnatov-mechtavshikh-preobrazit-mir-s/
- /news/nvidia-vypustila-besplatnuiu-model-na-100-mln-parametrov-kotoraia-v-realnom-vrem/
- /news/desiatki-tysiach-proverok-bezopasnosti-pokazyvaiut-intsident-openai-s-hugging-fa/
- /news/eshche-piaterykh-politseiskikh-obvinili-v-zloupotreblenii-kamerami-flock-skandal/
- /news/bill-geits-prizval-regulirovat-ii-bez-kontrolia-on-mozhet-privesti-k-milliardu-s/
- /news/goldman-sachs-k-2027-godu-big-tech-potratit-na-ii-infrastrukturu-12-trln-namnogo/
- /news/liudi-vstaiut-i-daiut-otpor-zhiteli-severnogo-devona-vosstaiut-protiv-ogromnogo/
- /news/google-testiruet-pokupki-na-prinadlezhashchem-walmart-marketpleise-flipkart-cher/
- /news/chinovniki-protesty-protiv-data-tsentrov-v-avstralii-zaimstvovannyi-u-ssha-shum/
- /news/dve-treti-it-rukovoditelei-otmechaiut-rezultaty-ot-ii-no-malo-kto-prerval-by-iz/
- /news/operatora-data-tsentra-oshtrafovali-na-1-mln-za-vybrosy-toksichnogo-gaza-v-okres/
- /news/issledovanie-dostup-k-ii-pochti-polnostiu-otbivaet-u-liudei-zhelanie-otvechat-ne/
- /news/ia-sozdala-interaktivnogo-tsifrovogo-avatara-i-s-nim-mozhno-pogovorit/
- /news/glav-openai-i-anthropic-vyzvali-na-senatskoe-rassledovanie-posle-intsidentov-s-v/
- /news/spory-ob-ii-uzhe-vliiaiut-na-vybory-2028-goda-chego-khotiat-kandidaty-ot-demokra/
- /news/narushennye-obeshchaniia-i-otobrannye-zemli-v-kroshechnoi-indiiskoi-derevne-stro/
- /news/openai-pytalas-skryt-chto-chatgpt-podrobno-obiasnial-shkolnomu-strelku-kak-dobit/
- /news/oksford-razreshil-openai-obuchat-ii-modeli-na-materialakh-bodlianskoi-biblioteki/
- /news/muse-ot-meta-tolko-dlia-vzroslykh-pochemu-on-pokhozh-na-detskuiu-igrushku/
- /news/sol-pi-ot-nvidia-pochti-vdvoe-sokrashchaet-raskhod-tokenov-u-koding-agentov-opti/
---

## Как устроен HomeBody

Обычно между языковой моделью и роботом есть отдельный обученный слой управления. HomeBody обходится без него: сменная визуально-языковая модель — в этой версии GPT Astra — напрямую вызывает навыки из расширяемой библиотеки. Среди них — захват предметов, навигация и открывание ящиков.

Сначала робот исследует комнату и создаёт её цифровую копию в Nvidia Isaac Sim, а затем записывает предметы и их расположение в пространственную память. Благодаря этому он может найти вещь, даже если она вышла из поля зрения камеры. Для задачи вроде «убрать на кухне» языковая модель планирует действия по шагам и исправляет ошибки по ходу выполнения.

## Ограничения и предыдущие проверки

Среди ограничений HomeBody — задержки GPT Astra, перегрев сервоприводов пальцев и высокие затраты на вычисления. Код проекта опубликован на GitHub.

В более ранних бенчмарках отмечалось, что пространственное рассуждение Astra заметно улучшилось. Другая проверка выявила проблемы безопасности, возникающие, когда Astra управляет роботом. OpenAI уже объявила о планах вернуться к робототехнике, в том числе для бытового применения.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/09/astra_robot_kitchen_test.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/researchers-plug-gpt-6-astra-directly-into-a-robot-and-let-it-clean-up-an-unfamiliar-kitchen/)"
```
