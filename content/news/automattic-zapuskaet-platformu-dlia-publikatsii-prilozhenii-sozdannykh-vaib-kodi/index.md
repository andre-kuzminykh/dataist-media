---
lang: ru
title: Automattic запускает платформу для публикации приложений, созданных вайб-кодингом, на фоне меняющегося интернета
teaser: Automattic, владелец WordPress.com, запустила Spacefast — сервис для размещения сайтов и приложений, созданных с помощью ИИ-инструментов и промтов. Он добавляет таким проектам базы данных, авторизацию, загрузку файлов, электронную почту и аналитику. Spacefast можно подключить к разным ИИ-агентам и чат-ботам или начать работу с Git-репозитория. Компания рассчитывает конкурировать с Lovable и Emergent, предлагая пользователям самим выбирать инструменты и способ работы.
published_at: '2026-11-09T14:08:48.867728+00:00'
listed_at: '2026-11-09T14:08:58.491043+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/11/09/automattic-debuts-a-platform-to-deploy-vibe-coding-apps-amid-a-changing-internet/
has_cover: true
cover_ref: 3661520705699840
translation: /news/automattic-launches-spacefast-for-prompt-built-apps/
related:
- /news/google-za-god-vypustila-chetyre-varianta-tpu-usilivaia-konkurentsiiu-s-nvidia/
- /news/u-ekspertov-est-partnery-hope-pomozhet-sokhranit-ikh-vmeste/
- /news/mogut-li-avtory-zashchititsia-ot-obvinenii-v-ispolzovanii-ii-s-pomoshchiu-servis/
- /news/klimaticheskie-preimushchestva-ii-poka-ne-dokazany/
- /news/baikery-i-zashchitniki-nasekomykh-obedinilis-protiv-novogo-data-tsentra-google/
- /news/poteriaet-li-dzhensen-khuang-post-dzheffri-zonnenfeld-iz-ielia-otsenivaet-shansy/
- /news/glava-microsoft-ai-gotov-priznat-za-ii-agentami-prava-esli-uvidit-ubeditelnye-do/
- /news/lovushka-effektivnosti-pochemu-optimizatsiia-vsego-podriad-mozhet-obernutsia-ser/
- /news/andrei-karpati-za-vykhodnye-sozdal-platformu-otobrannykh-video-s-pomoshchiu-clau/
- /news/uzhasno-chto-google-ne-daet-polzovateliam-prosto-otkliuchit-ii-obzory-google/
- /news/mozg-kak-kompiuter-metafora-sformirovala-sovremennyi-ii-no-mozhet-sbivat-s-tolku/
- /news/ifpi-predupredila-albanize-oslablenie-avtorskikh-prav-radi-ii-obernetsia-katastr/
- /news/mamdani-obvinil-google-v-tom-chto-kompaniia-ispolzuet-monopoliiu-chtoby-davit-na/
- /news/avtor-gorkogo-uroka-prigotovil-gorkii-urok-dlia-storonnikov-masshtabirovaniia-bo/
- /news/1-0-v-polzu-chelovechestva-na-vyborakh-v-ssha-ii-data-tsentry-i-bro-oligarkhiia/
- /news/ii-agentam-dlia-programmirovaniia-vse-eshche-nuzhna-ruchnaia-dorabotka-pochti-v/
- /news/modeli-mira-skoro-budut-povsiudu-chto-o-nikh-nuzhno-znat/
- /news/zasorenie-ii-britanskie-gosuchrezhdeniia-otbivaiutsia-ot-potoka-zhalob-napisanny/
- /news/goriachie-kholodilniki-lozhnaia-iadernaia-trevoga-i-krazha-6-mlrd-my-na-poroge-e/
- /news/po-memorandumu-razvedki-ssha-rukovoditelia-megaspeed-zaverbovali-sledit-za-glavo/
---

## От Stattic к Spacefast

Проектом руководит Батухан Икоз. Он начал работать над ним во время одного из хакатонов Automattic в начале года, когда занимался кроссплатформенным приложением для обмена сообщениями Beeper. Друзья без технического опыта присылали ему ссылки на проекты, созданные с помощью промтов и размещённые на Vercel. Икоз решил, что для запуска таких проектов нужен более простой способ, и начал разрабатывать сервис под названием Stattic — позднее его переименовали в Spacefast.

В Automattic уже была инфраструктура, включая сеть доставки контента, которую можно было использовать вместо Cloudflare. Икоз сначала поделился решением с друзьями, а затем добавил функции, чтобы расширить его возможности.

В сентябре компания запустила Spacefast в ограниченном режиме, чтобы собрать отзывы. Сервис использовали для внутренних макетов, слайд-шоу и сайтов с предложениями. При этом Spacefast конкурирует не только с Lovable и Emergent: Figma, Canva и Notion тоже выпускают продукты на стыке создания приложений с помощью промтов, макетов и презентаций.

```figure
src: fig_0.jpg
caption: Игра в стиле «Офиса» на Spacefast
source: "Источник: [techcrunch.com](https://techcrunch.com/2026/11/09/automattic-debuts-a-platform-to-deploy-vibe-coding-apps-amid-a-changing-internet/)"
```

## Выбор инструментов и корпоративные клиенты

Пользователи могут подключить к Spacefast ChatGPT, Claude, Hermes, OpenClaw, Grokbot, Muse, Pi, Cursor, Opencode или Amp. Другой вариант — связать сервис с Git-репозиторием.

Икоз считает, что Spacefast отличается от Lovable возможностью выбрать ИИ-агента и самостоятельно определить, как работать с сервисом. Но такой выбор подходит не всем: некоторым пользователям удобнее, когда продукт уже настроен за них.

Spacefast также может опираться на другие продукты Automattic: компания рассчитывает проще добавлять веб-аналитику, интеграцию с WordPress и функции электронной торговли через WooCommerce. Для корпоративных клиентов, по словам Икоза, актуальна проблема разрастания числа ИТ-сервисов: маркетинговые команды создают посадочные страницы в сервисах вроде Lovable, а компании хотят объединить эти инструменты и работать с поставщиком, который понимает корпоративные потребности. Икоз добавил, что у Automattic уже есть опыт обслуживания таких клиентов.

## Удержание пользователей и перемены в интернете

Икоз ожидает, что часть пользователей уйдёт после запуска: некоторые попробуют Spacefast, но вскоре потеряют интерес к созданию приложений. Задача команды — сделать так, чтобы проект на Spacefast было легко собрать, а результат был лучше, чем без этого сервиса.

Тем временем ИИ-чат-боты и сводки сокращают трафик сайтов и издателей. Рост рекламной выручки Google тоже замедлился. Икоз отмечает, что теперь люди создают сайты с помощью ChatGPT или Claude вместо размещения проектов на WordPress; по его мнению, по мере расширения интернета некоторым сайтам система управления контентом может вовсе не понадобиться.

Запуск Spacefast состоялся на фоне сложного периода в Automattic. Совет директоров отстранил генерального директора Мэтта Малленвега, но через несколько дней он вернул контроль над компанией. Позже мятежный совет заменили, а временный финансовый директор ушёл через несколько недель после назначения. В октябре TechCrunch сообщал о сокращениях в нескольких подразделениях Automattic и ожидании новых увольнений.

По оценке Dataist, Spacefast использует инфраструктуру Automattic, чтобы упростить запуск сайтов и приложений, созданных с помощью ИИ-инструментов. Но сервис выходит на рынок, где уже работают платформы для такого способа разработки, а сама компания признаёт, что часть пользователей может быстро потерять к нему интерес.
