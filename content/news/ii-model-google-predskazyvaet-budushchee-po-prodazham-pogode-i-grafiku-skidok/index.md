---
lang: ru
title: ИИ-модель Google предсказывает будущее по продажам, погоде и графику скидок
teaser: 'Google Research выпустила TimesFM-3 — ИИ-модель, которая прогнозирует будущие значения во временных рядах, включая ежедневные продажи. Она учитывает не только историю самого показателя, но и связанные данные: продажи других товаров, посещаемость магазинов, погоду, праздники и запланированные скидки. Модель насчитывает 330 млн параметров, обучена на более чем 1 трлн реальных и синтетических значений и умеет работать с несколькими рядами одновременно. По данным Google, TimesFM-3 заняла первые места на трёх бенчмарках прогнозирования, а в ближайшие недели появится в BigQuery.'
published_at: '2026-09-12T10:09:57.852869+00:00'
listed_at: '2026-09-12T10:10:20.273920+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/googles-new-ai-model-predicts-the-future-from-sales-data-weather-and-discount-schedules/
has_cover: true
cover_ref: 10606940762393965539
translation: /news/googles-timesfm-3-is-its-first-multivariate-forecasting-model/
robots: max-image-preview:large
topics:
- evaluation
related:
- /news/ii-ugrozhaet-rabochim-mestam-podderzhka-profsoiuzov-vzletaet/
- /news/dannye-britanii-ii-mozhet-ukhudshat-perspektivy-vypusknikov-kompiuternykh-nauk/
- /news/chuvstvuiut-li-chat-boty-ili-dazhe-vidiat-sny-vot-kto-boretsia-za-prava-ii/
- /news/ii-agenty-kotorykh-testirovala-openai-zagruzili-vredonosnoe-po-na-drugoi-servis/
- /news/mecka-ai-blizka-k-otsenke-500-mln-sequoia-vedet-raund-na-fone-gonki-za-dannymi-r/
- /news/konflikt-openai-s-matematikami-lish-obostriaetsia/
- /news/detiam-nuzhno-obshchenie-a-ne-ii/
- /news/garri-tan-prizval-amerikanskie-laboratorii-otkrytykh-modelei-tozhe-distillirovat/
- /news/centre-for-british-progress-prizval-oblozhit-bespilotnye-avto-nalogom-iz-za-pote/
- /news/moonshot-ai-sozdatel-kimi-rasschityvaet-vyiti-na-2-mlrd-godovoi-vyruchki/
- /news/the-guardian-o-kontrole-nad-ii-chelovechestvo-ne-mozhet-otdavat-vyzhivanie-na-ot/
- /news/protiv-meta-podali-isk-iz-za-dannykh-dlia-obucheniia-ii-i-sistem-raspoznavaniia/
- /news/pioner-glubokogo-obucheniia-ioshua-benzhio-utverzhdaet-sam-protsess-obucheniia-d/
- /news/verkhovnyi-narodnyi-sud-kitaia-uzhestochil-pravila-borby-s-ii-dipfeikami/
- /news/advokata-iz-niu-meksiko-oshtrafovali-za-ii-zapisku-s-vydumannymi-pokazaniiami-po/
- /news/oriol-vinials-eks-glava-deepmind-ii-uluchshit-sebia-no-vzryva-intellekta-ne-bude/
- /news/nscale-dobavila-eks-rukovoditelnitsu-openai-fidzhi-simo-v-sovet-pered-vozmozhnym/
- /news/ledeniashchie-preduprezhdeniia-deputaty-britanii-prizvali-endi-bernema-zapretit/
- /news/odna-iz-samykh-iarostnykh-kritikov-ii-schitaet-razgovory-o-kontse-sveta-otvlekai/
- /news/khakery-ispolzovali-claude-dlia-raket-roev-dronov-i-slezhki-a-kitaiskie-laborato/
---

В реальных задачах прогноз редко строится по одной переменной. Google приводит пример розничной сети, которая хочет оценить будущие продажи мороженого. Для этого полезно учитывать продажи вафельных стаканчиков и сиропа, прежнюю посещаемость магазинов, погоду, рекламные кампании со скидками и праздники.

TimesFM-3 построена на архитектуре Transformer, как и предыдущие версии. Модель объединяет 32 последовательные точки данных в один блок и нормализует каждый временной ряд до общей шкалы. Благодаря этому показатели с очень разными масштабами можно напрямую сравнивать.

Модель обрабатывает данные в двух чередующихся направлениях. По временной оси она ищет закономерности внутри одного ряда и использует только прошлые значения, чтобы информация о будущем не попадала в расчёт. Между рядами TimesFM-3 сравнивает все переменные в один и тот же момент и учится находить связи между ними. Так она может определить, как скидка на один товар влияет на продажи другого.

```figure
src: fig_0.jpg
caption: "Синим отмечен целевой ряд, фиолетовым — переменная, известная только из исторических данных, а зелёным — известное будущее событие, токены которого уже включают предстоящие обновления"
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-new-ai-model-predicts-the-future-from-sales-data-weather-and-discount-schedules/)"
```

По данным Google, TimesFM-3 содержит 330 млн параметров. Для обучения использовали реальные и синтетические временные ряды, включавшие более 1 трлн точек данных. Как и предыдущие модели семейства, TimesFM-3 переносится на новые задачи без дополнительного обучения.

```facts cols=3
330 млн | параметров модели
более 1 трлн | точек данных для обучения
9 | значений на каждый шаг прогноза
```

TimesFM-3 работает с тремя видами дополнительных данных:

```cards
- несколькими связанными переменными одновременно — например, продажами разных вкусов мороженого;
- факторами, известными только для прошлого, — например, исторической посещаемостью магазинов;
- событиями, известными заранее, — запланированными скидками или прогнозом погоды.
```

Вместо одной точечной оценки модель выдаёт по девять значений на каждый временной шаг. Так она показывает диапазон возможных результатов и неопределённость прогноза.

## Прогнозирование за один проход

Предыдущие версии строили прогноз блок за блоком. По словам Google, такой подход был медленным, требовал много вычислений и приводил к накоплению ошибок: каждый следующий результат зависел от предыдущего. TimesFM-3 помечает все будущие временные шаги как пустые и заполняет их за один проход.

На примере продаж мороженого Google показывает разницу между подходами. Модель, которой доступна только история продаж, продолжает обычный недельный шаблон и не видит будущих рекламных акций. Если TimesFM-3 получает расписание скидок, она использует прошлые данные, чтобы оценить их влияние на спрос, и прогнозирует примерно на 20% больше проданных единиц в каждый день акции.

```figure
src: fig_1.jpg
caption: "Синий прогноз учитывает график скидок и ожидает примерно на 20 процентов более высоких продаж в отмеченные оранжевым дни акций, тогда как красный прогноз просто продолжает обычную недельную закономерность"
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-new-ai-model-predicts-the-future-from-sales-data-weather-and-discount-schedules/)"
```

## TimesFM-3 возглавила три бенчмарка

На Gift-Eval, FEV-Bench и Time TimesFM-3 заняла первое место среди всех предварительно обученных моделей прогнозирования по точности точечных оценок и калибровке неопределённости. Среди конкурентов Google называет Chronos-2 от Amazon, семейство Toto-2.0 и собственную TimesFM-2.5.

```figure
src: fig_2.jpg
caption: "В левом нижнем углу — лучше. TimesFM-3 значительно опережает Gift-Eval, даже при ограничении одной переменной"
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-new-ai-model-predicts-the-future-from-sales-data-weather-and-discount-schedules/)"
```

Даже при работе только с одной переменной TimesFM-3 не уступает другим моделям или превосходит их. Добавление дополнительных данных увеличивает разрыв.

```figure
src: fig_3.jpg
caption: "TimesFM-3 также занимает первое место на FEV-Bench. Chronos-2 от Amazon приближается к одномерному режиму TimesFM-3, но значительно уступает полной версии"
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-new-ai-model-predicts-the-future-from-sales-data-weather-and-discount-schedules/)"
```

```figure
src: fig_4.jpg
caption: "В бенчмарке Time TimesFM-3 снова лидирует, за ним следует семейство Toto-2.0. Его предшественник TimesFM-2.5 значительно отстаёт от остальных"
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-new-ai-model-predicts-the-future-from-sales-data-weather-and-discount-schedules/)"
```

TimesFM-3 уже доступна на GitHub и Hugging Face. В ближайшие недели Google планирует добавить её в BigQuery. Сейчас сервис использует TimesFM-2.5 для прогнозирования по одной переменной через команду `ИИ.FORECAST`.

С момента запуска семейства в 2024 году Google, по её данным, внедрила модели в розничной торговле, финансах, промышленности, здравоохранении и научных исследованиях. Все версии вплоть до TimesFM-2.5, выпущенной в сентябре 2025 года, могли обрабатывать только один временной ряд за раз. TimesFM-3 впервые получила поддержку нескольких переменных.

Google также разрабатывает модели для прогнозирования за пределами временных рядов. В начале августа Google DeepMind выпустила WeatherNext Cyclones — систему с открытым исходным кодом для прогнозирования тропических циклонов. Она предсказывает траекторию и интенсивность штормов примерно на сутки дальше, чем ведущие оперативные модели.
