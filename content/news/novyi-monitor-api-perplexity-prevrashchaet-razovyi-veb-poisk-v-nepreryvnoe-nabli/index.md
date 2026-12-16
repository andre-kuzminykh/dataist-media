---
lang: ru
title: Новый Monitor API Perplexity превращает разовый веб-поиск в непрерывное наблюдение за сетью
teaser: 'Perplexity представила Monitor API: он регулярно проверяет сайты и поисковые запросы и отправляет важные изменения приложениям и ИИ-агентам через webhook. Разработчикам доступны два режима — мониторинг тем в вебе и новостях, а также отслеживание до 10 заданных страниц с фиксацией изменений относительно исходной версии. Сервис фильтрует результаты по заданным критериям, а в собственных тестах Perplexity сообщил о 63 свежих релевантных страницах за первые восемь часов — против 20 у Firecrawl и 15 у Exa. API уже доступен: веб-мониторинг стоит $1 за 1000 успешных запусков, мониторинг страниц — $1 за 1000 загруженных URL.'
published_at: '2026-11-22T15:08:58.507600+00:00'
listed_at: '2026-11-22T15:09:08.654974+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/perplexitys-new-monitor-api-turns-web-search-from-a-one-off-query-into-a-nonstop-watchdog/
has_cover: true
cover_ref: 5219932335711744176
translation: /news/perplexity-launches-an-api-for-continuous-web-monitoring/
related:
- /news/v-novom-filme-devida-finchera-pokhozhe-polno-ii/
- /news/udastsia-li-sokhranit-khrupkoe-soglasie-po-ii-v-razgar-politicheskoi-goriachki-i/
- /news/soobshchestvo-lean-i-mathlib-ofitsialno-podtverdilo-korrektnost-dokazatelstva-gi/
- /news/spetsialisty-po-bezopasnosti-pokazali-kak-deshevye-ii-servisy-voruiut-kliuchi-i/
- /news/nelepoe-obiavlenie-o-prodazhe-s-pomoshchiu-ii-prevratilo-razvalivaiushchuiusia-k/
- /news/banki-syty-po-gorlo-vashimi-ii-agentami/
- /news/sereznaia-oshibka-vozmushchenie-iz-za-prezentatsii-voennogo-ii-v-art-komplekse-b/
- /news/cherez-neskolko-chasov-posle-zaiavleniia-anthropic-o-dokazatelstve-gipotezy-rima/
- /news/oshibatsia-pochti-nelzia-chto-zakreditovannaia-oblachnaia-kompaniia-govorit-o-bu/
- /news/dazhe-samye-bystrye-ii-klastery-mogut-tormozit-iz-za-protsessov-vypuska-obnovlen/
- /news/sviashchennik-popytki-kremnievoi-doliny-naiti-dushu-ii-gluboko-trevozhat/
- /news/oderzhimost-kremnievoi-doliny-gibeliu-chelovechestva-iz-za-ii-tolkaet-chast-tekh/
- /news/ia-vypuskaiu-monstra-iz-kletki-stsenarist-taksista-pol-shreider-o-tom-kak-osvaiv/
- /news/znaete-eti-ii-chipy-kotorye-prinosiat-milliardy-rabochie-sobiraiushchie-ikh-govo/
- /news/dve-organizatsii-podtverdili-zaiavlenie-matematika-claude-pomog-dokazat-matemati/
- /news/openai-podelilas-novymi-podskazkami-dlia-gpt-6-2-astra-i-sol-kak-izbezhat-kratki/
- /news/prodat-ii-startapu-tsifrovuiu-kopiiu-svoego-litsa-eto-budushchee-gollivuda/
- /news/thinking-machines-udivila-petlevoi-modeliu-inkling-2-mini-kotoraia-rabotaet-loka/
- /news/ia-drozhala-plakala-zadykhalas-neizvedannaia-travma-razryva-otnoshenii-s-ii-komp/
- /news/masshtabnye-sboi-eto-tolko-nachalo/
---

## Поиск по расписанию и отслеживание страниц

Monitor API должен избавить разработчиков от необходимости самостоятельно запускать повторные поиски и писать код для удаления дублей и обнаружения изменений. Perplexity отмечает, что поддерживать такой подход становится почти невозможно, когда нужно следить за сотнями тем и страниц.

Веб-монитор отслеживает поисковый запрос через поиск Perplexity по вебу и новостям. Например, он может находить новости о новых раундах финансирования компаний, работающих над инфраструктурой ИИ. Монитор страниц следит максимум за 10 страницами — например, за страницами с ценами, журналами изменений или правилами. При первом запуске сервис сохраняет исходную версию, а затем возвращает текстовое сравнение, показывающее, что изменилось.

```figure
src: fig_0.jpg
caption: "Один запрос к API создаёт монитор, задавая поисковый запрос, цель, расписание и URL вебхука"
source: "Источник: [the-decoder.com](https://the-decoder.com/perplexitys-new-monitor-api-turns-web-search-from-a-one-off-query-into-a-nonstop-watchdog/)"
```

## Как сервис отбирает изменения

Perplexity использует собственную модель принятия решений: она сопоставляет результаты с целью, которую разработчик задаёт на естественном языке. Результаты веб-поиска проверяются на соответствие теме, надёжность источника, новизну и актуальность. Для изменений на страницах оценивается, насколько они важны для заданной цели. Сервис отправляет уведомление с оценкой уверенности, только если результат проходит все пороговые проверки.

Разработчик может отдельно менять порог для каждой проверки и корректировать цель, не создавая монитор заново. Запуски можно настроить с интервалом от 15 минут до недели или задать собственное расписание с помощью cron. Каждый новый запуск продолжает работу с места, на котором остановился предыдущий, а дубликаты отфильтровываются. Webhook-запросы подписываются; после временных ошибок Perplexity автоматически повторяет отправку. Монитор можно приостановить, возобновить или запустить вручную через API либо консоль API.

```figure
src: fig_1.jpg
caption: "Модель принятия решений отфильтровывает анонсы, слухи и обзоры, передавая агенту только подлинные новые объявления о раундах Series A и Series B"
source: "Источник: [the-decoder.com](https://the-decoder.com/perplexitys-new-monitor-api-turns-web-search-from-a-one-off-query-into-a-nonstop-watchdog/)"
```

## Результаты внутренних тестов

Perplexity сравнила Monitor API с сервисами Firecrawl, Exa и Parallel на 60 темах из реальных запросов к Search API. Среди них были новости компаний, технологические новинки и регулирование. Каждый поставщик работал со своим расписанием и настройками, а отдельная модель оценивала релевантность и свежесть результатов.

За первые восемь часов Perplexity получила 63 свежие релевантные страницы. У Firecrawl было 20, у Exa — 15, у Parallel Core и Parallel Lite — по 10. Компания называет результаты предварительными и полученными во внутренних тестах. Те же три конкурента лидировали в августовском бенчмарке Artificial Analysis, где сравнивались традиционные поисковые API для ИИ-агентов; Perplexity в том тесте не участвовала.

```facts cols=2
60 | тем в тесте
63 | страницы Perplexity
20 | страниц Firecrawl
15 | страниц Exa
```

```figure
src: fig_2.jpg
caption: "В ходе раннего внутреннего тестирования Perplexity Monitor API предоставил более чем втрое больше свежих релевантных результатов, чем ближайший конкурент"
source: "Источник: [the-decoder.com](https://the-decoder.com/perplexitys-new-monitor-api-turns-web-search-from-a-one-off-query-into-a-nonstop-watchdog/)"
```

## Для каких задач нужен мониторинг

Perplexity приводит в пример отделы продаж, которые отслеживают раунды финансирования и изменения в штате целевых компаний, и аналитиков, следящих за квартальной отчётностью и поглощениями. Другие ИИ-агенты могут сообщать об изменениях цен конкурентов или кратко пересказывать новые правила для специалистов по соблюдению требований.

Веб-мониторы стоят $1 за 1000 успешных запусков, а мониторы страниц — $1 за 1000 загруженных URL. Monitor API уже доступен через API и консоль API. Для него используется тот же ключ, что и для Search API, Context API и Agent API.

## Ставка на инструменты для разработчиков

Perplexity была одной из первых поисковых систем с ИИ, но веб-поиск стал стандартной функцией чат-ботов, включая ChatGPT, Claude и Gemini. В августе The Information сообщило, что Nvidia ведёт переговоры об инвестициях в Perplexity при оценке компании более чем в $30 млрд. Это усиливает для Perplexity необходимость находить прибыльные бизнес-модели.

Компания делает ставку на ИИ-агентов, в том числе Computer и постоянно работающих Teammates, а также на инструменты для разработчиков, такие как Search as Code.

По оценке Dataist, Monitor API переносит регулярный поиск и фильтрацию изменений в готовый сервис, который можно подключить к приложениям и ИИ-агентам. При этом цифры сравнения пока основаны на внутренних тестах Perplexity, а в августовском бенчмарке Artificial Analysis компания не участвовала.
