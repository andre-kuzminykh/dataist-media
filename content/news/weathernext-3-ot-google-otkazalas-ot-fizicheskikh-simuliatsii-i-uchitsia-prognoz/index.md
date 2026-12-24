---
lang: ru
title: WeatherNext 3 от Google отказалась от физических симуляций и учится прогнозировать погоду по данным спутников в реальном времени
teaser: Google Research и DeepMind выпустили WeatherNext 3 — ИИ-модель погоды, которая строит прогнозы непосредственно по данным геостационарных спутников в реальном времени, без традиционных физических симуляций. Она обновляет прогнозы каждый час и работает с сеткой до 5 км — это примерно в пять раз детальнее, чем у WeatherNext 2. Модель точнее предсказывает локальные явления, осадки и параметры, необходимые для расчёта выработки солнечных и ветряных электростанций. WeatherNext 3 уже используется в Google Search, Gemini, Google Maps и Google Earth Engine.
published_at: '2026-09-06T11:07:45.278090+00:00'
listed_at: '2026-09-06T11:08:00.817222+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/googles-weathernext-3-ditches-physics-simulations-and-learns-weather-directly-from-live-satellite-data/
has_cover: true
cover_ref: 2183562575407179060
translation: /news/googles-weathernext-3-trades-physics-simulations-for-satellite-feeds/
robots: max-image-preview:large
topics:
- world-models
related:
- /news/milliardery-vlivaiut-dengi-v-reklamu-o-tom-chto-data-tsentry-dlia-ii-polezny/
- /news/pochemu-kitai-strashilka-s-kotoroi-poklonniki-data-tsentrov-nikak-ne-rasstanutsi/
- /news/google-dobavila-v-prilozhenie-gemini-generatsiiu-muzyki-s-ii-na-novoi-modeli-lyr/
- /news/udalenie-ogranichenii-s-otkrytykh-ii-modelei-stalo-uslugoi-pod-kliuch/
- /news/the-seattle-times-i-newsday-stali-poslednimi-smi-podavshimi-v-sud-na-openai-i-mi/
- /news/otkliuchit-algoritmy-nedostatochno-tekhnogigantam-nuzhna-obiazannost-zabotitsia/
- /news/trevozhnaia-reklama-s-ii-zapolonila-sotsseti-pered-vyborami-v-viktorii-no-kto-za/
- /news/genesys-vykhodit-za-predely-kontakt-tsentra-chtoby-koordinirovat-agentnyi-ii/
- /news/artificial-analysis-pererabotala-intelligence-index-posle-skepsisa-k-otsenke-gpt/
- /news/openai-podtverzhdaet-intsident-s-viki-i-rabotaet-nad-sistemoi-bolee-polnogo-rask/
- /news/kogda-ii-obediniaetsia-s-kvantovymi-vychisleniiami/
- /news/kiberbezopasnost-v-2026-m-god-kogda-ii-stal-polem-boia-chto-dalshe/
- /news/anthropic-udeshevila-vychisleniia-dlia-ii-agentov-pered-vypuskom-fable-5-1/
- /news/turistov-spasli-posle-provalnogo-pokhoda-splanirovannogo-s-pomoshchiu-google-gem/
- /news/openai-vypustila-gpt-6-astra-posle-kureznogo-falstarta/
- /news/kak-siemens-vnedriaet-generativnyi-ii-na-proizvodstve/
- /news/uroki-dlia-top-menedzherov-posle-sboia-ii-zatronuvshego-chatgpt-claude-i-grok/
- /news/doverie-k-ii-zavoevyvaiut-ili-teriaiut-v-zavisimosti-ot-nedoveriia-k-ego-sozdate/
- /news/prospekt-ipo-anthropic-proverit-predpolozheniia-na-kotorykh-derzhitsia-bum-ii/
- /news/openai-podelilas-sovetami-po-promptingu-dlia-gpt-6-astra-i-stop-listom-shablonny/
---

## Главное

```cards
- Google и DeepMind выпустили WeatherNext 3 — ИИ-модель погоды, которая не использует традиционные физические симуляции и обучается непосредственно на спутниковых данных в реальном времени.
- Модель строит почасовые прогнозы на сетке 5 км — в пять раз детальнее предшественницы. Благодаря этому она точнее отображает локальные погодные явления и особенности рельефа.
- WeatherNext 3 формирует данные для возобновляемой энергетики, а её прогнозы осадков могут быть до 50% точнее. Модель уже работает в Google Search, Maps и Gemini.
```

WeatherNext 3 от Google Research и DeepMind отказывается от традиционных физических моделей и использует данные геостационарных спутников в реальном времени. Google заявляет о пятикратном увеличении детализации и ежечасном обновлении прогнозов.

Предыдущие ИИ-модели погоды, включая WeatherNext 2, обучались на данных численного прогноза погоды. Такие симуляции выполняются на суперкомпьютерах и поступают с задержкой до шести часов. По словам Google, это приводит к ошибкам в быстро меняющихся параметрах, таких как осадки и температура.

WeatherNext 3 вместо этого обрабатывает свежие данные геостационарных спутников. Модель каждый час строит новый прогноз на основе последних наблюдений с разрешением до 5 км. При быстро развивающихся грозах и осадках более короткий цикл обновления позволяет раньше получать прогнозы и повышает их точность.

## В пять раз подробнее

WeatherNext 3 формирует почасовые прогнозы с несколькими разрешениями:

```cards
- температура и влажность — 5 км;
- другие параметры у поверхности — 10 км;
- атмосферные показатели, включая скорость ветра, — 25 км.
```

У WeatherNext 2 была сетка 25 км, а обновление выполнялось раз в шесть часов. Новая модель даёт примерно в пять раз более детализированный прогноз.

```facts cols=3
5 км | температура и влажность
10 км | поверхностные параметры
25 км | атмосферные показатели
```

Google показывает разницу на примере прогноза температуры для Великобритании. Карта WeatherNext 2 с разрешением 25 км выглядит пиксельной, тогда как WeatherNext 3 с сеткой 5 км отображает особенности местного рельефа.

```figure
src: fig_0.jpg
caption: "WeatherNext 3 использует сетку с шагом пять километров для температуры у поверхности, различая горные хребты и береговые линии, которые в сетке WeatherNext 2 с шагом 25 километров размываются в блочные формы"
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-weathernext-3-ditches-physics-simulations-and-learns-weather-directly-from-live-satellite-data/)"
```

Модель также обучается на данных отдельных метеостанций. Это помогает учитывать береговые линии, долины и горы и строить более детальные глобальные прогнозы с учётом региональных условий. По оценке Google, наибольшую пользу WeatherNext 3 может принести регионам Латинской Америки, Африки и Азиатско-Тихоокеанского региона: высокие вычислительные затраты на традиционные региональные модели оставляли их без достаточного покрытия.

```figure
src: fig_1.jpg
caption: "Для осадков над Тихоокеанским Северо-Западом WeatherNext 3 гораздо чётче различает узкие полосы дождя, чем его предшественник, и ближе соответствует радиолокационным наблюдениям"
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-weathernext-3-ditches-physics-simulations-and-learns-weather-directly-from-live-satellite-data/)"
```

## Точнее осадки и данные для энергетики

Глобальные погодные модели давно испытывают трудности с прогнозированием осадков: дождь и снег зависят от быстрых процессов в облаках, происходящих на малых масштабах.

Google обучила WeatherNext 3 на двух источниках:

```cards
- спутниковом наборе данных IMERG от NASA;
- собственной глобальной системе анализа осадков, созданной на основе спутниковых и радиолокационных данных.
```

Для глобальных прогнозов на средний срок показатель CRPS, или непрерывный вероятностный балл ранжирования, демонстрирует улучшение до 60% по сравнению с IMERG, до 30% по сравнению с MRMS и до 10% по сравнению с данными дождемеров на коротких горизонтах прогноза.

```figure
src: fig_2.jpg
caption: "Модель получает данные с геостационарных спутников и традиционные аналитические данные, а затем формирует плотные поля атмосферы и осадков на сетке, а также точечные прогнозы для метеостанций и траекторий циклонов"
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-weathernext-3-ditches-physics-simulations-and-learns-weather-directly-from-live-satellite-data/)"
```

WeatherNext 3 также прогнозирует скорость ветра на высоте 100 м — примерно на уровне ветряных турбин. Это позволяет оценивать будущую выработку ветряных электростанций. Более точные данные об облачности и солнечном излучении помогают солнечным электростанциям рассчитывать ожидаемую генерацию. Google считает, что такие данные должны помочь операторам энергосистем балансировать производство и потребление.

## Выход в Search, Maps и Gemini

Google обновляет данные прогнозов каждый час. Исследователи, разработчики и компании могут запрашивать их через BigQuery и Earth Engine либо скачивать большими массивами из Google Cloud Storage.

WeatherNext 3 уже используется в погодных функциях следующих продуктов:

```cards
- Google Search;
- приложение Gemini;
- Google Maps;
- Weather API для Google Maps Platform;
- Google Earth Engine.
```

При планировании на день и более вперёд пользователи должны получать прогнозы осадков с точностью до 50% выше. Наибольший прирост ожидается в регионах, где прогнозы раньше были менее надёжными.

Google признаёт, что атмосфера всегда будет в некоторой степени непредсказуемой. Для официальных прогнозов, предупреждений об опасной погоде и рекомендаций по безопасности компания советует обращаться к национальным метеорологическим службам.

Google DeepMind представила WeatherNext 2 в ноябре 2025 года. Эта модель превзошла первое поколение WeatherNext в 99,9% всех метеорологических параметров и временных интервалов прогнозирования, а работала в восемь раз быстрее. Она обрабатывала сотни погодных сценариев менее чем за минуту на одном TPU.

WeatherNext 2 построили на базе Functional Generative Network — той же архитектуры, которая лежит в основе WeatherNext 3. Предыдущая модель уже использовалась в Google Search, Gemini, Pixel Weather и Weather API.

В августе 2026 года DeepMind выпустила WeatherNext 2 и WeatherNext Cyclones по открытой лицензии. Модель для циклонов в одной системе прогнозирует траекторию и силу тропического шторма. Она заглядывает примерно на сутки дальше, чем ведущие оперативные модели, хотя использует сетку примерно в 100 раз менее детальную.

В конце 2024 года DeepMind представила GenCast — первую вероятностную ИИ-модель погоды, которая превзошла ансамблевую систему ECMWF.

```video outside
embed: "https://www.youtube-nocookie.com/embed/_6jZlnRsXXQ"
title: "WeatherNext 3: более точные, своевременные и локальные прогнозы погоды"
caption: "WeatherNext 3: более точные, своевременные и локальные прогнозы погоды"
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-weathernext-3-ditches-physics-simulations-and-learns-weather-directly-from-live-satellite-data/)"
```
