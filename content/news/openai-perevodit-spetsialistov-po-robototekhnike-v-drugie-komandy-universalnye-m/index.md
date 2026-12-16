---
lang: ru
title: 'OpenAI переводит специалистов по робототехнике в другие команды: универсальные модели могут сделать специализированный ИИ для роботов ненужным'
teaser: OpenAI переводит исследователей по робототехнике в другие команды и рассчитывает ускорить работу над роботами за счёт универсальных моделей, включая GPT-6 Astra. Исследователи войдут в основную исследовательскую команду директора по исследованиям Марка Чена, а прикладное направление робототехники и аппаратная команда перейдут в подразделение Грега Брокмана. На симулированных задачах робототехники агент на базе Astra показал результат 74,8%, тогда как лучшие специализированные модели — 51%. В тесте с реальными роботизированными руками Astra завершила 7 из 100 заданий.
published_at: '2026-11-14T12:08:47.994360+00:00'
listed_at: '2026-11-14T12:09:00.000312+00:00'
category: robotics
score: 0.9
source: https://the-decoder.com/openai-reassigns-robotics-researchers-to-other-teams-as-general-purpose-models-might-make-specialized-robotics-ai-unnecessary/
has_cover: true
cover_ref: 15293044381620931632
translation: /news/openai-moves-robotics-specialists-to-other-teams/
related:
- /news/net-pilotov-dispetcherov-pochti-ne-ostalos-chto-mozhet-poiti-ne-tak/
- /news/runway-prevratila-video-ii-v-kontroller-robota-s-otkrytym-kodom-praxis-1/
- /news/eto-dikii-zapad-kak-ii-perevernul-literaturnyi-mir/
- /news/vse-vozdushnoe-prostranstvo-ssha-zakryli-cherez-neskolko-dnei-posle-zapuska-ii-s/
- /news/openai-vykhodit-na-rynok-kiberbezopasnosti-s-dvumia-produktami-daybreak/
- /news/google-rasshiriaet-vozmozhnosti-nauki-i-inzhenerii-s-komandnoi-rabotoi-teamwork/
- /news/startap-langchain-razrabatyvaiushchii-ii-agentov-otsenili-v-3-mlrd/
- /news/arendator-s-pomoshchiu-ii-oderzhal-verkh-nad-khoziainom-zhilia-v-sude/
- /news/pomeshannyi-na-ii-tekhnar-zaiavil-chto-ego-agenty-nashli-v-dzhungliakh-drevnee-p/
- /news/zapuskaite-nativnyi-inferens-dla-na-nvidia-jetson-agx-orin-iz-python-s-pomoshchi/
- /news/oi-dzhensen-za-samymi-moshchnymi-ii-modeliami-kitaia-stoiat-zapreshchennye-k-eks/
- /news/kakovo-borotsia-s-potokom-zhalob-sgenerirovannykh-ii/
- /news/anthropic-podkliuchila-claude-for-manufacturing-napriamuiu-k-zavodskim-programma/
- /news/nvidia-soma-retargeter-adaptiruet-dvizheniia-cheloveka-dlia-robotov/
- /news/ii-pomog-raskryt-otkrytiia-v-tetradiakh-kurta-gedelia-matematika-operedivshego-s/
- /news/novyi-koshelek-chatgpt-pozvoliaet-ii-agentam-vybirat-tovary-i-oformliat-pokupki/
- /news/novoe-prilozhenie-elevenlabs-obediniaet-zametki-so-vstrech-i-diktovku-dlia-koman/
- /news/byvshii-inzhener-alibaba-zapustil-octen-ii-poisk-za-10-millisekund-i-bezlimitnyi/
- /news/besstydnye-moshenniki-nazhivaiutsia-na-falshivykh-ii-foto-paparatstsi-znamenitos/
- /news/izrailskie-venchurnye-investory-vidiat-shans-dlia-konkurentov-na-fone-potriaseni/
---

## Почему OpenAI меняет структуру

Решение приняли настолько быстро, что OpenAI уже успела забронировать стенд на конференции CoRL в Остине, но к её началу стенд оказался пуст. По данным Fortune, компания считает, что универсальные модели вроде GPT-6 Astra смогут управлять роботами напрямую и уменьшат потребность в отдельных моделях для робототехники.

В исследовании Nvidia агент на базе Astra выполнил 74,8% заданий в симуляции. Лучший результат среди специализированных моделей составил 51%. Испытания проводили на симулированном роботе DROID, а не на физическом устройстве.

Отдельный бенчмарк StationeryBench сравнил GPT-6 Astra с MolmoAct2 от Ai2. Модели выполняли пять заданий с предметами на столе, используя двурукие роботизированные манипуляторы YAM. В 200 испытаниях Astra полностью завершила 7 из 100 заданий, а MolmoAct2 — ни одного. Средняя оценка прогресса составила 46 у Astra и 12 у MolmoAct2.

```facts cols=2
74,8% | результат Astra в симуляции
51% | лучший результат специализированных моделей
7 из 100 | задания, завершённые Astra
0 | задания, завершённые MolmoAct2
```

В другом испытании Astra работала на человекоподобном роботе: он перемещался по кухне и убирал её.

```video
src: "https://the-decoder.com/wp-content/uploads/2026/09/astra_robot_kitchen_test.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/openai-reassigns-robotics-researchers-to-other-teams-as-general-purpose-models-might-make-specialized-robotics-ai-unnecessary/)"
```

Пока неизвестно, сколько данных о робототехнике OpenAI и другие компании использовали при обучении своих моделей. Универсальные модели Anthropic и Google тоже недавно добились успехов в робототехнических задачах. При этом специализированные модели могут сохранять преимущества по стоимости, надёжности, скорости работы и энергопотреблению, даже если хуже переносят навыки на новые ситуации.

## Пространственное понимание и планы компании

Йоав Артци, исследователь ИИ из Корнеллского университета и Google DeepMind, считает Astra крупным шагом вперёд в пространственном понимании. По его словам, на ещё не опубликованном бенчмарке REMAP GPT-6 Astra достигает точности, близкой к человеческой. Артци предполагает, что OpenAI могла обучать модель на больших объёмах трёхмерных данных, например на сценах из Blender.

OpenAI закрыла подразделение робототехники в 2020 году. Сооснователь компании Войцех Заремба объяснял это нехваткой данных для обучения и тем, что большие языковые модели быстрее ведут к созданию общего искусственного интеллекта. В 2024 году компания восстановила команду.

Генеральный директор OpenAI Сэм Альтман, как сообщалось, рассчитывает провести первую публичную демку робота в 2027 году. В долгосрочной перспективе компания хочет создавать собственных роботов для повседневных задач. Одновременно на OpenAI давит финансовая необходимость сосредоточиться на основном бизнесе в области ИИ, где компания значительно уступила позиции Anthropic.

По оценке Dataist, перестройка отражает ставку OpenAI на универсальные модели как основу для управления роботами, но приведённые результаты не доказывают их превосходство в реальных условиях: часть тестов проходила только в симуляции, а специализированные модели могут быть дешевле, надёжнее и экономичнее. При этом компания сохраняет планы по созданию роботов и публичной демке, хотя одновременно испытывает давление, требующее сосредоточиться на основном бизнесе.
