---
lang: ru
title: Модели решений вроде Jev не объясняют свои ответы — контекст приходится задавать вам
teaser: 'Jev от TypeSafe AI, Clef от Cloudflare и Decisions API от OpenAI относятся к моделям решений: они пропускают развёрнутые текстовые ответы и возвращают структурированные данные в формате JSON вместе с вероятностью уверенности. Это ускоряет получение результата и упрощает его интеграцию в программы — разработчику не нужно разбирать обычный текст. Но модель не объясняет, почему пришла к такому выводу, поэтому контекст и ограничения приходится продумывать заранее.'
published_at: '2026-11-07T23:10:22.004624+00:00'
listed_at: '2026-11-07T23:10:35.004784+00:00'
category: ai
score: 0.8
source: https://venturebeat.com/orchestration/decision-models-like-jev-dont-explain-their-answers-that-makes-context-your-problem
has_cover: true
cover_ref: 11833447566760384248
translation: /news/decision-models-like-jev-deliver-faster-answers-but-need-prepared-context/
related:
- /news/ii-auditory-nakhodiat-bolshinstvo-narushenii-agentov-no-zavalivaiut-proveriaiush/
- /news/pomnite-kak-nachalniki-zastavliali-sotrudnikov-polzovatsia-ii-teper-oni-ponimaiu/
- /news/krestnyi-otets-ii-prizyvaet-gotovitsia-k-vyzvannomu-ii-blekautu-masshtaba-cherno/
- /news/kto-meshaet-robotam-uber-eats-razvozit-edu-po-trotuaram-zhenshchina-protiv-robod/
- /news/gosudarstvennaia-propaganda-v-nekotorykh-kitaiskikh-ii-modeliakh-lish-tonkii-slo/
- /news/deviat-ii-agentov-vzialis-za-samostoiatelnye-issledovaniia-po-otkrytym-voprosam/
- /news/gonka-vooruzhenii-za-data-tsentry-v-iugo-vostochnoi-azii-stavitsia-na-pauzu/
- /news/prilozheniia-dlia-ukhazhivaiushchikh-za-blizkimi-podkliuchaiut-ii-no-etogo-mozhe/
- /news/ii-data-tsentr-v-lanarkshire-polnostiu-pereidet-na-elektrichestvo-iz-natsionalno/
- /news/crusoe-prodala-google-problemnyi-proekt-data-tsentra-v-vaiominge/
- /news/openai-po-soobshcheniiam-privlekla-eshche-11-mlrd-pri-otsenke-v-125-trln/
- /news/v-ssha-trem-muzhchinam-prediavili-obvineniia-v-ispolzovanii-ii-chtoby-vydavat-se/
- /news/meta-predstavila-spaces-novyi-sposob-rabotat-vmeste-s-agentom-muse/
- /news/v-internete-obnaruzhili-sotni-obshchedostupnykh-khakerskikh-instrumentov-artex-s/
- /news/aktivisty-pronikli-na-stroiku-data-tsentra-microsoft-v-amsterdame/
- /news/besplatnye-kitaiskie-ii-modeli-pugaiushche-khorosho-spravliaiutsia-so-vzlomom/
- /news/inkling-2-small-ot-thinking-machines-pretenduet-na-zvanie-luchshei-zapadnoi-mode/
- /news/underdog-pokazala-v-novoi-demoversii-rechevuiu-model-razmerom-32-mb/
- /news/frontier-radar-5-esli-agi-uzhe-tak-blizok-pochemu-vse-ukhodiat-novye-laboratorii/
- /news/dannye-ramp-raskhody-na-ii-zamedliaiutsia-poka-anthropic-priblizhaetsia-k-ipo/
---

## Скорость вместо рассуждений

Современные большие языковые модели используют архитектуру трансформера: они обрабатывают промт и последовательно создают текст. Модели с миллиардами параметров обучаются на триллионах строк текста и усваивают сложные языковые закономерности. В развёрнутом ответе часто содержится и ход рассуждений, который привёл модель к выводу. Для его явного построения существуют отдельные модели рассуждений.

Модели решений сознательно обходятся без таких подробных рассуждений и сразу выдают результат. Этот подход, который автор называет мышлением первого типа, полезен там, где важны низкая задержка и экономия токенов. Однако разработчики могут получить взамен технический долг и лишиться одной из ключевых возможностей больших языковых моделей — объяснять, как получен ответ.

Автор проверил разницу, задав разным моделям через интерфейс OpenRouter вопрос: «Сегодня будет дождь?» Обычная языковая модель может рассмотреть, какая информация нужна для прогноза и каких данных не хватает. Модель решений вроде Jev вместо этого выдаёт значение в структуре `noul` — она названа в честь швейцарского математика и физика Даниэля Бернулли. В ней содержится только `true` или `false`.

Без пояснений такой ответ может ввести в заблуждение, особенно если речь идёт о важных вопросах. Это не означает, что модели решений бесполезны или ошибочны: просто они не объясняют свои выводы так, как традиционные языковые модели.

## Контекст приходится готовить заранее

Обычный ИИ-агент при неясном вопросе может попросить уточнения или подробно описать предположения, на которых строится ответ. Модель решений использует только предоставленный контекст: сопоставляет его со своими обучающими данными и возвращает структурированный результат, часто одно значение. Разработчик может использовать его и вероятность для выбора действия в приложении, но журналов с ходом принятия решения нет — понять, почему модель ответила именно так, полностью не получится.

Поэтому разработчику ИИ нужно заранее собрать в контексте или состоянии все сведения, необходимые для обоснованного ответа. Автор называет проектирование такого контекста важнейшим навыком для тех, кто создаёт ИИ-системы на основе моделей решений.

## Где применяют модели решений

Среди подходящих задач автор называет оценивание ответов чат-бота: их можно сравнивать с заранее заданными эталонными ответами. Ещё один пример — распределение обращений в службу поддержки по категориям и командам. Такие обращения часто содержат много текста, который нужно понять и отнести к нужной категории.

Какие ещё основные сценарии применения появятся, покажет время. Автор считает модели решений заметным технологическим обновлением в развитии больших языковых моделей. Даттарадж Рао — архитектор инноваций и исследований и разработок в Persistent Systems.

По оценке Dataist, модели решений переносят часть работы с модели на разработчика: ответ приходит быстрее, но его условия нужно тщательно задавать заранее. Отсутствие журнала рассуждений ограничивает возможность проверить, почему система выбрала конкретный вариант.
