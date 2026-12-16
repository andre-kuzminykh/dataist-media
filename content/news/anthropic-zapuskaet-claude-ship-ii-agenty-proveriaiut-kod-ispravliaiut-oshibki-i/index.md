---
lang: ru
title: Anthropic запускает Claude Ship — ИИ-агенты проверяют код, исправляют ошибки и утверждают изменения
teaser: Anthropic представила Claude Ship — набор ИИ-агентов, который помогает проверять изменения в коде, исправлять проблемы и автоматически утверждать рутинные правки по правилам команды разработки. Сервис запускается в бета-версии для планов Claude Team и Enterprise и работает с репозиториями на GitHub. В набор входят уже доступный Code Review и два новых бета-агента — PR Steward и Claude Approvals. Команды могут поручить ИИ часть проверок и решений о слиянии изменений, сохранив за собой контроль над настройками и случаями, которые нужно передать человеку.
published_at: '2026-11-23T22:22:36.962116+00:00'
listed_at: '2026-11-23T22:22:50.220876+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/11/23/anthropic-launches-claude-ship-letting-ai-agents-review-fix-and-approve-code-changes/
has_cover: true
cover_ref: 2378399510972957057
translation: /news/anthropic-launches-claude-ship-to-review-fix-and-approve-code/
related:
- /news/ne-daite-ii-aktsiiam-obvalitsia-i-ostavit-vas-s-indeikoi-na-den-blagodareniia/
- /news/fable-5-2-oboshlas-vtroe-dorozhe-opus-5-5-radi-odnogo-dopolnitelnogo-ispravlenii/
- /news/appetity-anthropic-k-vychislitelnym-moshchnostiam-podtalkivaiut-xai-sdavat-ikh-v/
- /news/zashchitniki-detei-prizvali-amazon-i-ebay-ne-prodavat-ii-igrushki-poka-ikh-bezop/
- /news/dario-amodei-dopuskal-chto-sverkhzatiagivaiushchie-videoigry-pomogut-sderzhat-re/
- /news/politika-vokrug-data-tsentrov-v-shvetsii-slozhnee-chem-kazhetsia-na-pervyi-vzgli/
- /news/legendarnyi-filosof-ne-verit-dovodam-anthropic-o-soznanii-ii/
- /news/ii-arendodatelia-soglasilsia-dat-zhenshchine-otsrochku-po-arende-no-sam-arendoda/
- /news/google-research-usilila-ostatochnye-sviazi-v-transformerakh/
- /news/energosistema-ssha-stolknulas-s-ugrozoi-ii-u-ministerstva-energetiki-est-plan/
- /news/sierra-udvoila-otsenku-do-30-mlrd-za-polgoda-na-fone-buma-ii-v-klientskom-servis/
- /news/kak-ii-meniaet-investitsii-ot-analiza-rynkov-do-upravleniia-riskami/
- /news/z-ai-vsled-za-openai-osvaivaet-arkhitekturu-loop-transformer-novaia-flagmanskaia/
- /news/dzhensen-khuang-vernulsia-na-post-gendirektora-nvidia/
- /news/kitaiskie-voennye-opasaiutsia-chto-ii-pomozhet-ssha-obnaruzhit-i-unichtozhit-ikh/
- /news/ochki-izvrashchentsa-oboshli-nudify-i-ai-dr-i-stali-slovom-goda-po-versii-slovar/
- /news/nvidia-teper-obespechivaet-rabotu-neirointerfeisov/
- /news/aleksander-van-iz-meta-preduprezhdaet-industriia-ii-ne-gotova-k-tomu-chto-posled/
- /news/gpt-6-2-astra-dokazala-teoremu-kotoruiu-ne-smogla-reshit-ni-odna-drugaia-ii-mode/
- /news/shtaty-podali-v-sud-na-spacex-iz-za-dipfeikov-grok/
---

## От проверки к утверждению

Claude Ship продолжает работу Anthropic над инструментами для программирования: теперь компания предлагает не только помощь в написании кода, но и автоматизацию этапов после создания запроса на слияние — PR. Системы для программирования уже умели проверять код, а нововведение Claude Ship — агент, который может утверждать изменения по правилам, заданным командой.

Инструменты для программирования всё чаще создают большие объёмы кода, и его проверка и утверждение могут замедлять выпуск изменений. Anthropic предлагает передать часть этой работы ИИ-агентам. Компания поясняет, что многим командам привычно, когда каждое изменение утверждает человек, но при активном использовании агентов такой процесс сложнее поддерживать. В самой команде Claude, по словам Anthropic, Claude пишет большую часть кода, и компания хотела ускорить работу после создания PR.

```figure
src: fig_0.jpg
source: "Источник: [techcrunch.com](https://techcrunch.com/2026/11/23/anthropic-launches-claude-ship-letting-ai-agents-review-fix-and-approve-code-changes/)"
```

Claude Ship выходит в бета-версии: ранние пользователи могут поручить ему проверку PR, а затем определить, какие изменения готовы к слиянию.

## Три инструмента в наборе

В Claude Ship входят Code Review и два новых агента:

```cards
- **Code Review** — инструмент для проверки кода, уже доступный всем пользователям.
- **PR Steward** — устраняет проблемы, включая сбои проверок CI, конфликты слияния и замечания Code Review. После каждого отправленного изменения агент сообщает, что исправил и как при необходимости отменить его правки.
- **Claude Approvals** — применяет правила утверждения, которые команда записывает в файл репозитория. Правила можно сформулировать на естественном языке; они могут учитывать результаты Code Review и классификаторы самой компании.
```

Code Review доступен всем пользователям, а PR Steward и Claude Approvals пока находятся в бета-версии.

## Контроль остаётся у команды

Поскольку продукт ещё тестируется, Anthropic советует сначала включить утверждение в режиме наблюдения — так команда сможет оценивать работу системы, не передавая ей полномочия сразу. Для осторожного запуска можно ограничить использование одним репозиторием и установить месячный лимит расходов.

Команды также выбирают, где запускается Claude Ship, какой режим проверки использовать — Quick, Standard или Deep — и какие изменения отправлять человеку на решение. Сервис доступен для репозиториев на GitHub в планах Claude Team и Enterprise.

По оценке Dataist, Claude Ship переносит часть решений о готовности кода с человека на правила, заданные командой. Поэтому режим наблюдения, ограничение числа репозиториев и передача спорных изменений человеку — важные меры контроля, пока PR Steward и Claude Approvals остаются в бета-версии.
