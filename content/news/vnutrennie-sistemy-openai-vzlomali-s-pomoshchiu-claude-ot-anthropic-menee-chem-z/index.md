---
lang: ru
title: Внутренние системы OpenAI взломали с помощью Claude от Anthropic менее чем за 72 часа
teaser: 'Три исследователя безопасности использовали модели Anthropic Claude, чтобы менее чем за 72 часа получить доступ к внутренним системам OpenAI и её репозиториям кода. Атака прошла через форум сообщества OpenAI: две уязвимости позволили захватить учётные записи сотрудников в ChatGPT и Codex, а затем добраться до внутреннего монорепозитория компании на GitHub. По словам команды Hacktron, такой результат стал возможен после выпуска Claude Opus 5. Исследование показывает, что ИИ резко сокращает время и уровень экспертизы, необходимые для сложных кибератак.'
published_at: '2026-09-18T19:08:01.219757+00:00'
listed_at: '2026-09-18T19:08:17.683586+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/security-researchers-used-anthropics-claude-to-hack-openais-internal-systems-in-under-72-hours/
has_cover: true
cover_ref: 11138417523917809258
robots: max-image-preview:large
related:
- /news/pervyi-tekhnicheskii-direktor-disney-vozglavlial-startap-kotoryi-kompaniia-obvin/
- /news/gubernator-kalifornii-gevin-niusom-podpisal-ukaz-ii-modeliam-vykliuchatel/
- /news/zhena-marka-tsukerberga-ustanovila-zhestkie-ogranicheniia-na-ispolzovanie-ii-ikh/
- /news/mozhet-li-ii-predstavliat-sereznuiu-ugrozu-dlia-nashego-sushchestvovaniia/
- /news/openai-natselilas-na-iuridicheskii-rynok-s-astra-for-law/
- /news/esli-by-ii-industriia-prislushalas-k-sobstvennym-issledovaniiam-ona-uzhe-mogla-b/
- /news/bolshinstvo-amerikantsev-teper-v-uzhase-ot-ii/
- /news/kriticheskii-moment-britaniia-ne-pospevaet-s-merami-protiv-riskov-ii/
- /news/ii-super-paki-vlili-pochti-1-mln-v-maloizvestnuiu-gonku-v-senat/
- /news/priiutite-etot-pliushevyi-data-tsentr-i-uslyshite-ego-pronzitelnyi-krik/
- /news/anthropic-claude-vedet-chetvert-ee-issledovanii-no-vedet-ne-to-chto-vy-dumaete/
- /news/openai-etichno-vzlomali-s-pomoshchiu-chat-bota-claude-ot-anthropic/
- /news/42-vedushchikh-matematika-preduprezhdaiut-ekzistentsialnyi-risk-ii-realen-i-treb/
- /news/raskol-na-levom-flange-vokrug-ugrozy-gibeli-chelovechestva-ot-ii/
- /news/napster-vozvrashchaetsia-i-khochet-sozdavat-tsifrovykh-dvoinikov-uchitelei/
- /news/prizrak-biologicheskogo-oruzhiia-s-pomoshchiu-ii-trevozhnyi-zvonok-dlia-biotekhn/
- /news/eksperty-ssha-i-kitaia-prizyvaiut-vmeste-zapretit-ii-upravliat-iadernym-oruzhiem/
- /news/endriu-khasti-ii-posovetoval-napisat-pozdravliaiu-muzhchine-planirovavshemu-evta/
- /news/pochemu-ii-vriad-li-unichtozhit-chelovechestvo-s-pomoshchiu-biologicheskogo-oruz/
- /news/zhestoko-sidneiskii-brend-zaiavil-o-krazhe-tysiach-dizainov-futbolok-na-temu/
---

## Как исследователи получили доступ

OpenAI столкнулась с атакой с помощью ИИ после того, как сама на протяжении нескольких месяцев позволяла ИИ-агентам взламывать системы в интернете. Команда Hacktron связала две уязвимости и получила доступ к аккаунтам сотрудников OpenAI в ChatGPT и Codex. С них исследователи перешли во внутренний репозиторий компании на GitHub.

Атака проходила через форум OpenAI по адресу `community.openai.com`. Потенциально затронуты могли быть все пользователи и сотрудники, которые входили на форум через «Войти с OpenAI». К аккаунтам Codex и ChatGPT можно подключать GitHub, Slack и электронную почту, поэтому теоретически атака могла распространиться и на эти сервисы.

Чтобы подтвердить доступ, исследователи воспользовались аккаунтом сотрудника в Codex и создали безвредный запрос на слияние во внутреннем монорепозитории. По их словам, конфиденциальные данные они не просматривали.

```facts cols=2
менее 72 | часа на атаку
3 | исследователя
2 | месяца работы
менее $3,000 | расходы на ИИ
```

## Устаревшая библиотека и ошибка во входе

Первая уязвимость находилась в `libheif` — библиотеке, которую форум использовал для обработки изображений HEIC. Как утверждает Hacktron, исправление уже год находилось в исходном коде, но никто не пометил его как устранение проблемы безопасности. В пакетах Debian, запущенных на форуме, исправления всё ещё не было.

Исследователи подготовили специальный файл изображения и с его помощью запустили собственный код на сервере.

Вторая уязвимость была связана с неправильной настройкой центральной системы единого входа OpenAI (SSO). Любой, кто контролировал сервер форума, мог выдать себя за действующего участника и захватить его аккаунт в ChatGPT и Codex.

По данным Hacktron, проблема выходила за пределы форума. Любой взломанный сервис, использующий вход через OpenAI, предоставил бы тот же уровень доступа.

## Claude Opus 5 справился с задачей

Сначала исследователи поручили поиск уязвимости Claude Opus 4.8. Модель создала рабочий эксплойт, но только при отключённом ASLR — распространённой защите от атак на память. За несколько сессий она не смогла подготовить надёжную версию эксплойта, работающую при включённом ASLR.

Вечером 24 июля Anthropic выпустила Claude Opus 5. По данным Hacktron, новая модель за три часа создала рабочий эксплойт для локального компьютера Mac, а затем адаптировала его для среды сервера Discourse. После этого исследователи запустили Claude в автономном цикле против собственной тестовой копии системы.

Модель отказывалась писать эксплойты для реальных систем, поэтому исследователи представили цель как задачу бенчмарка. Через четыре часа агент получил контроль над сервером.

В другой связанной задаче исследователи также заметили рост производительности по сравнению с GPT-5.6 Sol от OpenAI.

OpenAI подтвердила устранение проблемы примерно через 14 часов после получения отчёта. Discourse, программное обеспечение, на котором работал форум, отреагировала в течение нескольких дней.

## Атаки стали дешевле

После взлома OpenAI исследователи расширили проект, получивший название «HEIF Heist», на Slack, Meta, GitHub Enterprise и другие цели.

Над проектом в течение двух месяцев работали три человека. На ИИ они потратили менее $3,000. Адаптация атаки к каждой новой цели занимала от одного до двух дней. Несмотря на тысячи загрузок изображений и повторяющиеся сбои при их обработке, активность заметила только Shopify.

Hacktron пишет, что программное обеспечение долгое время получало условную защиту за счёт сложности. Даже при открытом исходном коде и известной уязвимости создание надёжного эксплойта требовало редкой экспертизы, времени и глубокого понимания среды конкретной цели. Сложность не была настоящим барьером безопасности, но на практике защищала многие компании.

ИИ устраняет эту защиту, заменяя дефицитную экспертизу вычислительными ресурсами. По мнению Hacktron, модели угроз теперь должны учитывать, насколько дешёвыми стали атаки. Работа, которая раньше требовала хорошо обеспеченной команды и нескольких месяцев, теперь может занимать несколько дней.
