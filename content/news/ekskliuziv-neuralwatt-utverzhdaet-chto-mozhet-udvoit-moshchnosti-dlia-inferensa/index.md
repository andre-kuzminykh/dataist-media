---
lang: ru
title: 'Эксклюзив: Neuralwatt утверждает, что может удвоить мощности для инференса без новых электростанций — вот как'
teaser: Стартап Neuralwatt разработал ПО, которое, по его оценке, может удвоить доступные мощности для инференса — обработки запросов обученной моделью — без увеличения энергопотребления дата-центров. Система Optimize меняет энергопотребление графических процессоров каждые 100 миллисекунд, учитывая неравномерный поток запросов и допустимое время ответа. В испытании с Mercury Computing и крупной энергетической компанией США серверы использовали на 23,3% меньше энергии без замедления обслуживания. На разработку ПО Neuralwatt привлекла $7 млн посевных инвестиций.
published_at: '2026-12-15T16:14:01.899616+00:00'
listed_at: '2026-12-15T16:14:15.454144+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/12/15/neuralwatt-says-it-can-double-inference-capacity-without-new-power-plants-heres-how/
recent_note: К слову, AWS [представила систему Trainium3SR](https://dataist.ai/news/amazon-razrabatyvaet-sobstvennye-bolee-bystrye-ii-chipy-no-vse-ravno-planiruet-d/), чтобы ускорить генерацию ответов ИИ. Похоже, за вычислительную эффективность теперь борются и железо, и софт.
has_cover: true
cover_ref: 2549991643379949664
translation: /news/neuralwatt-says-it-can-double-ai-computing-without-new-power-plants/
related:
- /news/perplexity-sviazka-silnoi-i-deshevoi-ii-modelei-spravliaetsia-s-agentskimi-zadac/
- /news/sem-altman-openai-vypustila-prilozhenie-sopostavimoe-s-iphone-ot-apple/
- /news/nvidia-po-soobshcheniiam-priostanavlivaet-postavki-ii-chipov-v-kitai/
- /news/tolstye-zavodskie-instruktsii-vechno-ustarevali-teper-ii-sledit-za-rabochimi-che/
- /news/dva-legendarnykh-uchenykh-v-oblasti-ii-so-stseny-raznosiat-sema-altmana-i-dario/
- /news/claude-enterprise-sam-vybiraet-mezhdu-haiku-sonnet-i-opus-s-pomoshchiu-avtomatic/
- /news/britanskii-reguliator-obiazal-whatsapp-otkryt-dostup-drugim-ii-agentam-posle-blo/
- /news/novye-vidzhety-claude-namekaiut-na-budushchee-gde-vy-sami-zadaete-komandy-os-svo/
- /news/novaia-ii-model-google-pozvolila-sniat-odezhdu-s-selfi-vplot-do-spushchennykh-tr/
- /news/ii-nauchil-robotov-dumat-teper-im-nuzhno-nauchitsia-dvigatsia/
- /news/bernem-planiruet-vnedrit-ii-vo-vse-gosuslugi-i-otrasli-ekonomiki-velikobritanii/
- /news/oracle-ne-obrashchaet-vnimaniia-na-skeptikov-i-zaiavliaet-chto-polnostiu-profina/
- /news/reklama-v-generativnom-poiske-prineset-229-mlrd-v-2027-godu/
- /news/kara-privlekla-82-mln-chtoby-okhlazhdat-chipy-dlia-ii-iskusstvennymi-almazami/
- /news/veteran-google-uvolilsia-v-znak-protesta-i-opublikoval-priamoe-pismo-obiasnivshe/
- /news/apple-v-poslednem-obnovlenii-po-ne-budet-siri-recap-i-live-rewind/
- /news/seed3d-3-0-ot-bytedance-sozdaet-3d-obekty-s-geometriei-4k-i-teksturami-8k/
- /news/perplexity-privlekla-finansirovanie-pri-otsenke-v-35-mlrd-pri-uchastii-nvidia/
- /news/kak-analiz-dnk-i-ii-mogut-pomoch-raskryt-ubiistvo-dzhonbenet-remsi/
- /news/krestnyi-otets-ii-preduprezhdaet-gotovtes-k-krakhu-bankov/
---

## Как ПО управляет энергопотреблением

Последние два года Neuralwatt разрабатывает инструменты, помогающие дата-центрам эффективнее использовать имеющееся оборудование для инференса. Так называют работу обученной модели, когда она отвечает на запрос — например, на вопрос пользователя чат-бота. Компания стремится сократить энергозатраты, не ухудшая заметно впечатления пользователей.

По оценке Neuralwatt, если установить её ПО во всех дата-центрах, выполняющих инференс, их вычислительные мощности можно будет удвоить без увеличения потребления электричества. Сооснователь и генеральный директор компании Чад Гибсон считает, что весь цикл инференса ещё можно оптимизировать.

Основатель и технический директор Neuralwatt Скотт Чемберлен объясняет подход особенностями работы микросхем: многие из них эффективнее, когда задействована лишь часть их мощности, чем при работе на пределе. При этом производительность компьютера и расход энергии не растут и не снижаются в одинаковой пропорции.

Neuralwatt использует эту особенность, чтобы графические процессоры, выполняющие значительную часть вычислений ИИ, расходовали энергию эффективнее. Поток запросов меняется, а пользователям не всегда нужен мгновенный ответ. Поэтому система может замедлить графический процессор, снизить энергопотребление и при этом удержать время ответа в заданных пределах.

## Испытание и новые продукты

Основной продукт компании, Optimize, включает специальные регуляторы энергопотребления. Они каждые 100 миллисекунд меняют, сколько электричества графические процессоры используют во время работы. По словам Чемберлена, система управляет балансом между производительностью оборудования и расходом энергии.

В недавнем испытании Neuralwatt работала с Mercury Computing и крупной энергетической компанией США. По данным стартапа, группа серверов использовала на 23,3% меньше энергии, при этом скорость обслуживания не снизилась.

Кроме Optimize, Neuralwatt разрабатывает ещё два продукта:

```cards
- **Deploy** помогает внедрить Optimize в уже работающих дата-центрах.
- **Cloud** будет направлять запросы ИИ в дата-центры, способные обрабатывать их с наибольшей эффективностью.
```

Стартап хочет сделать инструменты, которыми пользуются крупнейшие облачные компании, доступнее для других операторов дата-центров. Чемберлен отметил, что Meta и Microsoft публично рассказывали о применении собственных похожих решений, и предположил, что со временем подобные инструменты появятся у всех.

## Инвестиции и потребность в энергии

Для расширения внедрения своих продуктов Neuralwatt привлекла $7 млн посевных инвестиций. Раунд возглавила Blue Bear Capital; также участвовали Powerhouse Ventures, Remarkable Ventures Climate, Translink Capital и Banyan Ventures.

Гибсон и Чемберлен познакомились в Microsoft. Там Чемберлен разработал одни из первых методов измерения влияния вычислений и дата-центров на окружающую среду.

Дефицит электроэнергии стал одним из препятствий для расширения вычислительных мощностей ИИ. Некоторые аналитики предупреждают, что нехватка энергии вскоре может стать критической. Крупнейшие облачные компании — Amazon, Microsoft и Google — и другие разработчики дата-центров ищут доступ к новым источникам электричества. Среди них — загрязняющие воздух газовые турбины и старые реактивные двигатели, переоборудованные для выработки энергии. Использование таких двигателей привело к громким судебным разбирательствам.

По оценке Dataist, Neuralwatt предлагает сокращать энергозатраты за счёт более гибкого управления уже установленными графическими процессорами. Однако заявленное удвоение вычислительных мощностей — оценка компании, а опубликованный результат испытания относится к снижению энергопотребления на 23,3% без замедления обслуживания.
