---
lang: ru
title: 'Отчёт Anthropic об исправлениях в открытом ПО: хорошие и плохие новости'
teaser: Anthropic сообщила, что с октября по 15 декабря её бесплатным инструментом OSS Scanner воспользовались 594 проекта с открытым исходным кодом. Сканер отправил сопровождающим проектов 85 077 отчётов об уязвимостях; исправлены 25% — 21 337. Большинство отчётов, 71 199, содержали предложенный Claude патч, а такие уязвимости примерно на 40% чаще исправляли в течение двух недель. Данные показывают, что ИИ помогает не только находить ошибки, но и готовить исправления, однако сопровождающие проектов всё ещё не успевают закрывать многие из них.
published_at: '2026-12-22T18:07:39.582465+00:00'
listed_at: '2026-12-22T18:07:56.358582+00:00'
category: ai
score: 0.9
source: https://www.wired.com/story/theres-good-news-and-bad-news-in-anthropics-new-open-source-patch-report/
recent_note: Ещё недавно [ИИ заваливал сопровождающих ложными сообщениями](https://dataist.ai/news/ii-meniaet-kiberbezopasnost-okhotniki-za-uiazvimostiami-osvaivaiutsia-v-stremite/), а теперь помогает находить реальные уязвимости и предлагать патчи. Но скорость поиска пока обгоняет возможности команд всё исправлять.
has_cover: true
cover_ref: 16182793362421763276
translation: /news/anthropics-oss-scanner-found-85000-vulnerabilities-but-only-a-quarter-were-fixed/
related:
- /news/cognition-perenesla-svoego-ii-agenta-dlia-programmirovaniia-devin-na-iphone-i-ip/
- /news/kimi-k3-2-flash-sravnialas-s-pro-v-benchmarkakh-no-tratit-namnogo-bolshe-tokenov/
- /news/ne-spravites-vas-zameniat-kak-ii-zastavliaet-novichkov-rabotat-na-urovne-starshi/
- /news/kak-google-shopping-vyiavliaet-temy-pokupatelskogo-sprosa-bez-embeddingov/
- /news/neuzheli-my-stoim-na-poroge-novoi-kriptovoiny/
- /news/rabochaia-gruppa-belogo-doma-po-ii-kak-soobshchaetsia-budet-zashchishchat-amerik/
- /news/anthropic-otfiltrovala-dannye-kotorye-mogut-nastroit-claude-protiv-kompanii/
- /news/uvolennaia-sotrudnitsa-openai-preduprezhdaet-razrabotku-sverkhintellekta-nuzhno/
- /news/indiiskaia-nekommercheskaia-organizatsiia-prosit-zapretit-muse-v-whatsapp-poka-t/
- /news/muzhchina-mesiats-golodal-u-shtab-kvartiry-anthropic-i-popal-v-bolnitsu/
- /news/kak-sostavliat-promty-dlia-claude-opus-5-6-rekomendatsii-anthropic-v-novom-rukov/
- /news/bolnitsy-ssha-vnedriaiut-ii-medsestry-govoriat-chto-ot-etogo-vse-tolko-khuzhe/
- /news/zriteli-ne-khotiat-videt-ii-v-kino-gollivudu-stoit-k-nim-prislushatsia/
- /news/ii-agent-meta-muse-teper-mozhet-napriamuiu-obshchatsia-s-agentami-vashikh-druzei/
- /news/sozdatel-claude-code-boris-chernyi-zaiavil-chto-nastupila-singuliarnost-v-razrab/
- /news/okolo-9-100-vredonosnykh-navykov-zastavliaiut-ii-agentov-ustanavlivat-vredonosno/
- /news/openai-smiagchaet-ogranicheniia-na-ispolzovanie-svoikh-modelei-spetsialistami-po/
- /news/proton-brosaet-vyzov-google-translate-servisom-perevoda-s-uporom-na-konfidentsia/
- /news/ii-mozhet-probit-dyru-v-britanskikh-gosfinansakh-na-ps110-mlrd-k-2036-godu-issle/
- /news/openai-predstavila-gpt-ada-eksperimentalnuiu-ii-model-uskoriaiushchuiu-razrabotk/
---

## Какие уязвимости исправляют

Из всех найденных проблем 12 253 отчёта — 14% — получили оценку высокой или критической серьёзности. По данным Anthropic, сопровождающие проектов исправили 36% уязвимостей из этой группы. Это больше, чем доля исправлений среди всех находок, но всё ещё меньше половины.

```figure
src: fig_0.mp4
source: "Источник: [wired.com](https://www.wired.com/story/theres-good-news-and-bad-news-in-anthropics-new-open-source-patch-report/)"
```

Anthropic допускает, что часть отчётов могла остаться без исправлений, потому что сопровождающие сочли сведения OSS Scanner неверными. Однако выборочная проверка сторонней организации показала, что 99% обнаружений с высокой и критической серьёзностью были обоснованными и правильно оценёнными. Для уязвимостей средней серьёзности этот показатель составил 94%.

## Патчи помогают ускорить исправления

С октября Claude подготовил и проверил хотя бы один предполагаемый патч для 84% отчётов — 71 199 из 85 077. Уязвимости, к которым прилагалось такое предложение, примерно на 40% чаще исправляли в течение двух недель, чем находки из той же группы без патча.

Сооснователь Anthropic Бен Манн отметил, что модели всё лучше находят уязвимости и составляют исправления. По его словам, приоритет компании — передавать патчи сопровождающим проектов с открытым исходным кодом раньше, чем аналогичные возможности появятся у злоумышленников. За два месяца разработчики исправили более 21 000 проблем, часто силами небольших команд добровольцев, добавил Манн.

## Почему защитникам трудно поспевать

За последний год инструменты ИИ ускорили поиск уязвимостей, которыми могут воспользоваться злоумышленники. Быстрое обнаружение ошибок даёт разработчикам и специалистам по кибербезопасности возможность устранять их до того, как они приведут к проблемам. Но автоматизированный поиск создаёт и обратную нагрузку: защитники получают слишком много находок за короткое время и не успевают разбирать их все.

Особенно сложно небольшим проектам с открытым исходным кодом: у них часто не хватает людей и средств. Бесплатную поддержку таким проектам запустили и другие компании, в том числе OpenAI, но масштаб экосистемы остаётся огромным. Статистика Anthropic показывает отдельный прогресс, но общая картина защиты программного обеспечения остаётся неоднозначной.

Бывшая глава Агентства по кибербезопасности и защите инфраструктуры США Джен Истерли ранее говорила WIRED, что ИИ-инструменты могут помочь создавать более безопасные программы и быстрее устранять уязвимости автоматически. В перспективе это может поддержать масштабное обновление и защиту критической инфраструктуры. Пока же разработчики и специалисты по кибербезопасности пытаются справиться с потоком уязвимостей: ускорение поиска само по себе не означает, что исправления будут готовы вовремя.

По оценке Dataist, предложенные ИИ патчи могут помочь сопровождающим быстрее переходить от обнаружения ошибки к её устранению. Но даже при высокой точности отчётов четверть найденных уязвимостей пока исправлена, а для проектов с небольшими командами поток новых находок остаётся серьёзной нагрузкой.
