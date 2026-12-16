---
lang: ru
title: Профессор математики назвал новое доказательство расширенной гипотезы Римана от OpenAI «психоделическим сном сверхчеловеческого ИИ»
teaser: 'OpenAI опубликовала 12 новых рукописей с математическими результатами, в том числе предполагаемым доказательством расширенной гипотезы Римана. Работа занимает около 150 страниц и опирается на две другие статьи, созданные ИИ: одна из них длиннее 200 страниц, другая — 100. Профессор математики Абхишек Саха назвал доказательство непохожим на привычную человеческую математику. При этом математик MIT Эндрю Сазерленд независимо проверил машинно-читаемые доказательства OpenAI на языке Lean: доказательство гипотезы Римана прошло все проведённые им тесты.'
published_at: '2026-12-13T12:08:48.123938+00:00'
listed_at: '2026-12-13T12:09:04.039550+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/math-professor-calls-openais-new-extended-riemann-hypothesis-proof-a-psychedelic-dream-conjured-up-by-a-superhuman-ai/
recent_note: 'Совсем недавно сообщество Lean подтвердило корректность доказательства Альпёге, созданного с Claude: [Lean проверило доказательство гипотезы Римана](https://dataist.ai/news/soobshchestvo-lean-i-mathlib-ofitsialno-podtverdilo-korrektnost-dokazatelstva-gi/). Но теперь одной формальной проверки мало — важно ещё понять, что именно она подтверждает.'
has_cover: true
cover_ref: 14793576954704926519
translation: /news/openai-publishes-a-riemann-hypothesis-proof-called-alien/
related:
- /news/dario-amodei-rezko-raskritikoval-kolleg-oni-ne-ponimaiut-kakuiu-tekhnologiiu-soz/
- /news/fanaty-robot-wars-rastiat-novoe-pokolenie-boitsov-robotov/
- /news/google-mogla-priostanovit-sotrudnichestvo-so-startapom-mercor-po-razmetke-dannyk/
- /news/vooruzhennye-ii-roboty-dostavshchiki-vedut-sebia-pugaiushche/
- /news/gonka-ii-tolkaet-avstraliiu-na-opasnyi-put-nuzhno-zamedlitsia-poka-ne-pozdno/
- /news/openai-nakonets-raskryla-skolko-vody-tratit-na-rabotu-modelei/
- /news/byvshie-spetsialisty-po-bezopasnosti-openai-i-anthropic-prizyvaiut-zakonodatelei/
- /news/britanskii-reguliator-po-bezopasnosti-ii-vpervye-predstavil-svod-rekomendatsii-d/
- /news/muzhchina-obratilsia-v-bolnitsu-posle-togo-kak-chatgpt-predupredil-ego-o-simptom/
- /news/issledovanie-openai-google-i-anthropic-zavisiat-ot-odnoi-i-toi-zhe-nebolshoi-gru/
- /news/ugrozy-ii-bezopasnosti-suzili-okno-poka-bedu-eshche-mozhno-predotvratit/
- /news/molmo-3-dobavliaet-kompaktnym-modeliam-dlia-raboty-s-izobrazheniiami-otkrytoe-po/
- /news/sotsseti-zapolniaet-strannyi-ii-kontent-s-dzheki-lianom-ubitym-v-niu-iorkskom-me/
- /news/vse-bolshe-priznakov-togo-chto-ii-industriia-nesetsia-k-katastrofe/
- /news/whatsapp-zapuskaet-instrument-dlia-preduprezhdeniia-o-moshennichestve-kak-on-rab/
- /news/openai-po-soobshcheniiam-ne-vypolnila-pochti-vse-noiabrskie-tseli-no-vse-eshche/
- /news/pervye-otzyvy-o-pervom-polnostiu-sozdannom-ii-filme-v-kinoteatrakh-ssha-mrak/
- /news/novyi-proekt-soosnovatelia-zoox-robot-dostavshchik-meniaiushchii-formu/
- /news/dario-amodei-sovetuetsia-so-svoei-loshadiu-prinimaia-vazhnye-resheniia-dlia-anth/
- /news/pochti-vo-vsekh-stsenariiakh-iz-novoi-stati-anthropic-k-2029-godu-ii-sovershaet/
---

## Что именно проверили

Саха сравнил подход OpenAI с доказательством Левента Альпёге, подготовленным с помощью Claude. По его мнению, работа OpenAI выходит за пределы узнаваемых оснований теории чисел и, похоже, использует новую математическую теорию, выработанную моделями OpenAI при работе над другими статьями о вычислительной сложности. Насколько на этот подход повлияла работа Альпёге, Сахе определить трудно. Саму манеру доказательства он описал как очень необычную.

Сазерленд использовал Claude Code, чтобы отдельно проверить машинно-читаемые доказательства OpenAI на Lean. Помимо расширенной гипотезы Римана, проверку прошли несколько вариантов гипотезы abc — классический и вариант с явными границами. Ещё одно утверждение не прошло сравнительный тест из-за различия во вспомогательной лемме.

Однако такие проверки подтверждают только утверждения в том виде, в каком они записаны на Lean. Как отмечает Сазерленд в журнале проверки, отдельно нужно выяснить, точно ли эти утверждения соответствуют заявлениям OpenAI в рукописях.

## Математики не успевают за новыми доказательствами

Публикация OpenAI вышла на фоне потока заявлений о доказательствах, созданных с помощью ИИ. В начале декабря математик Anthropic Левент Альпёге сообщил, что вместе с коллегой и при активном использовании Claude решил несколько крупных задач теории чисел, включая расширенную гипотезу Римана.

В отличие от OpenAI, Альпёге пока не представил доказательства своих утверждений. Вместо этого он выложил 41 нескомпилированный файл Lean, каждый из которых заканчивается словом `sorry` — обозначением отсутствующего доказательства. Даже после формальной проверки доказательства Альпёге для гипотезы Римана в ноябре Институт математики Клэя заявил, что одной формальной корректности недостаточно: нужны подробное человеческое понимание доказательства и неспешная проверка.

Критика экспертов касалась и неотшлифованного кода Альпёге, опубликованного без обычной научной рукописи, и более ранней публикации OpenAI: тогда компания выпустила свыше 700 трудных для понимания рукописей, созданных ИИ. Математики указывали, что научные стандарты требуют, чтобы люди могли проследить доказательство, прежде чем считать задачу решённой. Новые 12 статей OpenAI увеличили отставание: исследователи всё ещё только начинают разбираться в прежних результатах.

По оценке Dataist, проверка Lean помогает установить формальную корректность записанных утверждений, но сама по себе не подтверждает, что они совпадают с выводами рукописей или понятны математикам. В этой истории проверяемость кода и человеческое понимание доказательства остаются разными задачами.
