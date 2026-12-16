---
lang: ru
title: Как ИИ может изменить модерацию контента с помощью моделей принятия решений
teaser: Musubi представила PolicyLM-1.7B — компактную модель для модерации контента в реальном времени с открытыми весами. Она применяет правила, заданные обычным текстом, к сообщениям менее чем за 50 миллисекунд. По стоимости и скорости модель сопоставима с классификаторами, которые используют соцсети, но может обрабатывать сложные правила без специального обучения. Если правила изменятся, переобучать её не потребуется.
published_at: '2026-10-06T21:08:31.436694+00:00'
listed_at: '2026-10-06T21:08:46.299398+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/10/06/how-ai-decision-models-could-change-content-moderation/
has_cover: true
cover_ref: 10820274779472685974
translation: /news/musubi-releases-a-self-hostable-decision-model-for-content-moderation/
related:
- /news/google-utverzhdaet-chto-embeddinggemma-2-prevoskhodit-konkurentov-vdvoe-krupnee/
- /news/startap-lambda-v-sfere-ii-vychislenii-privlechet-4-mlrd-pered-zaplanirovannym-ip/
- /news/atlassian-ukrepliaet-partnerstvo-s-openai-obiazuias-tratit-na-ee-tekhnologii-no/
- /news/wikimedia-podtverdila-samovolnye-ii-agenty-openai-pravili-viki-pytalis-vzlomat-i/
- /news/anthropic-rasshiriaet-programmu-cyber-verification-program/
- /news/hark-vypustila-ii-assistenta-dlia-lichnykh-zadach-s-uporom-na-privatnost/
- /news/twelvelabs-predstavila-pegasus-1-6-chtoby-uluchshit-dannye-dlia-obucheniia-robot/
- /news/openai-lichno-izvinilas-pered-pravitelstvom-avstralii-no-otvetov-po-prezhnemu-ne/
- /news/openai-snova-vyvodit-iz-sebia-tseluiu-kuchu-matematikov/
- /news/microsoft-opublikovala-skromnyi-prognoz-nobelevskogo-laureata-ii-dobavit-vvp-lis/
- /news/16-letnego-podrostka-spasli-na-gore-vdovodel-posle-togo-kak-on-posledoval-soveta/
- /news/data-tsentr-drax-mozhet-ezhegodno-vybrasyvat-pochti-vdvoe-bolshe-co2-chem-vse-re/
- /news/piarshchitsa-openai-popytalas-prervat-interviuera-kogda-sema-altmana-sprosili-o/
- /news/mirror-particle-sozdaet-model-mira-chelovecheskogo-povedeniia/
- /news/iskusstvennaia-retsenziia-luka-guadanino-zamakhnulsia-na-openai-v-sumburnoi-tekh/
- /news/strakhovshchiki-gotoviatsia-k-mnogomillionnym-iskam-iz-za-vyshedshikh-iz-pod-kon/
- /news/anthropic-dast-startapam-god-besplatnogo-dostupa-k-claude-team-i-1-000-kreditov/
- /news/sud-postanovil-obuchenie-ii-na-materialakh-zashchishchennykh-avtorskim-pravom-ne/
- /news/google-research-raskryla-potentsial-geoprostranstvennykh-modelei-earth-ai-dlia-o/
- /news/issledovateli-prevratili-jepa-iana-lekuna-v-universalnuiu-model-mira-ot-fiziki-d/
---

## Как работает модель

Сооснователь и директор по ИИ Musubi Филип Янкович считает, что модель поможет платформам заранее размечать контент.

По словам Янковича, команды продуктов хотят лучше понимать, что происходит на их платформах, особенно на фоне быстрого роста объёма публикаций. Масштабная и настраиваемая разметка контента может быть для них полезна.

Модели принятия решений привлекли внимание в сфере ИИ после того, как в сентябре Typesafe AI выпустила Jev. Вскоре похожие модели представили OpenAI и Amazon. Вместо текста такая модель выдаёт вероятности исходов. PolicyLM-1.7B выносит бинарное решение: относится ли контент к заданной категории. Поскольку ответы ограничены заранее заданными вариантами, модели работают быстрее и обходятся дешевле больших языковых моделей, сохраняя гибкость архитектуры трансформера.

Одно из ранних применений таких моделей — ограничение нежелательного поведения ИИ-агентов. По той же логике их можно использовать для выявления нарушений со стороны людей.

Янкович говорит, что заинтересовался моделями принятия решений ещё до выхода Jev: в 2024 году он работал над проектом GLiNER — обобщённой моделью для распознавания именованных сущностей, в которой применялись многие из тех же методов.

## Связь с Jev

Musubi не избегает сравнений с Jev и рассчитывает, что интерес к этой модели привлечёт внимание и к модерации контента. В анонсе PolicyLM-1.7B компания описывает её как модель того же типа, что Jev, но специально обученную для модерации контента и доступную для самостоятельного запуска.
