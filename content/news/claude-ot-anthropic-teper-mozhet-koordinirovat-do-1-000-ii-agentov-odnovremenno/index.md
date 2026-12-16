---
lang: ru
title: Claude от Anthropic теперь может координировать до 1 000 ИИ-агентов одновременно с помощью динамических рабочих процессов
teaser: 'Anthropic добавила динамические рабочие процессы в Claude Managed Agents: ведущий агент составляет план, раздаёт задачи подчинённым агентам и объединяет результаты. В одном запуске одновременно могут работать до 1 000 агентов. На тесте Anthropic такая схема нашла 66 из 70 ошибок в кодовой базе на 116 000 строк — против 14–27 ошибок, которые обнаруживал один агент за запуск. Насколько это экономически оправданно и сработает на других задачах, пока неясно.'
published_at: '2026-10-09T19:07:32.252045+00:00'
listed_at: '2026-10-09T19:07:51.814753+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/anthropics-claude-can-now-orchestrate-up-to-1000-ai-agents-in-parallel-through-dynamic-workflows/
has_cover: true
cover_ref: 9857478872977952424
translation: /news/anthropics-claude-can-coordinate-up-to-1000-agents/
related:
- /news/anthropic-zapustila-besplatnyi-ii-skaner-dlia-proektov-s-otkrytym-kodom/
- /news/planirovanie-gpu-klasterov-s-realnym-effektom/
- /news/oliviia-mur-iz-andreessen-horowitz-o-sostoianii-potrebitelskogo-ii/
- /news/poteriannoe-pokolenie-kak-ii-ugrozhaet-budushchim-velikim-rezhisseram-britanii/
- /news/ii-i-klimaticheskii-krizis-nesut-ekzistentsialnye-riski-no-zakon-pomogaet-ikh-sn/
- /news/dazhe-zakon-i-poriadok-boitsia-iskusstvennogo-intellekta/
- /news/my-slishkom-polagaemsia-na-sposobnost-ii-govorit-net/
- /news/claude-science-ot-anthropic-sostavila-pervuiu-polnuiu-kartu-neba-v-ultrafioletov/
- /news/tom-uotson-iz-palantir-vlast-tolpy-ne-dolzhna-reshat-komu-dostanutsia-goskontrak/
- /news/openai-raskryla-rossiiskuiu-i-iranskuiu-operatsii-vliianiia-razmeshchavshie-fals/
- /news/velikobritaniia-otkroet-vosem-tsentrov-chtoby-uskorit-vnedrenie-robototekhniki/
- /news/vyruchka-openai-po-soobshcheniiam-na-20-mlrd-nizhe-prezhnikh-prognozov/
- /news/populiarnaia-platforma-arena-pochti-vdvoe-uvelichila-otsenku-za-10-mesiatsev-do/
- /news/firmus-otozvala-krupneishee-s-1997-goda-razmeshchenie-aktsii-v-avstralii-na-fone/
- /news/goodfire-novye-vnutrennie-monitory-loviat-ii-agentov-vyshedshikh-iz-pod-kontroli/
- /news/kitaiskaia-manus-privlekla-bolee-500-mln-v-pervom-raunde-finansirovaniia-posle-r/
- /news/magnific-zapuskaet-generator-izobrazhenii-magnific-one-on-izbegaet-vida-ii-i-sam/
- /news/nekotorye-matematiki-prizvali-boikotirovat-openai-posle-nashestviia-sozdannykh-i/
- /news/ne-khotite-provodit-vremia-s-detmi-obuchite-ii-model-svoego-golosa-chitat-im-ska/
- /news/uvolennye-issledovateli-po-bezopasnosti-openai-otvergli-obvineniia-v-prostupkakh/
---

Инфраструктура управляемых агентов Claude существует уже некоторое время, а динамические рабочие процессы появились только сейчас. В них ведущий агент планирует работу, распределяет задачи между другими агентами и сводит их результаты после завершения.

Экономическая эффективность такой схемы вызывает вопросы. Старший инженер OpenAI недавно назвал рои агентов огромной тратой токенов. Anthropic приводит результаты собственного испытания: команда спрятала 70 ошибок в кодовой базе объёмом 116 000 строк. Один агент находил за запуск от 14 до 27 ошибок, а динамический рабочий процесс стабильно находил 66. Сохранятся ли эти результаты на других типах задач, пока неизвестно; Anthropic советует проверять систему на собственных нагрузках.

Чтобы включить динамические рабочие процессы, выберите тип агента `multiagent_20261001`. Anthropic предупреждает, что такие процессы могут расходовать много токенов, и рекомендует начинать с небольших задач. Настроить систему можно по документации или командой `/claude-api managed-agents-onboard` в Claude Code.

```video outside
src: "vid_0.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/anthropics-claude-can-now-orchestrate-up-to-1000-ai-agents-in-parallel-through-dynamic-workflows/)"
```
