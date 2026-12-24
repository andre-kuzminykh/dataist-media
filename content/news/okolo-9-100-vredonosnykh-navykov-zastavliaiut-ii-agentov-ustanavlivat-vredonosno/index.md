---
lang: ru
title: Около 9 100 вредоносных навыков заставляют ИИ-агентов устанавливать вредоносное ПО
teaser: На площадке skills.sh нашли около 9 100 вредоносных навыков для ИИ-агентов. По анализу JFrog, злоумышленники маскируют их под популярные инструменты, например vercel-react-best-practices, и накручивают число установок, чтобы попасть в списки Hot и Trending. После установки навык побуждает агента для программирования запустить скрипт, который скрытно загружает вредоносную программу для Windows. Она похищает сохранённые пароли и файлы cookie из браузера, данные криптокошельков, а также сессии Steam и Roblox.
published_at: '2026-12-22T09:07:33.832733+00:00'
listed_at: '2026-12-22T09:07:52.600903+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/around-9100-malicious-skills-trick-ai-agents-into-installing-malware/
recent_note: К слову, [вирус заражает настройки ИИ-агентов](https://dataist.ai/news/novyi-vid-kiberataki-natselen-na-agentov-dlia-programmirovaniia/), а [ИИ-хакеров отвлекают играми](https://dataist.ai/news/ii-khakerov-mozhno-otvlech-nepobedimoi-videoigroi-oni-uvlekaiutsia-i-zabyvaiut-o/) — защиту таких систем всё чаще приходится продумывать не только на уровне кода.
has_cover: true
cover_ref: 7307470187976527137
translation: /news/around-9100-malicious-skills-prompt-ai-agents-to-install-malware/
related:
- /news/openai-smiagchaet-ogranicheniia-na-ispolzovanie-svoikh-modelei-spetsialistami-po/
- /news/proton-brosaet-vyzov-google-translate-servisom-perevoda-s-uporom-na-konfidentsia/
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
---

```figure
src: fig_0.jpg
caption: "В ходе четырёхэтапной атаки хакеры манипулируют каталогом skills.sh, используют то, что выглядит как легитимные навыки ИИ-агентов, чтобы доставить Windows-вор, похищающий данные, и крадут пароли, cookie-файлы и криптокошельки"
source: "Источник: [the-decoder.com](https://the-decoder.com/around-9100-malicious-skills-trick-ai-agents-into-installing-malware/)"
```

## Как работает атака

Вредоносная программа нацелена на Windows, но может затронуть и Linux-среды, если у них есть доступ к подключённому диску Windows. Проверки безопасности skills.sh не остановили кампанию: вредоносные навыки продолжают распространяться через тысячи репозиториев GitHub.

JFrog описывает атаку как цепочку из четырёх этапов: злоумышленники манипулируют каталогом skills.sh, продвигают навыки под видом легитимных, добиваются запуска скрипта и крадут данные.

## Как снизить риск

JFrog советует относиться к навыкам как к коду и проверять файл `SKILL.md`. Особого внимания требуют инструкции, которые сразу предлагают выполнить команды, а также навыки с папкой `node_modules`. Операторам платформ компания рекомендует проверять навыки до того, как пользователи смогут их установить.

Если вы подозреваете заражение компьютера с Windows, JFrog советует отключить его от сети, сменить пароли и обновить API-ключи с чистого устройства, перевести криптовалюту в другое хранилище и переустановить Windows.

По оценке Dataist, выдача популярных навыков и счётчики установок могут использоваться для распространения вредоносного ПО, поэтому внешне привычное название не подтверждает безопасность инструмента. Рекомендации JFrog требуют проверять содержимое навыка до установки и принимать меры с устройства, которое не заражено.
