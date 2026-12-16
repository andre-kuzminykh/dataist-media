---
lang: ru
title: Quiver представила приложение для чтения новостей, которое группирует статьи по темам с помощью ИИ
teaser: 'Приложение Quiver собирает статьи, ролики с YouTube и Vimeo, подкасты и публикации из Mastodon и Bluesky в единой ленте. Пользователи могут распределять материалы по темам с помощью небольшой модели ИИ, которая работает прямо на устройстве: она определяет содержание статьи, но не пишет и не пересказывает новости и не отправляет данные в интернет. Quiver разработал бывший инженер-программист Netflix Фредди Карти. Приложение доступно для iPhone, iPhone Duo и iPad, а версия для Mac выйдет позднее.'
published_at: '2026-12-08T18:09:34.531401+00:00'
listed_at: '2026-12-08T18:09:48.017893+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/12/08/quiver-debuts-a-newsreader-that-uses-ai-to-organize-articles-by-topic/
has_cover: true
cover_ref: 3589911397474864517
translation: /news/quiver-launches-an-ai-powered-app-for-sorting-news-by-topic/
related:
- /news/v-ssha-troikh-muzhchin-obvinili-v-perenapravlenii-gpu-nvidia-dlia-prodazhi-megas/
- /news/google-khochet-povzrosleniia-ii-arta-i-poruchila-etu-zadachu-byvshemu-dizaineru/
- /news/naushniki-nothing-za-199-dlia-zametok-pervaia-stavka-kompanii-na-ii-dlia-produkt/
- /news/profsoiuzy-vsego-mira-prizvali-regulirovat-ii-iz-za-sereznykh-riskov-dlia-rabotn/
- /news/microsoft-prizyvaet-srochno-priniat-zakony-o-bezopasnosti-ii-ii-vykhodit-iz-pod/
- /news/startap-bites-dlia-zakaza-edy-na-baze-ii-osnovannyi-souchreditelem-grubhub-privl/
- /news/sdelai-rebenka-kak-nevinnye-detskie-foto-prevrashchaiut-v-otkrovennye-materialy/
- /news/anthropic-sovetuet-kompaniiam-proverit-nelzia-li-oboitis-prostym-kodom-prezhde-c/
- /news/inco-ai-khochet-uskorit-inferens-ii-s-pomoshchiu-kak-vy-uzhe-dogadalis-ii-agento/
- /news/ii-pomogaet-rasstavatsia-no-i-razrushaet-pary-chat-skazal-ne-izmeniai-devushke/
- /news/kitaiskii-politicheskii-golos-prizyvaet-evropu-schitat-realnoi-ugrozoi-dominirov/
- /news/openai-zaiavila-o-proryve-v-reshenii-matematicheskoi-zadachi-kotoroi-bolshe-sta/
- /news/byvshii-issledovatel-anthropic-khochet-naladit-slomannuiu-proverku-bezopasnosti/
- /news/the-new-york-times-podala-v-sud-na-ii-kompaniiu-ilona-maska-za-narushenie-avtors/
- /news/laboratoriia-v-bristole-sozdaet-ii-robotov-chtoby-liudi-dolshe-zhili-samostoiate/
- /news/instinct-i-doordash-obediniaiut-usiliia-chtoby-peredat-dostavku-ii-agentam/
- /news/openai-dobivaetsia-otkloneniia-iskov-o-strelbe-v-shkole-poka-sudia-otkloniaet-pr/
- /news/tainaia-sdelka-nvidia-s-vlastiami-pekina-pomogla-kitaiskim-ii-laboratoriiam-sokr/
- /news/suno-khochet-pereopredelit-chto-schitat-muzykoi-sozdannoi-ii-s-pomoshchiu-novoi/
- /news/novyi-etap-liderstva-ssha-v-poluprovodnikovoi-otrasli-nachalos-stroitelstvo/
---

## Лента из разных источников

Quiver работает с любыми источниками, у которых есть RSS-лента. Этот формат используют новостные издания и блоги, а также подкасты. Кроме того, в приложение можно добавить видео с YouTube и Vimeo и публикации из Mastodon и Bluesky.

В отличие от веб-сервисов Feedly и Inoreader, Quiver — приложение для устройств Apple, которое работает локально. Его можно связать с веб-сервисами FreshRSS, Miniflux или Feedbin либо начать пользоваться им, импортировав файл OPML.

```figure
src: fig_0.jpg
source: "Источник: [techcrunch.com](https://techcrunch.com/2026/12/08/quiver-debuts-a-newsreader-that-uses-ai-to-organize-articles-by-topic/)"
```

Карти рассказал TechCrunch, что хотел создать ленту, объединяющую статьи, YouTube, подкасты, Bluesky и Mastodon и подстраиваемую под его привычки чтения. Пользователь сам выбирает источники и может сортировать записи по темам с помощью модели, работающей на устройстве, а уведомления получать только от интересующих его источников.

Карти почти год разрабатывал Quiver как личный проект. Идея появилась после того, как популярное нативное RSS-приложение Reeder перешло на платную подписку. Карти также хотел поддержать пользователей, которые самостоятельно размещают RSS-сервисы.

## Как приложение сортирует материалы

Модель ИИ на устройстве обучена распознавать, о чём статья. Она не создаёт и не пересказывает новости и не передаёт информацию в интернет, а относит статьи из подключённых лент к заданным категориям независимо от источника. Среди возможных тем — наука, технологии и музыка.

Пользователи могут создавать фильтры по темам и настраивать уведомления, чтобы получать их только по интересующим категориям. Также можно заглушать слова, темы и авторов, оставлять в общей ленте выбранные источники или полностью исключать остальные. Настройки доступны долгим нажатием на статью и синхронизируются между устройствами.

```figure
src: fig_1.jpg
source: "Источник: [techcrunch.com](https://techcrunch.com/2026/12/08/quiver-debuts-a-newsreader-that-uses-ai-to-organize-articles-by-topic/)"
```

В Quiver также есть синхронизация через iCloud, чтение без подключения к интернету, сохранение позиции воспроизведения на YouTube и прослушивание подкастов во время чтения. Приложение поддерживает виджеты на главном экране и экране блокировки, а также автоматизации через Shortcuts.

## Бесплатный тариф и подписка

Начать пользоваться Quiver можно бесплатно: в этом тарифе разрешено подключить до 12 лент. Если приложение подключено к серверу синхронизации, лимита на количество лент нет.

Подписка Quiver+ снимает ограничение на число лент и открывает дополнительные функции, включая уведомления, чтение без подключения к интернету и возможность заглушать материалы. Она стоит $1.99 в месяц или $14.99 в год; также доступна разовая покупка за $39.99.

По оценке Dataist, Quiver объединяет привычную RSS-ленту с сортировкой материалов на устройстве, не отправляя их содержимое в интернет. Часть функций, включая уведомления и чтение офлайн, доступна по подписке, а для неограниченного числа лент нужно подключить сервер синхронизации.
