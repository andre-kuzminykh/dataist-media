---
lang: ru
title: 'Google включилась в гонку моделей принятия решений: Gemini Decision 1 оценивает 1000 вопросов за один проход'
teaser: Google DeepMind представила Gemini Decisions API — интерфейс для закрытых вопросов с ответом «да» или «нет», выбором из вариантов и оценкой по шкале. Модель Gemini Decision 1 может за один проход обработать до 1000 независимых вопросов по тексту, изображениям, аудио, видео и PDF. Она сразу оценивает варианты и выдаёт вероятности с показателями уверенности за 150–250 миллисекунд. Google уже применяет API для динамического выбора моделей в Gemini Notebook, прототипирования дизайна в Stitch и проверок безопасности в Google Search.
published_at: '2026-11-11T21:08:55.426338+00:00'
listed_at: '2026-11-11T21:09:08.333983+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/google-joins-the-decision-model-wave-with-gemini-decision-1-scoring-1000-questions-in-a-single-pass/
has_cover: true
cover_ref: 7715672304151578889
translation: /news/google-enters-the-race-with-gemini-decision-1-for-fast-decisions-across-thousand/
related:
- /news/raskhody-kompanii-ssha-na-ii-v-oktiabre-dostigli-novogo-maksimuma-no-rost-zamedl/
- /news/nosimye-ustroistva-pomogut-otsenivat-serdechno-sosudistye-pochechnye-i-metabolic/
- /news/anthropic-ii-sokrashchaet-preimushchestvo-nvidia-v-cuda-perekhod-na-chipy-amd-za/
- /news/deepl-khochet-chtoby-sinkhronnyi-perevod-nakonets-peredaval-sarkazm-i-smeny-nast/
- /news/startap-khochet-borotsia-s-biologicheskim-oruzhiem-na-osnove-ii-s-pomoshchiu-ii/
- /news/stavka-openai-na-korporativnye-prodazhi-dovela-kvartalnuiu-vyruchku-do-10-mlrd-n/
- /news/novyi-ii-agent-databricks-govorit-gendirektoru-ali-godsi-vsiu-pravdu-bez-prikras/
- /news/kitaiskaia-lovushka-dlia-khuanga-srabotala-glava-nvidia-vse-ravno-v-nee-popalsia/
- /news/plurai-khochet-uluchshit-rabotu-ii-agentov-tem-zhe-podkhodom-kotoryi-pomog-vyves/
- /news/trustedrouter-zapustil-tri-novye-zashifrovannye-fiuzhn-modeli-obediniaiushchie-n/
- /news/amerikanskie-brokery-dannykh-prodaiut-kitaiskim-ii-laboratoriiam-sredy-dlia-obuc/
- /news/prilozheniia-sozdannye-s-pomoshchiu-grok-raskryli-dannye-patsientov-paroli-v-otk/
- /news/issledovanie-data-tsentry-dlia-ii-planiruiut-stroit-sobstvennye-elektrostantsii/
- /news/13-letniaia-shkolnitsa-sprosila-ii-o-samoubiistve-na-shkolnom-noutbuke-trevogu-n/
- /news/krizis-v-nvidia-zastavil-ekspertov-po-korporativnomu-upravleniiu-dostat-popkorn/
- /news/ii-sdelal-otsenku-studencheskikh-rabot-pochti-nevozmozhnoi-zaiavil-reguliator-vy/
- /news/openai-i-anthropic-zhdet-novyi-nadzor-v-niu-iorke-vstupil-v-silu-zakon-o-bezopas/
- /news/botpsy-lichnyi-pomoshchnik-na-ustroistve-s-agentnoi-iazykovoi-modeliu-menee-chem/
- /news/oura-pokupaet-startap-counsel-health-v-sfere-pervichnoi-pomoshchi-na-baze-ii-za/
- /news/ii-agent-meta-muse-poiavilsia-na-apple-watch-i-chasakh-s-android-wear-os/
---

## Как работает API

В отличие от обычной модели, которая формирует развёрнутый ответ, Gemini Decision 1 оценивает заданные варианты напрямую. Для каждого она возвращает вероятность и значение уверенности. Такой подход рассчитан на задачи с ограниченным набором ответов: например, выбор одного из нескольких вариантов или оценку по шкале.

```figure
src: fig_0.jpg
caption: "Gemini Decision 1 лидирует в наборе тестов в таких категориях, как маршрутизация агентов, рассуждение и мультимодальное понимание, а также демонстрирует наименьшую ошибку калибровки (Top-1 ECE)"
source: "Источник: [the-decoder.com](https://the-decoder.com/google-joins-the-decision-model-wave-with-gemini-decision-1-scoring-1000-questions-in-a-single-pass/)"
```

По данным Google, API стоит $0,10 за миллион входных токенов; плата за выходные токены не взимается. Компания утверждает, что это примерно в пять раз дешевле Gemini 3.5 Flash-Lite.

API уже доступен через Google AI Studio. Интеграции с OpenRouter, LangChain, Vercel и другими платформами появятся позднее.

## К рынку присоединилась Google

В последние недели похожие модели стали выпускать и другие компании. После стартапа Jev свои решения представили OpenAI, Cloudflare и Microsoft.

По оценке Dataist, Gemini Decision 1 выделяется обработкой до 1000 вопросов за один проход и скоростью ответа в 150–250 миллисекунд. При этом доступность через другие платформы пока только расширяется: Google говорит, что интеграции с OpenRouter, LangChain и Vercel ещё разворачиваются.
