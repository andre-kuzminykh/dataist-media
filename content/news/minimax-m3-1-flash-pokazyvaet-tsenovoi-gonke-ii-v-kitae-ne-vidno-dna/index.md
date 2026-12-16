---
lang: ru
title: 'MiniMax M3.1 Flash показывает: ценовой гонке ИИ в Китае не видно дна'
teaser: 'MiniMax выпустила M3.1 Flash — новую модель для рассуждений, которая набрала 42 балла в Artificial Analysis Intelligence Index: на 13 баллов больше предыдущей M3 и менее чем за половину прежней стоимости задачи. Она сравнялась с GLM-5.3-Flash, немного обошла Gemini 3.8 Flash с 41 баллом и уступила Deepseek V4.1 Flash 1017, набравшей 45 баллов. На сложных тестах M3.1 Flash показала лучшие результаты, чем GLM-5.3-Flash и Deepseek, а стоимость задачи составляет около $0,22. При этом модель склонна отвечать даже тогда, когда не уверена: по оценке Artificial Analysis, её доля галлюцинаций — 93%.'
published_at: '2026-10-19T19:16:31.351011+00:00'
listed_at: '2026-10-19T19:16:54.151474+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/minimax-m3-1-flash-shows-chinas-ai-price-race-has-no-floor-in-sight/
has_cover: true
cover_ref: 36609985923858944
translation: /news/minimax-m3-1-flash-prices-ai-tasks-at-about-0-22/
related:
- /news/mvf-preduprezhdaet-puzyr-ii-mozhet-obrushit-vsiu-mirovuiu-ekonomiku/
- /news/kling-ai-vypustila-versiiu-4-0-so-stereozvukom-mnogoiazychnoi-sinkhronizatsiei-g/
- /news/laplace-intelligence-proveriaet-robotov-i-bespilotnye-avtomobili-na-prochnost-do/
- /news/nvidia-vypustila-novye-otkrytye-modeli-dlia-korporativnykh-ii-agentov-i-pk/
- /news/anthropic-taino-lobbiruet-zakon-ii-model-mozhno-ostanovit-tolko-esli-ona-grozit/
- /news/liudi-s-pomoshchiu-ii-snova-prevrashchaiut-umnye-televizory-v-obychnye/
- /news/stranitsy-spravki-whatsapp-raskryli-skrytye-instruktsii-dlia-chat-bota-meta/
- /news/sensatsionnoe-esse-utverzhdaet-ii-ustroen-ne-tak-kak-my-dumaem/
- /news/prilozheniia-glp-1-reklamiruiut-rydaiushchie-zhenshchiny-sozdannye-ii/
- /news/v-avstralii-prizyvaiut-usilit-zashchitu-chastnoi-zhizni-rabotnikov-rabotodateli/
- /news/obychnyi-muzhchina-tak-uverenno-vret-ob-ii-chto-zaiavit-budto-znakom-s-nesushche/
- /news/rasprodazha-aktsii-ii-dobralas-i-do-tekh-chto-investory-schitali-nadezhnymi/
- /news/stripe-pokupki-cherez-ii-agentov-rastut-no-kompaniia-ne-raskryvaet-tsifry/
- /news/robot-kotorogo-ia-ne-ozhidal-sozdat/
- /news/peredel-rynka-ii-oblakov-uzhe-blizko-nvidia-riskuet-bolshe-vsekh/
- /news/issledovateli-ostavili-claude-na-virtualnom-ostrove-i-on-nachal-igrat/
- /news/otchet-podrostki-v-ssha-obkhodiat-roditelskii-kontrol-apple-i-google-i-skachivai/
- /news/muzykalnaia-organizatsiia-preduprezhdaet-ii-uzhe-obuchali-na-pesniakh-kaili-mino/
- /news/investitsii-v-obshchestvennoe-blago/
- /news/rezhisser-spustil-15-mln-na-chudovishchnyi-ii-film-no-govorit-chto-sekonomil-des/
---

В тесте «Humanity’s Last Exam» M3.1 Flash набрала 48% — больше, чем Deepseek и GLM. В бенчмарке CritPt, который проверяет рассуждения по физике на исследовательском уровне на 71 сложной задаче, результат составил 22%. Это выше, чем у GLM-5.3-Flash с 15% и Gemini 3.8 Flash с 18%, но ниже результата Deepseek — 24%. В тесте на точность фактов AA-Omniscience модель верно ответила на 56% вопросов. Это заметно больше, чем у GLM-5.3-Flash с 28% и Deepseek с 43%.

```figure
src: fig_0.jpg
caption: "MiniMax-M3.1-Flash набирает 42 балла против 29 у M3 в индексе интеллекта Artificial Analysis, при этом резко снижает стоимость задачи"
source: "Источник: [the-decoder.com](https://the-decoder.com/minimax-m3-1-flash-shows-chinas-ai-price-race-has-no-floor-in-sight/)"
```

M3.1 Flash использует значительно меньше выходных токенов, чем конкурирующие модели, поэтому стоимость одной задачи снижается примерно до $0,22. По заявлению MiniMax, новая модель работает втрое быстрее M3. Её слабое место — доля галлюцинаций в 93%: по данным Artificial Analysis, модель пытается ответить на каждый вопрос теста, даже если не уверена в ответе.

Модель принимает текст и изображения, а размер контекстного окна достигает одного миллиона токенов. API стоит $0,15 за миллион входных токенов и $0,60 за миллион выходных; для кэшированных входных токенов цена составляет $0,015. MiniMax планирует выпустить модель с открытыми весами 23 октября. API уже доступен на platform.minimax.io, а также компания предлагает настольное приложение MiniMax Code.

## Результаты Deepseek и MiniMax разошлись

В прямом сравнении с недавно выпущенной Deepseek V4.1 Flash 1017 ни одна модель не лидирует во всех тестах. Deepseek набрала 45 баллов в Intelligence Index против 42 у MiniMax и немного опередила её в CritPt: 24% против 22%.

В других тестах впереди MiniMax. В «Humanity’s Last Exam» она набрала 48%, тогда как Deepseek — 43%. В AA-Omniscience MiniMax правильно ответила на 56% вопросов против 43% у Deepseek. Кроме того, стоимость задачи у MiniMax немного ниже: $0,22 против $0,26. По данным бенчмарка, MiniMax потребовала около 189 млн выходных токенов, а Deepseek — 224 млн.

```figure
src: fig_1.jpg
caption: "На DeepSWE v1.1 MiniMax-M3.1-Flash набирает до 73,7% при стоимости менее 0,30 доллара за задачу"
source: "Источник: [the-decoder.com](https://the-decoder.com/minimax-m3-1-flash-shows-chinas-ai-price-race-has-no-floor-in-sight/)"
```

Обе модели получат версии с открытыми весами. Deepseek уже доступна на Hugging Face, а релиз MiniMax запланирован на 23 октября.
