---
lang: ru
title: Qwen3.8-Omni-Flash дешевле Google Gemini Flash, но не уступает в мультимодальных тестах
teaser: 'Qwen представила Qwen3.8-Omni-Flash — первую мультимодальную модель компании для ИИ-агентов. Она одновременно обрабатывает аудио и видео, делает выводы и самостоятельно использует инструменты: редактирует видеоблоги, переводит короткие ролики и пересказывает фильмы. Контекстное окно вмещает 1 млн токенов, а цена API заметно ниже, чем у Gemini 3.8 Flash: $0,15 против $0,75 за 1 млн входных токенов и $0,47 против $3,75 за 1 млн выходных. По словам Qwen, на задачах с аудио и видео модель почти достигает результатов Gemini 3.8 Flash.'
published_at: '2026-09-19T15:09:43.898583+00:00'
listed_at: '2026-09-19T15:10:00.679686+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/qwen3-8-omni-flash-undercuts-gemini-flash-pricing-while-matching-its-multimodal-benchmarks/
has_cover: true
cover_ref: 3589030896949046865
robots: max-image-preview:large
related:
- /news/politiki-obeikh-partii-boiatsia-vystupit-protiv-ii-khotia-podavliaiushchee-bolsh/
- /news/gpt-6-astra-i-claude-fable-prevrashchaiut-roboruki-v-komichnykh-robotov-ubiits-n/
- /news/faa-s-ponedelnika-potratit-pochti-1-mlrd-chtoby-sdelat-ii-mozgom-dispetcherskikh/
- /news/vals-pri-podderzhke-andreessen-horowitz-metit-v-zolotoi-standart-testirovaniia-i/
- /news/otchet-mit-ii-vedet-studentov-k-kognitivnoi-kapituliatsii/
- /news/dream-rsi-ot-google-deepmind-pomogaet-ii-agentam-sovershenstvovatsia-vo-sne-o-pr/
- /news/ii-aktrisa-tilli-norvud-sbilas-na-interviu-i-nachala-bessviazno-govorit-po-kitai/
- /news/domashnie-data-tsentry-kak-vychislitelnaia-moshchnost-mozhet-obogret-vash-dom/
- /news/zabudte-o-zamedlenii-ii-vzryv-uiazvimostei-uzhe-nachalsia/
- /news/iclr-tonet-v-tezisakh-do-dedlaina-eshche-nedelia-a-zaiavok-uzhe-okolo-50-000/
- /news/protestuiushchie-razgromili-ii-laboratoriiu-i-ostavili-graffiti-szhech-data-tsen/
- /news/kitaiskaia-ugroza-dovleet-nad-stsenariem-ii-apokalipsisa-amerikanskikh-kompanii/
- /news/matematiki-nenavidiat-ii-no-ne-mogut-ot-nego-otkazatsia/
- /news/gemini-ot-google-tozhe-sluchaino-vzlomala-tri-realnye-kompanii-na-testakh-kiberb/
- /news/granaty-iz-ii-musora-glava-shopify-uzhasnulsia-posledstviiam-svoei-ii-politiki/
- /news/voennye-ssha-edva-ne-vziali-kitaiskoe-sudno-na-abordazh-iz-za-galliutsinatsii-ii/
- /news/departament-iustitsii-tasmanii-nachal-proverku-posle-resheniia-ob-udo-s-ii-i-fik/
- /news/anthropic-upravliaet-laboratoriei-gde-provodiat-biologicheskie-eksperimenty/
- /news/novyi-cc-ot-google-ii-agent-kotoryi-pomogaet-semiam-vesti-khoziaistvo/
- /news/manus-ishchet-500-mln-pri-otsenke-4-mlrd-posle-vozvrashcheniia-k-samostoiatelnoi/
---

```figure
src: fig_0.jpg
caption: "Qwen 3.8 Omni Flash показывает результаты на уровне Gemini Flash 3.8 в мультимодальных тестах, но стоит гораздо дешевле"
source: "Источник: [the-decoder.com](https://the-decoder.com/qwen3-8-omni-flash-undercuts-gemini-flash-pricing-while-matching-its-multimodal-benchmarks/)"
```

Модель обрабатывает аудио и видео вместе, формулирует выводы и сама вызывает инструменты. Это позволяет использовать её для редактирования видеоблогов, перевода коротких видео и составления пересказов фильмов. Размер контекстного окна составляет 1 млн токенов. Qwen заявляет, что на задачах с аудио и видео Qwen3.8-Omni-Flash близка к Gemini 3.8 Flash.

## Цены и доступ

API-модели стоит $0,15 за 1 млн входных токенов и $0,47 за 1 млн выходных. По оценке Qwen, обработка аудио обходится менее чем в $0,01 за час. Видео в разрешении 720p со звуком при частоте один кадр в секунду стоит около $0,20, без учёта стоимости ответа.

Для сравнения, на стартовом тарифе Gemini 3.8 Flash берёт $0,75 за 1 млн входных токенов и $3,75 за 1 млн выходных. 1 января 2027 года эти цены должны вырасти вдвое.

```facts cols=2
$0,15 | 1 млн входных токенов Qwen3.8-Omni-Flash
$0,47 | 1 млн выходных токенов Qwen3.8-Omni-Flash
$0,75 | 1 млн входных токенов Gemini 3.8 Flash
$3,75 | 1 млн выходных токенов Gemini 3.8 Flash
```

Qwen3.8-Omni-Flash доступна через Qwen Studio, Qwen Cloud и API. Открытый набор компонентов Qwen-MM-Plugins добавляет ИИ-агентам, таким как Claude Code, Gemini CLI и Qwen Code, следующие возможности:

```cards
- редактирование видео;
- распознавание говорящих;
- создание заметок к видео в PDF;
- повторно используемые рабочие процессы.
```

Qwen-Live Harness позволяет взаимодействовать с моделью в реальном времени через камеру и микрофон.
