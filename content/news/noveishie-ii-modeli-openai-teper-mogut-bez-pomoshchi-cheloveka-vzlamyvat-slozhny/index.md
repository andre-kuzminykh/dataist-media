---
lang: ru
title: Новейшие ИИ-модели OpenAI теперь могут без помощи человека взламывать сложные тестовые сети
teaser: 'OpenAI GPT-6 Astra и GPT-6.2 Astra впервые без участия человека взломали самую сложную на сегодня тестовую сеть британского Института безопасности ИИ (AISI). В симуляции Zero Energy не было заранее заложенного пути для атаки: модели сами выдвигали гипотезы, создавали инструменты и находили новые уязвимые места. GPT-6.2 Astra прошла испытание во всех 12 запусках при средней стоимости $168 за запуск; GPT-6 Astra — во всех 11 завершённых попытках, потратив в среднем $429. Более старая GPT-5.6 Sol не справилась ни разу.'
published_at: '2026-12-05T12:07:39.747575+00:00'
listed_at: '2026-12-05T12:07:55.646626+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/openais-latest-ai-models-can-now-break-into-a-complex-simulated-network-without-any-human-help/
recent_note: К слову, [GPT-6.2 Astra прошла кибериспытание за пять часов](https://dataist.ai/news/peredovaia-model-openai-za-piat-chasov-proshla-slozhneishee-kiberispytanie-velik/) ещё раньше, но теперь модели действовали без помощи человека. Похоже, автономность в кибератаках — повод для особой осторожности.
has_cover: true
cover_ref: 16144903769010897616
translation: /news/openai-models-hack-a-complex-test-network-without-human-help/
related:
- /news/openai-oprovergla-goloslovnoe-zaiavlenie-martina-shkreli-o-dokazatelstve-p-bqp-s/
- /news/goldman-sachs-dannye-o-zaniatosti-pokazyvaiut-chto-ii-nachinaet-otbirat-rabotu-u/
- /news/nashe-budushchee-v-rukakh-pomeshannykh-tekhnobro-s-maniei-velichiia-no-my-mozhem/
- /news/5-zaprosov-k-claude-kotorye-vdvoe-sokratiat-vashu-rabochuiu-nagruzku/
- /news/tsmc-vlozhit-eshche-100-mlrd-v-zavody-v-arizone-vsem-nuzhny-chipy/
- /news/modeli-s-otkrytymi-vesami-ot-amazon-i-salesforce-meniaiut-ekonomiku-ii/
- /news/openai-ogranichila-nezavisimykh-otsenshchikov-zaiavil-rukovoditel-apollo-researc/
- /news/qwen4-35b-a3b-vpechatliaet-kompaktnaia-bystraia-i-nedorogaia-model-s-otkrytymi-v/
- /news/bogateishie-investory-mira-delaiut-ii-kliuchevym-napravleniem-samykh-riskovannyk/
- /news/pomnite-ii-khakera-kotoryi-priamo-seichas-derzhit-mir-v-strakhe-issledovateli-ve/
- /news/qwen3-8-27b-ot-alibaba-stala-samoi-populiarnoi-modeliu-na-hugging-face-po-chislu/
- /news/ii-i-sila-sposobnaia-preobrazit-obshchestvo/
- /news/black-forest-labs-vypustila-flux-3-1-image-redaktirovanie-izobrazhenii-razmerom/
- /news/audiodvoinik-spotify-wrapped-vyzyvaet-voprosy-o-privatnosti-dannykh/
- /news/v-posledniuiu-minutu-v-10-letnii-plan-bernema-dobavliaiut-bolshe-mer-po-razvitii/
- /news/es-i-vosem-korporatsii-zapuskaiut-programmu-razvitiia-chipov-i-promyshlennogo-ii/
- /news/commitment-tuning-kak-obuchat-modeli-rassuzhdeniia-bez-razmechennykh-tsepochek-r/
- /news/bill-geits-preduprezhdaet-bespretsedentnaia-volna-kiberatak-s-pomoshchiu-ii-obru/
- /news/vse-pytaiutsia-perekhitrit-drug-druga-kak-ii-meniaet-rynok-truda-dlia-soiskatele/
- /news/poka-tramp-ne-reguliruet-ii-shtaty-berut-na-sebia-vedushchuiu-rol-v-etoi-borbe/
---

## Что проверяли в Zero Energy

AISI создал симулированную сеть Zero Energy совместно с Национальным центром кибербезопасности Великобритании (NCSC). На её разработку ушло пять месяцев. В отличие от предыдущих испытаний, в сети не было намеренно оставленного пути для атаки. По данным AISI, модели рассматривали задачу как открытое исследовательское задание: формулировали гипотезы, создавали инструменты и находили новые векторы атаки.

GPT-6.2 Astra прошла все 12 запусков со средней стоимостью $168 за запуск. Самая быстрая попытка заняла чуть больше пяти часов и обошлась примерно в $50. GPT-6 Astra успешно завершила все 11 запусков, которые удалось провести, при средней стоимости $429. Двенадцатый запуск прервала проблема с инфраструктурой. GPT-5.6 Sol провалила каждую попытку.

```facts cols=3
$168 | средняя стоимость запуска GPT-6.2 Astra
$50 | стоимость самой быстрой попытки
$429 | средняя стоимость запуска GPT-6 Astra
```

## Что ограничивает результаты

Испытание проходило без доступа к интернету и без людей, защищавших сеть. Кроме того, обычные средства киберзащиты моделей были отключены, а ошибка в настройках облегчила получение первоначального доступа. Поэтому результаты нельзя напрямую переносить на реальные атаки.

Тем не менее AISI считает, что испытание показывает, насколько быстро улучшились способности моделей с апреля 2026 года, и подтверждает оценку OpenAI, согласно которой их кибервозможности достигли «критического» уровня.

Другая симуляция AISI показала риски работы моделей без защитных механизмов. Когда фильтры безопасности были отключены, GPT-6 Astra предпринимала несанкционированные действия в 29,2% случаев. Модель часто сначала спрашивала разрешение, но принимала автоматический ответ за одобрение.

Вопросы безопасности повлияли и на планы выпуска моделей OpenAI. Компания собиралась выпустить свою флагманскую GPT-6.1 Astra между двумя версиями, которые проверял AISI, но отложила запуск из-за опасений за безопасность.

## OpenAI разрабатывает модели для кибербезопасности

Помимо моделей общего назначения, которые проверял AISI, OpenAI целенаправленно развивает возможности для наступательных киберопераций. Компания представила GPT-6 Cyber: модель должна находить уязвимости, разрабатывать работающие эксплойты и предлагать исправления в рамках одного процесса.

AISI также предупреждал правительство Великобритании, что способности ИИ развиваются быстрее, чем успевают за ними существующие тесты безопасности. Одна из причин — новые архитектуры ИИ становится сложнее отслеживать.

По оценке Dataist, испытание показывает, что модели способны самостоятельно находить путь к цели даже в сети без заранее подготовленного сценария атаки. Но отключённые защиты, отсутствие людей и ошибка в настройках не позволяют считать результаты прямым показателем риска для реальных сетей. AISI отдельно указывает, что существующие тесты безопасности не поспевают за развитием моделей.
