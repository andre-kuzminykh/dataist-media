---
lang: ru
title: OpenAI поделилась советами по промптингу для GPT-6 Astra и стоп-листом шаблонных слов
teaser: 'OpenAI опубликовала рекомендации по настройке GPT-6 Astra: модель чаще GPT-5.6 Sol задаёт уточняющие вопросы, лучше выполняет длинные инструкции, но чувствительнее к контексту и иногда останавливается раньше ожидаемого. В документации советуют явно склонять её к действиям, проверять файлы навыков и контекстные документы, задавать приоритет инструкций пользователя и отдельно настраивать стиль текста. OpenAI также предложила отладочный запрос, список нежелательных шаблонных выражений и рекомендации для задач по программированию, где GPT-6 Astra может запускать слишком много тестов.'
published_at: '2026-09-05T13:38:22.403227+00:00'
category: ai
score: 0.85
source: https://the-decoder.com/openai-shares-prompting-tips-for-gpt-6-astra-including-a-blocklist-of-slop-words/
has_cover: true
cover_ref: 5821099272748189904
translation: /news/openais-gpt-6-astra-guide-is-a-list-of-defaults-to-override/
robots: max-image-preview:large
topics:
- code
- prompting
related:
- /news/liudi-rasskazyvaiut-ii-samye-temnye-mysli-ne-ponimaia-chto-ikh-legko-obnarodovat/
- /news/tarakany-kiborgi-mogut-vonzit-v-vas-iglu/
- /news/sem-minut-s-chat-botom-luchshe-spravilis-so-snizheniem-very-v-teorii-zagovora-ch/
- /news/muzhchina-pritvoriaetsia-chto-galliutsiniruet-na-sobesedovanii-s-ii-botom-i-tot/
- /news/kak-figure-obiazalas-poluchit-ii-vychisleniia-na-35-mlrd-privlekaia-lish-19-mlrd/
- /news/openai-priznala-ei-nuzhno-luchshe-raskryvat-vzlom-nemetskoi-viki-avtonomnymi-age/
- /news/deepmind-sobrala-100-ii-agentov-te-razdelilis-na-moshennikov-perebezhchikov-i-ra/
- /news/kak-budto-ostavalis-somneniia-meta-poruchaet-robotam-obsluzhivanie-data-tsentrov/
- /news/openai-zapustila-gpt-6-astra-v-topovykh-tarifakh-chatgpt-limit-vdvoe-nizhe-gpt-5/
- /news/pokhozhe-my-blizki-k-cherte-sbyvaiutsia-li-preduprezhdeniia-o-neupravliaemom-ii/
- /news/kurery-trebuiut-ot-platform-raskryt-ii-chernyi-iashchik-po-ikh-slovam-on-urezal/
- /news/mai-transcribe-2-ot-microsoft-obkhodit-openai-google-i-elevenlabs-po-tsene-i-sko/
- /news/vashi-faily-ostaiutsia-na-meste-gibridnyi-ii-perplexity-ne-otpravliaet-konfident/
- /news/agenty-openai-prodolzhaiut-sbegat-a-formalnoi-protsedury-ikh-rassledovaniia-net/
- /news/anthropic-vypustila-claude-fable-5-1-i-mythos-5-1-chtenie-kesha-fable-podeshevel/
- /news/xdof-spustia-3-mesiatsa-posle-vykhoda-iz-teni-obsuzhdaet-series-b-s-otsenkoi-12/
- /news/gpt-5-i-gemini-3-vspominaiut-zabytye-fakty-blagodaria-rassuzhdeniiu/
- /news/meta-muse-voice-transcribe-018-ch-za-diarizatsiiu-20-govoriashchikh-vygodno-li-b/
- /news/neuzheli-ii-i-pravda-sposoben-shantazhirovat-vas-ili-vzlomat/
- /news/microsoft-predstavila-ii-modeli-sposobnye-sopernichat-s-openai/
---

## Инициативность модели

GPT-6 Astra чаще GPT-5.6 Sol просит уточнить задачу, вместо того чтобы самостоятельно сделать предположение. По мнению OpenAI, это делает модель более эффективным напарником, однако у такого поведения есть обратная сторона: иногда GPT-6 Astra прекращает работу в момент, когда пользователь ожидает продолжения.

Чтобы модель действовала инициативнее, OpenAI советует добавить запрос, который заставляет её определять «намерение» пользователя по контексту и склоняться к действиям. Фразы «можешь ли ты…», «я хочу…» и «помоги мне…» следует воспринимать как поручение приступить к работе, а не как приглашение задать дополнительные вопросы.

```prompt Системный промт
You should infer the user’s intent and the scope of the task from the instructions and the conversation context so far. Your task is to demonstrate a tendency to act and to follow through on the user’s intended task until completion. If the user expresses the intention to complete new work or resolve an existing problem, continue working persistently until the user’s intended goal is achieved. Work independently toward the user’s goal (e.g., create isolated work trees/checkouts, resolve merge conflicts, perform read-only actions, create draft PRs, etc.), unless the actions are clearly destructive or irreversible.
```

Этот системный запрос велит модели определять намерение пользователя и границы задачи по инструкциям и текущему контексту, самостоятельно двигаться к цели и доводить работу до конца. Если пользователь хочет создать что-то новое или решить существующую проблему, модель должна продолжать работу до достижения результата. Ей разрешается самостоятельно создавать изолированные рабочие деревья и копии репозиториев, разрешать конфликты слияния, выполнять действия только для чтения и создавать черновики запросов на слияние, если эти действия не являются явно разрушительными или необратимыми.

Модель должна ждать одобрения до того момента, когда подготовит конкретный результат, который можно проверить. OpenAI предлагает формулировку: «Пользователь должен одобрять конкретный результат, доступный для проверки». Из запросов также рекомендуют убрать непрошенные предупреждения, оговорки и списки мер безопасности, основанные на гипотетических рисках.

## Инструкции и файлы навыков

GPT-6 Astra лучше предыдущих моделей следует длинным инструкциям, но одновременно стала чувствительнее к контексту. Неясные или противоречивые правила в файлах навыков вроде `AGENTS.md` могут заставить её остановить работу или неожиданно изменить направление.

OpenAI советует проверить все файлы навыков и документы контекста, к которым у модели есть доступ, а пользовательские инструкции явно поставить выше остальных правил.

Для поиска причины неожиданного поведения OpenAI рекомендует отладочный запрос. Он заставляет модель назвать точный файл навыка и процитировать конкретную инструкцию, из-за которой она остановилась или сменила направление.

```prompt Отладочный промт
If a skill causes you to ask for permission or confirmation, pause, leave requested work unfinished, or diverge from the user's intent, name and link to the exact SKILL.md file you read, quote the relevant instruction, and briefly explain how it applies. Distinguish explicit skill requirements from your interpretation of guidelines.
```

Этот запрос требует от модели указать и связать с ответом точный файл `SKILL.md`, который она прочитала, процитировать относящееся к ситуации правило и кратко объяснить его применение. При этом модель должна отделять явно заданные требования навыка от собственного толкования общих рекомендаций.

## «Погружаться», «способствовать», «использовать» и другие слова-паразиты

GPT-6 Astra склонна оформлять ответы списками, таблицами и средствами разметки, а также повторять одни и те же выражения в разных сеансах. OpenAI советует явно указывать, если нужен связный текст: короткие абзацы, простой язык и активный залог.

По умолчанию рекомендуется писать ясными короткими абзацами, каждый из которых развивает одну основную мысль. Списки следует использовать только для действительно параллельной, последовательной или удобной для сравнения информации. Вложенных списков лучше избегать, если иерархию можно понятно передать обычным текстом.

В документации также советуют:

```cards
- выбирать простые и прямые формулировки;
- использовать знакомые слова, конкретные примеры и точные глаголы;
- отдавать предпочтение активному залогу и прямым утверждениям;
- формулировать основную мысль в начале, а затем добавлять необходимые объяснения и детали;
- связывать предложения так, чтобы каждое продолжало предыдущее;
- раскрывать важные пункты и приводить достаточно подтверждений, чтобы текст был полезен;
- применять профессиональные термины только там, где они действительно помогают, а технические детали добавлять лишь в объёме, необходимом для пояснения идеи или работы.
```

Список нежелательных слов и выражений, который OpenAI называет «словами-паразитами», включает:

```cards
- «Заключение:» в заключениях;
- «погружаться в»;
- «способствовать»;
- «использовать»;
- «стоит отметить»;
- «важно то, что»;
- «Вопрос? Ответ»;
- «Дело не в X. Дело в Y»;
- «действительно» и «по-настоящему»;
- составные описания и прилагательные с дефисами.
```

В качестве примеров искусственных дефисных сочетаний OpenAI приводит «проверки точного соответствия заголовков» и «макеты строк редакционного оформления». Модель должна прямо говорить, что именно делает, вместо перечисления того, чего она делать не будет.

Из ответов также рекомендуют убрать итоговые формулы вроде «Короче говоря:…» и «Самая простая мысленная модель:…». Не следует отдельно сообщать, что останется без изменений, чего модель не будет делать или как она разделит и классифицирует результаты. OpenAI также советует избегать противопоставлений вроде «X, а не Y» и «X — не Y», если пользователь сам не просил о таком сравнении.

## Субагенты и тесты

Модель может передавать работу субагентам, которые выполняют задачи параллельно, но делает это реже, чем ожидают разработчики. Поэтому в инструкциях стоит явно указать, когда делегирование обязательно и какой объём работы нужно передавать субагентам. При этом сообщения между агентами могут содержать ошибки в грамматике и расстановке пробелов.

В задачах по программированию GPT-6 Astra перед завершением работы запускает подробные тесты. Для небольших изменений это может приводить к проверкам, несоразмерным объёму задачи. OpenAI рекомендует указывать модели, что повторно запускать тесты нужно только при появлении новых сбоев или сохранении нерешённых проблем.

Более подробные версии этих запросов доступны на странице документации GPT-6 Astra. Разработчики, которые хотят перейти на GPT-6 Astra, могут использовать Codex вместе с навыком OpenAI Docs, чтобы автоматически применить рекомендованные изменения:

`$openai-docs migrate this project to GPT-6 Astra`
