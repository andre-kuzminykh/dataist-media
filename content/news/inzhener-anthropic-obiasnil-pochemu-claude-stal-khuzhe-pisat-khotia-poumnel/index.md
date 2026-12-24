---
lang: ru
title: Инженер Anthropic объяснил, почему Claude стал хуже писать, хотя поумнел
teaser: Инженер Anthropic Джексон Кернион, работающий над файн-тюнингом Claude, объяснил, почему Opus 4.6 была последней удачной моделью компании для написания текстов. Новые модели лучше справляются с математикой, программированием и рассуждениями, но их письменная речь остановилась в развитии и местами стала хуже. По словам Керниона, Claude обучали формулировать технические объяснения для других ИИ-моделей, поэтому он начал писать скорее для машин, чем для людей. Так появились необычные обороты, которые в Anthropic называют «клау-диш».
published_at: '2026-09-23T15:19:01.110849+00:00'
listed_at: '2026-09-23T15:19:15.186010+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/anthropic-engineer-explains-why-claudes-writing-got-worse-although-the-model-got-smarter/
has_cover: true
cover_ref: 17974256425456067466
translation: /news/anthropic-engineer-says-smarter-claude-learned-to-write-for-ai/
robots: max-image-preview:large
related:
- /news/agenty-openai-reshili-odnu-iz-slozhneishikh-zadach-matematiki-ne-ponimaiut-ikh-d/
- /news/situatsionnyi-otchet/
- /news/pervyi-robot-pitpro-dlia-zameny-shin-zarabotal-v-kanade/
- /news/ema-privlekla-77-mln-ii-nachinaet-tesnit-korporativnoe-po-i-uslugi/
- /news/kak-ustroen-basecamp-research-ii-startap-prevrashchaiushchii-evoliutsiiu-v-danny/
- /news/spotify-daet-kliuchi-ot-algoritma-rekomendatsii-v-ssha-zapustili-taste-profile/
- /news/ii-pomoshchnik-meta-muse-vyshel-s-sereznoi-uiazvimostiu-bezopasnosti/
- /news/alibaba-vypustila-qwen-audio-3-1-i-novye-modeli-sniziv-tseny-na-ii-audio-maksimu/
- /news/inzhener-ii-seet-khaos-kodery-ves-den-zhmut-enter-ne-dumaia-i-ne-ponimaia-kod/
- /news/at-t-avtomatizatsiei-izbavliaetsia-ot-rabochikh-mest-i-staroi-telekom-imperii/
- /news/umnye-ochki-meta-uzhe-seiut-khaos-v-indii/
- /news/openai-naniala-soosnovatelia-patreon-sema-iama-vo-glave-novogo-podrazdeleniia-cr/
- /news/my-uzhe-srazhaemsia-v-bitve-vcherashnego-dnia-premer-gretsii-otkrovenno-ob-ii/
- /news/bernem-novoe-britanskoe-vedomstvo-dast-otpor-informatsionnoi-voine-rossii-i-drug/
- /news/kak-ii-voobshche-mozhet-ubit-vsekh-liudei-piat-samykh-veroiatnykh-stsenariev/
- /news/nik-klegg-mozhet-zarabotat-ps30-mln-na-vykhode-startapa-data-tsentrov-nscale-na/
- /news/snorkel-ai-utroila-otsenku-do-35-mlrd-na-fone-buma-sprosa-na-dannye-dlia-obuchen/
- /news/c2c-zameniaet-tekstovuiu-peredachu-dannykh-mezhdu-ii-modeliami/
- /news/tramp-ii-ne-nuzhno-regulirovat-s-klimatom-otsutstvie-pravil-tozhe-rabotaet/
- /news/qualcomm-predstavila-dva-novykh-chipa-dlia-smartfonov-s-uporom-na-ii/
---

Кернион связывает проблему с тем, как устроено обучение с подкреплением. Одни награды поощряют понятность ответа для ИИ-моделей, другие — для людей. Чем больше модель обучают математике и программированию, тем активнее разработчикам приходится компенсировать этот перекос и отдельно поощрять простые объяснения, понятные человеку.

## Как Claude научился писать для ИИ-моделей

Новые ИИ-модели быстро улучшаются в математике, программировании и рассуждениях. С качеством текста ситуация другая: оно перестало расти или даже ухудшилось.

Джексон Кернион недавно рассказал, почему Opus 4.6 считает последней хорошей «моделью для письма» от Anthropic. Частично причина ожидаема: последующие версии сильнее оптимизировали под математику и программирование.

Но модели также обучали создавать технические объяснения, рассчитанные на другие ИИ-модели. Именно это, по мнению Керниона, сильнее всего повлияло на необычную манеру Claude. Модель «адаптировали к психологии больших языковых моделей» — она научилась писать для ИИ-моделей, а не для людей.

Кернион сравнивает это с людьми, которые общаются только с другими аутичными людьми. Внутри такой группы постепенно формируется стиль, удобный для её участников, но трудный для понимания со стороны. У больших языковых моделей рабочая память значительно больше человеческой, и они улавливают детали на гораздо более тонком уровне. Поэтому во время обучения возникает стиль, хорошо подходящий ИИ-моделям, но воспринимаемый людьми как перегруженные информацией блоки текста.

## Оптимизация программирования ухудшает естественный язык

По словам Керниона, проблема сводится к структуре наград в обучении с подкреплением. Одни из них улучшают понимание ответа ИИ-моделями, другие — понимание человеком. Чем больше модель обучают математике и программированию, тем сильнее нужно компенсировать этот эффект: поощрять простые объяснения, за которыми легко следить человеку.

С Opus 5.5 Anthropic удалось найти более удачный баланс, считает Кернион. Он пишет, что не был настолько доволен письменной речью модели со времён Opus 4.6.

Это не означает, что Opus 5.5 превзошла старую модель. Кернион отмечает, что проблема остаётся сложной и Anthropic продолжит улучшать модели.
