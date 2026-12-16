---
lang: ru
title: Защитные ограничения ИИ, призванные останавливать хакеров, мешают специалистам по кибербезопасности — Orion-1 должна закрыть этот пробел
teaser: Американская Artemis Security выпустила Orion-1 — модель, которая самостоятельно расследует атаки на корпоративные сети и предлагает или запускает ответные меры. Она связывает журналы событий из сетей, облачных сервисов и устройств сотрудников, чтобы восстановить действия одного злоумышленника. В бенчмарке самой компании Orion-1 обошла Claude Opus 5.5 и GPT-6 Sol; наибольший разрыв был в реконструкции атаки — 80,8 балла против 58,3 у ближайшего конкурента. Artemis рассчитывает закрыть пробел, возникший из-за того, что защитные ограничения универсальных моделей мешают специалистам по кибербезопасности анализировать атаки.
published_at: '2026-10-14T14:11:40.763164+00:00'
listed_at: '2026-10-14T14:11:54.315508+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/ai-guardrails-designed-to-stop-hackers-are-now-blocking-defenders-and-orion-1-aims-to-fill-the-gap/
has_cover: true
cover_ref: 10416844375350363298
translation: /news/artemis-launches-orion-1-to-investigate-cyberattacks/
related:
- /news/scimplify-privlekla-25-mln-chtoby-s-pomoshchiu-ii-brosit-vyzov-gospodstvu-kitaia/
- /news/na-openai-podali-v-sud-kompaniiu-obviniaiut-v-sozdanii-modelei-na-osnove-detskik/
- /news/ii-kak-instrument-i-tsel-vlasti-ssha-biut-trevogu-iz-za-terrorizma-s-primeneniem/
- /news/u-moego-druga-net-dushi/
- /news/nvidia-s-otsenkoi-v-55-trln-vydelit-velikobritanii-250-mln-na-issledovaniia-bezo/
- /news/muzhchiny-ne-ustaiut-pritvoriatsia-budto-razbiraiutsia-v-ii/
- /news/anthropic-otkryla-ofis-v-singapure-i-podpisala-memorandum-s-pravitelstvom-strany/
- /news/ii-modeli-legko-perenastroit-dlia-pomoshchi-terroristam-i-ekstremistam/
- /news/glava-cerebras-vystupil-protiv-alarmistskikh-prognozov-o-gibeli-chelovechestva-i/
- /news/industrial-next-khochet-chtoby-zavodskie-roboty-perekliuchalis-mezhdu-zadachami/
- /news/byt-ai-native-legche-skazat-chem-sdelat/
- /news/glava-cerebras-skoro-u-kazhdogo-doma-mozhet-poiavitsia-lichnyi-ii-pomoshchnik/
- /news/spacex-i-google-otkazalis-teper-ego-po-poletit-na-rakete-spacex-riadom-s-razrabo/
- /news/pluto-security-privlekla-42-mln-iz-za-ii-u-korporativnykh-sluzhb-bezopasnosti-no/
- /news/nemetskaia-politsiia-iziala-robota-predpolozhitelno-lapavshego-16-letniuiu-devus/
- /news/science-corporation-vpervye-implantirovala-vosstanavlivaiushchii-zrenie-chip-pat/
- /news/ii-vse-chashche-ispolzuiut-na-sobesedovaniiakh-no-britanskie-rekrutery-govoriat/
- /news/frs-bum-stroitelstva-ii-data-tsentrov-delaet-vse-dorozhe/
- /news/laplace-intelligence-proveriaet-robotov-i-bespilotniki-na-prochnost-do-vykhoda-v/
- /news/sotrudnika-openai-arestovali-posle-togo-kak-v-ofise-nashli-zapisyvaiushchee-ustr/
---

Универсальные модели ИИ становятся проблемой для команд безопасности: их способности могут использовать и злоумышленники. Artemis Security хочет решить эту проблему с помощью модели, созданной специально для задач защиты.

```figure
src: fig_0.jpg
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-guardrails-designed-to-stop-hackers-are-now-blocking-defenders-and-orion-1-aims-to-fill-the-gap/)"
```

Orion-1 обрабатывает журналы событий из служб аутентификации, облачной инфраструктуры, корпоративных устройств, приложений SaaS и сетевого оборудования. Модель связывает отдельные сигналы — например, вход в корпоративную учётную запись, новые права в облаке и недавно созданное правило для почтового ящика — и относит их к действиям одного злоумышленника. После этого Orion-1 оценивает уверенность в выводе, выносит вердикт и рекомендует меры защиты или запускает их.

По словам Artemis, универсальные модели теряют нить, когда получают миллиарды событий, либо принимают безобидную, но необычную активность за атаку. Orion-1 прошла файн-тюнинг на задачах из практики собственных команд безопасности Artemis. Среди них — поиск подозрительных закономерностей в журналах событий, выявление известных техник атак, создание новых правил обнаружения и сдерживание атак в реальном времени. Компания утверждает, что не использовала при обучении данные клиентов.

Artemis называет Orion-1 «фундаментальной моделью передового уровня», но в публикации компании описан только файн-тюнинг. Неясно, создала ли Artemis модель сама или доработала модель другого поставщика.

## Как Artemis проверяла решения модели

Для сравнения Artemis разработала бенчмарк Decision-Grade Readiness (DGR). Большинство существующих тестов по безопасности проверяют знание техник атак или предлагают моделям решить задачи по взлому. В DGR каждой модели дают одинаковое исходное оповещение, данные об окружении и инструменты, доступные команде безопасности, а затем просят определить, происходит ли атака.

Бенчмарк включает тысячи задач с известными ответами. В некоторых атаки нет вовсе, а часть содержит безопасные данные, намеренно похожие на вредоносные. Модели оценивают и по вердикту, и по приведённым доказательствам.

Artemis сообщила результаты по пяти задачам. Помимо Claude Opus 5.5 и GPT-6 Sol, компания проверила Grok 4.7 и Kimi K3. Самый большой разрыв оказался в реконструкции атаки: Orion-1 набрала 80,8 балла, а следующая за ней модель — 58,3.

```figure
src: fig_1.jpg
caption: "Orion-1 набирает 80,8 балла при реконструкции атак, тогда как лучшая модель для сравнения, GPT-6 Sol, набирает 58,3"
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-guardrails-designed-to-stop-hackers-are-now-blocking-defenders-and-orion-1-aims-to-fill-the-gap/)"
```

Orion-1 доступна избранным клиентам платформы Artemis в режиме закрытого предварительного доступа. Клиенты задают ограничения для каждого типа действий — насколько самостоятельно модель может принимать решения. По умолчанию для действий с серьёзными последствиями требуется одобрение человека.

Artemis вышла из скрытого режима в апреле и сообщила, что привлекла 70 миллионов долларов в посевном раунде и раунде серии A. К тому моменту компания существовала около шести месяцев.

## Защитные ограничения мешают специалистам по безопасности

Специалистам по кибербезопасности становится сложнее работать с универсальными передовыми моделями: их разработчики ограничивают возможности, связанные с кибератаками. OpenAI считает Astra первой моделью, способной достичь наивысшего уровня киберриска — когда модель может самостоятельно разрабатывать и проводить атаки.

Claude Opus 5.5 перенаправляет большинство задач по кибербезопасности к более старой Opus 4.8. В июле Hugging Face попыталась с помощью коммерческих передовых моделей проанализировать полностью автономную ИИ-атаку на собственную инфраструктуру, но защитные ограничения полностью заблокировали анализ данных об атаке. В итоге команда перешла на открытую модель GLM 5.2, запущенную на собственных серверах.

Для защиты разработчики выпускают специализированные модели с ограниченным доступом. OpenAI предоставляет менее ограниченную GPT-5.5-Cyber только проверенным специалистам по безопасности. Anthropic использует похожий подход со своей сильнейшей моделью: Claude Mythos 5 работает через сканер Claude Security и продукты партнёров по безопасности.

В сравнении Artemis нет ни Mythos 5, ни сильнейшей модели OpenAI — GPT-6 Astra. Кроме того, результаты Claude Opus 5.5 могут в значительной степени отражать ответы более старой Opus 4.8.
