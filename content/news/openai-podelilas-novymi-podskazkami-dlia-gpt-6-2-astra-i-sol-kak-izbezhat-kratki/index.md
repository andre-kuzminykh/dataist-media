---
lang: ru
title: 'OpenAI поделилась новыми подсказками для GPT-6.2 Astra и Sol: как избежать кратких ответов и лишних вопросов'
teaser: 'OpenAI опубликовала готовые системные промты для GPT-6.2 Astra и Sol и описала изменения в API. Компания советует пересмотреть прежние инструкции: модели стали отвечать короче, а при неясных деталях — делать обратимые предположения и продолжать работу вместо обычных уточняющих вопросов. В задачах по программированию они должны повторно использовать имеющийся код, не добавлять лишние абстракции и писать новые тесты лишь по запросу, требованиям репозитория или для проверки конкретных ошибок. Изменения API могут удалять прежние рассуждения из истории диалога и влиять на качество ответов и расход токенов.'
published_at: '2026-11-21T21:07:53.119312+00:00'
listed_at: '2026-11-21T21:08:05.512173+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/openai-shares-new-prompting-tips-for-gpt-6-2-astra-and-sol-to-fix-brief-answers-and-unnecessary-questions/
has_cover: true
cover_ref: 3588468217582767153
translation: /news/openai-updates-prompt-guidance-for-gpt-6-2-astra-and-sol/
related:
- /news/prodat-ii-startapu-tsifrovuiu-kopiiu-svoego-litsa-eto-budushchee-gollivuda/
- /news/thinking-machines-udivila-petlevoi-modeliu-inkling-2-mini-kotoraia-rabotaet-loka/
- /news/ia-drozhala-plakala-zadykhalas-neizvedannaia-travma-razryva-otnoshenii-s-ii-komp/
- /news/masshtabnye-sboi-eto-tolko-nachalo/
- /news/my-nashli-edinstvennyi-dostoinyi-ii-chatbot-takoi-kroshechnyi-chto-pomeshchaetsi/
- /news/gibel-chelovechestva-ne-sdelaiut-li-roboruki-liudei-nenuzhnymi/
- /news/kak-google-duplex-nauchilas-zvonit-kompaniiam-za-vas-cherez-gemini/
- /news/chem-bolshe-tekstov-chitala-ii-t-mobile-tem-khuzhe-stanovilis-ee-otvety/
- /news/openai-znachitelno-uslozhnila-izvlechenie-vnutrennikh-rassuzhdenii-svoikh-noveis/
- /news/federalnye-vlasti-ssha-rassleduiut-problemy-s-bukhgalterskoi-otchetnostiu-nvidia/
- /news/lozh-dzhensena-khuanga-vstrevozhila-sovet-nvidia-eshche-do-ego-otstavki/
- /news/signal-blokiruet-skrinshoty-na-ios-27-i-android-chtoby-ii-agenty-ne-chitali-lich/
- /news/matematik-anthropic-utverzhdaet-chto-dokazal-gipotezu-rimana-s-pomoshchiu-claude/
- /news/zabudte-o-robotakh-buntariakh-po-nastoiashchemu-nas-dolzhny-pugat-tekhnomilliard/
- /news/samyi-nepravilno-poniatyi-grafik-v-sfere-ii-poluchil-krupnoe-obnovlenie/
- /news/chipy-vyderzhat-usloviia-kosmosa-a-vyderzhit-li-ikh-finansirovanie/
- /news/doch-dzhensena-khuanga-tozhe-rabotaet-v-nvidia-po-soobshcheniiam-ona-krichit-na/
- /news/rasprodazha-tekhaktsii-mozhet-usilitsia-prezhde-chem-poiavitsia-povod-pokupat/
- /news/nvidia-vkladyvaet-ne-menee-500-mln-v-diffuzionnye-modeli-inception-chtoby-usilit/
- /news/analiz-bloomberg-vakansii-v-kitae-dlia-rabotnikov-pod-vliianiem-ii-stalo-sokrash/
---

## Как скорректировать стиль ответов

OpenAI рекомендует разработчикам, переходящим на GPT-6.2 Astra или Sol, проверить системные промты и предлагает готовые шаблоны в документации. Astra рассчитана на самые требовательные задачи, Sol — на сложную работу при меньших затратах.

По словам OpenAI, Astra по умолчанию пишет короче и прямее, чем предыдущие модели. Поэтому инструкции вроде «отвечай кратко» могут потребовать пересмотра. Для повседневной работы в роли коллеги компания советует попросить модель использовать термины пользователя и исходных материалов, писать в активном залоге и начинать с главного. Если текст предназначен внешней аудитории, модель должна учитывать, что читателям может не хватать контекста. При редактировании ей следует сохранять смысл и формулировки автора.

В длинных задачах модель иногда переносит в итоговый ответ сокращения из собственных рассуждений или сообщений других агентов. Для этого OpenAI предлагает отдельный промт: итог должен быть понятен сам по себе, без чтения предыдущих сообщений.

```prompt Промт для самостоятельного итогового ответа
Treat your final answer as the user's first look at your work, and not as a continuation of intermediate commentary. The final answer must always be fully self-contained: users should never need to read earlier commentary updates for context, since they are collapsed when the final answer is shown to the user.
Write the final answer and all other human-facing material anew for the intended reader. Do not copy or closely paraphrase your рассуждение or adopt its writing style. Do not carry over working shorthand, jargon, or abbreviations from your рассуждение, tool calls, or instructions to subagents and automations.
```

Промт требует писать итог и другие материалы для людей заново, с учётом адресата. Модель не должна копировать рассуждения, перенимать их стиль или использовать сокращения и жаргон из рабочих сообщений, вызовов инструментов и инструкций другим агентам.

## Когда модели действовать самой

Если намерение пользователя неясно, GPT-6.2 иногда предлагает следующий шаг и ждёт подтверждения. OpenAI советует поручить модели самостоятельно выполнять такие шаги, если у неё есть разрешение. Останавливаться нужно при существенном изменении объёма задачи, реальном препятствии, необходимости решения со стороны пользователя или перед необратимым либо разрушительным действием.

Если не хватает деталей, модель должна обозначить обратимые предположения и продолжить работу. По словам OpenAI, более высокий уровень усилий при рассуждении также помогает ей не пропускать итоговые проверки в длинных задачах.

```prompt Промт для продолжения задачи без лишних уточнений
Avoid stopping to end the turn while the task is incomplete or if there is an authorized next step you can take, and instead take the next steps within task scope to progress the user's request. If your final response before ending the turn is a suggested next step, a plan, a request to the user for a routine decision, instructions for a task to execute, or similar handoff to the user, take these steps yourself to make progress towards what the user asked for. Make sure that you have authorization to do so, and flag any assumptions or decisions you make to the user.
Only stop to clarify with the user if there is significant change in task scope, you are concretely blocked, have a decision that the user needs to resolve, or before irreversible or destructive actions.
```

Здесь модели предлагают не завершать ответ, пока задача не выполнена и остаются разрешённые следующие шаги. О предположениях и принятых решениях нужно сообщать пользователю; уточнять следует только при существенной перемене задачи, блокировке, необходимости его решения или перед необратимыми действиями.

## Меньше лишнего кода и тестов

OpenAI считает, что GPT-6.2 пишет более эффективный код, чем предыдущие модели. Шаблон для программирования предписывает повторно использовать существующую логику и не создавать новые вспомогательные функции без необходимости. Новые тесты следует добавлять по запросу, требованиям репозитория или для выявления конкретной регрессии, которую не обнаруживают имеющиеся проверки.

Код при этом должен оставаться читаемым: меньшее число строк, короткие имена переменных, минификация и плотные однострочные выражения не заменяют простоту. Комментарии и имена переменных должны быть понятны человеку; выражения со множеством условий, ветвлений и скрытых предположений считаются излишне сложными. Лишние уровни абстракции и вспомогательные функции тоже могут усложнять код.

```prompt Промт для задач по программированию
Above all, be thorough in producing high-quality, correct code that completely fulfills the user's task. Keep the code easy to read and verify that the user-requested outcome works as they intend. Follow these instructions when coding:
(a) Reuse existing logic in the user's repo when you can. You should reuse existing classes, methods, representations, and APIs in the codebase as long as they preserve correctness. Before consolidating or removing code, preserve the behavior its callers rely on unless the task requires changing it. (b) Skip new tests unless requested, required by the repo, or needed to catch a specific regression existing tests would miss. (c) Make sure that code is human readable. Do not use fewer lines, shorter variable names, minified formatting, or dense one-liners as substitutes for simplicity. Ensure that comments and variable names are readable and understandable to a human. Code-golfed expressions count as overly complex when they encode many branches, conditions, or hidden assumptions. (d) Avoid unnecessary indirection and abstraction. Helper functions, utility functions, and class abstractions can add cognitive complexity even when they do not add branches.
```

Для интерфейсов разработчикам советуют отдельно указывать требования к изображениям и типографике. По умолчанию шаблон предпочитает реалистичные изображения, созданные генератором или найденные поиском; SVG следует использовать только по запросу. Декоративную нумерацию, значки-заполнители и поясняющие подписи, которые повторяют уже видимый текст интерфейса, предлагается исключить.

## Что меняется в API

Начиная с GPT-6.2, Responses API удаляет прежнее содержимое рассуждений, если разработчик редактирует историю диалога, переключается на некоторые другие модели или меняет конечного пользователя либо организацию. Из-за этого модель может повторять уже проделанную работу: качество ответов снижается, а расход токенов растёт.

Для новых интеграций OpenAI рекомендует средний уровень рассуждения. В существующих настройках с уровнями «нет» или «минимальный» компания советует перейти на низкий. Параметры `temperature` и `top_p` больше не поддерживаются.

## Предыдущие рекомендации и цены

В апреле OpenAI советовала не переносить старые наборы промтов в GPT-5.5 и предлагала начинать с коротких инструкций, сосредоточенных на результате. В сентябре компания выпустила промты для GPT-6 Astra, призванные сократить число повторных вопросов и исключить шаблонные фразы ИИ. Тогда разработчик OpenAI Эрик Провеншер также предупреждал, что перегруженные файлы навыков и `AGENTS.md` замедляют модель. Раньше Astra запускала тщательные проверки даже при небольших изменениях; теперь GPT-6.2 должна писать новые тесты только по запросу.

OpenAI выпустила GPT-6.2 Astra и Sol 17 ноября. Цены на Astra в API начинаются с $8 за миллион входных токенов и $40 за миллион выходных при контексте до 272 000 токенов. После этого лимита стоимость Astra 6.2 повышается до $16 за миллион входных и $60 за миллион выходных токенов; чтение кэша стоит $0,80 за миллион токенов. Astra 6.0 после порога обходится ещё дороже — $20 за миллион входных и $75 за миллион выходных токенов.

Длинные сеансы программирования и работы могут быстро исчерпать лимит контекста. Поэтому Codex автоматически сжимает контекст при достижении 272 000 токенов. По словам Теда Сандерса из OpenAI, выбор модели зависит от бюджета и требований к качеству.

По оценке Dataist, рекомендации OpenAI настраивают поведение моделей под конкретные рабочие процессы, но требуют обновить системные промты и интеграции. Изменение истории в API может привести к повторной работе и дополнительным расходам, а цены Astra заметно растут после лимита в 272 000 токенов.
