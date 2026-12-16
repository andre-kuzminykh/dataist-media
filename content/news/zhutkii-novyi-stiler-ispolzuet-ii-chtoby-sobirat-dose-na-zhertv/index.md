---
lang: ru
title: Жуткий новый стилер использует ИИ, чтобы собирать досье на жертв
teaser: Исследователи Cisco Talos обнаружили новый вариант вредоносной программы для кражи данных — Volta-Autodoxer. Она передаёт собранные сведения коммерческим языковым моделям, чтобы те составляли досье на жертв и помогали быстрее находить самые ценные цели. Вредонос крадёт пароли, токены, платёжные данные и сведения об аккаунтах, а затем анализирует цифровые следы человека. Для работы с ИИ Volta по умолчанию использует Claude Opus 4.6, но может переключиться на Kimi K2 или Gemini 2.5 Flash.
published_at: '2026-10-31T12:11:53.518838+00:00'
listed_at: '2026-10-31T12:12:06.939138+00:00'
category: ai
score: 0.9
source: https://www.wired.com/story/kernel-panic-volta-autodoxer-ai-infostealer-malware/
has_cover: true
cover_ref: 3761388713348487817
translation: /news/volta-uses-ai-to-rank-victims-from-stolen-data/
related:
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
- /news/model-claude-sama-vybrala-gennuiu-terapiiu-i-prooperirovala-mozg-myshi-bez-reshe/
- /news/ii-konserzh-zest-podbiraet-restorany-i-broniruet-stoliki-v-perepiske/
- /news/zloi-qwen-schitaet-chto-liudei-nuzhno-szhech-zazhivo-kak-issleduiut-neirony-iazy/
- /news/vredonosnoe-rasshirenie-claude-code-v-magazine-cursor-pytalos-poluchit-udalennyi/
- /news/pervyi-orbitalnyi-data-tsentr-google-uzhe-rabotaet-i-pishet-stikhi/
- /news/openai-zadala-novye-pravila-povedeniia-dlia-ii-modelei-kotorymi-uzhe-trudno-upra/
- /news/papa-lev-vystupil-protiv-priznaniia-ii-lichnostiu/
- /news/sem-altman-terpet-ne-mozhet-ideiu-zapuskat-sobstvennye-ii-modeli-doma-i-schitaet/
---

## Что собирает Volta

Программы для кражи данных часто маскируют под поддельное программное обеспечение. Они похищают с заражённых устройств имена пользователей, пароли, токены аутентификации, файлы cookie, данные банковских карт и другую информацию. В последние годы такие вредоносы помогли провести ряд крупных утечек: от атак, связанных со Snowflake и затронувших AT&T; и Ticketmaster, до кражи терабайта данных Disney. Всего за последние годы с их помощью украли сотни миллионов учётных данных.

По словам исследователя безопасности Cisco Talos Райана Феттермана, Volta собирает широкий набор сведений. Вредонос объединяет их в структурированное досье и отправляет нескольким языковым моделям. Те должны выступить в роли аналитика разведывательной информации и подготовить обоснованную ссылками оценку жертвы — в том числе помочь определить приоритетность целей.

Cisco Talos обнаружила вредонос с помощью нового фреймворка CAIRN, предназначенного для выявления инструментов взлома с возможностями ИИ. Феттерман уточнил, что исследователи не отслеживали, применяли ли Volta в реальных атаках.

Вредонос ищет пароли, сохранённые в браузерах, токены Microsoft OAuth, файлы cookie, данные платёжных карт и начальные фразы криптокошельков. Он также получает доступ к активным сессиям Discord, Telegram, Steam и Roblox. Затем Volta проводит более глубокую проверку, используя результаты первого этапа.

Изучая Gmail жертвы или другой центральный аккаунт, вредонос собирает более подробные сведения о человеке, его местоположении и привычках. Среди источников — чеки и история заказов в сервисах UberEats и DoorDash.

## Как Volta использует ИИ

Собранные данные Volta передаёт на анализ через OpenRouter — сервис, который позволяет отправлять промты разным поставщикам ИИ. По умолчанию вредонос обращается к Claude Opus 4.6 от Anthropic. Если ограничения модели помешают обработке запроса, предусмотрен запасной вариант — открытая модель Kimi K2 от китайской компании Moonshot AI. Если и она не сработает, Volta переключится на Gemini 2.5 Flash от Google.

Запасные модели и более старые, недорогие варианты — распространённые приёмы среди злоумышленников.

Создатели Volta подготовили для языковых моделей промт длиной 240 слов. В нём есть маркированные пункты и нумерованный список. Модель просят составить краткую сводку о человеке, описать его занятия, оценить его «стоимость» и обобщить сведения о его мерах цифровой безопасности. Кроме того, промт требует связывать данные из разных источников — например, проверять, совпадает ли пароль от Wi-Fi с фамилией человека. Авторы отдельно призывают модель копать глубже, а не расширять охват анализа.

По словам Феттермана, промт составлен так, чтобы прямо не указывать на преступную цель. При этом создатели вредоноса, похоже, учитывают, что модель может отказать с первого раза, и предусмотрели последовательное переключение на системы с менее строгими ограничениями. ИИ-функции дополняют основную программу: Volta продолжит работать и без них.

## ИИ в инструментах злоумышленников

Некоторые киберпреступники и мошенники жалуются, что форумы киберпреступников заполняют низкокачественные материалы, созданные ИИ. Вместе с тем исследователи всё чаще находят злоумышленников, которые применяют языковые модели для программирования или анализа массивов украденных данных.

Например, специалисты компании CrowdStrike, занимающейся анализом киберугроз, недавно рассказали WIRED о четырёх хакерских группах с разным уровнем подготовки. Они общались на китайском, испанском и английском, индонезийском и русском языках и использовали ИИ-инструменты для атак на десятки целей по всему миру. Среди пострадавших были государственные учреждения и компании из сфер здравоохранения, розничной торговли и путешествий.

Феттерман считает, что некоторые детали Volta указывают на то, что вредонос могли создать для продажи разным злоумышленникам, а не для кампаний одной конкретной группы. В основе программы остаётся обычный похититель данных, но ИИ-функции позволяют быстрее выявлять наиболее ценные цели.

Это может повысить шансы злоумышленников использовать украденные учётные данные или токены аутентификации, пока те не истекли и пароли не сменили. По словам Феттермана, более продвинутые инструменты становятся доступны и злоумышленникам с невысоким уровнем подготовки.
