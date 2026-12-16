---
lang: ru
title: 'Perplexity: связка сильной и дешёвой ИИ-моделей справляется с агентскими задачами лучше автоматических маршрутизаторов'
teaser: Perplexity сравнила два автоматических маршрутизатора моделей с парой, в которой более сильная модель поручает часть работы дешёвой. В тесте на 158 задачах Gemini 4 Neon в связке с Deepseek V4.1-Flash набрала 53,1% при стоимости $3,32 за задачу. OpenRouter Auto Router и Jev Router от TypeSafe показали результаты ниже и обошлись дороже. Gemini 4 Neon в одиночку набрала почти столько же, но стоила почти вдвое больше, чем пара.
published_at: '2026-12-15T16:09:24.504688+00:00'
listed_at: '2026-12-15T16:09:39.637542+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/perplexity-says-pairing-a-strong-ai-with-a-cheap-one-beats-automatic-model-routers-on-agent-tasks/
recent_note: Любопытно, что в тесте [Gemini 4 Neon возглавила рейтинг отладки](https://dataist.ai/news/venturebeat-proverila-9-peredovykh-ii-modelei-na-realnykh-zadachakh-otladki-gemi/), а здесь её проверяют уже в связке с дешёвой моделью. Похоже, решает не число агентов, а то, кому поручают сложную работу.
has_cover: true
cover_ref: 1373231416958127635
translation: /news/perplexity-finds-model-pairing-beats-automatic-routing-on-cost/
related:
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
- /news/apple-dobavila-chatgpt-gemini-i-claude-v-homeview-teper-siri-ne-odinoka/
---

```figure
src: fig_0.jpg
caption: "В задачах с терминалом эта пара показала результаты на уровне Gemini в одиночку при меньших затратах на TerminalBench 4.1, но при больших затратах на TerminalBench Science 0.1. |"
source: "Источник: [the-decoder.com](https://the-decoder.com/perplexity-says-pairing-a-strong-ai-with-a-cheap-one-beats-automatic-model-routers-on-agent-tasks/)"
```

В тесте на терминальные задачи связка показала такой же результат, как Gemini 4 Neon в одиночку, на TerminalBench 4.1, но стоила дешевле. На TerminalBench Science 0.1 пара оказалась дороже. На собственном исследовательском бенчмарке Perplexity WANDR связка также позволила сэкономить: почти вся экономия по сравнению с одиночной Gemini пришлась именно на него.

**Результаты теста:**

```cards
- **Gemini 4 Neon и Deepseek V4.1-Flash** — 53,1% при $3,32 за задачу.
- **OpenRouter Auto Router** с теми же моделями — 41,4% при $7,06.
- **Jev Router от TypeSafe** — 40,9% при $6,94.
- **Gemini 4 Neon в одиночку** — 53% при $6,32.
```

Каждая связка и каждый маршрутизатор прошли тест только один раз. Perplexity считает, что ведущую роль должна занимать более сильная модель: когда роли поменяли местами, результат упал до 33,5%.

## Споры о пользе нескольких агентов

Данные Perplexity появились на фоне разногласий о том, насколько полезны команды ИИ-агентов. Недавно Vals AI обнаружила измеримое преимущество таких команд лишь в одном из четырёх сравнений. Anthropic, напротив, советует компаниям использовать одного основного агента вместо нескольких вспомогательных.

При этом Perplexity сама продаёт продукт для маршрутизации моделей: с ноября компания предлагает Orchestrator — API для подключения моделей разных поставщиков.

По оценке Dataist, результаты Perplexity показывают преимущество конкретной связки в её тестах, но не доказывают, что такой подход всегда дешевле: на TerminalBench Science 0.1 пара стоила дороже одиночной Gemini. Кроме того, каждый вариант проверили лишь один раз, поэтому устойчивость результатов по этим данным оценить нельзя.
