---
lang: ru
title: Box выбрала Nvidia Nemotron для новой системы поиска по содержимому, рассчитанной на ИИ-агентов
teaser: На конференции для разработчиков Box представила Box Content Retrieval — систему поиска по содержимому, в которую встроят модели для создания эмбеддингов Nvidia Nemotron. По данным компании, это позволит ИИ-агентам быстрее находить подходящие фрагменты документов, а запросы станут в четыре раза быстрее, будут давать на 20% меньше ошибок и требовать на 90% меньше токенов. Функция появится в начале следующего года у всех клиентов Box с тарифом Enterprise Advance.
published_at: '2026-11-05T21:08:39.988501+00:00'
listed_at: '2026-11-05T21:08:51.438555+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/11/05/box-taps-nvidias-nemotron-for-new-agent-first-content-retrieval-system/
has_cover: true
cover_ref: 4595935869439693040
translation: /news/box-chooses-nvidia-models-to-help-ai-agents-search-more-accurately/
related:
- /news/posle-razgroma-na-mestnykh-golosovaniiakh-openai-pytaetsia-zaruchitsia-podderzhk/
- /news/sotrudniki-google-govoriat-chto-im-ne-daiut-rasskazyvat-publike-pravdu-ob-ii/
- /news/meta-polzovateli-v-ssha-teper-mogut-obshchatsia-po-videosviazi-so-svoim-ii-avata/
- /news/google-gemini-omni-1-2-flash-uvelichila-dlinu-video-do-15-sekund-i-snizila-tsenu/
- /news/openai-vypustila-novuiu-model-dlia-kiberbezopasnosti-etogo-dostatochno/
- /news/u-detei-podsevshikh-na-ii-chat-boty-psikhicheskoe-zdorove-zametno-khuzhe/
- /news/greg-brokman-openai-mozhet-byt-gotova-k-ipo-v-2027-godu/
- /news/laureat-gonkurovskoi-premii-priznalsia-chto-ispolzoval-ii/
- /news/soosnovatel-reddit-sozdavat-sotsseti-bolshe-ne-kruto/
- /news/ni-odin-ii-agent-ne-nabral-bolshe-12-v-novom-benchmarke-semianalysis-na-realnykh/
- /news/aktsii-buzzfeed-rukhnuli-a-stavka-na-ii-obernulas-provalom/
- /news/kak-formalno-proveriat-veb-prilozheniia-sozdannye-ii-agentami-s-pomoshchiu-pdd-k/
- /news/kak-nosimye-datchiki-vyiavliaiut-priznaki-vysokogo-davleniia/
- /news/axiom-math-ne-khochet-puskat-ii-shlak-v-matematiku/
- /news/pochemu-vybor-ii-modeli-stal-infrastrukturnym-resheniem/
- /news/dropbox-pokupaet-tigris-data-za-350-mln-chtoby-ukrepit-infrastrukturu-dlia-ii/
- /news/on-zarabatyvaet-na-trollinge-ii-laboratorii-teper-vse-khotiat-s-nim-rabotat/
- /news/avstraliitsy-poka-ne-oshchutili-polzy-ot-ii-i-data-tsentrov-vybory-v-ssha-pokaza/
- /news/ekskliuziv-smart-koltso-aina-khochet-stat-pultom-dlia-vashego-ii-agenta/
- /news/apple-urezaet-vnutrennie-biudzhety-na-ii-i-planiruet-sokrashchat-ikh-dalshe/
---

## Как работает Box Content Retrieval

Вместо того чтобы читать документы целиком, агент получит фрагменты, наиболее подходящие к запросу или задаче. По словам генерального директора Box Аарона Леви, это должно повысить релевантность поиска для агентов.

Система использует проект Nvidia Nemotron Embed, в который входят открытые модели эмбеддингов для автоматизированного поиска. Такие модели обрабатывают данные с помощью больших языковых моделей, чтобы агенты могли эффективнее их использовать. По словам TechCrunch, крупные лаборатории часто уделяют этому классу моделей мало внимания. Однако поиск стал одним из направлений открытого проекта Nvidia: в июле новая версия Nemotron заняла первое место в бенчмарке RTEB, который оценивает качество поиска.

```facts cols=3
4 раза | быстрее
20% | меньше ошибок
90% | меньше токенов
```

## Поиск по смыслу и доступам

Box ожидает, что система будет особенно полезна вместе с активными агентами. В качестве примера компания приводит юристов: им будет проще находить нужные положения договоров и прецеденты. Эмбеддинги Nemotron учитывают не только ключевые слова, но и связанные с ними понятия. Поэтому поиск сможет находить материалы на близкие юридические темы, даже если в документах использованы другие формулировки или язык.

Модели Nemotron доступны бесплатно, но Box Content Retrieval также опирается на уже существующие метаданные Box и настройки разрешений. Поэтому воспроизвести систему с нуля будет сложно. По словам Леви, в одном программном интерфейсе объединены пять технологий.

По оценке Dataist, Box соединяет открытые модели Nvidia с собственными метаданными и контролем доступа, так что результат зависит не только от качества эмбеддингов. Заявленные показатели скорости, точности и расхода токенов — ожидания Nvidia; сроки запуска известны лишь в общем виде: начало следующего года.
