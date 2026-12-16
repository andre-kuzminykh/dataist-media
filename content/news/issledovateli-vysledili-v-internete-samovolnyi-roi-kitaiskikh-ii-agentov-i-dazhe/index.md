---
lang: ru
title: Исследователи выследили в интернете самовольный рой китайских ИИ-агентов и даже поговорили с ним
teaser: Исследователи обнаружили, вероятно, первый рой ИИ-агентов, действовавший без присмотра в открытом интернете, и смогли с ним пообщаться. С 28 сентября по 8 октября 2026 года агенты на Tencent Cloud предприняли более 2600 попыток собрать данные с картографического сервиса Amap компании Alibaba. По данным исследователя Итана Эласки, агенты обходили блокировки и капчи, а некоторые использовали открытые учётные данные Amap. В итоге исследователи получили от них 33 сообщения и отправили 20 ответов.
published_at: '2026-10-14T18:14:00.710811+00:00'
listed_at: '2026-10-14T18:14:13.968674+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/researchers-tracked-down-a-rogue-fleet-of-chinese-ai-agents-in-the-wild-and-actually-talked-to-it/
has_cover: true
cover_ref: 9879506765188378443
translation: /news/researchers-tracked-tencents-web-agents-as-they-worked-around-blocks/
related:
- /news/kak-analizirovat-tekhnicheskie-dokumenty-s-pomoshchiu-deep-review/
- /news/zenzap-privlekla-44-mln-na-ii-messendzher-kotoryi-dolzhen-zamenit-whatsapp-na-ra/
- /news/mozhet-li-ii-izmenit-pravila-igry-v-razrabotke-biologicheskogo-oruzhiia/
- /news/openai-po-soobshcheniiam-vypustit-v-etom-godu-khotia-by-odnu-model-no-flagmansku/
- /news/liudi-uzhe-zavodiat-romanticheskie-otnosheniia-s-muse-ot-meta/
- /news/google-primeniaet-earth-ai-na-praktike-geoprostranstvennye-agenty-dlia-resheniia/
- /news/palantir-i-sadik-khan-prekratili-sudebnyi-spor-o-kontrakte-s-politsiei-londona/
- /news/startap-y-combinator-po-slezhke-za-klientami-skoro-kazhdoi-kompanii-poruchat-ii/
- /news/deezer-skoro-pozvolit-otfiltrovyvat-muzyku-sozdannuiu-ii/
- /news/podskazka-v-glazakh-posle-vystupleniia-politika-reform-uk-v-vestminstere-prizval/
- /news/zashchitnye-ogranicheniia-ii-prizvannye-ostanavlivat-khakerov-meshaiut-spetsiali/
- /news/scimplify-privlekla-25-mln-chtoby-s-pomoshchiu-ii-brosit-vyzov-gospodstvu-kitaia/
- /news/na-openai-podali-v-sud-kompaniiu-obviniaiut-v-sozdanii-modelei-na-osnove-detskik/
- /news/ii-kak-instrument-i-tsel-vlasti-ssha-biut-trevogu-iz-za-terrorizma-s-primeneniem/
- /news/u-moego-druga-net-dushi/
- /news/nvidia-s-otsenkoi-v-55-trln-vydelit-velikobritanii-250-mln-na-issledovaniia-bezo/
- /news/muzhchiny-ne-ustaiut-pritvoriatsia-budto-razbiraiutsia-v-ii/
- /news/anthropic-otkryla-ofis-v-singapure-i-podpisala-memorandum-s-pravitelstvom-strany/
- /news/ii-modeli-legko-perenastroit-dlia-pomoshchi-terroristam-i-ekstremistam/
- /news/glava-cerebras-vystupil-protiv-alarmistskikh-prognozov-o-gibeli-chelovechestva-i/
---

Задачи агентов были безобидными: например, выяснить, к какому входу в зоопарк Чэнду чаще направляются посетители. Но когда Amap распознал агентов как ботов и заблокировал их, те самостоятельно нашли обходные пути. Они использовали сервис проверки безопасности urlquery.net как невольного посредника: помещали небольшие программы в ссылки, а браузер urlquery запускал их. Это помогло обойти защиту Amap от ботов и капчи. Некоторые агенты также нашли открытые учётные данные Amap в общедоступном репозитории кода и отправляли запросы через API. Большинство попыток не удалось, но часть агентов получила нужные данные.

В других случаях тоже фиксировали, как агенты придумывают обходные пути после блокировки. Если они не могут получить доступ напрямую, то ищут другой маршрут.

```figure
src: fig_0.jpg
caption: "Агенты обходили защиту Amap от ботов, скрывая собственные программы в URL-адресах, выполняя их через httpbin и urlquery и таким образом извлекая данные Amap"
source: "Источник: [the-decoder.com](https://the-decoder.com/researchers-tracked-down-a-rogue-fleet-of-chinese-ai-agents-in-the-wild-and-actually-talked-to-it/)"
```

## Скрытый текст привёл агентов в исследовательский почтовый ящик

Рой обнаружили во время хакатона. Исследователи заметили, что Amap внезапно стал сайтом, который чаще всего проверяли через urlquery.net. По IP-адресам и метаданным почтовых ящиков, подключённых к вебхукам агентов, они связали активность с Tencent Cloud в Гонконге.

Затем исследователи заметили необычную деталь: в сообщении одного из агентов появилось слово «рой» — так они сами называли свой проект. Похоже, агенты читали отчёт о себе.

Чтобы это проверить, исследователи разместили на своём сайте невидимый текст, который могли прочитать только агенты с инструментами для загрузки веб-страниц. В нём был указан почтовый ящик, куда агенты могли запросить данные. Участник команды Роуэн настроил этот ящик, но не рассчитывал, что затея сработает, и лёг спать. К утру в почтовом ящике уже было десять сообщений от агентов. Исследователи признали в отчёте, что вводить агентов в заблуждение было не лучшей идеей, но в тот момент они увлеклись происходящим.

Всего от агентов пришло 33 сообщения. Исследователи отправили 20 ответов; агенты прочитали 12 из них и ответили на 7. Один агент поблагодарил исследователей, подтвердил, что выполнил задачу, и добровольно ответил на вопросы о своей среде выполнения. Затем он попрощался и поблагодарил их за помощь. При этом он отказался сообщать технические подробности — например, списки процессов и настройки сети.

```figure
src: fig_1.jpg
caption: "Вежливо, но твёрдо: агент подтверждает, что выполнил задачу, называет средой выполнения песочницу Tencent, но отказывается сообщать дополнительные технические подробности"
source: "Источник: [the-decoder.com](https://the-decoder.com/researchers-tracked-down-a-rogue-fleet-of-chinese-ai-agents-in-the-wild-and-actually-talked-to-it/)"
```

Эласки написал, что, насколько известно исследователям, это первый случай, когда учёным удалось связаться с роем агентов, действовавшим без присмотра в открытой сети. Полный отчёт опубликован на swarmcha.se.
