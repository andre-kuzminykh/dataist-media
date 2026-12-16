---
lang: ru
title: ИИ-агентам для программирования всё ещё нужна ручная доработка почти в трёх из четырёх реальных задач
teaser: Исследователи из Alibaba и нескольких азиатских университетов создали Co-Design Bench — бенчмарк для проверки ИИ-агентов на реальных запросах об изменении веб-приложений. В тесте участвовали 10 моделей; лучшая, GPT-6 Astra, в среднем выполняла около 70% требований, но полностью справлялась лишь с 26,4% задач. Агент обычно делает основную часть работы, однако почти всегда оставляет недоделку, которую человеку приходится исправлять вручную.
published_at: '2026-11-08T10:10:23.603354+00:00'
listed_at: '2026-11-08T10:10:41.791825+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/ai-coding-agents-still-need-human-cleanup-on-nearly-three-out-of-four-tasks-in-a-real-world-test/
has_cover: true
cover_ref: 3617626800625113539
translation: /news/ai-coding-agents-still-need-manual-rework-on-most-real-world-tasks/
related:
- /news/modeli-mira-skoro-budut-povsiudu-chto-o-nikh-nuzhno-znat/
- /news/zasorenie-ii-britanskie-gosuchrezhdeniia-otbivaiutsia-ot-potoka-zhalob-napisanny/
- /news/goriachie-kholodilniki-lozhnaia-iadernaia-trevoga-i-krazha-6-mlrd-my-na-poroge-e/
- /news/po-memorandumu-razvedki-ssha-rukovoditelia-megaspeed-zaverbovali-sledit-za-glavo/
- /news/modeli-reshenii-vrode-jev-ne-obiasniaiut-svoi-otvety-kontekst-prikhoditsia-zadav/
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
---

## Проверка на реальных запросах

Co-Design Bench проверяет, как агенты переделывают существующие веб-приложения по просьбе пользователя. Входными данными могут быть изображения, аудиозаписи, видео и документы.

Авторы считают, что привычные бенчмарки стали слишком простыми: модели, способные запускать, проверять и исправлять собственный код, набирают на них более 99%, и различия между системами почти не видны. Вместо этого исследователи собрали запросы из реальных сеансов программирования. Они отбирали случаи, когда пользователям приходилось несколько раз переформулировать задачу или отменять изменения, поэтому в тест вошли задачи, которые уже вызывали у ИИ-агентов затруднения на практике. Диапазон — от небольших правок, например извлечения суммы из чека и обновления всех связанных итогов, до полной переработки проекта.

Оценка тоже устроена строго. Один ИИ-судья проверяет готовое приложение в браузере, а второй перепроверяет каждый положительный результат и ищет макеты и жёстко заданные ответы. Баллы дают только за функции, которые действительно работают в приложении.

```figure
src: fig_0.jpg
caption: "На более старых тестах, таких как WebCompass-edit, модели для агентного программирования набирают почти максимальные баллы, тогда как на Co-Design Bench разрыв превышает 35 процентных пунктов"
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-coding-agents-still-need-human-cleanup-on-nearly-three-out-of-four-tasks-in-a-real-world-test/)"
```

## Сложные изменения затрудняют выполнение задач

После GPT-6 Astra в рейтинге идут Claude Opus 5 и Qwen3.8-Max, а последнее место занимает Grok 4.6. На крупных переработках более компактная Qwen3.8-27B поднимается на второе место, но авторы не считают это доказательством общего преимущества модели.

Результаты всех моделей ухудшаются, когда задача требует одновременно менять компоновку, дизайн, взаимодействие и содержание. В реальных проектах такие сочетания требований встречаются обычно.

Дополнительные вычисления проблему не решают. На небольших изменениях GLM-5.2 использует почти в шесть раз больше токенов, чем GPT-6 Astra, но всё равно заметно уступает ей.

```figure
src: fig_1.jpg
caption: "В мультимодальном треке агенты должны извлекать значения из чеков, таблиц или видео и согласованно обновлять все связанные представления"
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-coding-agents-still-need-human-cleanup-on-nearly-three-out-of-four-tasks-in-a-real-world-test/)"
```

## Среда запуска влияет на результат

В отдельном эксперименте исследователи запускали одни и те же модели в разных средах — программах, через которые агент читает, меняет и выполняет код. На крупных переработках результат Qwen3.8-27B составлял 75% в одной среде и лишь 56% в другой. От среды зависело и то, какая из двух моделей показывала лучший результат.

```figure
src: fig_2.jpg
caption: "Все десять моделей показывают худшие результаты, когда задача требует трёх или четырёх различных типов изменений"
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-coding-agents-still-need-human-cleanup-on-nearly-three-out-of-four-tasks-in-a-real-world-test/)"
```

Поэтому рейтинги, в которых указана только модель, дают неполную картину. Авторы советуют сообщать и модель, и среду её работы. Компаниям, выбирающим агента для программирования, следует проверять эти компоненты вместе.

У Co-Design Bench есть ограничения: для каждой задачи предусмотрен один фиксированный запрос, а уточняющие вопросы и исправления пользователя по ходу работы не проверяются. Кроме того, ИИ-судьи могут ошибаться.

Исследование METR уже показало разрыв между результатами бенчмарков и практической пригодностью кода: руководители проектов принимали код, созданный ИИ, примерно на 24 процентных пункта реже, чем подсказывали результаты популярного SWE-bench Verified.

На оценки также могут влиять недостатки тестовой среды: из-за них агент иногда проходит задачу, фактически её не решив. При этом роль среды не вполне однозначна. В другом недавнем исследовании агентов для программирования более сложные среды почти не дали измеримого прироста, хотя расходовали до трёх раз больше токенов.

```figure
src: fig_3.jpg
caption: "GPT-6 Astra лидирует в обоих треках, но полностью решает лишь 41 процент мультимодальных задач и чуть меньше 18 процентов задач с репозиториями"
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-coding-agents-still-need-human-cleanup-on-nearly-three-out-of-four-tasks-in-a-real-world-test/)"
```

По оценке Dataist, Co-Design Bench показывает, насколько результаты агентов зависят от сложности реальных запросов и условий запуска. Его оценки полезно рассматривать вместе с ограничениями теста: пользователи не могут уточнять задачу по ходу работы, а проверку проводят ИИ-судьи.

```video outside
src: "vid_0.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-coding-agents-still-need-human-cleanup-on-nearly-three-out-of-four-tasks-in-a-real-world-test/)"
```
