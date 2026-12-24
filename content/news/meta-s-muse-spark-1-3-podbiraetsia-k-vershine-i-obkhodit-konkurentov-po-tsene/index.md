---
lang: ru
title: Meta с Muse Spark 1.3 подбирается к вершине и обходит конкурентов по цене
teaser: 'Meta выпустила Muse Spark 1.3 — уже четвёртую модель серии за пять месяцев. Независимые тесты показывают заметный рост результатов в задачах с участием ИИ-агентов: версии max и xhigh набрали 62 и 61 балл против 57 у августовской Muse Spark 1.2, но до лидеров модель всё ещё не дотягивает. Главным преимуществом остаётся цена: один индексный тест стоит $0.55, дешевле всех моделей с результатом от 59 баллов.'
published_at: '2026-09-03T12:37:56.629874+00:00'
listed_at: '2026-09-03T12:38:41.838754+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/meta-closes-in-on-the-top-with-muse-spark-1-3-and-undercuts-rivals-on-price/
has_cover: true
cover_ref: 9241492145991344256
translation: /news/metas-muse-spark-1-3-leads-one-test-and-only-in-preview/
robots: max-image-preview:large
topics:
- agents
- efficiency
related:
- /news/glava-openai-sem-altman-bum-vychislitelnykh-moshchnostei-neustoichivaia-nelepost/
- /news/uvlechenie-billa-simmonsa-chatgpt-predaet-tvorcheskii-dukh-ego-saita/
- /news/vot-poiskovyi-ii-instrument-flock-dlia-politseiskikh/
- /news/perezhivshaia-detskoe-seksualnoe-nasilie-chatbot-ilona-maska-sozdaval-nezakonnye/
- /news/anthropic-narashchivaet-infrastrukturu-claude-sdelka-s-lambda-na-35-mlrd/
- /news/zapad-s-likovaniem-predskazyval-krakh-kitaia-a-tot-tem-vremenem-sozdaval-revoliu/
- /news/pervye-londonskie-bespilotnye-taksi-vyshli-na-liniiu-ikh-uzhe-mozhno-zakazat/
- /news/meta-prodvigaet-sredi-sotrudnikov-novogo-ii-agenta-no-sdaet-nazad-s-tokenmaksing/
- /news/palo-alto-networks-zaplatila-500-mln-za-console-podderzhannyi-thrive-po-dannym-i/
- /news/novaia-tekhnika-rassuzhdeniia-openai-vstrevozhila-ekspertov-po-bezopasnosti-ii/
- /news/rossiiskie-matematiki-nauchili-ii-modeli-obshchatsia-drug-s-drugom-bez-slov/
- /news/vlasti-ssha-podderzhali-openai-obuchenie-ii-na-zashchishchennykh-avtorskim-pravo/
- /news/gemini-3-8-flash-tretia-biudzhetnaia-model-google-za-shest-nedel-a-peredovye-vse/
- /news/bogateishii-chelovek-indii-teper-khochet-sdelat-starye-pk-prigodnymi-dlia-ii/
- /news/anthropic-namerenno-obuchila-kraine-nesoglasovannyi-ii-zhazhdat-nagrady-i-on-nat/
- /news/wonderful-menee-chem-za-6-mesiatsev-bolee-chem-vdvoe-uvelichila-otsenku-do-5-mlr/
- /news/voditeli-uber-podali-v-evrope-kollektivnyi-isk-iz-za-bezdushnogo-i-strashnogo-ii/
- /news/logichnyi-predel-sobesedovanii-s-ii-dva-bota-govoriat-drug-s-drugom/
- /news/polezno-znat-ii-amazon-dlia-pokupok-teper-opredeliaet-moshennicheskoe-li-soobshc/
- /news/niu-iork-zapretit-uchenikam-gosshkol-polzovatsia-ii-do-starshei-shkoly/
---

Muse Spark 1.3 доступна через Muse Code и API моделей Meta. Серия стартовала в апреле, затем в июле вышла версия 1.1, а в августе — 1.2. Сейчас пользователям доступен уровень xhigh. Более требовательный к вычислениям max появится после дополнительных проверок безопасности; пока он работает в ограниченном предварительном доступе для партнёров, сообщает Artificial Analysis.

Цена не изменилась: $1.25 за миллион входных токенов и $4.25 за миллион выходных. Один тест из набора Intelligence Index обходится в $0.55. Среди моделей с результатом от 59 баллов более дешёвых вариантов нет. Модели с сопоставимым результатом стоят от $0.94 до $1.23 за такой тест. При этом Muse Spark 1.3 всё же дороже предыдущей версии 1.2, для которой стоимость составляла $0.40.

```facts cols=2
$0.55 | стоимость индексного теста
62 балла | результат max
61 балл | результат xhigh
$1.25 и $4.25 | цена входных и выходных токенов
```

В Intelligence Index вариант max набрал 62 балла, а xhigh — 61. В августе результат версии 1.2 составлял 57 баллов, в июле — 53. Рост во многом связан с весами отдельных тестов: GDPval-AA v2 даёт 20% итоговой оценки, Terminal-Bench 2.1 — 16%, а τ³-Bench Banking — 14%. Именно в этих трёх тестах Meta добилась наиболее заметного прогресса.

В τ³-Bench Banking ИИ-агенты используют инструменты в смоделированном банковском сценарии. Вариант max набрал 52% — это первое место на текущий момент по данным Artificial Analysis и единственный тест, где модель уверенно лидирует. Доступный уровень xhigh достиг 47% и сравнялся с Claude Fable 5.1 (max) и GLM-5.3-Flash, но не превзошёл их. У Muse Spark 1.2 было 35%.

В Terminal-Bench 2.1 проверяется программирование в терминале. Результат xhigh вырос с 80 до 85%, а max достиг 86%. Однако Claude Fable 5.1 сохраняет лидерство: её max набрал 91,4%, xhigh — 91,0%, high — 89,9%.

В тесте GDPval-AA v2 с наибольшим весом Meta улучшила результат с 1615 до 1709 у xhigh и 1754 у max. Шкала откалибрована по уровню работы людей-экспертов: 1000 баллов соответствуют их результатам в 220 реальных профессиональных задачах. Claude Fable 5.1 (max) получила 1853. Преимущество версии max достигается за счёт вычислений: она использует на 62% больше токенов рассуждения, чем xhigh.

```figure
src: fig_0.jpg
source: "Источник: [the-decoder.com](https://the-decoder.com/meta-closes-in-on-the-top-with-muse-spark-1-3-and-undercuts-rivals-on-price/)"
```

В GPQA Diamond, где задаются научные вопросы экспертного уровня, Muse Spark поднялась с 90 до 94%. Это результат в группе лидеров, но ниже показателей Gemini 3.8 Flash (high) с 95,3% и Grok 4.6 (high) с 94,9%. В CritPt, тесте по исследовательской физике, рост оказался заметнее — с 18 до 26%. При этом модель отстаёт от GPT-5.6 Sol (max), набравшей 32,3%, и Claude Fable 5.1 (xhigh) с 31,1%.

По двум показателям Muse Spark 1.3 уступила версии 1.2. Результат AA-LCR снизился с 83 до 79%. В AA-Omniscience фактическая точность упала максимум на три пункта: модель стала чаще отказываться отвечать, если не уверена в ответе.

Meta и Artificial Analysis пока не назвали цену варианта max. В будущем должны выйти более крупные модели и версия с открытыми весами.
