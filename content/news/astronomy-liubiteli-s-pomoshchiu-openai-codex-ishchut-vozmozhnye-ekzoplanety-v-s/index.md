---
lang: ru
title: Астрономы-любители с помощью OpenAI Codex ищут возможные экзопланеты в старых данных NASA
teaser: Два астронома-любителя использовали инструменты OpenAI и открытые данные NASA, чтобы искать экзопланеты в наблюдениях космических телескопов. Кевин Бонд проверил кривые блеска примерно 100 000 звёзд из миссии Kepler и обнаружил два сигнала, которые независимо подтвердил исследователь SETI. Ещё не установлено, вызваны ли они планетами. Итан Берд применил модель GPT-6.2 Astra к данным примерно о 19 млн звёзд и отобрал 49 кандидатов; одного из них передали исследователям миссии TESS для дополнительной проверки.
published_at: '2026-11-29T10:07:41.558154+00:00'
listed_at: '2026-11-29T10:07:54.102417+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/amateur-astronomers-use-openai-codex-to-spot-possible-new-exoplanets-in-old-nasa-data/
has_cover: true
cover_ref: 6996932911133508376
translation: /news/amateur-astronomers-find-possible-exoplanet-signals-in-nasa-data/
related:
- /news/anthropic-otritsaet-chto-claude-obuchali-sabotirovat-rabotu/
- /news/novoe-issledovanie-stavit-pod-somnenie-kak-ii-kompanii-testiruiut-sistemy-bezopa/
- /news/severnaia-koreia-zapustila-sobstvennyi-ii-chat-bot-strashno-predstavit-kto-otvet/
- /news/armiia-ssha-obiavila-o-planakh-stroit-chastnye-ii-data-tsentry-na-voennykh-bazak/
- /news/terens-tao-vidit-v-ii-put-k-bolshoi-matematike-no-dokazatelstva-tekhnogigantov-n/
- /news/glava-sakana-ai-sobstvennye-modeli-kompanii-nuzhny-ne-tolko-dlia-natsionalnoi-be/
- /news/robototekhnicheskii-startap-embo-privlek-110-mln-posevnykh-investitsii-na-sozdan/
- /news/ia-velel-emu-bolshe-nikogda-ne-zvonit-ii-boty-sozdaiut-khaos-s-bronirovaniem-sto/
- /news/ii-kompanii-mogut-skryvat-sensatsionnye-otkrytiia-sposobnye-vyzvat-khaos-vo-vsem/
- /news/openai-podala-vstrechnyi-isk-k-apple-obviniv-ee-v-krazhe-kommercheskikh-tain-i-d/
- /news/moderatsiia-kontenta-v-meta-kak-soobshchaetsia-serezno-slomalas-posle-zameny-liu/
- /news/bloomberg-zapreshchennye-chipy-nvidia-blackwell-obnaruzhili-v-data-tsentre-shank/
- /news/openai-sozdaet-platformu-dannykh-athena-chtoby-ii-agenty-menshe-gadali-o-smysle/
- /news/vlasti-belgii-prikazali-google-ostanovit-stroitelstvo-data-tsentra-bez-razreshen/
- /news/mestnoe-soobshchestvo-vozmushcheno-bolnitsa-avtomatiziruet-meditsinskie-professi/
- /news/istoriia-pitstsy-ii-agent-vpervye-v-velikobritanii-oplatil-pokupku-bez-karty/
- /news/byvshaia-sotrudnitsa-meta-prizvala-bernema-rasshirit-zapret-na-soglasheniia-o-ne/
- /news/eto-ne-pomogaet-v-amerikanskikh-magazinakh-trebuiut-ogranichit-primenenie-ii-po/
- /news/esli-bot-oshibetsia-kto-budet-otvechat-riteilery-vykhodiat-na-neizvedannuiu-terr/
- /news/natural-england-vystupila-protiv-data-tsentra-cherez-neskolko-nedel-ministry-pri/
---

Астрономы искали транзиты — моменты, когда планета проходит перед своей звездой с точки зрения Земли и заслоняет небольшую часть её света. На графике блеска это выглядит как спад яркости. Если он повторяется через равные промежутки времени, причиной может быть планета.

## Поиск Кевина Бонда в данных Kepler

Инженер OpenAI и астрофотограф-любитель Кевин Бонд поручил Codex сравнить опубликованные методы поиска планет, объединить их в одну программу и проверить, улучшают ли изменения кода результаты. Один ИИ-агент обработал кривые блеска примерно 100 000 звёзд, наблюдавшихся в рамках миссии Kepler с 2009 по 2018 год. Второй агент внимательнее изучил кандидатов, отмеченных первой программой. Всего система выдала более 200 сигналов, в том числе 10 от планет, подтверждённых ранее.

Особенно выделились две звезды:

```cards
- **KIC 5689121** находится в созвездии Лиры. Она холоднее Солнца и примерно вдвое меньше его. Яркость звезды снижается каждые 13,8 дня; возможная планета примерно в 2,4 раза шире Земли.
- **KIC 6691030** расположена в северной части неба. Спад яркости повторяется каждые 4,8 дня — это может соответствовать планете меньше Нептуна.
```

Оба сигнала независимо обнаружил астроном из Института SETI. Вишал Гаджар, который курирует там международные программы SETI, считает, что пайплайн Бонда мог выявить кандидатов, пропущенных обычными методами поиска. Первичные проверки выглядят обнадёживающе, но понять природу сигналов помогут только последующие наблюдения. По данным OpenAI, на это могут уйти месяцы или годы.

## GPT-6.2 Astra отобрала 49 кандидатов

Итан Берд, основатель почтового стартапа Primitive, попросил GPT-6.2 Astra разработать два поиска: широкий поиск кандидатов в планеты и отдельный поиск в обитаемой зоне. Так называют диапазон расстояний от звезды, на котором планета с подходящей атмосферой может удерживать жидкую воду. Модель изучила научные публикации, написала программное обеспечение и провела первичные проверки.

Для анализа использовались данные примерно о 19 млн звёзд со спутника NASA TESS, запущенного в 2018 году, а также из других открытых архивов. Первый запуск выделил 49 кандидатов. Берд отправил один из наиболее перспективных объектов исследователям миссии TESS, которые планируют изучить его подробнее. Он собирается передать им ещё два кандидата; сам поиск продолжается.

## Что может имитировать сигнал планеты

Падение яркости само по себе не доказывает, что рядом со звездой есть планета. Похожий сигнал возникает, когда две звезды затмевают друг друга. Кроме того, перепады температуры на борту телескопа могут влиять на приборы и создавать впечатление, что звезда стала тусклее. Поэтому астрономы оценивают кандидатов статистически или проверяют их другими способами. Например, метод лучевых скоростей измеряет, насколько сильно гравитация планеты заставляет звезду двигаться вперёд и назад.

ИИ используют для поиска планет уже несколько лет. В 2017 году исследователи обучили нейросеть на 15 000 проверенных сигналов Kepler и обнаружили восьмую планету у звезды Kepler-90. Всего к настоящему времени подтверждено более 6 400 экзопланет.

Институт SETI и проект Breakthrough Listen используют ИИ-агентов для работы с массивом телескопов Allen в Северной Калифорнии, а также применяют модели ИИ для анализа поступающих радиосигналов. NASA и IBM выпустили базовую модель для исследований Луны. Она использует данные за 17 лет, собранные аппаратом Lunar Reconnaissance Orbiter, и ищет водяной лёд у полюсов.

OpenAI представила GPT-6.2 Astra в середине ноября и называет её «лучшей в мире моделью для учёных». Недавно модель самостоятельно подготовила математическое доказательство, которое можно проверить машинными средствами.

По оценке Dataist, ИИ помогает быстрее просеивать архивы наблюдений и находить сигналы для дальнейшей проверки. Но ни два сигнала из данных Kepler, ни кандидаты, отобранные GPT-6.2 Astra, пока не подтверждают существование новых планет: для этого нужны дополнительные наблюдения.
