---
lang: ru
title: 'Киберугроза агентного ИИ: какие меры должна принять каждая компания'
teaser: 'По словам Чака Брукса, автора Forbes, кибератаки всё чаще выполняют автономные системы на основе агентного ИИ: они планируют действия, адаптируются, используют уязвимости, перемещаются по сети и закрепляются в ней почти без участия человека. По данным AllAboutAI.com, число инцидентов с ИИ растёт примерно на 72% в год, а автоматическое сканирование достигает 36 000 попыток в секунду. О таких инцидентах сообщили 87% организаций, об угрозах, связанных с дипфейками, — 85%. Брукс призывает компании строить защиту с расчётом на то, что злоумышленники смогут проникнуть в их сети.'
published_at: '2026-12-17T00:09:02.939273+00:00'
listed_at: '2026-12-17T00:09:19.197327+00:00'
category: ai
score: 0.8
source: https://www.forbes.com/sites/chuckbrooks/2026/12/16/the-agentic-ai-cyber-threat-what-measures-every-business-must-take/?ss=ai
recent_note: К слову, [исследователи описали вирус для ИИ-агентов](https://dataist.ai/news/novyi-vid-kiberataki-natselen-na-agentov-dlia-programmirovaniia/), а британский центр уже сообщал о взломах с автономными инструментами. Похоже, ждать, пока агентная угроза станет привычной, — плохая стратегия.
has_cover: true
cover_ref: 4286119926659502871
translation: /news/agentic-ai-is-speeding-up-cyberattacks-how-companies-should-prepare/
related:
- /news/google-ukrepliaet-globalnuiu-gotovnost-k-vspyshkam-zabolevanii/
- /news/isk-k-google-ii-posovetoval-neirootlichnoi-podrostke-porvat-s-roditeliami-i-sbez/
- /news/dokumenty-meta-planirovala-skanirovat-knigi-i-unichtozhat-ikh-radi-obucheniia-ii/
- /news/startap-cyera-spetsializiruiushchiisia-na-bezopasnosti-ii-agentov-privlek-1-mlrd/
- /news/google-vyplatit-1-mlrd-i-pozvolit-shkolam-ssha-otkliuchat-ii-rezhim-po-soglashen/
- /news/google-deepmind-vypustila-gemini-titanium-novaia-model-dlia-kiberzashchity-nakho/
- /news/ii-mozhet-obednit-obychnykh-liudei-i-dazhe-nyneshnikh-vysokooplachivaemykh-spets/
- /news/cognition-kupila-zellic-eto-uzhe-vtoraia-sdelka-v-sfere-kiberbezopasnosti-menee/
- /news/ii-agenty-pytaiutsia-delat-pokupki-no-mnogie-riteilery-im-meshaiut/
- /news/anthropic-ii-poka-ne-lishaet-amerikantsev-raboty/
- /news/u-aktsii-nvidia-poiavilsia-novyi-risk-klienty-dolshe-platiat-za-pokupki/
- /news/ikh-uvolili-na-volne-buma-ii-no-oni-vse-eshche-delaiut-stavku-na-tekhnologii/
- /news/openai-preduprezhdaet-ii-mozhet-lishit-liudei-samostoiatelnosti-i-prizyvaet-zame/
- /news/mirovye-lidery-preduprezhdaiut-katastrofa-iz-za-ii-mozhet-proizoiti-cherez-mesia/
- /news/ramp-privlekla-3-mlrd-pochti-vdvoe-uvelichiv-otsenku-kompanii-za-polgoda/
- /news/pochemu-nekotorye-radikalnye-pessimisty-nadeiutsia-chto-ii-kak-mozhno-skoree-pri/
- /news/kak-anthropic-razvivaet-standart-model-hardware-standard-vmeste-s-arm/
- /news/issledovateli-s-pomoshchiu-ii-vyiavili-priznaki-oshibok-i-vozmozhno-nauchnogo-mo/
- /news/robot-dlia-ping-ponga-proryv-v-razrabotke-gumanoidov/
- /news/adobe-pozvolit-otkliuchat-generativnyi-ii-v-photoshop-i-lightroom/
---

## Как меняются атаки

Гибридных противников, которые сочетают автоматизацию, машинное обучение, полиморфное вредоносное ПО и ботнеты, называют «Chimera Bots». Разведка, прежде занимавшая недели, теперь может укладываться в часы или минуты. Фреймворки ARTEX, Cairn, PentAGI и HexStrike помогают связывать техники атаки, искать учётные данные и получать привилегированный доступ на машинной скорости.

FBI и CISA подтвердили применение этих инструментов против частных организаций, объектов критической инфраструктуры и федеральных сетей. ИИ также позволяет масштабировать голосовые клоны, видеодипфейки и фишинговые сообщения, учитывающие контекст.

Ускорение атак автор связывает с тремя изменениями: агентные системы могут действовать рекурсивно; генеративный ИИ превращает социальную инженерию в масштабируемый процесс; сложные возможности становятся доступнее благодаря большим контекстным окнам, удешевлению инференса и открытым наступательным инструментам.

## Что компаниям включить в защиту

Брукс советует исходить из вероятности проникновения и выстраивать защиту сразу для нескольких типов инфраструктуры:

```cards
- Внедрить Zero Trust для IT, OT, IoT, периферийных устройств, цепочек поставок и ИИ-агентов.
- Использовать защитный ИИ и SOAR, а также микросегментацию, отзыв учётных данных и изоляцию систем на машинной скорости.
- Защищать модели, данные и процессы с ИИ-агентами от атак через промты, отравления моделей и несанкционированного использования ИИ — shadow ИИ.
- Применять непрерывную аутентификацию, поведенческую биометрию и многофакторную аутентификацию для переводов и привилегированного доступа.
- Инвентаризировать устройства и использовать SBOM — перечень компонентов программного обеспечения.
- Переходить к квантово-устойчивой криптографии.
- Хранить проверяемые резервные копии офлайн или в неизменяемом виде.
- Подготовить планы реагирования и регулярно проводить учения.
```

В качестве практических ориентиров автор называет обязательные директивы CISA, фреймворк кибербезопасности NIST и CMMC. Советам директоров и руководителям ведомств он рекомендует рассматривать киберриск как бизнес-риск. Защитникам, по его оценке, нужно сопоставить скорость атак архитектурой, автоматизацией, строгой кибергигиеной и отработанной устойчивостью.

По оценке Dataist, рекомендации Брукса сводятся к двум задачам: ограничить возможности злоумышленника перемещаться по сети и заранее подготовиться к восстановлению после проникновения. При этом приведённые цифры основаны на данных AllAboutAI.com, а подтверждение FBI и CISA относится к применению конкретных фреймворков.
