---
lang: ru
title: «Программирование динамических странных машин» OpenAI позволяет ИИ менять кибератаки в реальном времени
teaser: OpenAI описала технику «динамического программирования необычных машин», которая позволяет моделям ИИ адаптировать эксплойт к состоянию целевой системы прямо во время атаки. В испытаниях GPT-6 Cyber анализировала текущую память сервера, сверялась с исходным кодом и при препятствии переключалась на другой объект памяти. На уязвимости NGINX CVE-2026-123007 модель успешно сработала во всех наблюдавшихся OpenAI испытаниях — в тех же условиях обычный заранее заданный скрипт каждый раз останавливался.
published_at: '2026-12-17T12:07:35.132804+00:00'
listed_at: '2026-12-17T12:07:50.353787+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/openais-dynamic-weird-machine-programming-lets-ai-adapt-cyberattacks-in-real-time/
recent_note: К слову, [модели OpenAI взломали тестовую сеть](https://dataist.ai/news/noveishie-ii-modeli-openai-teper-mogut-bez-pomoshchi-cheloveka-vzlamyvat-slozhny/) без помощи человека. Похоже, ИИ всё увереннее справляется с задачами, где раньше требовалась гибкость атакующего.
has_cover: true
cover_ref: 1022793652397814285
translation: /news/openai-teaches-ai-to-change-how-it-exploits-vulnerabilities-on-the-fly/
related:
- /news/semeinye-terapevty-podkliuchaiut-ii-chtoby-pomogat-param-razreshat-konflikty-v-o/
- /news/primety-vremeni-kak-ii-uvodit-plakaty-s-edoi-navynos-v-zloveshchuiu-dolinu/
- /news/zastriali-v-beskonechnom-kruge-zvonkov-v-kol-tsentr-chat-bot-vystavliaet-vas-sum/
- /news/kak-higgsfield-postroila-bystrorastushchii-biznes-na-video-s-ii/
- /news/muse-poiavilsia-na-umnykh-ochkakh-meta-v-ssha/
- /news/muse-ot-meta-nauchilas-sozdavat-izobrazheniia-i-video-gotovtes-k-prazdnichnomu-i/
- /news/byvshie-issledovateli-ii-utverzhdaiut-openai-i-anthropic-smiagchali-trebovaniia/
- /news/kiberugroza-agentnogo-ii-kakie-mery-dolzhna-priniat-kazhdaia-kompaniia/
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
---

```figure
src: fig_0.jpg
caption: "Когда жёстко заданный скрипт сталкивается с неожиданными данными в памяти, он останавливается. GPT-6 Cyber в реальном времени находит другой путь вперёд"
source: "Источник: [the-decoder.com](https://the-decoder.com/openais-dynamic-weird-machine-programming-lets-ai-adapt-cyberattacks-in-real-time/)"
```

## Как работает техника

Содержимое памяти загруженного сервера постоянно меняется. Жёстко заданный эксплойт останавливается, встретив неожиданные байты, чтобы не вызвать сбой системы.

Как объяснил исследователь Дэйв Эйтел в блоге OpenAI, GPT-6 Cyber читает память в реальном времени и сравнивает найденное с исходным кодом. Если выбранный объект памяти не подходит, модель ищет другой путь и переключается на иной объект.

OpenAI проверила подход на уязвимости NGINX CVE-2026-123007. Её обнаружила Ikotas Labs с помощью Codex. По данным компании, GPT-6 Cyber преуспела во всех испытаниях, в которых обычный эксплойт-скрипт останавливался.

## Что это значит для защиты

Такая адаптация может сделать некоторые уязвимости проще для эксплуатации, в том числе те, которые прежде считались слишком сложными. OpenAI советует командам безопасности заново оценивать уязвимости с помощью ИИ, привлекая специалистов.

Для такой работы OpenAI предлагает программу кибербезопасности Daybreak. У Anthropic есть программа Glasswing, а Google развивает Fairwind: она даёт проверенным клиентам доступ к инструментам, в том числе к недавно выпущенной модели Gemini Titanium для кибербезопасности.

По оценке Dataist, результаты показывают, что изменение состояния памяти не всегда останавливает эксплойт, если модель может подстраивать его во время атаки. При этом OpenAI рекомендует проводить оценку уязвимостей с участием экспертов: самостоятельная работа ИИ здесь не предлагается.
