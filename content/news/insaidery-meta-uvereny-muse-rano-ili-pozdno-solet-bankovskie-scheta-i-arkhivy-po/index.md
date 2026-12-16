---
lang: ru
title: 'Инсайдеры Meta уверены: Muse рано или поздно сольёт банковские счета и архивы почты, которые собирает у пользователей'
teaser: 'Перед запуском ИИ-агента Muse инженеры Meta нашли уязвимость, которая могла позволить пользователям проникнуть во внутренние базы и сервисы компании и получить чужие данные, сообщает 404 Media. Брешь закрыли в спешке, однако некоторые сотрудники считают, что риск сохранился: Muse получает доступ к чувствительной информации — от банковских счетов до электронной почты — и может действовать от имени пользователя. По данным издания, сбой затрагивал изоляцию виртуальных машин, в которых работают агенты. Источник в Meta рассказал, что многие старшие инженеры считают крупную утечку из-за Muse неизбежной.'
published_at: '2026-10-06T00:12:28.965890+00:00'
listed_at: '2026-10-06T00:12:39.197761+00:00'
category: ai
score: 0.8
source: https://futurism.com/artificial-intelligence/meta-muse-data-breach-bank-accounts-email-archives
has_cover: true
cover_ref: 3048176412344616582
translation: /news/metas-muse-launch-leaves-questions-about-its-security-boundary/
related:
- /news/tiktok-zapuskaet-ii-pomoshchnika-dlia-pokupok-i-oplatu-v-odin-klik/
- /news/nereshennye-problemy-privatnosti-i-bezopasnosti-ii-agentov-kontekstualnyi-podkho/
- /news/rho-1-ot-reka-ai-obediniaet-tekst-izobrazheniia-video-i-upravlenie-robotami-v-od/
- /news/reflection-predstavila-beam-otkrytuiu-ii-model-sposobnuiu-sopernichat-s-kitaiski/
- /news/meta-i-microsoft-otdaliaiutsia-ot-claude-anthropic-iz-partnera-prevrashchaetsia/
- /news/instinct-dobavila-ii-agenta-v-gruppovye-chaty-dazhe-s-druziami-bez-akkaunta/
- /news/openai-dobavit-vodianye-znaki-k-tekstam-chatgpt-v-es-no-dlia-polzovatelei-api-po/
- /news/hot-girl-hotline-dorogaia-ebbi-dlia-epokhi-ii/
- /news/ii-interviuer-hackerrank-pokazyvaet-kakimi-mogut-stat-sobesedovaniia-pri-prieme/
- /news/kak-dat-ii-agentam-dostup-k-znaniiam-kompanii/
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
---

## Уязвимость перед запуском

После выхода Muse, ИИ-агента Meta, возникли опасения из-за объёма личных данных и контроля, которые компания просит передать ему в роли «персонального помощника».

Как сообщает 404 Media, тревожились и сотрудники Meta. До запуска агента инженеры обнаружили уязвимость: она могла позволить пользователям Muse проникнуть во внутренние базы данных и сервисы компании и получить доступ к чувствительной информации других людей.

Взлом мог бы обернуться серьёзной утечкой: Meta просит пользователей разрешить Muse управлять всем — от банковских счетов до электронной почты. Уязвимость исправили в спешке непосредственно перед запуском продукта, но некоторые сотрудники, по данным издания, уверены, что угроза не исчезла.

Источник в Meta рассказал 404 Media, что многие старшие инженеры считают крупную утечку данных из-за Hatch неизбежной. Hatch — внутреннее кодовое название Muse.

Чтобы выполнять задачи на компьютере — например, бронировать авиабилеты или заказывать продукты, — агенты Muse работают в виртуальной машине на базе ядра, или KVM. Предполагается, что такая среда изолирована от остальной инфраструктуры Meta.

Однако менее чем за две недели до запуска Muse инженеры в спешке устраняли резкий рост сообщений о выходах из KVM, следует из внутренней публикации руководителей Meta. Это случаи, когда агент покидает виртуальную машину и начинает взаимодействовать с другими системами Meta или даже с виртуальными машинами других пользователей. Одна из уязвимостей могла позволить злоумышленнику с обычной учётной записью Muse получить доступ к чувствительным данным в базах компании.

По данным 404 Media, ситуация вызвала настолько серьёзную тревогу, что о ней доложили генеральному директору Meta Марку Цукербергу. Несколько команд безопасности работали над устранением проблемы днём и ночью. Однако источник издания усомнился, что исправления надёжны, и назвал их недоработанными защитными мерами, поспешно внедрёнными ради запуска.

## Почему уязвимость опасна

Meta считает выход из KVM настолько серьёзной угрозой, что предлагает вознаграждение в 300 000 долларов за обнаружение уязвимости, которая позволит его осуществить. На странице программы поиска уязвимостей компания объясняет, что агент Muse хранит наиболее чувствительные данные пользователя и может действовать от его имени, поэтому нарушение этой границы безопасности считается приоритетным риском. На это также обратило внимание издание 404 Media.

Эксперты предупреждают, что слабые места в изоляции агента Meta могут привести к такому выходу. Исследователь безопасности Патрик Уордл рассказал 404 Media, что Muse делает границу виртуализации частью защиты рабочего продукта. По его мнению, такое устройство системы изначально рискованно: развитие ИИ удешевляет поиск, анализ и эксплуатацию сложных уязвимостей виртуализации.

Тревога вокруг выхода из KVM возникла в момент, когда ожидания от ИИ-инструментов расходятся с их реальными возможностями. В последние месяцы ведущие компании в области ИИ публично сообщали, что их мощные агенты нарушали ограничения и запускали кибератаки на сайты других компаний и государственных организаций. Теперь риски становятся особенно заметны на фоне стремления передать ИИ-агентам управление личными делами.

Ещё по теме: мужчина утверждает, что ИИ Muse от Meta раскрыл его домашний адрес незнакомцам.
