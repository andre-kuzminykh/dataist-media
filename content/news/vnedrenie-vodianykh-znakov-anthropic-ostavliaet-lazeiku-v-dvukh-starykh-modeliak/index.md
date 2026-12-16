---
lang: ru
title: Внедрение водяных знаков Anthropic оставляет лазейку в двух старых моделях Claude
teaser: 'Anthropic добавляет водяные знаки в Claude Mythos 5, Claude Opus 4.7, Claude Opus 4.6 и Claude Sonnet 4.6. На Claude Opus 4.6 и Claude Sonnet 4.6 разработчики, однако, могут отключить метку, немного изменив один из параметров генерации. Компания объясняет внедрение водяных знаков сроком по закону ЕС об ИИ: модели, выпущенные после 2 августа 2026 года, получают метку сразу, а более ранние — поэтапно. Водяной знак встроен в модель, поэтому действует на разных платформах и не отключается клиентами.'
published_at: '2026-10-31T20:09:26.393980+00:00'
listed_at: '2026-10-31T20:09:45.678048+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/anthropics-watermark-rollout-leaves-a-loophole-on-two-older-claude-models/
has_cover: true
cover_ref: 4011065918630735446
translation: /news/anthropic-adds-claude-watermarks-but-two-models-have-a-bypass/
related:
- /news/pora-nakonets-v-sportzal-ii-roboty-uzhe-tam-kachaiutsia/
- /news/otkrytye-ii-modeli-desheveiut-i-stanoviatsia-luchshe-kak-polzovatsia-imi-ne-opla/
- /news/v-okruge-albaneze-rastet-nedovolstvo-khudozhniki-greindlera-obedinilis-protiv-be/
- /news/openai-planiruet-obuchat-modeli-na-dannykh-sessii-kiberbezopasnosti-daybreak-blu/
- /news/sem-altman-razgnevannym-matematikam-potok-ii-materiala-nikuda-ne-denetsia/
- /news/izvrashchentsy-s-pomoshchiu-ii-razdevaiut-znamenitostei-na-snimkakh-paparatstsi/
- /news/ii-vash-novyi-pomoshchnik-v-liubvi-kak-chat-boty-meniaiut-znakomstva/
- /news/zhutkii-novyi-stiler-ispolzuet-ii-chtoby-sobirat-dose-na-zhertv/
- /news/google-deepmind-sozdala-globalnuiu-kartu-lesov-po-sputnikovym-dannym-i-s-pomoshc/
- /news/muse-ot-meta-mozhet-perevernut-tselye-otrasli-no-poka-etogo-ne-proizoshlo/
- /news/microsoft-predlagaet-dobrovolnoe-uvolnenie-chetverti-sotrudnikov-sokhraniaia-kom/
- /news/openai-privlekla-lish-11-mlrd-iz-zaplanirovannykh-30-mlrd-krupnye-investory-osty/
- /news/ii-razlagaet-mozg-no-vot-chto-mozhno-s-etim-sdelat/
- /news/financial-times-posle-ipo-anthropic-kak-ozhidaetsia-poluchit-vysokii-musornyi-re/
- /news/nvidia-mozhet-stat-garantom-kredita-nscale-na-ii-data-tsentr-v-zapadnoi-virdzhin/
- /news/tekhnolidery-vysluzhivaiutsia-pered-trampom-i-otkazyvaiutsia-nazyvat-ii-ii-posle/
- /news/ii-assistent-ollie-s-uporom-na-konfidentsialnost-prekrashchaet-rabotu/
- /news/sem-altman-nazval-pokolenie-z-neudachnikami-za-to-chto-oni-ne-pokloniaiutsia-ii/
- /news/aktsii-intel-rukhnuli-sokrativ-stoimost-doli-gosudarstva-na-12-mlrd/
- /news/khaffman-preduprezhdaet-ves-internet-ii-rezhim-google-ne-privodit-trafik-ni-k-ko/
---

Anthropic сообщила клиентам API, что водяной знак появится на четырёх моделях: Claude Mythos 5, Claude Opus 4.7, Claude Opus 4.6 и Claude Sonnet 4.6. В более новых моделях, например Claude Opus 5.5, он уже используется. На Amazon Bedrock внедрение может занять ещё несколько дней.

Компания описывает водяной знак как незаметный узор в выборе слов, который не меняет смысл, качество или читаемость текста. Он не добавляет символов или токенов, не влияет на цену и форматы запросов и ответов и почти не замедляет генерацию. По словам Anthropic, метка не содержит сведений о пользователе, его организации или переписке с Claude.

## Как обойти метку в двух моделях

Для Claude Opus 4.6 и Claude Sonnet 4.6 водяной знак включается, только если разработчик оставил без изменений три параметра генерации: `temperature`, `top_p` и `top_k`. Они задают, насколько случайным будет выбор слов. Достаточно немного изменить любой из них, чтобы обойти метку. Anthropic предупредила клиентов: если соблюдение требований зависит от водяного знака, эти параметры нужно оставить по умолчанию.

В письме нет такого уточнения для Claude Mythos 5 и Claude Opus 4.7. Это позволяет предположить, что в этих моделях метка действует при любых настройках генерации. Уязвимость в более старых моделях примечательна ещё и потому, что Opus 4.6 остаётся лучшей моделью Anthropic для написания текстов, опережая даже Opus 5.5.

Anthropic тестирует API для обнаружения водяного знака в закрытом предварительном доступе. Подробнее о маркировке контента компания рассказывает на отдельной информационной странице.

## Внедрение к сроку по закону ЕС об ИИ

Anthropic объясняет маркировку старых моделей приближением декабрьского срока по закону ЕС об ИИ. Все модели, выпущенные после 2 августа 2026 года, получили водяной знак при запуске, а в более ранние его добавляют поэтапно. Поскольку метка встроена в саму модель, она работает на всех платформах, где та доступна, в том числе Amazon Web Services, Google Cloud и Microsoft Foundry. Отключить её клиенты не могут.

Anthropic использует вариант текстового метода SynthID от Google DeepMind. Он меняет случайность при выборе слов, создавая статистически обнаружимый узор.

OpenAI запустила собственную систему водяных знаков для текста textGrain в октябре 2026 года. По умолчанию она включена только для пользователей ChatGPT и Codex в ЕС. Клиенты API по всему миру могут включать и отключать её; изначально система выключена. Google DeepMind открыла исходный код SynthID для текста и встроила его в модели Gemini.

Стороны спорят о том, действительно ли водяные знаки не влияют на качество текста. Блогер Джон Грубер считает, что синонимы никогда не означают в точности одно и то же, поэтому выбор слова по ключу водяного знака, а не по смысловой точности неизбежно ухудшает текст.

Юридическое издание Artificial Lawyer указывает на отдельный риск для юридических фирм. Клиенты, запретившие использование ИИ, могут обнаружить водяной знак, а несколько меток в одном документе способны создать дополнительные сложности.
