---
lang: ru
title: Claude помог исследователю найти затерявшегося в открытых данных кандидата в карликовые планеты
teaser: 'С помощью Claude исследователь обнаружил кандидата в карликовые планеты менее чем за пять часов: объект раньше не замечали в открытых астрономических данных. Модель написала код для поиска слабых сигналов в снимках, сделанных телескопом TESS в 2019–2023 годах. Находку независимо подтвердили архивы Pan-STARRS, ZTF, а также телескопов Исаака Ньютона и Subaru. Объект, получивший внутреннее обозначение TESS TNO-2, оценивают в 700–900 км в поперечнике — примерно треть диаметра Плутона. Его орбиту две команды измерили в четыре раза точнее.'
published_at: '2026-12-10T18:11:38.281755+00:00'
listed_at: '2026-12-10T18:11:50.433987+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/claude-helped-a-researcher-find-a-dwarf-planet-candidate-hiding-in-plain-sight-in-public-data/
recent_note: К слову, астрономы-любители тоже [искали экзопланеты в данных NASA](https://dataist.ai/news/astronomy-liubiteli-s-pomoshchiu-openai-codex-ishchut-vozmozhnye-ekzoplanety-v-s/) с помощью ИИ. Похоже, архивы космоса ещё долго будут подбрасывать сюрпризы.
has_cover: true
cover_ref: 2883625592256868648
translation: /news/claude-helped-find-a-dwarf-planet-candidate-in-data-archives/
related:
- /news/color-uskorila-razrabotku-beta-versii-s-pomoshchiu-modelei-s-otkrytym-kodom/
- /news/pochtovoe-prilozhenie-sunflower-na-baze-ii-prizvano-izbavit-ot-khaosa-vo-vkhodia/
- /news/data-tsentr-nscale-dlia-anthropic-zamorozhen-ekonomiia-nvidia-skazyvaetsia-na-pr/
- /news/menia-prevratili-v-ii-gotku-moshenniki-kradut-obrazy-zhenshchin-i-delaiut-iz-nik/
- /news/ai2-obuchila-novuiu-versiiu-olmo-na-tpu-google-cloud/
- /news/ii-startapy-naperegonki-sozdaiut-obviazku-dlia-tvorcheskikh-prilozhenii/
- /news/ii-startap-s-otsenkoi-v-100-mln-rassypalsia-v-prakh-i-polnostiu-zakrylsia/
- /news/startap-byvshikh-sotrudnikov-palantir-otsenili-v-135-mlrd-on-delaet-stavku-na-to/
- /news/za-sorniakami-budushchee-ii-lazery-i-vozmozhno-rezkoe-sokrashchenie-raskhoda-ger/
- /news/kak-shveitsarskii-startap-prevratil-50-tysiach-neirosetei-v-obuchaiushchie-danny/
- /news/meta-perenesla-podkhod-s-bazovymi-modeliami-iz-sovremennogo-ii-v-issledovanie-mo/
- /news/ii-startap-privlekaet-robotov-chtoby-oslabit-khvatku-kitaia-v-proizvodstve/
- /news/gribnaia-ferma-za-10-mln-funtov-v-pinvine-vustershir-proizvodit-griby-mirovogo-k/
- /news/startap-valkai-v-sfere-razrabotki-lekarstv-s-pomoshchiu-ii-otsenili-v-15-mlrd-po/
- /news/novaia-stranitsa-explore-v-claude-pomozhet-nakhodit-artefakty-kolleg/
- /news/ii-ataki-zatronuli-sistemy-strakhovaniia-po-bezrabotitse-kak-minimum-v-17-shtata/
- /news/karl-pei-nothing-ne-namerena-ogranichivatsia-roliu-dogoniaiushchei-na-rynke-ii-u/
- /news/osnovatel-fig-prodavshego-kompaniiu-amazon-privlek-41-mln-chtoby-vnedrit-vaib-ko/
- /news/byvshii-rukovoditel-produkta-x-zapustil-startap-foil-dlia-zashchity-tsifrovoi-in/
- /news/dannye-venturebeat-claude-operedil-gemini-v-programmirovanii-58-protiv-5/
---

## Как нашли объект

По данным Anthropic, исследователь использовал Claude Fable 5.2 и нашёл объект в полосе Млечного Пути менее чем за пять часов. Поиск там осложняют яркие звёзды на заднем плане.

Claude написал код для метода сдвига и суммирования: отдельные изображения совмещали по траекториям, перебирая до 25 000 вариантов. Так слабый сигнал объекта становился заметнее. Первые обнаружения сделали на снимках космического телескопа TESS за 2019–2023 годы. Затем находку независимо подтвердили данные Pan-STARRS, ZTF и телескопов Исаака Ньютона и Subaru. Результаты измерений передали в Центр малых планет.

## Что известно о TESS TNO-2

Диаметр объекта оценивают в 700–900 км — примерно в треть диаметра Плутона. Среди известных кандидатов он занимает приблизительно 20-е место. В самой удалённой точке своей орбиты объект находится почти вдвое дальше от Солнца, чем Плутон.

Независимо тот же объект обнаружила команда MIT под руководством Те Хана. Внутри группы его назвали TESS TNO-2. Исследователи использовали модели ИИ, в том числе Claude и Codex, чтобы написать код для анализа и подготовить графики, однако сами модели не направляли поиск объекта.

```figure
src: fig_0.jpg
caption: "TESS TNO-2 — кандидат в карликовые планеты, найденный в общедоступных архивах с помощью Claude Fable 5.2. По оценкам, его диаметр составляет 700 километров — примерно треть диаметра Плутона"
source: "Источник: [the-decoder.com](https://the-decoder.com/claude-helped-a-researcher-find-a-dwarf-planet-candidate-hiding-in-plain-sight-in-public-data/)"
```

Обе команды измерили орбиту объекта в четыре раза точнее. Это открытие последовало за работой астрономов-любителей, которые с помощью моделей OpenAI нашли возможные экзопланеты в старых данных NASA.

По оценке Dataist, этот случай показывает, как модели ИИ могут помогать находить объекты в уже собранных архивах, ускоряя анализ данных. При этом сам поиск TESS TNO-2 потребовал независимого подтверждения наблюдениями из нескольких архивов и работой другой команды.
