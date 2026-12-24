---
lang: ru
title: Proton бросает вызов Google Translate сервисом перевода с упором на конфиденциальность
teaser: 'Швейцарская компания Proton выпустила Proton Translate — онлайн-переводчик, который, по заявлению компании, поддерживает 75 языков и защищает данные пользователей. Сервис переводит текст, изображения и документы, включая PDF, файлы Word и PowerPoint, TXT и Markdown. Можно выбрать быстрый режим или более медленный, но точный режим «Внимательный», а также стиль перевода: буквальный, неформальный или нейтральный. Переводчик доступен в браузере; без регистрации можно переводить до 2000 символов за раз.'
published_at: '2026-12-22T01:09:02.232410+00:00'
listed_at: '2026-12-22T01:09:13.677071+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/12/21/proton-takes-on-google-translate-with-a-privacy-focused-translation-service/
has_cover: true
cover_ref: 4145987535358004754
translation: /news/proton-challenges-google-translate-with-a-privacy-focused-service/
related:
- /news/ii-mozhet-probit-dyru-v-britanskikh-gosfinansakh-na-ps110-mlrd-k-2036-godu-issle/
- /news/openai-predstavila-gpt-ada-eksperimentalnuiu-ii-model-uskoriaiushchuiu-razrabotk/
- /news/anthropic-proverila-mozhno-li-ogranichit-samouluchshenie-ii/
- /news/data-tsentr-za-45-mlrd-chastichno-obrushilsia-iz-za-silnogo-vetra/
- /news/palata-predstavitelei-ssha-edinoglasno-priniala-zakon-ob-eksportnom-kontrole-dav/
- /news/niu-iork-obiazal-razrabotchikov-ii-raskryvat-na-kakikh-dannykh-obuchaiut-modeli/
- /news/v-indii-astrologicheskie-prilozheniia-obognali-servisy-znakomstv-vo-mnogom-blago/
- /news/reflection-ai-otkryla-odobrennym-kompaniiam-dostup-k-beam-2-0-base-oni-smogut-so/
- /news/storonnik-ii-s-pomoshchiu-ii-skopiroval-igru-na-kotoruiu-indi-razrabotchik-potra/
- /news/anthropic-vypustila-claude-opus-5-6-i-sonnet-5-6-po-prezhnim-tsenam-api-predstav/
- /news/pochemu-biologi-predchuvstvuiut-perelomnyi-moment-iz-za-ii/
- /news/openai-i-anthropic-po-soobshcheniiam-predlagaiut-deviatiznachnye-summy-za-ekskli/
- /news/anthropic-rasskazala-o-svoem-podkhode-k-vyravnivaniiu-claude/
- /news/mnenie-the-guardian-o-skrytykh-mysliakh-ii-mashiny-znaiut-o-nas-bolshe-chem-my-o/
- /news/gpt-ada-ot-openai-reshila-zadachu-nad-kotoroi-ekspert-bezuspeshno-bilsia-godami/
- /news/eshche-odin-sotrudnik-google-ushel-iz-za-slishkom-bystrogo-razvitiia-peredovykh/
- /news/issledovanie-ii-chatboty-blokiruiut-nezavisimuiu-proverku-riskov-dlia-psikhiches/
- /news/anthropic-obnovila-konstitutsiiu-claude/
- /news/earendil-vypustila-pi-roam-otkrytuiu-operatsionnuiu-sistemu-dlia-ii-agentov/
- /news/kak-raspoznat-moshennichestvo-s-ii-poka-ego-vse-trudnee-vyiavliat/
---

## Как устроена защита данных

Proton Translate работает на базе Lumo — ИИ-ассистента Proton. Перед отправкой в интернет браузер шифрует текст или файл. Сервер Proton расшифровывает данные для перевода, а затем снова шифрует результат и отправляет его обратно в браузер, где тот открывается.

При переводе документов браузер также восстанавливает исходное форматирование. По словам Proton, для этого используется временная память, а содержимое не сохраняется на накопитель устройства. Компания утверждает, что не хранит серверные журналы запросов и не использует пользовательские данные для обучения моделей ИИ. Google Translate, для сравнения, подпадает под общую политику конфиденциальности Google, которая допускает использование пользовательских данных для обучения ИИ.

Proton считает, что такой подход может сделать пользователей спокойнее при переводе личных документов — например, медицинских карт, деловых контрактов и финансовых записей. Компания разработала сервис для собственных нужд: её дочерние предприятия работают примерно в десятке стран, и им нужны переводчики, но Proton не хотела загружать конфиденциальные документы в обычные сервисы.

```figure
src: fig_0.jpg
source: "Источник: [techcrunch.com](https://techcrunch.com/2026/12/21/proton-takes-on-google-translate-with-a-privacy-focused-translation-service/)"
```

## Доступ и ограничения

Сервис работает в интернете. Без учётной записи можно переводить до 2000 символов за раз, зарегистрированным пользователям доступен лимит в 5000 символов, а подписчики любого платного плана Proton могут переводить до 10 000 символов. Компания также предлагает Proton Translate API, чтобы разработчики могли добавить переводчик в свои сайты и приложения.

Если интерес к сервису окажется достаточным, Proton рассмотрит выпуск отдельных мобильных приложений.

По оценке Dataist, Proton Translate предлагает альтернативу Google Translate для работы с документами, которые пользователи не хотят передавать сторонним сервисам. Но заявления о защите данных и обработке файлов исходят от самой Proton; компания пока лишь допускает, что при достаточном интересе выпустит мобильные приложения.
