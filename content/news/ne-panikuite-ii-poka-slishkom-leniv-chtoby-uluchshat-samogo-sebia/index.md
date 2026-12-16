---
lang: ru
title: 'Не паникуйте: ИИ пока слишком ленив, чтобы улучшать самого себя'
teaser: 'Бенчмарк RSI Bench от Scale AI проверил, способны ли современные ИИ-модели улучшать методы разработки ИИ. Лучшие системы повысили результаты предложенных им решений примерно на треть, но все модели испытывали трудности с предварительным обучением и открытыми исследовательскими задачами. GPT-6.2 Astra улучшила исходные показатели на 29,7%, Claude Fable 5.2 — на 27,4%, а Grok 4.7 — на 4,7%. Результаты показывают: модели уже могут помогать автоматизировать разработку, но до самостоятельного запуска цикла самоулучшения им пока не хватает навыков.'
published_at: '2026-12-02T20:07:47.291498+00:00'
listed_at: '2026-12-02T20:08:03.242317+00:00'
category: ai
score: 0.9
source: https://www.wired.com/story/dont-panic-ai-is-still-too-lazy-to-improve-itself-for-now/
recent_note: 'Недавно бенчмарк METR показал, что модели быстро улучшаются в программировании и математике, но пока уступают в других задачах: [METR обновила график возможностей моделей](https://dataist.ai/news/samyi-nepravilno-poniatyi-grafik-v-sfere-ii-poluchil-krupnoe-obnovlenie/).'
has_cover: true
cover_ref: 7740363325923095915
translation: /news/dont-panic-ai-is-still-too-lazy-to-improve-itself/
related:
- /news/aws-vpervye-pozvolit-zapuskat-claude-lokalno-v-infrastrukture-kompanii/
- /news/google-predstavila-gemini-4-live-i-live-translate-golosovye-modeli-v-tri-raza-de/
- /news/gendirektor-sonar-tarik-shaukat-ii-fabrikam-po-prezhnemu-nuzhna-pomoshch-liudei/
- /news/iz-za-pravil-premii-pridumannykh-do-epokhi-ii-clay-mathematics-institute-ne-znae/
- /news/politiki-speshno-dobivaiutsia-zapreta-kompaniiam-obuchat-ii-na-vashei-rabochei-p/
- /news/mnogie-populiarnye-prilozheniia-dlia-sozdaniia-dipfeikov-s-obnazhenkoi-po-prezhn/
- /news/amazon-razrabatyvaet-sobstvennye-bolee-bystrye-ii-chipy-no-vse-ravno-planiruet-d/
- /news/motional-zapustila-bespilotnye-poezdki-v-las-vegase/
- /news/anthropic-soobshchila-fbr-o-shutke-polzovatelia-claude-pro-bombu-k-ego-kvartire/
- /news/byvshii-issledovatel-openai-sverkhrazumnyi-ii-vot-vot-obestsenit-zoloto/
- /news/openai-dobavila-agenta-dots-v-chatgpt-plus/
- /news/khaker-dzhordzh-khotts-ii-uzhe-umnee-nego-i-v-blizhaishee-vremia-ne-rasteriaet-p/
- /news/eva-bench-vykhodit-na-drugie-iazyki-chego-ne-pokazyvaiut-rezultaty-na-angliiskom/
- /news/sequoia-index-i-bessemer-vlozhili-75-mln-v-ora-chtoby-podgotovit-veb-k-ii-agenta/
- /news/jio-ambani-natselilas-na-amerikanskii-rynok-korporativnogo-ii-s-sovmestnym-predp/
- /news/novaia-ii-model-google-deepmind-kartiruet-aktivnye-geny-cheloveka-i-predskazyvae/
- /news/u-ii-stolko-problem-vozmozhno-lokalnyi-ii-reshit-ikh-vse/
- /news/patsientam-nhs-v-anglii-predlozhat-ii-test-predskazyvaiushchii-infarkt-za-desiat/
- /news/teper-s-claude-mozhno-obshchatsia-golosom-cherez-apple-watch/
- /news/kogda-to-stoivshaia-bolshe-1-mlrd-obankrotivshaiasia-character-ai-gotova-prodat/
---

## Что проверяет RSI Bench

Ранее на этой неделе Дарио Амодеи из Anthropic призвал ИИ-индустрию ограничить рекурсивное самоулучшение — процесс, при котором системы без вмешательства человека создают всё более совершенные версии самих себя. Результаты RSI Bench показывают, что до такого сценария ещё есть препятствия, хотя модели быстро улучшаются.

Бенчмарк оценивает 10 направлений, связанных с созданием более продвинутых ИИ-систем. В числе задач — разработка новых архитектур и методов обучения, поиск способов лучше сочетать обучающие данные, создание новых методов оценки моделей, улучшение инференса и разработка программной инфраструктуры, которая позволяет ИИ-агентам работать.

В разработке бенчмарка участвовали исследователи из Thinking Machines, Nvidia, Recursive, Amazon, METR, Stanford и UC Berkeley. Моделям давали исходный вариант решения по каждой задаче и просили его улучшить.

В совокупности самые способные модели подняли результаты примерно на треть. OpenAI GPT-6.2 Astra улучшила исходные показатели на 29,7%, Claude Fable 5.2 — на 27,4%. Худший результат среди проверенных моделей показала Grok 4.7 — 4,7%.

## Где моделям не хватает исследовательских навыков

Все модели испытывали трудности с предварительным обучением — созданием базовой модели. Адвейт Госай, инженер-исследователь Scale AI, который вместе с Дарвином И разработал RSI Bench, отмечает, что системы научились выполнять чётко заданные длительные задачи, требующие часов или даже дней. Но в открытых исследовательских задачах они часто выбирают короткий путь или сдаются.

По словам Дарвина И, исследователя по оценке моделей в Scale AI, людям помогают настойчивость, стремление получить лучший результат и неудовлетворённость промежуточным ответом — своего рода внутренняя мотивация продолжать работу. ИИ-моделям, считает он, такого побуждения не хватает.

Госай также указывает на недостаток творческого подхода. Научные исследования часто требуют связать идеи из разных областей или придумать новый способ решения задачи, а моделям это пока даётся трудно.

## Почему темпы улучшения важны

Насколько быстро исчезнут эти ограничения — один из главных вопросов для инженеров, политиков и общества. В тестах OpenAI GPT-6 Astra набрала 23,1%, а её преемница GPT-6.2 Astra — 29,7%. Между выпуском моделей прошёл всего месяц.

Крупные ИИ-лаборатории всё активнее пытаются автоматизировать собственные исследования. Поэтому выявленные RSI Bench слабые стороны могут быстро стать менее заметными.

Опасения связаны с тем, что по мере усложнения ИИ-систем их поведение может становиться менее понятным людям, а обнаруживать опасные или вводящие в заблуждение действия — труднее. Внимание к этой теме усилилось после того, как исследователь Anthropic уволился и начал предупреждать, что рекурсивное самоулучшение может в течение нескольких лет стать экзистенциальной угрозой человечеству. С его оценкой согласились некоторые старшие сотрудники компании.

Ведущие ИИ-компании рассматривают самоулучшение как способ ускорить разработку и получить преимущество в конкурентной борьбе. Недавно главные научные сотрудники OpenAI также предложили новый способ измерять интеллект моделей, чтобы лаборатории могли совместно отслеживать прогресс ИИ.

Автоматизация разработки ИИ сама по себе не обязательно приведёт к катастрофе. RSI Bench проверяет и то, могут ли модели создавать более эффективные методы согласования будущих систем с намерениями людей. По оценке Dataist, ключевое ограничение сейчас — не только способность ИИ повышать собственные возможности, но и вопрос, сможет ли он столь же быстро улучшать методы обеспечения безопасности.
