---
lang: ru
title: Очистка истории чата помогает ИИ-агентам находить лучшие решения
teaser: 'Исследование Microsoft Research показало, что долгие запуски исследовательских ИИ-агентов могут упираться в разные уровни качества, даже если дать им больше вычислений. Причина — накопленный контекст переписки: он направляет агента к похожим идеям и мешает искать другие подходы. Метод Fork-and-Flush сбрасывает историю чата, сохраняя файлы и результаты работы. На том же вычислительном бюджете он повысил средний нормализованный результат на 66% относительно одиночных запусков и дал лучший средний результат в 12 из 13 задач.'
published_at: '2026-10-12T17:07:36.191990+00:00'
listed_at: '2026-10-12T17:07:50.168001+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/clearing-chat-history-helps-ai-agents-find-better-solutions/
has_cover: true
cover_ref: 14589474043395267096
translation: /news/fork-and-flush-lifts-ai-agent-scores-66-across-13-tasks/
related:
- /news/simuliruia-obuchenie-uchenikov-mozhno-uluchshit-ii-tiutorov/
- /news/bred-smit-schitaet-chto-velikobritaniia-luchshe-drugikh-podkhodit-dlia-regulirov/
- /news/microsoft-planiruet-k-2027-godu-narastit-moshchnosti-sobstvennykh-ii-chipov-maia/
- /news/antiutopiia-i-unizhenie-vot-kakovo-bylo-prokhodit-sobesedovanie-s-ii-assistentom/
- /news/belyi-dom-peredumal-i-vernul-britanskomu-institutu-bezopasnosti-ii-dostup-k-pere/
- /news/byvshii-rukovoditel-plaud-privlek-26-mln-na-ii-prilozhenie-kotoroe-slushaet-vas/
- /news/odin-iz-kliuchevykh-ingredientov-bezopasnosti-ii-demokratiia/
- /news/odna-iz-osnovnykh-grupp-liubitelei-ii-pedofily/
- /news/meditsinskie-dolgi-v-ssha-rastut-dlia-ikh-vzyskaniia-vse-chashche-ispolzuiut-ii/
- /news/dazhe-v-novykh-akkauntakh-chatgpt-uveriaet-polzovatelei-chto-ikh-intellekt-v-vys/
- /news/ia-stala-gorazdo-ostorozhnee-shest-roditelei-o-tom-kak-ogranichivaiut-detiam-sot/
- /news/alphaproof-nexus-ot-google-deepmind-reshil-desiatki-otkrytykh-matematicheskikh-z/
- /news/velikobritaniia-ukrepit-kiberzashchitu-ministr-prizovet-ii-kompanii-usilit-mery/
- /news/ii-agenty-mogut-bezoshibochno-vypolniat-kazhdyi-vyzov-instrumenta-i-vse-ravno-na/
- /news/bum-tsentrov-obrabotki-dannykh-dlia-ii-rezko-uvelichivaet-chislo-gazovykh-elektr/
- /news/smozhet-li-ii-industriia-sklonit-protivnikov-data-tsentrov-na-svoiu-storonu-otka/
- /news/issledovanie-komandy-ii-agentov-tratiat-massu-tokenov-radi-pochti-nezametnogo-ro/
- /news/eksperty-preduprezhdaiut-kamery-flock-lish-nachalo-antiutopicheskoi-slezhki-koto/
- /news/etot-grafik-raskhodov-na-data-tsentry-na-fone-vsego-ostalnogo-stroitelstva-vas-u/
- /news/eti-rukovoditeli-schitaiut-chto-golosovoi-ii-eshche-ne-perezhil-svoi-moment-chat/
---

## Агенты застревают в «бассейнах идей»

Исследователи изучили так называемых «агентов для авторских исследований» — ИИ-системы, которые многократно предлагают решения, оценивают их и дорабатывают с учётом обратной связи. Восемь независимых запусков одного агента на одной задаче вышли на заметно разные уровни: итоговые оценки составили от 68,3 до 100,0. Согласно статье, разрыв сохранялся и при существенном увеличении вычислительного бюджета.

Исследователи нанесли решения всех запусков на двумерную карту, где близкие по смыслу варианты расположены рядом, а затем сравнили результаты. Решения одного запуска почти всегда оставались в небольшой области карты. Авторы назвали такие области «бассейнами идей».

Агенты тратят значительную часть оставшегося вычислительного бюджета на улучшение решений в менее продуктивной области вместо того, чтобы искать подходы, найденные в других запусках. Это сохраняется даже тогда, когда агенты время от времени сжимают историю переписки.

```figure
src: fig_0.jpg
caption: "Слева одиночный запуск (серый, пунктирный) продолжает уточнять решения в рамках одного и того же бассейна идей. Fork-and-Flush запускает параллельные ветви с чистыми контекстами чата, сохраняет лучшую ветвь и отбрасывает остальные. Справа ветвь с чистым контекстом переходит в другой бассейн идей и набирает более высокий балл"
source: "Источник: [the-decoder.com](https://the-decoder.com/clearing-chat-history-helps-ai-agents-find-better-solutions/)"
```

## Очистка истории чата открывает новые подходы

Предложенный метод Fork-and-Flush объединяет два механизма. При «разветвлении» агент запускает K параллельных ветвей, каждая из которых наследует рабочее пространство и все созданные файлы. При «сбросе» ветвь теряет весь контекст чата, но сохраняет рабочее пространство. Так она начинает новую переписку, опираясь на уже сделанную работу.

Ветвь, которой оставили историю чата родительского процесса, обычно возвращается в тот же бассейн идей: прежние рассуждения направляют её следующие шаги. Свежий контекст возвращает разнообразие поиска. История переписки исчезает, но код, файлы и сохранённые результаты остаются в рабочем пространстве.

## На 66% выше средний нормализованный результат

Исследователи проверили Fork-and-Flush на 13 длительных задачах, среди которых укладка полиомино, планирование работ на станках и криптоанализ. В набор также вошли сжатие классификатора CIFAR и оптимизация ядра VLIW. Отдельные запуски длились от нескольких часов до более чем 100 часов. Агенты работали с GPT-5.6-terra и GPT-5.5 через интерфейс командной строки GitHub Copilot.

При одинаковом вычислительном бюджете средний результат Fork-and-Flush после нормализации по минимуму и максимуму составил 0,78. Для одиночных запусков он равнялся 0,47, а для варианта с выбором лучшего из четырёх запусков — 0,54. В статье указаны относительные улучшения на 66,0% и 44,4% соответственно. Метод показал наивысший средний результат в 12 из 13 задач.

Результаты Fork-and-Flush оказались и стабильнее: нормализованное стандартное отклонение снизилось до 0,16 против 0,26 у одиночных запусков. Простая очистка контекста чата без разветвления улучшила результаты на 22%.

```facts cols=2
13 | длительных задач
66% | относительное улучшение
12 из 13 | задач с лучшим средним результатом
0,16 | нормализованное стандартное отклонение
```

## Более сильным моделям тоже может понадобиться сброс контекста

Чтобы проверить, помогают ли более способные модели избегать бассейнов идей, исследователи изучили задачи MAX-3-SAT на трёх моделях разного размера: Qwen3.5-4B, 9B и 27B. Разброс между запусками следовал перевёрнутой U-образной кривой и достигал пика на задачах у границы возможностей модели — примерно посередине между результатом случайного угадывания и результатом эталонного решателя.

Авторы отмечают, что открытые исследовательские задачи по определению находятся на пределе возможностей моделей. По их ожиданиям, различия между запусками, на которых основан Fork-and-Flush, сохранятся и по мере улучшения моделей — просто граница переместится к более сложным задачам. Результаты показывают, что регулярный сброс контекста может быть полезен и для передовых исследовательских агентов.

```figure
src: fig_1.jpg
caption: "Результаты сильнее всего различаются на задачах, находящихся на грани возможностей модели: одни запуски завершаются успехом, другие значительно уступают. Модели почти всегда справляются с очень лёгкими задачами и терпят неудачу на очень сложных. Эта закономерность наблюдается для всех трёх протестированных размеров модели"
source: "Источник: [the-decoder.com](https://the-decoder.com/clearing-chat-history-helps-ai-agents-find-better-solutions/)"
```
