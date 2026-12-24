---
lang: ru
title: Новый агентный анализ видео в Google Gemini сокращает расход токенов до 88%
teaser: Google добавляет анализ видео с помощью агента в несколько моделей Gemini. Вместо просмотра ролика с фиксированной частотой модель сама ищет нужные фрагменты, выбирает скорость анализа и подходящий тип данных — кадры, звук или расшифровку. По данным Google, это сокращает расход токенов и стоимость обработки до 88%, сохраняя больше деталей, чем обычный просмотр одного кадра в секунду.
published_at: '2026-09-02T08:38:10.923019+00:00'
listed_at: '2026-09-02T08:38:39.749312+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/google-geminis-new-agent-based-video-analysis-cuts-token-usage-by-up-to-88-percent/
has_cover: true
cover_ref: 9475855103908351208
translation: /news/gemini-flash-models-choose-their-own-frames-cutting-tokens-up-to-88/
robots: max-image-preview:large
topics:
- agents
- vision
- efficiency
related:
- /news/s-nas-khvatit-tysiachi-sotrudnikov-sidneiskogo-universiteta-bastuiut-iz-za-ii-i/
- /news/razrabotchik-strategii-britanskogo-pravitelstva-v-sfere-ii-perekhodit-v-anthropi/
- /news/tekhnogiganty-ubivaiut-privatnost-avstraliia-poluchila-redkii-shans-urezat-ikh-v/
- /news/istochniki-afterquery-stala-bystreishim-edinorogom-y-combinator-otsenka-32-mlrd/
- /news/google-obnovila-android-menshe-ukachivaniia-bolshe-dostupnosti-i-ne-tolko/
- /news/anthropic-otkryla-proverku-ii-teksta-claude-reguliatoram-smi-faktchekeram-i-drug/
- /news/anthropic-razrabatyvaet-korporativnye-peredovye-mery-zashchity-vmeste-s-klientam/
- /news/openai-skoro-vypustit-pervuiu-ii-model-s-kriticheskimi-kibersposobnostiami/
- /news/anthropic-predstavila-novuiu-fable-deshevle-s-menshim-chislom-ogranichenii/
- /news/kuriruiushchii-voennyi-ii-chinovnik-pentagona-prodal-aktsii-ii-kompanii-na-milli/
- /news/kak-ii-rasschital-mezhzvezdnyi-put-k-alfe-tsentavra/
- /news/google-research-kartiruet-globalnye-vybrosy-metana-iz-kosmosa-pri-pomoshchi-glub/
- /news/chatgpt-health-podkliuchili-k-epic-vrachi-smogut-importirovat-dannye-patsientov/
- /news/otvet-google-canva-ii-instrument-gde-vmesto-dizaina-zadaiut-zaprosy/
- /news/fbr-muzhchina-otravil-obzory-ii-google-i-ubedil-zhenshchin-chto-on-igrok-nfl/
- /news/air-privlekla-50-mln-chtoby-kompanii-proveriali-navyki-i-dopolneniia-ii-agentov/
- /news/novyi-glava-google-deepmind-vazhnee-vsego-liderstvo-v-peredovom-ii/
- /news/vyshedshaia-iz-inkubatora-sequoia-empirik-zapustilas-s-21-mln-predskazyvat-sboi/
- /news/alexa-teper-soobshchit-o-novinkakh-kotorye-mogut-podtolknut-vas-k-pokupke/
- /news/hugging-face-predstavila-huggingface-kernels-bolee-200-webgpu-iader-dlia-lokalno/
---

## Точность коротких событий

Новые Gemini 3.7 Flash, 3.6 Flash и 3.5 Flash-Lite умеют находить события длительностью меньше секунды — например, смену состояния объекта или монтажную склейку, которые можно пропустить при обработке одного кадра в секунду. Google считает, что благодаря этому автоматический видеомонтаж станет точнее.

Система также ищет отдельные сцены в многочасовых записях, не расходуя миллионы токенов. Если она замечает подозрительный временной отрезок, то повторно анализирует его с более высокой частотой кадров. Это помогает находить аномалии, считать повторяющиеся движения и отслеживать отдельные объекты во времени.

```facts cols=3
88% | максимальное сокращение расхода токенов
1 кадр/с | стандартная частота обработки
меньше 1 секунды | длительность распознаваемых событий
```

```figure
src: fig_0.jpg
caption: "На 1H-VideoQA и LVBench потребление токенов снижается на 88%, а точность немного повышается"
source: "Источник: [the-decoder.com](https://the-decoder.com/google-geminis-new-agent-based-video-analysis-cuts-token-usage-by-up-to-88-percent/)"
```

До сих пор Gemini обрабатывала видео статично: по умолчанию брала один кадр в секунду, хотя через API частоту можно было изменить. С момента запуска встроенного анализа видео в 2025 году модель расшифровывала звуковую дорожку и изучала кадры с такой же, посекундной, частотой.

## Как Gemini выбирает фрагменты

В режиме с агентом рассуждение модели напрямую связано со встроенными инструментами анализа видео. Gemini сама решает, какие отрезки просматривать, с какой скоростью и в каком формате — по кадрам, аудио или расшифровке. В обработку попадают только сигналы, необходимые для конкретной задачи.

Теперь Gemini использует внутренний инструмент, который извлекает из видео только нужный фрагмент. Раньше разработчики могли вручную собрать похожий избирательный подход, но теперь этим занимается сама модель.

```figure
src: fig_1.jpg
caption: "Вместо загрузки видео с фиксированной частотой кадров Gemini использует цикл, чтобы выборочно получать кадры, аудио или расшифровки из нужных фрагментов"
source: "Источник: [the-decoder.com](https://the-decoder.com/google-geminis-new-agent-based-video-analysis-cuts-token-usage-by-up-to-88-percent/)"
```

Новая схема развивает подход «зрения с помощью агента», который Google представила для Gemini 3 Flash в январе. Тогда модель получила возможность писать и запускать код на Python, чтобы увеличивать, обрезать и размечать изображения, а затем проверять результат в цикле «подумать — действовать — наблюдать» перед ответом.

При запуске эта функция работала автоматически не во всех случаях. Её основу Google заложила ещё раньше: в декабре, представляя Gemini 3 Flash, компания назвала рассуждение о визуальных и пространственных свойствах видео одной из будущих способностей модели.

```html outside
<figure class="vid"><div class="vid-box"><video controls preload="metadata" playsinline class="vid-player"><source src="https://the-decoder.com/wp-content/uploads/2026/09/Google-Gemini-Video-Analysis-Haystack-1.webm#t=0.1" type="video/webm"></video></div><p class="vid-src">Источник: <a href="https://the-decoder.com/google-geminis-new-agent-based-video-analysis-cuts-token-usage-by-up-to-88-percent/" target="_blank" rel="noopener nofollow">the-decoder.com</a></p></figure>
```

## Результаты на длинных видео

Преимущество нового режима заметнее всего на длинных роликах: от десятиминутных обучающих видео до лекций длительностью 90 минут и многочасовых записей. При статичной обработке разработчикам приходилось выбирать между большим расходом токенов и методами, которые отбрасывали важные детали.

В собственных бенчмарках Google, включая LongVideoBench, Gemini 3.7 Flash с анализом видео с помощью агента показывает наивысшее общее качество и лучшее сочетание точности и экономичности.

```figure
src: fig_2.jpg
caption: В собственной оценке Google 1H-VideoQA Gemini 3.7 Flash достигает наивысшей точности при самой низкой стоимости одного запроса
source: "Источник: [the-decoder.com](https://the-decoder.com/google-geminis-new-agent-based-video-analysis-cuts-token-usage-by-up-to-88-percent/)"
```

Функция уже доступна для загруженных видео и роликов с YouTube через Gemini API в Google ИИ Studio и Gemini Enterprise Agent Platform. В конфигурации API разработчику нужно выбрать режим обработки \`agentic\`. Оплата идёт по стандартным тарифам Gemini API за токены, без дополнительной комиссии. Подробности опубликованы в руководстве для разработчиков.

## Интеграция с продуктами Google

Google собирается использовать эти улучшения и в собственных продуктах. В ближайшее время функция должна появиться у всех пользователей приложения Gemini на версиях Flash и Flash Lite.

В следующие месяцы анализ видео с помощью агента также начнёт поддерживать функцию «Спросить YouTube» на странице просмотра. Ответы должны точнее соответствовать тому, что действительно показано в ролике.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/09/SxS_LVBench_with_end_card.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/google-geminis-new-agent-based-video-analysis-cuts-token-usage-by-up-to-88-percent/)"
```
