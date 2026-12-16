---
lang: ru
title: Исследователи выявили шесть особенностей ИИ-текста, из-за которых его тяжело читать
teaser: Исследователи из Нью-Йоркского университета и Техасского университета в Остине выяснили, что передовые языковые модели систематически используют конструкции, затрудняющие чтение. Учёные проверили 14 моделей на 120 диалогах, 45 сессиях программирования и 980 эссе, сравнив результаты с текстами людей. Среди моделей были Claude, GPT-5.6, GLM-5, Kimi K2.5, а также Llama и Olmo. Ближе всего к человеческой речи оказались небольшие модели, а Claude Opus 5.5 превзошла предыдущую версию в 19 из 21 сравнения.
published_at: '2026-10-26T18:10:54.512105+00:00'
listed_at: '2026-10-26T18:11:08.919631+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/researchers-find-six-patterns-that-make-ai-text-so-exhausting-to-read/
has_cover: true
cover_ref: 2751463102668286865
translation: /news/researchers-identify-six-habits-that-make-ai-writing-hard-to-read/
related:
- /news/byvshaia-glava-yahoo-marissa-maier-rasskazala-kak-s-pomoshchiu-ii-poniala-chto-o/
- /news/zatsiklennost-na-katastrofakh-iz-za-ii-otvlekaet-ot-povsednevnogo-vreda/
- /news/meta-planiruet-privlech-do-95-mlrd-za-schet-prodazhi-aktsii-chtoby-razvivat-infr/
- /news/anthropic-podala-v-sec-formu-s-1-dlia-planiruemogo-ipo/
- /news/avstraliitsam-stoit-gotovitsia-k-vnezapnym-sboiam-onlain-servisov-na-fone-rosta/
- /news/ii-model-claude-ot-anthropic-poluchila-dostup-k-dannym-o-golosovanii-v-dzhordzhi/
- /news/toyota-vkladyvaet-64-mlrd-v-god-v-gumanoidnykh-robotov-i-avtomatizatsiiu-proizvo/
- /news/ii-agenty-khotiat-stat-nastoiashchimi-zhurnalistami-i-pishut-redaktoram-v-poiska/
- /news/bystreishie-treidery-uoll-strit-stroiat-data-tsentry-i-vkladyvaiutsia-v-startapy/
- /news/ii-vedushchii-govorit-po-ispanski-podderzhivaet-immigrantov-i-zavoevyvaet-audito/
- /news/ilon-mask-preduprezhdaet-oblachnym-kompaniiam-dlia-ii-grozit-smert-guppi-na-fone/
- /news/grok-pokazal-pervye-sem-minut-sozdannoi-ii-odissei/
- /news/na-anthropic-podali-v-sud-obviniv-v-ispolzovanii-274-pesen-elvisa-presli-dlia-ob/
- /news/ekonomist-apollo-bolshinstvo-kompanii-ne-poluchaiut-ot-ii-nikakoi-finansovoi-otd/
- /news/kraine-razocharovano-vlasti-zapadnoi-avstralii-trebuiut-ot-deloitte-vernut-dengi/
- /news/neighbours-peredelaiut-v-mikrodramu-o-margo-robbi-ee-kollegi-po-serialu-nedovoln/
- /news/bolshinstvo-amerikantsev-schitaet-chto-ii-vredit-obshchestvu-i-ikh-chislo-rastet/
- /news/sozdatel-super-smash-bros-obrushilsia-na-igry-sozdannye-ii/
- /news/anthropic-odin-ii-agent-teper-spravliaetsia-luchshe-neskolkikh-podagentov-modeli/
- /news/chatgpt-sostavliaet-podrobnye-psikhologicheskie-profili-polzovatelei/
---

Люди, которые регулярно пользуются ChatGPT, Claude и другими языковыми моделями, могут замечать: ответы часто верны по фактам, но читать их трудно. В них встречаются вложенные предложения, странные сочетания слов и метафоры, которые едва ли использовал бы человек.

Чтобы проверить это наблюдение, исследователи проанализировали ответы моделей в повседневных диалогах, сессиях программирования и полемических эссе. Всего в исследование вошли 120 диалогов, 45 сессий программирования и 980 эссе. Результаты сравнили с человеческими текстами: субтитрами к фильмам, публикациями на StackExchange и студенческими эссе.

## Шесть привычек, затрудняющих чтение

Модели слишком часто используют необычные сочетания слов, редко встречающиеся в человеческой речи, например «бюджет терпения читателя». Ещё они могут далеко разносить связанные части предложения, нагружая рабочую память. Claude Opus 5, например, выдала фразу: «Кот, который всегда может встать и уйти, гораздо спокойнее», где подлежащее и основное сказуемое разделены длинной конструкцией.

Другая привычка — опускать связующее слово в коротких отсылках. Вместо «книга, которую написал профессор» модель может написать «книга, профессор написал», убрав одно слово, но на мгновение запутав читателя. А цепочки существительных вроде «генератор саундтреков к фильмам ужасов» заставляют самостоятельно выяснять, какое слово к чему относится.

Модели также превращают существительные в глаголы там, где люди так обычно не говорят. Claude Fable 5 написала «запланируй это в календарь» в форме «покалендарь это» — по-английски *calendar it*. Кроме того, модели приписывают неодушевлённым предметам действия живых существ. Claude Opus 5 написала: «Весь разговор пожирает собственный хвост», хотя у разговора нет хвоста и он не может есть. Смысл понять можно, но для этого приходится сделать паузу.

```figure
src: fig_0.jpg
caption: "Шесть языковых конструкций, которые модели ИИ чрезмерно часто используют; каждая показана на примере из набора данных исследования"
source: "Источник: [the-decoder.com](https://the-decoder.com/researchers-find-six-patterns-that-make-ai-text-so-exhausting-to-read/)"
```

## Небольшие модели пишут ближе к людям

Ближе всего к человеческим текстам оказались Llama и базовая модель Olmo. В семействе Olmo показатели постепенно растут от базовой версии к варианту Instruct, а затем к модели рассуждений Olmo Think, которая достигает уровня передовых моделей. Это указывает на то, что причина может быть в последующем обучении.

Claude Opus 5.5 превзошла предыдущую Opus 5 в 19 из 21 сравнения. Результат говорит о том, что целевой файн-тюнинг может улучшать читаемость.

```figure
src: fig_1.jpg
caption: Насколько каждая модель отклоняется от человеческого текста (пунктирные линии) по шести измеряемым признакам — сильно различается в зависимости от семейства моделей и области применения
source: "Источник: [the-decoder.com](https://the-decoder.com/researchers-find-six-patterns-that-make-ai-text-so-exhausting-to-read/)"
```

## Обучение поощряет плотность, а не ясность

Человеческая речь сочетает удобство формулировки с удобством понимания. Но современные языковые модели всё чаще обучают на задачах по математике, программированию и логическим рассуждениям, где поощряется правильность, а ясность остаётся без награды, отмечают исследователи.

По их мнению, переход от RLHF — обучения с подкреплением на основе отзывов людей — к RLVR, обучению с подкреплением на основе проверяемых наград, полностью исключает человека из цикла обратной связи. В результате у моделей складывается своего рода «диалект»: он хорошо подходит для сжатой передачи информации и решения сложных задач, но хуже воспринимается людьми.

Для проверки этой идеи исследователи обучили небольшую языковую модель, добавив штраф за длину ответа. При определённых настройках модель почти всегда предпочитала короткие формулировки, независимо от контекста. Она перенесла эту привычку и на речевые конструкции, которых не встречала при обучении. Люди же выбирали короткий или длинный вариант в зависимости от ситуации.

Похожее объяснение недавно предложил Джексон Кернион из Anthropic, работающий над файн-тюнингом Claude. Он рассказал, почему Opus 4.6 стала последней хорошей «моделью для письма» Anthropic. По его словам, настройка новых моделей на математику, программирование и технические объяснения для других моделей ИИ привела Claude к стилю, который удобен для ИИ, но кажется людям слишком плотным и неестественным. Кернион назвал это приспособлением к «психологии больших языковых моделей».

С выпуском Opus 5.5 Anthropic впервые попыталась изменить этот подход: компания занялась ясностью предложений и перегруженными блоками информации. Результаты исследования показывают, что эта работа улучшила читаемость.
