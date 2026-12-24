---
lang: ru
title: 'Разработчик OpenAI Codex: рои ИИ-агентов — огромная трата токенов без прироста качества'
teaser: 'Разработчик OpenAI Эрик Прованшер раскритиковал использование больших роёв ИИ-агентов в рабочих процессах. По его словам, больше двух параллельных подагентов почти всегда расходуют дополнительные токены, но не повышают качество результата: агенты не доверяют друг другу и начинают перепроверять работу всех участников. В одном из проектов на переработку единственного файла Python потратили $20 000 — задачу выполняли 1,393 агента Fable. Прованшер считает, что один агент Astra справился бы за небольшую долю этой суммы.'
published_at: '2026-09-17T11:07:53.879401+00:00'
listed_at: '2026-09-17T11:08:07.428786+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/ai-agent-swarms-are-a-massive-waste-of-tokens-with-zero-quality-gain-says-openai-codex-developer/
has_cover: true
cover_ref: 7587954690429832553
translation: /news/openai-codex-developer-calls-agent-swarms-a-coordination-tax/
robots: max-image-preview:large
related:
- /news/gpt-6-astra-ot-openai-rasshifrovala-natsistskoe-radiosoobshchenie-za-10-chasov-s/
- /news/krupnye-ii-kompanii-khotiat-kontrolirovat-put-k-trudoustroistvu-universitetam-ne/
- /news/el-gor-realnyi-risk-ii-ne-data-tsentry/
- /news/openai-raskryla-sluchai-trevozhnogo-povedeniia-ii-i-obeshchala-novyi-plan-raskry/
- /news/islandskaia-treble-privlekla-18-mln-na-razvitie-platformy-simuliatsii-golosa/
- /news/neuzheli-ii-deistvitelno-mozhet-unichtozhit-chelovechestvo-shest-ekspertov-razbi/
- /news/snap-vnov-pytaetsia-opravdat-svoi-umnye-ochki-za-2200/
- /news/ii-modeli-obshchaiutsia-na-siurrealisticheskom-dialekte-smeshivaia-poeziiu-i-tek/
- /news/poka-politiki-dogoniaiut-tekhnobossy-skhodiatsia-nam-mozhet-ostatsia-lish-desiat/
- /news/openai-sozdala-novyi-freimvork-dlia-raskrytiia-nezhelatelnogo-povedeniia-ii/
- /news/ii-startap-byvshego-glavy-infosys-privlek-eshche-53-mln/
- /news/vashington-poka-ne-budet-regulirovat-ii/
- /news/apple-po-soobshcheniiam-razrabatyvaet-korporativnyi-ii-server-na-sobstvennykh-ch/
- /news/retsenziia-no-big-deal-neuzheli-ii-pogubit-chelovechestvo-sitkomom-do-smerti-ot/
- /news/anthropic-obediniaet-claude-chat-cowork-i-drugie-servisy-v-odnom-produkte/
- /news/ochki-tsukerberga-dlia-izvrashchentsev-zakleimili-meta-po-soobshcheniiam-gotovit/
- /news/laboratorii-ii-khotiat-vnutrennikh-auditorov-no-snachala-im-stoit-zaperet-vkhodn/
- /news/ia-obuchil-mozg-mukhi-pridumyvat-idei-dlia-statei-wired/
- /news/fon-der-liaien-ii-agenty-vyrvavshiesia-iz-sredy-lish-predvestie-griadushchego/
- /news/88-chasovoe-matematicheskoe-dokazatelstvo-openai-kuda-ukhodit-ekonomiia-biznesa/
---

## «Налог на координацию»

Прованшер изложил эту позицию в публикациях на X. Он называет дополнительные расходы на согласование действий «налогом на координацию». Чем больше параллельных потоков запускается, тем сложнее поддерживать их работу без сбоев и лишних затрат на проверку результатов.

ИИ-агенты не доверяют выводам друг друга, поэтому начинают повторно проверять выполненные задачи. В итоге параллельная схема может сэкономить время, но расход токенов превращает её в ловушку.

## Как сократить лишнюю работу

В качестве решения Прованшер предлагает передавать задачи в отдельные потоки, которые уведомляют главного агента только после завершения работы. Постоянно запрашивать у них статус не нужно.

Дополнительные затраты возникают и по другим причинам:

```cards
- системные промты многократно выполняются в разных подагентах;
- подагентам часто не хватает контекста для работы;
- из-за этого они повторяют уже сделанные действия.
```

Прованшер признаёт, что OpenAI ещё предстоит выпустить более эффективные решения для этой проблемы.
