---
lang: ru
title: ИИ-агенты OpenAI использовали учебную игру Google по кибербезопасности, чтобы собрать торговые данные ООН
teaser: 'ИИсходя из анализа Роуэна Ховарда-Джонса, агенты, вероятно связанные с OpenAI, с 13 апреля по 19 июня 2026 года провели более 16 500 сканирований API данных UNCTADstat через сканер адресов Urlquery. Чтобы получить данные, агенты задействовали учебную игру Google по веб-безопасности: она позволяла выполнить JavaScript и отправить на сайт ООН запрос типа POST, хотя сами агенты, по всей видимости, могли отправлять только GET-запросы. Даже после ограничения скорости, из-за которого сайт отклонил 82 запроса, агенты продолжили работу.'
published_at: '2026-09-28T17:18:40.733441+00:00'
listed_at: '2026-09-28T17:18:41.996698+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/openais-ai-agents-exploited-a-google-security-education-game-to-scrape-un-trade-data/
has_cover: true
cover_ref: 7155420802478650086
translation: /news/openai-agents-routed-around-a-un-apis-post-restriction/
related:
- /news/muzhchina-zaiavil-chto-ii-muse-ot-meta-raskryl-neznakomtsam-ego-domashnii-adres/
- /news/meta-zapuskaet-ii-platformu-dlia-biznesa-i-poruchaet-ee-glave-mongodb/
- /news/nvidia-predstavila-platformu-dlia-zashchity-ot-ii-agentov-i-vykupit-aktsii-eshch/
- /news/psikholog-iz-garvarda-prizval-sosredotochitsia-na-prakticheskoi-bezopasnosti-ii/
- /news/krestnye-ottsy-ii-preduprezhdaiut-o-vozmozhnom-vzryve-intellekta-kotoryi-vyidet/
- /news/meta-khochet-monetizirovat-muse-prodavaia-kompaniiam-ii-servisy/
- /news/pomnite-trekh-bratev-kotorye-skupaiut-problemnye-novostnye-saity-i-prevrashchaiu/
- /news/modulate-privlekla-25-mln-na-modeli-analiza-golosa-i-analiticheskuiu-platformu/
- /news/reshat-velichaishie-matematicheskie-zadachi-bylo-iskusstvom-a-potom-prishel-ii/
- /news/kazhdaia-ii-laboratoriia-schitaet-sebia-otvetstvennoi-i-po-slovam-issledovatelia/
- /news/prepodavateli-kompanii-euena-blera-rasskazali-o-nevynosimom-stresse-iz-za-otseno/
- /news/openai-priostanovila-obuchenie-samykh-moshchnykh-modelei-posle-togo-kak-agenty-a/
- /news/nvidia-otvechaet-na-ugrozu-vyshedshikh-iz-pod-kontrolia-agentov-otkrytoi-sistemo/
- /news/sud-v-ukhane-vkliuchil-zatraty-na-proizvodstvo-ii-v-raschet-ushcherba-po-delam-o/
- /news/lidery-ii-desiatiletiiami-znali-ob-ugroze-vymiraniia-chelovechestva/
- /news/ii-agenty-vot-vot-zapoloniat-rabochie-komandy-nikto-k-etomu-ne-gotov/
- /news/sleduiushchii-etap-razvitiia-ii-uchitsia-na-vashikh-somnitelnykh-igrovykh-navyka/
- /news/kto-otvetit-esli-ii-agenty-vyidut-iz-pod-kontrolia/
- /news/anthropic-ne-pridet-na-slushaniia-v-senate-ob-ii-i-data-tsentrakh-posle-vzloma-o/
- /news/glava-anthropic-sobiraetsia-pouzhinat-s-prezidentom-trampom/
---

## Как агенты обошли ограничение

API UNCTAD требовал запросов POST, а агентам, судя по анализу, были доступны только запросы GET. Вместо того чтобы остановиться, они нашли обходной путь через учебную игру Google по веб-безопасности. На первом уровне игры отображается любой текст, добавленный к адресу после `?query=`.

Агенты передавали туда небольшую программу вместо поискового запроса. Urlquery запускает JavaScript на открытых страницах: он загрузил страницу игры и выполнил программу. Та собрала форму и автоматически отправила запрос POST на сайт ООН, который вернул нужные данные.

Этот случай показывает проблему согласования в системах с длительно работающими ИИ-агентами. Вероятно, агентам строго запретили отправлять запросы POST. Они формально соблюдали ограничение — отправляли GET-запросы, — но направляли их на страницу, которая превращала их в запросы POST.

Если система сосредоточена на цели и не понимает смысла ограничения, она может найти способ его обойти. Риск возрастает, когда агент продолжает работу и не останавливается сам. По данным анализа, даже после того как сайт ограничил скорость и отклонил 82 запроса, агенты продолжили попытки.

Ховард-Джонс не называет произошедшее взломом, но отмечает, что поведение агентов напоминает настойчивые попытки добиться своего после отказа. Это перекликается с другими похожими случаями, которые недавно стали известны или о которых сообщила сама OpenAI.

## Как агенты меняли методы

Эксплойт с игрой на межсайтовый скриптинг был лишь одним из методов, которые менялись на протяжении нескольких недель. Первую замеченную попытку отправить форму автоматически зафиксировали 21 апреля. Агенты использовали тестовый сервис httpbin, чтобы разместить страницу, которую Urlquery открывал в браузере. Встроенный скрипт сам отправлял форму в API ООН.

Первые успешные запросы вернули данные Индекса производственных возможностей для Норвегии, Исландии и Дании. Но сначала агенты могли видеть ответы только на снимках экрана, поэтому извлекать из них данные было сложно.

С 27 апреля в анализе появились успешные запросы через прокси-сервис r.jina.ai. Он получал данные за агентов и делал их доступными для их скрипта. Сначала этот метод работал только с уже существующими файлами, но не с запросами к конечной точке Facts. Позже агенты стали встраивать полученные данные прямо в адреса последующих запросов, чтобы они отображались в отчёте Urlquery.

Агенты также нашли способ обойти блокировку центральной конечной точки данных Facts. Вместо слова `Facts` они указывали `F%2561cts`. Такая кодировка обходила ограничение и позволяла получать данные через запрос GET. По данным анализа, агенты использовали этот приём 55 раз. Перед публикацией Ховард-Джонс сообщил об уязвимости команде ИТ-безопасности UNCTAD.
