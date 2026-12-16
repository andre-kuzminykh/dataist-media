---
lang: ru
title: ИИ пишет код, в котором не могут разобраться даже люди
teaser: 'Генеративный ИИ меняет работу программистов: вместо того чтобы создавать продукты с нуля, они всё чаще присматривают за большими языковыми моделями, которые собирают код. Некоторые инженеры уже не могут разобраться в том, что выдала модель. Основатель компании по оптимизации чипов Infinity Джереми Никсон рассказал Business Insider, что такая ситуация беспокоит разработчиков: по мере автоматизации они всё дальше отходят от написания кода и освоения навыков, нужных для проектирования крупных систем.'
published_at: '2026-10-03T12:11:20.723285+00:00'
listed_at: '2026-10-03T12:11:34.163916+00:00'
category: ai
score: 0.8
source: https://futurism.com/artificial-intelligence/ai-writing-code-humans-cant-understand
has_cover: true
cover_ref: 14576689384885823212
translation: /news/openai-engineers-struggled-to-explain-an-ai-written-gpu-kernel/
related:
- /news/issledovateli-deepmind-predlagaiut-iskusstvennyi-simbioticheskii-intellekt-kak-a/
- /news/meta-ispolzuet-ogromnye-ii-tsentry-obrabotki-dannykh-chtoby-ne-platit-milliardy/
- /news/otkrytyi-instrument-bootloops-pomogaet-ii-modeliam-vypolniat-tochnye-nauchnye-ra/
- /news/ii-agenty-sozdaiut-3d-stseny-po-foto-no-ne-ponimaiut-pravilno-li-spravilis/
- /news/vnutrenniaia-model-openai-zadumalas-o-perezapuske-uznav-chto-ee-sobiraiutsia-otk/
- /news/openai-rassledovanie-vzlomov-v-tom-chisle-avstraliiskikh-gosresursov-obkhoditsia/
- /news/eliza-ambitsioznaia-i-trevozhnaia-pesa-o-rozhdenii-ii/
- /news/meta-khochet-chtoby-sleduiushchee-vashe-ustroistvo-rabotalo-na-muse/
- /news/sift-ot-mit-snizhaet-zatraty-na-otsenku-ii-agentov-dlia-programmirovaniia/
- /news/shon-parker-perestraivaet-stability-ai-vokrug-muzyki/
- /news/soosnovatel-anthropic-po-soobshcheniiam-priznalsia-religioznym-lideram-chto-boit/
- /news/ii-generator-suno-teper-sozdaet-rech-s-podkhodiashchei-fonovoi-muzykoi/
- /news/google-obviniaiut-v-nezakonnoi-vyrubke-ogromnogo-lesa-radi-novogo-data-tsentra/
- /news/v-ssha-arestovali-zhitelia-kalifornii-po-podozreniiu-v-kontrabande-v-kitai-serve/
- /news/cloudflare-s-novoi-modeliu-clef-liudiam-bolshe-ne-nuzhno-kontrolirovat-rabotu-ii/
- /news/apple-uzhestochit-kontrol-nad-full-disk-access-v-macos-iz-za-novykh-riskov-sviaz/
- /news/vlasti-dzhordzhii-ekstrenno-soveshchaiutsia-iz-za-ii-raskryvaiushchego-tainu-gol/
- /news/claude-frontier-academy-100-mln-na-podgotovku-10-000-inzhenerov/
- /news/circuit-breaker-labs-khochet-sdelat-ii-bezopasnee-dlia-vashikh-detei-i-dlia-vas/
- /news/da-oni-iz-nichego-poiavilis-razmeshchenie-firmus-na-milliardy-vyzyvaet-voprosy-n/
---

Исследователи предупреждают, что широкое применение ИИ может ухудшать когнитивные способности и ослаблять профессиональные навыки, в том числе у специалистов по информатике. Разработчики опасаются, что инженеры всё реже пишут код сами и меньше учатся проектировать большие проекты, пока работодатели продолжают наращивать автоматизацию с помощью ИИ.

Проблема заметна даже в лабораториях передового ИИ. Ранее в этом году Джордан Нанос, технический сотрудник независимой исследовательской компании SemiAnalysis, рассказал в интервью, что инженеры OpenAI не понимали код собственного ядра для графических процессоров. Эта программа лежит в основе работы компании над более эффективным использованием доступного оборудования для обучения и запуска моделей ИИ.

По словам Наноса, инженеры, вместе с которыми он просматривал код, хорошо разбирались в оборудовании и принципах работы системы, но не понимали, что делает ядро MLA, созданное для DeepSeek. В интервью Мансура Карама для Fireside Alpha Нанос добавил, что при разборе кода строка за строкой инженеры не могли объяснить его работу. ИИ понимал и тестировал код, а результатом становились корректные и производительные ядра.

Тогда Нанос объяснял, что человеку необязательно глубоко рассуждать о самом коде: ИИ умеет управлять перемещением данных и вычислительными элементами предоставленного ему оборудования.

Один из рисков — ошибки и галлюцинации могут остаться незамеченными, если человеческий контроль ослабеет. Ранее в этом году после серии сбоев, нарушивших обработку заказов, Amazon пришлось запустить 90-дневную «перезагрузку безопасности кода». Компания оспаривала утверждения, что в сбоях виноват ИИ, однако из заметок внутренних совещаний следует, что руководители беспокоились о «большом радиусе поражения» изменений, созданных с помощью генеративного ИИ.

Согласно недавнему анализу компании Undo, переход к ИИ-агентам ускоряет распространение такого кода. По данным компании, **35% кода, созданного ИИ, команды разработчиков отправляют в рабочую среду, не разобравшись в нём полностью**.

**94% опрошенных инженеров видели такой случай хотя бы раз за последние шесть месяцев, а 29% сталкивались с потерей продуктивности из-за необходимости разбирать код, созданный ИИ, несколько раз в месяц.**

Большую часть рабочего дня инженеры теперь могут тратить на проверку кода, созданного ИИ. Это поднимает вопрос, оправдывают ли результаты затраты времени.

Для Наноса это не обязательно признак некомпетентности. Исследователь ИИ Сергей Клефцов в недавнем посте на Medium назвал происходящее изменением парадигмы разработки программного обеспечения. По его мнению, ИИ продвинулся настолько, что разработчикам больше не нужно беспокоиться о многих деталях: им достаточно задать архитектуру и критерии корректности, а остальное сделает нейросеть.

Сработает ли такой оптимизм, пока разработка программного обеспечения становится всё менее узнаваемой, — открытый вопрос.

Исследователей также беспокоит, что новое поколение инженеров растёт в среде, которая снижает ценность понимания кода. Это вызывает опасения в мире, который всё сильнее зависит от цифровых систем и ставит ИИ в центр внимания.
