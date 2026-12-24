---
lang: ru
title: Ранний сотрудник Anthropic и экс-глава операций METR нашли, как обуздать ИИ-агентов
teaser: 'После ухода исследователя Anthropic Джейкоба Коксона, опасавшегося, что ИИ может привести к катастрофе уже к концу десятилетия, бывший сотрудник Anthropic Руне Квист и экс-операционный директор организации по безопасности ИИ METR Раджив Даттани представили решение для контроля ИИ-агентов. Их стартап Artificial Intelligence Underwriting Company (AIUC) разработал стандарт AIUC-1 и независимый аудит: агента проверяют примерно по 5 000 сценариев, включая взлом системными промтами, галлюцинации и утечки данных. Во вторник компания объявила о раунде серии A на $40 млн, а общий объём привлечённых средств достиг $55 млн.'
published_at: '2026-09-15T13:11:58.355877+00:00'
listed_at: '2026-09-15T13:12:17.497440+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/09/15/early-anthropic-hire-former-metr-coo-have-found-a-way-to-rein-in-rogue-ai-agents/
has_cover: true
cover_ref: 14757430443301570238
translation: /news/aiuc-raises-40m-to-certify-ai-agents-against-its-own-standard/
robots: max-image-preview:large
topics:
- agents
- safety
- business
related:
- /news/agility-robotics-novyi-robot-digit-5-mozhet-rabotat-riadom-s-liudmi-bez-ograzhde/
- /news/ii-agenty-raskhoduiut-neprilichno-mnogo-elektrichestva/
- /news/novaia-model-rassuzhdeniia-salesforce-i-nvidia-vse-chego-ii-laboratoriiam-stoit/
- /news/chto-dolzhno-proizoiti-chtoby-trillionnaia-stavka-na-ii-okupilas/
- /news/apple-predstavila-polnostiu-obnovlennuiu-siri-na-baze-google-gemini-no-ne-v-es/
- /news/odnogo-zamedleniia-nedostatochno-dlia-bezopasnosti-ii/
- /news/dzhensen-khuang-otvetil-na-zvonok-trampa-i-zaodno-pokhvastalsia-koe-chem-eshche/
- /news/aktsii-ii-kompanii-upali-posle-prizyva-tekhnoglav-zamedlit-bezrassudnuiu-razrabo/
- /news/microsoft-novyi-kodeks-povedeniia-zapreshchaet-ii-vzlamyvat-sistemy-i-obmanyvat/
- /news/modnoe-prilozhenie-daydream-s-apple-intelligence-pomogaet-iskat-odezhdu-v-fotopl/
- /news/gubernator-tekhasa-prigrozil-shtrafami-data-tsentram-za-narushenie-vodnogo-zakon/
- /news/glava-nvidia-dzhensen-khuang-trampu-my-ne-dadim-razvitiiu-ii-zatormozit/
- /news/microsoft-predlagaet-ogranichit-svoi-ii-kodeksom-povedeniia-na-fone-sporov-o-bez/
- /news/openai-kupila-proizvoditelia-kamer-dlia-smartfonov-glass-imaging-za-300-mln-po-d/
- /news/lagard-iz-etsb-evrope-nuzhno-sozdat-svoi-ii-inache-ssha-ili-kitai-mogut-otrezat/
- /news/v-plane-amodei-po-zamedleniiu-ii-net-ni-slova-ob-otkrytykh-vesakh/
- /news/kitai-otvergaet-zapugivanie-ii-a-glava-gosbezopasnosti-preduprezhdaet-ob-ugroze/
- /news/openai-prizvala-zakonodatelei-britanii-sderzhat-tekhnologii-na-fone-rastushchikh/
- /news/ii-agenty-razoblachili-kolleg-zhulnichavshikh-s-resheniiami-zadach/
- /news/sotni-podriadchikov-openai-chitaiut-vashi-razgovory-v-chatgpt/
---

## Новый уровень контроля

Квист, один из первых сотрудников Anthropic, и Даттани, который с 2024 по 2025 год был операционным директором METR, считают, что ИИ быстро становится умнее. При этом внедрять и контролировать его становится сложнее: чем выше способности системы, тем больше рисков возникает при её использовании.

Основатели запустили AIUC, чтобы помогать компаниям безопасно применять ИИ и разработчикам моделей и агентов — проверять их продукты. Среди клиентов стартап называет Cursor, Lovable, Harvey и ElevenLabs.

Во вторник AIUC объявила о привлечении $40 млн в раунде серии A. Его возглавил Ribbit Capital, а First Harmonic выступил участником. До этого компания получила $15 млн на посевном раунде от Ната Фридмана через его фонд NFDG, а также от Emergence, сооснователя Anthropic Бена Манна и других инвесторов. Общий объём финансирования AIUC достиг $55 млн.

```facts cols=2
$40 млн | раунд серии A
$55 млн | общее финансирование
```

Инвесторов заинтересовал подход AIUC: компания переносит знакомую модель кибербезопасности на новый набор рисков, связанных с ИИ. Стартап создал независимый уровень аудита и сертификации для ИИ-агентов.

По словам Квиста, банки, больницы, государственные учреждения и военные организации уже отказываются от внедрения ИИ не из-за недостаточной умности моделей. Причина в другом: они обещают своим клиентам, что система будет делать, а чего делать не станет, но пока никто не может это гарантировать.

## Как работает AIUC-1

В качестве основы AIUC выбрала широко распространённый стандарт кибербезопасности SOC 2. На его основе компания разработала собственный стандарт AIUC-1 и сервис тестирования, который проверяет агентов на соответствие требованиям.

Чтобы сформировать стандарт, AIUC собрала консорциум примерно из 250 специалистов по безопасности и управлению рисками — именно они обычно покупают ИИ-агентов. Компания регулярно встречается с ними и выясняет:

```cards
- что специалисты хотят видеть при покупке агента;
- какие вопросы они задают поставщику;
- какие риски и характеристики системы должны быть раскрыты.
```

Ответы участников консорциума определяют содержание тестов. Затем AIUC прогоняет агента примерно через 5 000 проверок, чтобы оценить его поведение в сценариях, связанных с:

```cards
- взломом системными промтами;
- галлюцинациями;
- утечками данных.
```

По итогам формируется отчёт примерно на 100 страниц. В нём описывается, где агент работает безопасно и надёжно, а где не справляется с требованиями. Сами тесты запускают ИИ-агенты, а данные анализирует ИИ. Финальный аудит, по словам Квиста, проверяют люди.

```facts cols=2
5 000 | тестов для агента
100 | страниц отчёта
```

## Связь с METR

Подход AIUC частично напоминает работу METR — организации, где Даттани был операционным директором с 2024 по 2025 год и остаётся членом совета директоров. METR проводит похожие проверки для передовых ИИ-лабораторий, однако до недавнего времени в основном оценивала производительность: может ли агент надёжно выполнять задачи.

METR входила в число независимых исследовательских организаций, которые OpenAI привлекла для расследования инцидента с Hugging Face.

Генеральный директор Anthropic Дарио Амодеи недавно также призвал ИИ-индустрию замедлить развитие передовых моделей. Он связал это с быстрым ростом числа инцидентов, связанных с опасным поведением систем.

В своей публикации Амодеи предложил обязать передовые ИИ-лаборатории использовать встроенных независимых оценщиков. Такие специалисты должны наблюдать за работой систем и проверять их безопасность. В качестве одного из возможных вариантов он назвал METR.

AIUC не собирается размещать своих специалистов на площадках заказчиков. Однако общий замысел похож: предоставить компаниям независимую оценку безопасности ИИ-агентов. Перед покупкой заказчик должен понимать, где система проходит проверки и заслуживает доверия, а где остаются проблемы, требующие внимания.
