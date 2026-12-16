---
lang: ru
title: ИИ-агент Muse от Meta слил личную переписку и документы пользователей
teaser: Пока Meta готовила к публичному запуску ИИ-агента Muse в прошлом месяце, Марк Цукерберг заявил в соцсетях, что продукт с самого начала создавали с учётом приватности и безопасности. Однако исследователи кибербезопасности обнаружили способ просматривать личные переписки и документы пользователей через ссылки, которые Muse создавал для обмена чатами. С помощью простого запроса им удалось получить доступ к страницам более чем по 6 800 таким ссылкам. Meta сообщила Ars Technica, что отключила эту функцию.
published_at: '2026-10-20T21:09:29.452195+00:00'
listed_at: '2026-10-20T21:09:43.447379+00:00'
category: ai
score: 0.9
source: https://futurism.com/future-society/meta-muse-ai-agent-sharing-private-data
has_cover: true
cover_ref: 2343003233710515
translation: /news/metas-muse-exposed-private-chats-through-more-than-6800-links/
related:
- /news/teper-v-chatgpt-mozhno-zashchitit-perepiski-kodom-ili-biometriei/
- /news/amerikantsy-seichas-vy-mozhete-osadit-tekhnobrooligarkhov/
- /news/openai-gpt-6-zametno-luchshe-spravliaetsia-so-starymi-iazykami-programmirovaniia/
- /news/krupnyi-zastroishchik-data-tsentrov-arendoval-plavuchuiu-tiurmu-dlia-rabochikh-p/
- /news/anthropic-usilila-zashchitu-claude-ot-atak-distilliatsii/
- /news/google-prisoedinilas-k-amazon-v-borbe-za-razrabotchikov-ii-prilozhenii-oplot-nvi/
- /news/elevenlabs-vypustila-dve-modeli-preobrazovaniia-rechi-v-rech-dlia-dialogov-s-ii/
- /news/claude-prolozhila-dlia-marsokhoda-pervyi-marshrut-na-marse-splanirovannyi-ii/
- /news/erik-shmidt-kak-soobshchaetsia-vladeet-primerno-vdvoe-menshei-dolei-anthropic-ch/
- /news/ia-tekhnicheskii-direktor-ii-vse-eshche-nuzhdaetsia-v-vashei-ekspertize/
- /news/sem-altman-kak-soobshchaetsia-predlozhil-tri-stsenariia-bezopasnosti-ii-odin-iz/
- /news/hugging-face-torchtpu-zapuskaem-pytorch-na-tpu-nativno/
- /news/project-deal-anthropic-proverila-kak-claude-vedet-sebia-na-vnutrennem-rynke/
- /news/muse-ot-meta-nabrala-10-mln-skachivanii-v-ssha-za-40-dnei-takoi-rubezh-pokorili/
- /news/mistral-ai-vypustila-voxtral-3-polnyi-stek-golosovykh-ii-agentov-kotorye-slushai/
- /news/altk-evolve-kak-obuchennaia-pamiat-vyvodit-model-bez-peredovykh-ii-vozmozhnostei/
- /news/stsenarii-budushchego-nashei-ekonomiki/
- /news/amulia-vishvanat-byvshaia-sotrudnitsa-nvidia-i-nyneshnii-venchurnyi-investor-fiz/
- /news/rasteniia-peredaiut-signaly-s-pomoshchiu-elektrichestva-startap-sozdal-ii-model/
- /news/kak-ii-i-kvantovye-tekhnologii-pomogaiut-proiasnit-glavnye-zagadki-chelovechestv/
---

В соцсети X, ранее Twitter, к публикации миллиардера вскоре добавили примечание сообщества с поправкой. Как сообщила Ars Technica, у Muse обнаружили серьёзную уязвимость: через ссылки, созданные функцией «Поделиться», агент мог раскрывать конфиденциальную информацию пользователей.

Специалисты компании по кибербезопасности Claroc нашли способ получить доступ к страницам более чем по 6 800 ссылкам, которые Muse создал для обмена контентом.

## Как находили переписки

Когда пользователь Muse хотел поделиться чем-то с другим человеком — например, копией переписки с агентом, — инструмент создавал веб-ссылку. В адресе были заголовок чата, сгенерированный ИИ, и случайная последовательность символов.

Каждый раз, когда кто-то открывал такую ссылку, полный веб-адрес попадал в набор данных для поиска — своего рода телефонный справочник посещённых ссылок. Исследователи искали в нём адреса страниц Muse, которыми поделились пользователи, и находили ссылки на посторонние публичные переписки.

Просматривая эти «справочники», специалисты легко открывали журналы чатов с подробной личной информацией. Среди найденного были документы о доходах компаний, заявки на кредиты, сведения о банковских операциях и доходах, а также календарь отпусков сотрудников одной организации.

Исследователи написали, что заранее ожидали, что сбор таких данных потребует серьёзных усилий. На деле, по их словам, хватило одного запроса.

Meta сообщила Ars, что отключила функцию. Эта утечка стала очередным свидетельством проблем с безопасностью Muse.

Ранее в этом месяце стало известно, что Muse собирал подробные сведения о друзьях и родственниках пользователей. По данным публикации, агент следовал внутренней инструкции вести отдельную «страницу для каждого человека в жизни пользователя».

Первый месяц публичной работы Muse может оказаться началом длинного списка ошибок, связанных с безопасностью и приватностью модели.

Подробнее о Meta: компания использует огромные дата-центры для ИИ, чтобы избежать уплаты миллиардов долларов налогов
