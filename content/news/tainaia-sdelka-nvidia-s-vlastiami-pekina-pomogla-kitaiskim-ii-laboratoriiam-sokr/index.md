---
lang: ru
title: Тайная сделка Nvidia с властями Пекина помогла китайским ИИ-лабораториям сократить отставание
teaser: Секретные условия сделки Nvidia по покупке израильской Mellanox привлекли внимание из-за возможной связи с обходом американских экспортных ограничений. По данным CBS News, китайская лаборатория DeepSeek использовала сетевое оборудование Mellanox InfiniBand, чтобы компенсировать недостаток пропускной способности ускорителей Nvidia H800 при обучении модели V3. Эти чипы были менее производительными версиями H100, а их экспорт в Китай запретили в 2023 году. Сделка на $6,9 млрд предусматривала, что китайские компании сохранят доступ к технологиям Mellanox, а критически важные разработки не перенесут в США.
published_at: '2026-12-07T22:08:45.768338+00:00'
listed_at: '2026-12-07T22:08:59.975657+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/12/07/nvidias-secret-deal-with-beijing-regulators-helped-chinese-ai-labs-catch-up/
recent_note: Кстати, [DeepSeek обучала модели на запрещённых чипах Nvidia](https://dataist.ai/news/oi-dzhensen-za-samymi-moshchnymi-ii-modeliami-kitaia-stoiat-zapreshchennye-k-eks/), а [Китай обходил запреты на поставки ускорителей](https://dataist.ai/news/kontrabanda-arenda-i-zapasy-kak-kitai-obkhodit-zapret-na-ii-chipy-i-pochemu-oni/). Похоже, одних экспортных ограничений для сдерживания китайских лабораторий мало.
has_cover: true
cover_ref: 6020642680979035815
translation: /news/nvidias-china-deal-helped-labs-work-around-chip-restrictions/
related:
- /news/suno-khochet-pereopredelit-chto-schitat-muzykoi-sozdannoi-ii-s-pomoshchiu-novoi/
- /news/novyi-etap-liderstva-ssha-v-poluprovodnikovoi-otrasli-nachalos-stroitelstvo/
- /news/shrift-sans-ai-prevrashchaet-ukradennyi-iz-interneta-tekst-v-bessmyslitsu-dlia-i/
- /news/qiz-security-privlekla-19-mln-v-raunde-serii-a-obeshchaia-usilit-shifrovanie-na/
- /news/nvidia-otchitalas-o-prodazhakh-v-kitae-na-805-mlrd-skolko-ostalos-za-kadrom/
- /news/okazalos-data-tsentry-ii-ezhegodno-privodiat-k-sotniam-smertei/
- /news/vse-bolshe-kompanii-v-ssha-viniat-ii-v-sokrashcheniiakh-no-glavnoi-prichinoi-ost/
- /news/bogi-ne-dariat-podarkov-retsenziia-na-film-o-chelovecheskom-masterstve-za-predel/
- /news/cohere-obnovila-otkrytuiu-model-dlia-raspoznavaniia-rechi-i-vypustila-versiiu-na/
- /news/chto-umeet-far-1-ot-amazon/
- /news/glava-anthropic-amodei-investor-ugrozhal-po-mafioznomu-dobivaias-otmeny-zakona-o/
- /news/vzlety-i-padeniia-robotizirovannykh-zvukov/
- /news/investoram-nvidia-stoit-gotovitsia-k-novym-plokhim-novostiam/
- /news/zastroishchik-burdzh-khalify-delaet-stavku-na-ii-agentov-i-grozit-laboratoriiam/
- /news/bitkoin-effektno-rukhnul-na-fone-opasenii-chto-ii-vzlamyvaet-ego-kriptografiiu/
- /news/tesla-i-spacex-otkazalis-ot-sliianiia-iz-za-raznoglasii-po-otsenke-kompanii/
- /news/glavnyi-nauchnyi-sotrudnik-openai-nam-nuzhno-opredelit-predel/
- /news/glava-g42-pen-siao-mirovye-pravila-dlia-ii-poiaviatsia-slishkom-pozdno-chtoby-pr/
- /news/razvedka-ssha-khochet-ogranichit-issledovaniia-ii-kotorye-odnazhdy-mogut-pomoch/
- /news/retsenziia-na-magnifica-humanitas-papy-lva-xiv-srochnoe-poslanie-ob-ii-kotoroe-d/
---

## Условия покупки Mellanox

В 2019 году Nvidia договорилась о покупке Mellanox — израильского производителя высокоскоростного сетевого оборудования для соединения серверов с GPU по стандарту InfiniBand. До этого Nvidia годами интегрировала оборудование компании в свои продукты. Стоимость сделки составила $6,9 млрд.

Китайские антимонопольные органы согласились одобрить покупку при условии, что Nvidia примет несколько непубличных обязательств. Они должны были гарантировать китайским компаниям доступ к технологиям Mellanox. Одно из условий запрещало переносить критически важные разработки компании в США: американские регуляторы могли бы ограничить экспорт сетевого оборудования за рубеж.

На прошлой неделе главу Nvidia Дженсена Хуанга спрашивали об этой договорённости в Конгрессе. Он пояснил, что соглашение с китайским правительством не было секретным, а оставалось непубличным.

## Как DeepSeek использовала InfiniBand

В 2024 году DeepSeek разрабатывала модель-конкурента ChatGPT. Выход V3 стал заметным событием для открытых моделей. Андрей Карпаты назвал её языковой моделью передового уровня, обученной за смехотворно небольшой бюджет.

Обучение обошлось лаборатории чуть менее чем в $6 млн. Чтобы добиться нужных результатов на оборудовании, которое американские лаборатории считали устаревшим, DeepSeek пришлось искать способы компенсировать его ограничения. В то время американские лаборатории в основном использовали ускорители H100, тогда как DeepSeek обучала модель на H800 — разрешённой к экспорту версии H100 с более медленными каналами связи. В 2023 году экспорт даже этих менее производительных чипов в Китай ограничили.

В отчёте о разработке V3 исследователи описали сетевую конфигурацию, которая помогала восполнить недостаток пропускной способности при обмене данными между GPU. Каждый узел оснастили восемью сетевыми картами InfiniBand CX7 со скоростью 400 Гбит/с, чтобы увеличить возможности масштабирования системы и компенсировать этот недостаток.

Сетевое оборудование Mellanox не подпадало под те же ограничения, что и ускорители. Поэтому оно, по-видимому, помогло китайским лабораториям обойти ограничения на поставки чипов Nvidia. CBS News первым сообщил о связи между условиями сделки по Mellanox и использованием DeepSeek сетевой технологии InfiniBand. Nvidia не ответила на запрос TechCrunch о комментарии.

## Другие способы получить доступ к чипам

В экспортном контроле США оставались и другие, возможно более серьёзные пробелы. До прошлого месяца китайские лаборатории могли удалённо использовать самые передовые американские чипы через дата-центры в Юго-Восточной Азии, особенно в Малайзии.

В публикациях также сообщалось, что передовые GPU Nvidia могли перенаправлять от формально законных покупателей в китайские дата-центры. Анализ китайских открытых языковых моделей передового уровня, опубликованный в прошлом месяце, показал: у большинства обнаружились признаки, совместимые как минимум с частичным обучением на передовых чипах Nvidia GB200.

По оценке Dataist, история с Mellanox показывает, что экспортные ограничения на сами ускорители не гарантируют контроля над всей инфраструктурой, необходимой для обучения моделей. В этом случае сетевое оборудование помогло компенсировать ограничения H800, а удалённый доступ к чипам и возможное перенаправление поставок указывают на другие способы получить передовые вычислительные ресурсы.
