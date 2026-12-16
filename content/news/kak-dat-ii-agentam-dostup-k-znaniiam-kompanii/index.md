---
lang: ru
title: Как дать ИИ-агентам доступ к знаниям компании
teaser: ИИ-системы постоянно собирают и анализируют данные, но корпоративным ИИ-агентам часто не хватает знаний о том, что эти данные означают именно для конкретной организации. Без такого контекста агентам трудно рассуждать о ситуации, принимать решения и действовать надёжно. В обзоре MIT Technology Review, основанном на опросе 300 руководителей в сфере данных, ИИ и технологий, говорится, что этот пробел — одна из причин, по которым проекты с ИИ-агентами не доходят до производства. В среднем туда переходит лишь 34% таких проектов.
published_at: '2026-10-05T16:15:16.304512+00:00'
listed_at: '2026-10-05T16:15:27.965030+00:00'
category: ai
score: 0.8
source: https://www.technologyreview.com/2026/10/05/1145580/connecting-ai-agents-to-enterprise-knowledge/
has_cover: true
cover_ref: 1890329325292381593
translation: /news/only-34-of-ai-agent-projects-reach-production-review-finds/
related:
- /news/anthropic-nezametno-stanovitsia-krupneishim-korporativnym-donorom-ssha-nakanune/
- /news/aleph-alpha-vypustila-kolibri-model-s-otkrytymi-vesami-v-podderzhku-tsifrovogo-s/
- /news/mask-priznal-pochemu-robotaksi-tesla-nelzia-doveriat-po-nocham/
- /news/issledovateli-otslezhivaiut-kitaiskii-flot-ii-agentov/
- /news/glava-federalnogo-rassledovaniia-trebuet-ot-openai-obiasnit-kak-ona-ostanovit-ii/
- /news/novyi-format-reklamy-chatgpt-zapolniaet-zagruzochnyi-ekran-generatsii-izobrazhen/
- /news/udastsia-li-safeworld-ubedit-liudei-chto-roboty-s-generativnym-ii-im-ne-navredia/
- /news/cohere-north-2-ogranichivaet-raskhody-na-ii-agentov-i-daet-im-pamiat/
- /news/sem-altman-radi-polzy-ii-pridetsia-priniat-i-plokhie-veshchi/
- /news/doklad-mit-ii-vytesniaet-konsultatsii-i-uchebnye-gruppy-podryvaia-doverie-prepod/
- /news/predsedatelstvo-velikobritanii-v-g20-vyvedet-endi-bernkhema-na-mirovuiu-stsenu-k/
- /news/liudi-terpet-ne-mogut-ii-tak-pochemu-zhe-ne-mogut-im-nasytitsia/
- /news/iwf-soobshchaet-o-rezkom-roste-chisla-sozdannykh-ii-materialov-seksualnogo-nasil/
- /news/google-priostanovila-programmu-voznagrazhdenii-za-oshibki-v-otkrytom-po-iz-za-re/
- /news/kitaiskie-khakery-vydavali-sebia-za-sotrudnika-anthropic-chtoby-vyvedat-sekrety/
- /news/mcdonalds-taino-vnedrila-ii-modeli-chtoby-tochno-rasschityvat-tseny-na-svoi-burg/
- /news/ii-zapuskaet-tsikly-obrechennosti-vo-vsekh-sferakh-ekonomiki/
- /news/tramp-predstavil-novye-sily-sverkhintellekta/
- /news/my-sozdali-ii-agenta-dlia-servicenow-no-realnye-bolevye-tochki-okazalis-uzhe-che/
- /news/tramp-naznachil-glavu-razvedki-dzheia-kleitona-kuratorom-ii-v-belom-dome/
---

```figure
src: fig_0.jpg
source: "Источник: [technologyreview.com](https://www.technologyreview.com/2026/10/05/1145580/connecting-ai-agents-to-enterprise-knowledge/)"
```

Организациям нужно запускать и масштабировать больше проектов с ИИ-агентами, чтобы получить обещанный рост эффективности. Иначе они рискуют не оправдать уже вложенные средства и уступить конкурентам, которые эффективнее используют своих агентов.

Обзор оценивает, насколько компании умеют обеспечивать ИИ-агентов контекстом для понимания данных. Авторы рассматривают три вида знаний: семантические знания, эпизодическую память и процедурные знания. Также они изучают, что мешает компаниям расширять доступ агентов к знаниям и какие меры помогают преодолеть эти препятствия.

## Основные выводы

```cards
- **Слабые данные и нехватка знаний тормозят проекты.** В среднем до производства доходит около трети проектов с ИИ-агентами — 34%. С этой проблемой сталкиваются даже технологические компании. Основные препятствия — устаревшие системы данных, вопросы безопасности и конфиденциальности, а также нехватка знаний и контекста.
- **Более развитые знания связаны с успехом агентов.** У небольшого числа лидеров по внедрению в производство за пределы пилотного этапа в среднем проходит 61% проектов. Их возможности в работе со знаниями выше, чем у остальных компаний, особенно в семантической области. Это преимущество тесно связано с более высокой долей проектов, дошедших до производства.
- **Разрозненность данных затрудняет доступ к знаниям.** Чаще всего компании называли главной проблемой недостаточный обмен данными между системами: этот ответ выбрали 55% участников. Лидеры по внедрению чаще указывают на безопасность и конфиденциальность — об этом сообщили 72% представителей этой группы.
- **Компании хотят укрепить связь между данными и агентами.** Руководители ожидают наибольшего эффекта для качества решений от усиления структурной основы, связывающей данные организации с её ИИ-агентами. Опрошенные эксперты считают, что этого можно добиться с помощью слоя знаний.
- **Инвестиции охватят несколько технологий.** Чтобы расширить доступ агентов к знаниям, компании планируют вкладываться в технологии поиска и извлечения данных: пайплайны загрузки, готовые для ИИ API и генерацию с дополнением извлечёнными данными (RAG). В числе приоритетов также ИИ-агенты для оценки и графы знаний.
```

```figure
src: fig_1.jpg
source: "Источник: [technologyreview.com](https://www.technologyreview.com/2026/10/05/1145580/connecting-ai-agents-to-enterprise-knowledge/)"
```
