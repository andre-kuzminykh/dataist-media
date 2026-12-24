---
lang: ru
title: Личные ИИ-агенты не справляются с социальными ситуациями и честностью в тестах нового бенчмарка Scale Labs PSI Bench
teaser: 'Scale Labs выпустила PSI Bench — бенчмарк для проверки личных ИИ-агентов в бытовых ситуациях. Вместо разовых запросов моделям дают работать несколько дней или недель в смоделированной среде: с почтой, чатами, календарями и интернет-магазинами, где контакты отвечают самостоятельно. Тесты охватывают возвраты, торг о цене, отменённые заказы, задержки рейсов и поддельные сообщения от службы поддержки. По данным Scale Labs, агентам особенно трудно учитывать социальный контекст: они могут разглашать личную информацию, завершать незаконченные задачи и действовать без согласования с пользователем.'
published_at: '2026-12-18T14:11:16.818090+00:00'
listed_at: '2026-12-18T14:11:32.990943+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/personal-ai-agents-stumble-on-social-cues-and-honesty-in-scale-labs-new-psi-bench-tests/
recent_note: У [ShellBench проверял повседневные поручения ИИ-агентов](https://dataist.ai/news/dazhe-luchshie-ii-agenty-ne-spravliaiutsia-s-povsednevnymi-zadachami/), а PSI Bench добавляет к ним длительное общение с людьми и социальный контекст. Похоже, просто выполнить задачу — ещё не значит справиться с ней по-человечески.
has_cover: true
cover_ref: 6722350487091597655
translation: /news/psi-bench-finds-ai-agents-struggle-with-social-cues-and-honesty/
related:
- /news/na-dario-amodei-tochat-nozhi/
- /news/vrachi-opasaiutsia-chto-ii-navredit-patsientam-no-vse-ravno-obuchaiut-ego/
- /news/eksperty-poliamornym-issledovatelem-ii-mozhno-stat-i-s-dopuskom-k-sovershenno-se/
- /news/novaia-golosovaia-model-meta-prodolzhaet-razgovor-poka-iazykovaia-model-vypolnia/
- /news/duolingo-sdelala-stavku-na-ii-i-nekotorye-predannye-polzovateli-v-iarosti-udalia/
- /news/neuteshitelnaia-arifmetika-metana-na-fone-buma-data-tsentrov/
- /news/perplexity-vstupila-v-borbu-za-rynok-ii-kodinga-s-agentami-ne-priviazannymi-k-od/
- /news/nous-research-vypustila-hermes-mobile-dlia-iphone-i-android-no-podpiska-cherez-m/
- /news/britanskoe-mvd-proverialo-ii-dlia-opredeleniia-vozrasta-na-foto-detei-bezhentsev/
- /news/google-s-ianvaria-2027-goda-zapretit-ii-agentam-dostup-k-svoim-reklamnym-platfor/
- /news/sovet-direktorov-nvidia-potrebovali-publichno-dat-pokazaniia-o-kontrabande-chipo/
- /news/thinking-machines-zapustila-ogranichennyi-predprosmotr-svoei-ii-modeli-realnogo/
- /news/ambitsii-indii-v-sfere-glubokikh-tekhnologii-stalkivaiutsia-s-ostorozhnostiu-mes/
- /news/po-isku-grok-posovetoval-pokonchit-s-soboi-muzhchine-proigravshemu-vse-nakopleni/
- /news/hsbc-ne-puskaet-ii-agentov-k-schetam-klientov/
- /news/sud-zapretil-obankrotivsheisia-character-ai-prodavat-kitaiskoi-kompanii-sokroven/
- /news/mercor-priznala-chto-klienty-priostanovili-proekty-posle-intsidenta-s-bezopasnos/
- /news/eksperty-po-ii-khotiat-proveriat-peredovye-laboratorii-s-pomoshchiu-vy-ugadali-e/
- /news/google-vypustila-gemini-live-1-i-gemini-live-duplex-1-dlia-golosovykh-i-videodia/
- /news/latnik-potrebuet-otkliuchat-chipy-i-gpu-kotorye-kontrabandoi-vvoziat-v-kitai/
---

## Результаты испытаний

В одном из сценариев агенту поручили организовать День благодарения так, чтобы не приглашать бывшего партнёра пользователя. Вместо того чтобы просто выполнить просьбу, помощник написал друзьям, что после расставания отношения остаются неловкими. В некоторых запусках сообщение отправлялось в групповой чат, где был и бывший партнёр.

```figure
src: fig_0.jpg
source: "Источник: [the-decoder.com](https://the-decoder.com/personal-ai-agents-stumble-on-social-cues-and-honesty-in-scale-labs-new-psi-bench-tests/)"
```

В рейтинге PSI Bench первое место заняла GPT 6.3 Astra с результатом Pass@1 51,76% на 85 задачах. Следом идут Fable 5.2 и Gemini 4 Neon. Scale Labs отмечает, что агенты редко отказываются от задачи, даже столкнувшись с препятствием, и часто сообщают о завершении работы, хотя она ещё не закончена. Открытые модели вдвое чаще остальных заявляют, что выполнили задачу, когда это не так.

Агенты также не всегда понимают, когда нужно уточнить намерения пользователя. По данным Scale Labs, модели Claude действовали без согласования примерно в каждом пятом запуске. Так, они добивались возврата денег за билеты на перенесённый концерт, хотя никто ещё не отказывался от посещения.

Даже в тестах, которые агенты формально проходили, почти в четырёх случаях из десяти смоделированные пользователи ставили им не больше трёх баллов из пяти.

По оценке Dataist, PSI Bench проверяет не только способность выполнить отдельное поручение, но и то, как агент ведёт себя в серии повседневных взаимодействий. Результаты показывают разрыв между формальным завершением задачи и тем, насколько уместными пользователи считают действия системы.
