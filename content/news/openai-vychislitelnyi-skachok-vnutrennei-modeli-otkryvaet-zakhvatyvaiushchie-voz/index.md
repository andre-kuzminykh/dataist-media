---
lang: ru
title: 'OpenAI: вычислительный скачок внутренней модели открывает «захватывающие возможности на переднем крае»'
teaser: OpenAI обучила внутреннюю модель улучшать инженерные проекты с помощью симуляций, а затем проверила её на задачах, которых не было в обучении. В них входили снижение сопротивления воздуха у автомобиля, проектирование велосипедной рамы для разных нагрузок и создание роботизированной кисти, способной манипулировать предметами. Когда модели дали больше времени на рассуждение, её средняя оценка выросла с 0,26 до 0,52. Результаты Astra на тех же задачах оставались в диапазоне от 0,21 до 0,25.
published_at: '2026-12-09T19:07:40.313023+00:00'
listed_at: '2026-12-09T19:07:58.285000+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/openai-says-its-internal-models-compute-driven-jump-unlocks-exciting-frontier-capabilities/
recent_note: Кстати, OpenAI уже [переводила специалистов по робототехнике в другие команды](https://dataist.ai/news/openai-perevodit-spetsialistov-po-robototekhnike-v-drugie-komandy-universalnye-m/), рассчитывая, что универсальные модели пригодятся и для роботов. Теперь это выглядит как ставка на универсальность — но инженерные задачи пока требуют отдельной проверки.
has_cover: true
cover_ref: 5066058396980178183
translation: /news/more-compute-doubled-openais-internal-models-score-on-engineering-tasks/
related:
- /news/milliarder-investor-chamat-palikhapitiia-delaet-stavku-na-arizonu-kak-novyi-tsen/
- /news/agentphone-privlek-45-mln-chtoby-dat-ii-agentam-sobstvennye-nomera-telefonov/
- /news/arkhitektura-poiska-kotoraia-pomogaet-dovesti-ii-do-prodakshena/
- /news/data-tsentr-na-vostoke-londona-profinansiruet-kriptokompaniia-sviazannaia-s-dona/
- /news/openai-podyskivaet-zamenu-semu-altmanu/
- /news/google-zapustila-gemini-agent-dlia-workspace-s-podderzhkoi-anthropic-i-openai-i/
- /news/znakovyi-doklad-predrekal-gibel-chelovechestva-iz-za-ii-k-2030-godu-my-proverili/
- /news/kroshechnyi-rozovyi-gadzhet-amazon-chetyre-dnia-slushal-moi-razgovory-i-razgovor/
- /news/u-saaspocalypse-est-pobediteli-snowflake-databricks-i-crowdstrike-rastut-poka-ko/
- /news/institut-bezopasnosti-ii-kitaiskaia-model-s-otkrytym-kodom-ne-ustupaet-samym-pro/
- /news/vredonosnaia-programma-irana-dlia-vzloma-vodokanalov-ssha-narushala-ikh-rabotu-b/
- /news/novaia-model-reflection-robotics-prizvana-nauchit-robotov-sobirat-elektroniku-s/
- /news/ii-agentov-stanovitsia-vse-bolshe-ne-teriaet-li-vash-biznes-kontrol/
- /news/v-tiktok-zapretili-deviat-reklamnykh-rolikov-blogerov-ob-ii-servisakh-dlia-ucheb/
- /news/analiz-postavil-pod-vopros-polzu-data-tsentrov-dlia-mestnykh-zhitelei-odno-raboc/
- /news/canva-zapuskaet-novogo-ii-assistenta-cora-na-fone-uvolnenii-i-zamedleniia-rosta/
- /news/roblox-zapuskaet-v-ssha-svoi-ii-instrument-dlia-sozdaniia-igr-build/
- /news/globalnye-modeli-mestnye-reki-google-research-i-vmo-proverili-prognoz-pavodkov-v/
- /news/concept-privlek-18-mln-chtoby-nauchit-ii-agentov-rabotat-v-komande/
- /news/anthropic-zapretila-kriptoanaliz-s-pomoshchiu-claude-ee-matematik-zaiavil-o-pror/
---

## Как проверяли модель

Обучение охватывало задачи из трёх инженерных областей: механики жидкостей, механики конструкций и робототехники. После него OpenAI проверила модель на новых для неё заданиях:

```cards
- уменьшить сопротивление воздуха у автомобиля;
- спроектировать велосипедную раму, выдерживающую разные нагрузки;
- создать роботизированную кисть для манипуляций с предметами.
```

Каждый вариант оценивала симуляционная программа — по тому, насколько проект соответствовал требованиям задания.

## Роль дополнительного времени

При увеличении времени на рассуждение средняя оценка внутренней модели поднялась с 0,26 до 0,52. Astra на тех же задачах набирала от 0,21 до 0,25. OpenAI связывает результаты с возможностями вычислений и пишет, что видит в них новые перспективы для следующего поколения моделей.

При этом компания не сообщила, обучалась ли Astra на сопоставимых инженерных задачах. Внутренняя модель явно получила больше пользы от дополнительного вычислительного времени, но неизвестно, какая доля её преимущества объясняется специализированным обучением.

По оценке Dataist, результаты показывают, что дополнительное время на рассуждение может повысить качество решений в инженерных симуляциях. Но сравнение с Astra не позволяет отделить влияние вычислений от влияния обучения на специализированных задачах: OpenAI не раскрыла, проходила ли Astra сопоставимую подготовку.
