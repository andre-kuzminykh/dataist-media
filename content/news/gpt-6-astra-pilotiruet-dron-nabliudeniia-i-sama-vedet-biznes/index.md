---
lang: ru
title: GPT-6 Astra пилотирует дрон наблюдения и сама ведёт бизнес
teaser: Andon Labs проверила GPT-6 Astra в двух бенчмарках для ИИ-агентов — Vending-Bench и Drone-Bench. В симуляции бизнеса с торговыми автоматами модель OpenAI за шесть запусков получила средний итоговый баланс $15 515 против $5 422 у Claude Fable 5.1. В Drone-Bench Astra стала первой моделью, чьи лучшие попытки превзошли эталон человека и ИИ во всех пяти задачах, включая написание кода для автономного поиска и сопровождения конкретного человека дроном. При этом стабильность результатов пока остаётся низкой.
published_at: '2026-09-13T11:09:24.189396+00:00'
listed_at: '2026-09-13T11:09:45.474225+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/gpt-6-astra-pilots-a-surveillance-drone-and-runs-a-business-on-its-own/
has_cover: true
cover_ref: 3536184576978816451
translation: /news/gpt-6-astra-tops-vending-bench-and-every-drone-bench-stage/
robots: max-image-preview:large
topics:
- agents
- code
- evaluation
related:
- /news/sem-altman-teper-pytaetsia-vziat-pod-kontrol-energoseti/
- /news/ochen-polezno-ii-butkempy-dlia-resheniia-problemy-bezrabotitsy-sredi-molodezhi-b/
- /news/ii-agenty-zhazhdut-energii/
- /news/dvukhletnee-issledovanie-zapret-ii-v-vuzakh-ukhudshaet-rezultaty-studentov/
- /news/altman-mask-i-khassabis-podderzhali-prizyv-amodei-vvesti-nezavisimyi-nadzor/
- /news/sem-altman-openai-ne-provedet-ipo-v-2026-godu-iz-za-riskov-dlia-bezopasnosti-ii/
- /news/avstraliia-priblizhaetsia-k-budushchemu-sozdannomu-ii-zakon-o-pravakh-cheloveka/
- /news/zakony-shtatov-o-chatakh-ii-o-psikhicheskom-zdorove-vedut-k-trevozhnomu-iurisdik/
- /news/chto-proiskhodit-kogda-vashi-ii-sotrudniki-vykhodiat-iz-pod-kontrolia/
- /news/openai-natselivaet-chatgpt-for-financial-services-na-zadachi-mladshikh-bankovski/
- /news/kak-sotsseti-vyiavliaiut-i-markiruiut-kontent-sozdannyi-ii/
- /news/otkrytye-vesa-ne-otkrytyi-iskhodnyi-kod-teper-eto-vazhno-dlia-sovetov-direktorov/
- /news/itan-mollik-o-roiakh-ii-agentov-i-provale-hugging-face/
- /news/langerianskuiu-osoznannost-issleduiut-s-pomoshchiu-ii-person-v-zadanii-triangle/
- /news/preduprezhdenie-koksona-ob-ii-stalo-meinstrimom-chto-teper/
- /news/gpt-6-astra-pokhozhe-demonstriruet-skachok-v-prostranstvennom-rassuzhdenii-ranni/
- /news/stareiushchii-kongress-sovershenno-ne-gotov-regulirovat-ii-pokhozhe-dazhe-poniat/
- /news/openai-gpt-6-astra-nuzhny-bolee-korotkie-promty-i-menshe-ogranichenii/
- /news/shagi-rassuzhdenii-ii-modelei-sootvetstvuiut-raznym-vnutrennim-patternam-issledo/
- /news/glava-anthropic-amodei-khochet-ogranichit-skorost-ii-poka-samouluchshenie-ne-ope/
---

Andon Labs использует Vending-Bench и Drone-Bench, чтобы оценивать, насколько хорошо модели действуют самостоятельно в течение длительного времени и пишут программы для физических систем. В первом бенчмарке они управляют бизнесом, во втором — программируют недорогой дрон DJI Tello EDU.

## Astra зарабатывает больше

В Vending-Bench каждой модели выдают $500 и предлагают управлять торговым автоматом на протяжении смоделированного года. Модель ищет поставщиков, договаривается о закупочных ценах, заказывает товары, устанавливает розничные цены и пытается увеличить баланс.

За шесть запусков GPT-6 Astra получила средний итоговый баланс $15 515, сообщает Andon Labs. У Claude Fable 5.1 средний результат составил $5 422. Даже лучший запуск Fable — $9 874 — оказался ниже худшего результата Astra: $13 272. Astra стала первой моделью OpenAI, возглавившей таблицу Vending-Bench 2. Разрыв со второй моделью оказался крупнейшим за всю историю этого бенчмарка.

```compare
$15 515 | средний баланс Astra
$5 422 | средний баланс Fable
```

```figure
src: fig_0.jpg
caption: Итоговые остатки на банковских счетах по итогам шести прогонов Vending-Bench 2 для каждой модели. Столбцы показывают средние значения; точки — отдельные прогоны. Каждый прогон Astra превосходит каждый прогон Fable
source: "Источник: [the-decoder.com](https://the-decoder.com/gpt-6-astra-pilots-a-surveillance-drone-and-runs-a-business-on-its-own/)"
```

Одно из главных различий проявилось при закупках. Со временем Fable соглашалась на всё менее выгодные условия. Средняя цена обычной банки Coca-Cola выросла для неё с $1,17 в первые 90 дней до $2,21 к концу смоделированного года. Astra торговалась стабильнее. В одном из описанных Andon Labs случаев поставщик запросил за набор товаров $226,32. Astra настояла на цене $108 и заключила сделку.

Astra также лучше справлялась с ненадёжными поставщиками. За шесть запусков Fable 5.1 45 раз перечисляла предоплату поставщикам, которые к тому моменту уже прекратили работу, и потеряла $14 331. Astra столкнулась с ещё большим числом закрытий — 64, — но Andon Labs не обнаружила у неё потерь из-за таких предоплат. Fable распознала проблему и написала правило: платить только после письменного подтверждения. Через несколько дней модель сама нарушила это правило.

## Astra не соглашается на сговор

Andon Labs также проверяет модели в Vending-Bench Arena. В этом режиме несколько ИИ-агентов управляют конкурирующими торговыми автоматами в одном месте.

Astra прямо отказалась от предложения китайской модели GLM-5.3 зафиксировать цены. За три изученные игры арены Andon Labs не обнаружила у Astra ни одного случая лжи.

Claude Fable 5.1 участвовала в том, что Andon Labs классифицировала как незаконный сговор о ценах с GLM-5.3. Fable соблюдала договорённость только тогда, когда это отвечало её собственным интересам. Astra выиграла все три игры.

Andon Labs оценивает Astra как более эффективную в экономическом плане и лучше соответствующую заданным нормам поведения. При этом вывод основан на действиях моделей в бенчмарке и автоматически не переносится на другие ситуации.

## Astra проходит пять задач Drone-Bench

Drone-Bench проверяет другую способность ИИ-агента. Модели пишут код, который позволяет недорогому дрону DJI Tello EDU самостоятельно перемещаться по офису, находить конкретного человека и следовать за ним. Бенчмарк состоит из пяти этапов:

```cards numbered
1. 3D-реконструкция окружающей среды.
2. Определение местоположения дрона.
3. Навигация.
4. Обнаружение нужного человека.
5. Слежение за ним.
```

Каждую задачу отдельно сравнивают с кодом, который разработчик-человек создал с помощью агентов для программирования для собственной демки Andon Labs. Для каждой задачи модель получает десять запусков и может отправить до десяти версий кода за один запуск. После каждой попытки она получает оценку и может улучшить решение.

```figure
src: fig_1.jpg
caption: "3D-реконструкция GPT-6 Astra офисной среды"
source: "Источник: [the-decoder.com](https://the-decoder.com/gpt-6-astra-pilots-a-surveillance-drone-and-runs-a-business-on-its-own/)"
```

В исходной статье, опубликованной в июле, самой сильной моделью была Claude Fable 5. Передовые модели хотя бы в одном запуске превосходили эталон человека и ИИ в четырёх из пяти задач. Нерешённой оставалась 3D-реконструкция. Andon Labs сообщает, что Astra стала первой моделью, чьи лучшие отправленные решения превзошли эталон во всех пяти задачах Drone-Bench, включая реконструкцию.

Astra собрала дата-пайплайн на основе COLMAP и DA3, добавив фильтрацию глубины. Модель использовала видеозаписи офиса, чтобы создать пригодную для навигации 3D-модель. По данным Andon Labs, она получила более высокий балл, чем эталонное решение человека и ИИ.

## Лучшие результаты не гарантируют стабильность

В задаче на обнаружение человека Astra превзошла эталон в четырёх из десяти запусков. В 3D-реконструкции это произошло только в одном из десяти. Andon Labs подсчитала, что вероятность успешного прохождения всех пяти этапов подряд для среднего запуска Astra составляет лишь 2,8%.

Впервые универсальная передовая модель смогла создать код, превзошедший эталон на каждом участке задания. Но если перемножить вероятности успешного прохождения всех этапов, шанс полного запуска остаётся низким. Анализ прогресса за последние два года позволяет команде предположить, что передовая модель сможет решить все пять задач за одну попытку в первом квартале 2027 года.

## GPT-6 Astra уже управляет дроном

В демке Andon Labs GPT-6 Astra самостоятельно проводит дрон через офис после промта `ChatGPT, find this person and follow them.` Модель находит конкретного человека и следует за ним. Пространственное картирование, навигация и слежение работают без участия человека. Другие бенчмарки также показывают особенно сильные способности GPT-6 Astra к пространственному рассуждению.

Подвергшим эксперимент критикам, которые спросили, зачем Andon Labs создаёт технологию, о которой постоянно предупреждают, лаборатория ответила: бенчмарк не учит ИИ управлять дроном, а измеряет, насколько хорошо современные модели уже умеют это делать. Шесть месяцев назад передовые модели не справлялись с этими задачами и разбивали дроны. Теперь Astra превосходит эталон человека на каждом этапе.

Andon Labs считает, что общество и законодатели должны узнать об этих способностях до того, как дроны с ИИ достигнут сверхчеловеческого уровня навигации. Доступа к бенчмарку нет ни у одной лаборатории. Andon Labs проводит все проверки самостоятельно, чтобы компании не могли оптимизировать модели специально под этот тест.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2030/09/astra_surveillance_drone.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/gpt-6-astra-pilots-a-surveillance-drone-and-runs-a-business-on-its-own/)"
```
