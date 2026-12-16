---
lang: ru
title: 'Anthropic: один ИИ-агент теперь справляется лучше нескольких подагентов — модели сами осиливают сложные задачи'
teaser: 'Anthropic предлагает компаниям проверить, можно ли заменить группы специализированных подагентов одним основным ИИ-агентом, который загружает нужный контекст по запросу. По опыту компании, такая схема часто даёт более качественные результаты, обходится дешевле и работает быстрее: в одном сравнении одиночный агент справился примерно вдвое быстрее мультиагентной системы. Новые модели, начиная с Opus 4.5, а также Opus 5.5 и Fable 5.1, уже способны самостоятельно выполнять сложные планы. Для перехода Anthropic выпустила на GitHub набор инструментов миграции.'
published_at: '2026-10-25T12:11:52.986742+00:00'
listed_at: '2026-10-25T12:12:06.159593+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/anthropic-says-one-ai-agent-beats-many-subagents-now-that-models-can-handle-complexity-alone/
has_cover: true
cover_ref: 12732294288770894425
translation: /news/anthropic-says-one-agent-can-replace-sprawling-agent-groups/
related:
- /news/chatgpt-sostavliaet-podrobnye-psikhologicheskie-profili-polzovatelei/
- /news/nvidia-otkryla-kod-flora-razmetka-video-dlia-robotov-obkhoditsia-v-125-raz-deshe/
- /news/microsoft-zaiavila-chto-ee-novaia-ii-model-stavit-diagnozy-luchshe-vrachei/
- /news/chemu-protivniki-data-tsentrov-v-ssha-mogut-nauchitsia-u-drugikh-stran/
- /news/soosnovatel-anthropic-dzhek-klark-perenes-prognoz-o-samouluchshenii-ii-na-2027-g/
- /news/byvshii-glava-google-erik-shmidt-nazval-openai-i-anthropic-sovremennymi-kolonial/
- /news/openai-predlagaet-skidki-do-90-chtoby-peremanit-krupneishikh-klientov-anthropic/
- /news/openmobile-2-dokazal-otkrytye-ii-agenty-dlia-smartfonov-mogut-sopernichat-s-zakr/
- /news/sinteticheskii-dvoinik-pochemu-futbolist-sbornoi-avstralii-krishtian-volpato-sta/
- /news/troe-uvolennykh-issledovatelei-po-bezopasnosti-openai-govoriat-chto-im-tak-i-ne/
- /news/esli-zastavit-vybrat-ii-model-grok-podderzhivaet-respublikantsev-a-model-openai/
- /news/ii-srazu-povyshaet-effektivnost-mladshikh-patentnykh-iuristov-no-mozhet-nezametn/
- /news/novaia-ii-model-block-dessa-obuchalas-tolko-na-chelovecheskoi-rechi-i-raspoznaet/
- /news/banki-gotoviatsia-k-posledstviiam-bespretsedentnoi-katastrofy-vyzvannoi-ii/
- /news/my-rassledovali-character-ai-i-obnaruzhili-nastoiashchii-koshmar-teper-kompaniia/
- /news/istoriia-s-php-pokazyvaet-kak-ii-delaet-uiazvimosti-opasnee-dlia-ekspluatatsii/
- /news/milliardery-ot-ii-vlivaiut-dengi-v-politiku-chtoby-vliiat-na-vybory-no-eto-obora/
- /news/data-tsentr-po-sosedstvu-na-peredovoi-novoi-bitvy-davida-s-goliafom-v-mire-tekhn/
- /news/za-kulisami-sovet-direktorov-meta-sporit-s-markom-tsukerbergom-iz-za-ego-nekontr/
- /news/dzhon-khili-obeshchaet-zadeistvovat-biudzhet-chtoby-ukrepit-bezopasnost-velikobr/
---

Рекомендация основана на опыте команды Applied AI Anthropic с несколькими корпоративными внедрениями. Агент с навыками нередко превосходил по качеству и монолитные промты, и схемы с подагентами. В одном случае в клиентский агент встроили дюжину специализированных подагентов. Из-за высокой задержки пользоваться им стало сложнее, а поддерживать единый стиль общения с брендом — труднее.

```video outside
src: "vid_0.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/anthropic-says-one-ai-agent-beats-many-subagents-now-that-models-can-handle-complexity-alone/)"
```

## Модели берут координацию на себя

По словам Anthropic, многие системы агентов устроены по знакомой схеме: определяют намерение пользователя, проходят фиксированный пайплайн обработки, делят пользователей на сегменты, направляют их по разным веткам рекомендаций и передают управление оркестратору. Теперь значительную часть этой работы модель может выполнить сама — в рамках конкретной задачи.

Anthropic называет эту тенденцию «законом Конвея» для агентов. Архитектура системы начинает повторять организационную структуру: каждая команда выпускает собственного подагента, и со временем их набираются сотни. Они пересекаются по функциям, но работают без общих стандартов. Затем появляется то, что компания называет «промтом Франкенштейна»: команды добавляют в системный промт правила, которые противоречат друг другу. По оценке Anthropic, для многих задач достаточно чистого системного промта, четырёх-пяти простых инструментов для работы с данными и фиксированных ограничений на формат ответа.

```figure
src: fig_0.jpg
caption: "В рабочем процессе с несколькими агентами контекст теряется при каждой передаче задачи между написанием функциональности, написанием тестов и проверкой кода. В рабочем процессе с одним агентом один агент пишет и функциональность, и тесты, поскольку уже знает контекст, а отдельный проверяющий лишь запускает тесты и сообщает результаты"
source: "Источник: [the-decoder.com](https://the-decoder.com/anthropic-says-one-ai-agent-beats-many-subagents-now-that-models-can-handle-complexity-alone/)"
```

Например, для новых моделей Anthropic сократила системный промт Claude Code более чем на 80%. Отчасти это стало возможно благодаря тому, что навыки и инструменты загружаются только при необходимости. Новые модели также сообщают о ходе своей работы и проверяют результат, поэтому некоторые дополнительные уровни контроля могут быть лишними.

Подагенты по-прежнему нужны, если измерения показывают, что качество работы одиночного агента ухудшается из-за ограничений контекстного окна; если несколько задач необходимо выполнять параллельно в отдельных контекстных окнах; или если агенту трудно выбирать инструменты.

Для пошагового перехода Anthropic опубликовала на GitHub набор инструментов миграции. Он помогает выявить существующие схемы работы, сравнить альтернативы и проверить наиболее подходящий вариант. Компания предостерегает от объединения подагентов без проверки: в одном тесте с агентом поддержки слияние действительно уменьшило задержку, но нарушило работавший процесс. Основной агент стал отвечать самостоятельно, вместо того чтобы обращаться к нужному специалисту.

```video outside
src: "vid_1.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/anthropic-says-one-ai-agent-beats-many-subagents-now-that-models-can-handle-complexity-alone/)"
```

## Навыки не должны разрастаться

Вместо отдельных агентов для каждой команды Anthropic советует упаковывать рабочие процессы в навыки, а инструменты загружать по запросу через поиск. За системный промт и общее качество должна отвечать небольшая центральная команда. При этом, отмечает компания, способность модели выбирать инструменты обычно ухудшается, когда их описаний становится больше 30–50. Поэтому ответственные в командах должны следить, чтобы библиотеки навыков не разрастались.

Справочные материалы — например, рекомендации, спецификации продуктов и определения метрик — Anthropic предлагает хранить в базах знаний. Агент сможет обращаться к ним через инструмент поиска, когда возникнет необходимость. Такие материалы также можно добавлять в навыки как справочные файлы. Компания не советует получать контекст с помощью кода и напрямую вставлять его в промты.

Выводы Anthropic согласуются с недавними исследованиями. В исследовании Vals команды агентов работали быстрее одиночных агентов, но не обеспечивали более высокого качества. Увеличение числа агентов с 10 до 30 или 100 не улучшило результат, зато заметно повысило расходы. Разработчик OpenAI Эрик Провеншер также усомнился в пользе роёв агентов, отметив, что они «почти наверняка» приводят к лишним затратам.
