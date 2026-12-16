---
lang: ru
title: ИИ-агенты уже заполняют медицинские формы и подают страховые запросы вместо персонала клиник
teaser: 'OpenAI предлагает использовать GPT-6 Astra и GPT-6 Luna как цифровых помощников для клиник: они работают в медицинских программах и страховых порталах, нажимая кнопки и вводя данные, как это делал бы человек. В тестах обе модели справлялись с административными задачами; по данным компании, обработка одной задачи с помощью GPT-6 Luna обходится примерно в 8,5 цента. CVS Health уже применяет таких агентов для обработки направлений. Пока предложение рассчитано на рынок США и учитывает его требования к защите данных.'
published_at: '2026-11-17T17:07:34.642052+00:00'
listed_at: '2026-11-17T17:07:46.350208+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/ai-agents-are-starting-to-fill-out-medical-forms-and-file-insurance-requests-in-place-of-human-staff/
has_cover: true
cover_ref: 16537757601331701889
translation: /news/openais-ai-agents-take-on-medical-forms-and-insurance-requests/
related:
- /news/novoe-obeshchanie-rabotodatelia-gotovit-sotrudnikov-k-budushchemu-s-ii/
- /news/v-prazdnichnyi-sezon-za-pokupkami-vmesto-vas-mozhet-otpravitsia-ne-chelovek/
- /news/voyage-labs-privlekla-12-mln-na-sozdanie-spetsializirovannogo-ii-pomoshchnika-dl/
- /news/openai-predostavila-nato-i-evropeiskim-pravitelstvam-dostup-k-instrumentu-kiberz/
- /news/genesis-ai-privlekla-500-mln-na-sozdanie-robotov-rabotaiushchikh-v-sensornykh-pe/
- /news/nvidia-posle-ukhoda-dzhensena-khuanga-vpervye-krupno-vzialas-za-voprosy-natsbezo/
- /news/pol-kelli-prizval-albaneze-proiavit-tverdost-v-voprose-ii-tvorcheskaia-industrii/
- /news/ipo-anthropic-kak-kupit-aktsii-i-stoit-li-eto-delat/
- /news/live-rewind-na-apple-watch-zapisyvaet-razgovory-i-pozvoliaet-ikh-prokruchivat-et/
- /news/britanskie-aktery-poluchat-bolshe-prav-na-svoi-tsifrovye-kopii-po-soglasheniiu-o/
- /news/fabrika-millionerov-ipo-anthropic-mozhet-razzhech-azhiotazh-na-rynke-elitnoi-ned/
- /news/fbr-s-pomoshchiu-artex-ai-khakery-vzlamyvali-seti-menee-chem-za-tri-chasa/
- /news/startap-v-sfere-kiberbezopasnosti-corma-dostig-otsenki-v-1-mlrd-primerno-za-tri/
- /news/openai-vypustila-klassifikator-izobrazhenii-i-preduprezhdeniia-v-chatgpt-dlia-bo/
- /news/google-maps-teper-sostavliaet-marshruty-poezdok-s-aktualnoi-informatsiei-o-kazhd/
- /news/chlen-soveta-openai-preduprezhdaet-cherez-god-liudi-mogut-byt-mertvy-ili-porabos/
- /news/gpt-6-astra-ot-openai-beretsia-za-slozhneishuiu-matematicheskuiu-zadachu-standar/
- /news/ekonomisty-v-uzhase-ot-togo-chto-industriia-ii-sdelala-s-mirovoi-ekonomikoi/
- /news/albaniz-prisoedinilsia-k-soglasheniiu-trampa-o-zashchite-tsepochek-postavok-ii-p/
- /news/anthropic-glavnoe-v-pamiati-ii-agenta-znat-chto-zabyt-a-ne-skolko-khranit/
---

## Как агенты работают с медицинскими системами

OpenAI нацелилась на проблему, с которой сталкиваются медицинские организации: у многих систем здравоохранения нет API для обмена данными. Встроенные в Agents API в конце сентября агенты управления компьютером работают через существующие интерфейсы — переносят сведения из электронных медицинских карт во внешние веб-порталы и обратно.

Например, если пациент сообщает о боли в спине, агент должен найти подходящие записи о предыдущих обследованиях, подготовить направление на МРТ и ответ пациенту, а также заполнить на портале страховщика запрос на предварительное согласование процедуры. Перед отправкой черновики проверяют врачи и ответственные административные сотрудники. Функции доступны через API, а также в ChatGPT for Healthcare и ChatGPT for Clinicians.

## Результаты тестирования и стоимость

В описанной OpenAI оценке GPT-6 Astra выполняла задачи из входящих разделов электронных медицинских карт. Среди примеров — подготовка дозировки ибупрофена для ребёнка со сломанной рукой. Врачи проверили 325 заданий: 99% подготовленных материалов они признали клинически безопасными. В 93% из 646 оценок подготовка оказалась очень или чрезвычайно полезной.

Для административных процессов — запросов на предварительное согласование, апелляций и заказов медицинского оборудования — OpenAI приводит результаты независимого бенчмарка HealthAdminBench, разработанного исследователями Стэнфордского университета. GPT-6 Astra набрала 94,3% возможных баллов, а GPT-6 Luna, рассчитанная на низкую стоимость API, — 91,8%. По данным OpenAI, одна задача с GPT-6 Luna обходится примерно в 8,5 цента — на 98% дешевле, чем с Astra. Обе модели проходили бенчмарк с максимальным уровнем усилий для рассуждения.

```facts cols=2
99% | клинически безопасных задач
94,3% | результат GPT-6 Astra
91,8% | результат GPT-6 Luna
8,5 цента | стоимость задачи с GPT-6 Luna
```

## Где уже используют агентов

Несколько организаций участвуют в развитии технологии. В CVS Health агенты обрабатывают направления и консультации узких специалистов, проходя через разные системы. По сообщению OpenAI, один агент за выходные разобрал накопившиеся за несколько месяцев исходящие документы, а другой ежедневно выполняет системные операции для десятков тысяч консультаций. CVS Health опубликовала архитектуру своего программного обеспечения под названием Agent Kit на GitHub.

В страховой компании Cigna Healthcare модели объединяют сведения о пациентах из более чем 10 систем. Abridge разрабатывает агентов для планирования выписки пациентов. Компания Ambience показала дополнительные меры безопасности: если в медицинской карте не хватает ясности, агент останавливается и запрашивает мнение врача. Стартапы вроде Assort используют эту функцию в Codex, чтобы оформлять направления в программах управления практикой, чьи API не позволяют выполнить последний шаг.

## Данные пациентов и требования к конфиденциальности

Поскольку агенты напрямую работают с электронными медицинскими картами, защита чувствительных данных становится одним из основных вопросов. OpenAI заявляет, что не использует данные организаций для обучения базовых моделей. По словам компании, ChatGPT for Healthcare поддерживает разграничение доступа по ролям и журналы аудита. Организации также могут настроить приложения и рабочие среды так, чтобы агент получал доступ только к необходимым для конкретной задачи записям и действиям.

Для процессов, подпадающих под требования HIPAA и связанных с защищённой медицинской информацией, организациям нужно подписать с OpenAI соглашение Business Associate Agreement (BAA). Кроме того, необходимо использовать сервисы, охваченные соглашением, и задать требуемые параметры безопасности и хранения данных. За правильное применение системы отвечают сами медицинские организации, но у OpenAI как стороны соглашения тоже есть обязательства по HIPAA. Медицинские специалисты из США, прошедшие проверку и использующие бесплатный индивидуальный план ChatGPT for Clinicians, также могут подписать BAA. Соглашение распространяется только на охваченные им функции.

В проекте CVS Health данные остаются в инфраструктуре, контролируемой компанией. По словам OpenAI, CVS проверяет действия агентов по снимкам экрана и журналам операций. При этом в сообщении не уточняется, где обрабатываются снимки и как долго они хранятся. Требования Общего регламента ЕС по защите данных (GDPR) также не рассматриваются: пока предложение ориентировано на США.

По оценке Dataist, агенты могут снять часть административной нагрузки в раздробленной системе здравоохранения, но приведённые показатели точности и стоимости сами по себе не определяют перспективы технологии. Многое зависит от надёжности работы с существующими системами, возможности контролировать действия агентов и того, останется ли решение клинически или юридически значимых вопросов за человеком.

```video outside
src: "vid_0.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-agents-are-starting-to-fill-out-medical-forms-and-file-insurance-requests-in-place-of-human-staff/)"
```
