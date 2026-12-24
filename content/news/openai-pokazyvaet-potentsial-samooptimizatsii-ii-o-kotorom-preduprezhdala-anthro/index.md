---
lang: ru
title: OpenAI показывает потенциал самооптимизации ИИ, о котором предупреждала Anthropic
teaser: OpenAI сообщила, что её модели за 28 часов написали вычислительное ядро для языковой модели Kimi K3 под специализированный чип Etched, архитектуру которого раньше не встречали. Для работы модели использовали техническую документацию на оборудование — её не было в обучающих данных. По оценке OpenAI, код достиг 97% предполагаемого предела производительности для этой операции. В других тестах модели ускорили обработку входных данных Kimi K3 на 14,2%, а генерацию ответов Deepseek-V3.1 — на 27–116% в зависимости от числа параллельных запросов.
published_at: '2026-12-20T14:07:36.831200+00:00'
listed_at: '2026-12-20T14:07:49.403835+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/openai-shows-the-ai-self-optimization-potential-anthropic-warned-about/
recent_note: Любопытно, что [OpenAI обучила модель улучшать инженерные проекты](https://dataist.ai/news/openai-vychislitelnyi-skachok-vnutrennei-modeli-otkryvaet-zakhvatyvaiushchie-voz/) с помощью симуляций — теперь ИИ помогает оптимизировать и код для новых чипов. Такие результаты скорее добавляют поводов для осторожности, чем для паники.
has_cover: true
cover_ref: 3732592201751121059
translation: /news/openai-shows-ais-potential-to-optimize-itself-a-concern-anthropic-raised/
related:
- /news/openai-utverzhdaet-chto-ee-vnutrenniaia-ii-model-reshila-eshche-odnu-krupnuiu-ne/
- /news/nil-lourens-ii-teper-spravliaetsia-pochti-s-liubymi-abstraktnymi-deduktivnymi-ra/
- /news/energogigant-preduprezhdaet-v-2027-godu-vozmozhny-veernye-otkliucheniia-esli-ne/
- /news/sozdannaia-kitaem-organizatsiia-mirovogo-sotrudnichestva-v-sfere-ii-nachala-rabo/
- /news/dve-ruki-po-litsu-kak-eksperty-sozdaiut-znaki-dlia-ii-na-britanskom-zhestovom-ia/
- /news/bazuka-dynia-nevazhno-kakoe-slovo-semeinyi-parol-pomozhet-zashchititsia-ot-ii-mo/
- /news/avstraliiskoe-leto-kiberatak-pochemu-khakerskomu-apokalipsisu-mozhet-ne-byt-kont/
- /news/informator-faa-vnedrenie-ii-ostavliaet-aviadispetcherov-v-rasteriannosti-i-vyzyv/
- /news/poka-vyruchka-openai-stoit-na-meste-sem-altman-nabrasyvaetsia-v-x-na-sluchainogo/
- /news/ii-agenty-openai-vse-chashche-reshali-kak-provodit-issledovaniia-a-liudi-teriali/
- /news/byvshie-issledovateli-obviniaiut-openai-i-anthropic-v-oslablenii-mer-bezopasnost/
- /news/politsiia-ssha-sopostavliaet-gilzy-s-pomoshchiu-ii-za-minuty-no-eksperty-predupr/
- /news/amazon-zapisyvaet-razgovory-s-pomoshchiu-umnykh-chasov-i-sostavliaet-pugaiushche/
- /news/modelnye-agentstva-prizyvaiut-modnye-brendy-soobshchat-ob-ispolzovanii-ii-modele/
- /news/anthropic-sozdala-rattle-iazyk-v-dukhe-rust-kotoryi-formalno-proveriaet-kod-vplo/
- /news/povsemestnaia-slezhka-i-moshchnyi-ii-stremitelno-sozdaiut-totalnuiu-sistemu-nabl/
- /news/v-san-frantsisko-golodaiushchii-u-ofisa-anthropic-vstupaet-v-chetvertuiu-nedeliu/
- /news/sovershenno-nevinovnyi-muzhchina-boitsia-chto-ego-ubiut-v-tiurme-ego-arestovali/
- /news/eto-ia-no-ne-ia-mozhet-li-ii-davat-khoroshie-sovety-po-krasote/
- /news/vot-kak-na-samom-dele-mozhet-proizoiti-krizis-ii-kotorogo-tak-boiatsia/
---

```figure
src: fig_0.jpg
caption: "Модели OpenAI стабильно повышали пропускную способность обработки входных данных на чип для Kimi K3 2.8T на чипах Etched на 14,21%, улучшив версию, которую эксперты уже оптимизировали, и сохранив косинусное сходство выше 0,999. |"
source: "Источник: [the-decoder.com](https://the-decoder.com/openai-shows-the-ai-self-optimization-potential-anthropic-warned-about/)"
```

Etched разрабатывает специализированный чип Sohu — ASIC, предназначенный для моделей на архитектуре трансформеров. В отличие от графических процессоров Nvidia, которые подходят для широкого круга задач, Sohu рассчитан на одну: запуск моделей вроде GPT и Kimi K3.

## Оптимизация для Sohu

В первом тесте модели OpenAI вместе с Etched создали вычислительное ядро для Kimi K3 за 28 часов. Оно предназначено для выполнения одной операции на чипе. По данным OpenAI, результат составил 97% от оценённого потолка производительности этой операции.

В других испытаниях модели дорабатывали системы, которые уже оптимизировали для чипов Etched:

```cards
- Для Kimi K3 пропускная способность обработки входных данных на одном чипе выросла на 14,2% за 30 часов. Сравнение проводилось с версией, которую совместно оптимизировали специалисты и ИИ.
- Для Deepseek-V3.1 генерация выходных данных ускорилась на 27–116%. Результат зависел от количества запросов, обрабатываемых параллельно.
```

## ИИ ускоряет разработку ИИ

Результаты показывают цикл обратной связи, о котором предупреждала Anthropic: ИИ ускоряет работу над самим ИИ. Отчасти поэтому Anthropic ограничивает возможности внешних пользователей применять свои модели для подобных задач. Насколько оправданы эти ограничения, остаётся предметом споров; при этом, отмечает источник, ИИ уже ускоряет собственную разработку.

По оценке Dataist, результаты OpenAI показывают, что модели могут помогать оптимизировать программное обеспечение даже для незнакомого оборудования, используя его техническую документацию. Но приведённые показатели относятся к конкретным операциям и чипам Etched: источник не сообщает, насколько такой подход применим к другим архитектурам.
