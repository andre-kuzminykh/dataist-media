---
lang: ru
title: Anthropic запретила криптоанализ с помощью Claude — её математик заявил о прорывах в теории чисел
teaser: 'Anthropic внесла криптоанализ в список запрещённых способов использования Claude: теперь нельзя просить модель разрабатывать методы взлома распространённого шифрования или решать математические задачи, на которых оно основано. Ограничения уже действуют для Claude Opus 5.5, Fable 5.2 и Mythos 5.2 и, по оценке компании, затронут менее 0,006% сеансов Opus. На этом фоне математик Anthropic Левент Альпёге заявил, что с помощью Claude решил несколько задач теории чисел, однако доказательства пока не опубликовал.'
published_at: '2026-12-08T21:07:57.382579+00:00'
listed_at: '2026-12-08T21:08:21.743132+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/anthropic-bans-cryptanalysis-with-claude-as-its-own-mathematician-claims-breakthroughs-in-number-theory/
recent_note: 'Напомним: [Anthropic и OpenAI нашли слабости в криптографии](https://dataist.ai/news/anthropic-i-openai-vystupili-s-sovmestnym-zaiavleniem-o-novykh-dostizheniiakh-v/) и пока решают с властями, когда раскрывать подробности. Похоже, здесь осторожность уже важнее открытой науки.'
has_cover: true
cover_ref: 7865303985820629281
translation: /news/anthropic-bans-claude-from-cryptanalysis-as-its-mathematician-claims-breakthroug/
related:
- /news/nik-klegg-prizval-ministrov-zashchitit-detei-ot-ii-chatbotov-kotorye-ikh-obmanyv/
- /news/nori-zapustila-ii-agenta-kotoryi-pomogaet-semiam-spravliatsia-s-povsednevnymi-de/
- /news/meta-vypustila-kompaktnuiu-zakrytuiu-model-muse-ember-1-1-i-vdvoe-snizila-stoimo/
- /news/quiver-predstavila-prilozhenie-dlia-chteniia-novostei-kotoroe-gruppiruet-stati-p/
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
---

## Что запрещает новая политика

Anthropic объясняет ограничения быстрым ростом математических способностей современных языковых моделей. Запрет распространяется на всех клиентов, в том числе участников Cyber Verification Program. Запросы, отмеченные фильтрами, будут отнесены к категории «криптоанализ».

Разработчикам по-прежнему разрешено добавлять шифрование в приложения, работать над квантовыми алгоритмами, не связанными с криптографией, и исправлять ошибки в существующем криптографическом коде. При этом фильтры могут ошибочно блокировать разрешённую работу — например, исследования новых методов шифрования, теории чисел и теории сложности. Сообщить о ложном срабатывании в Claude Code можно командой `/feedback`.

## Почему компании заговорили о слабостях шифрования

Поводом для ограничений стали сообщения о результатах моделей, обученных решать сложные математические задачи. The New York Times писала, что модели Anthropic и OpenAI обнаружили слабость в криптографии на эллиптических кривых. Она защищает криптовалюты, включая Bitcoin, банковские операции и некоторые коммуникационные платформы.

В совместном заявлении, опубликованном в выходные, OpenAI и Anthropic сообщили о «слабостях в отдельных частях криптографии, защищающей интернет». Компании не уточнили, о каких именно слабостях идёт речь.

По данным The New York Times, ссылающейся на знакомых с ситуацией людей, Anthropic впервые обнаружила проблему в октябре, а OpenAI в основном воспроизвела результат в ноябре. Издание сообщило, что открытия встревожили администрацию Трампа. Американские ведомства опасаются, что однажды ИИ сможет взломать тип шифрования, который долго считался практически неуязвимым и используется для защиты государственных секретов и других чувствительных данных.

## Новые заявления Альпёге пока без доказательств

Пока Anthropic ограничивает использование Claude для криптоанализа, математик компании Левент Альпёге заявил, что вместе с коллегой, чьё имя пока не раскрывает, решил несколько крупных задач теории чисел. Альпёге — автор прежнего результата о гипотезе Римана, полученного с помощью ИИ.

В публикации перечислены восемь тем: новое доказательство расширенной версии гипотезы Римана, другие гипотезы и вопросы теории чисел, предложенная новая концепция и следствия, выходящие за пределы этих задач. Альпёге написал, что специалисты по теории чисел давно подозревали существование лежащей в основе этих результатов идеи, а продвижение стало возможным после того, как он и коллега нашли «правильное определение». Он описал работу как возможность «впервые встретиться с целыми числами» и назвал результат почти научной фантастикой. При этом Альпёге допустил, что другие исследователи могли первыми прийти к некоторым из этих идей.

Пока математик представил мало подтверждений. Он выложил архив из 41 файла Lean и отметил, что в нём ещё есть «мусор». Доказательства, по его словам, появятся позже. Анализ Университета Ватерлоо показал, что в каждом файле сформулировано утверждение, а заканчивается он словом `sorry` — в Lean это заглушка на месте недостающего доказательства.

```figure
src: fig_0.jpg
caption: через X
source: "Источник: [the-decoder.com](https://the-decoder.com/anthropic-bans-cryptanalysis-with-claude-as-its-own-mathematician-claims-breakthroughs-in-number-theory/)"
```

## Что известно о прежнем доказательстве

Новая публикация Альпёге набрала в X более 7 миллионов просмотров — во многом благодаря его прежней работе. 20 ноября 2026 года он представил доказательство гипотезы Римана, подготовленное с помощью ИИ. Тогда он опубликовал полное формальное доказательство на Lean: около 17 миллионов строк в 175 187 файлах.

Сообщество Lean и Mathlib официально подтвердило корректность доказательства. Проверки Университета Ватерлоо подтвердили исходную и сокращённую версии с помощью нескольких независимых ядер.

Однако результат остаётся спорным. Позднее Альпёге признал, что допустил неловкие ошибки при объяснении своей работы. Институт математики Клэя рассматривает, может ли доказательство с помощью ИИ претендовать на приз в 1 миллион долларов, и подчёркивает, что люди также должны понимать доказательство.

По оценке Dataist, в этой истории важно разделять два уровня подтверждения: прежнее доказательство прошло формальную проверку, а новые заявления Альпёге пока подкреплены только файлами-заглушками. Ограничения Anthropic показывают, что компания считает математические способности моделей потенциальным риском для криптографии, но конкретную обнаруженную слабость ни OpenAI, ни Anthropic не раскрыли.
