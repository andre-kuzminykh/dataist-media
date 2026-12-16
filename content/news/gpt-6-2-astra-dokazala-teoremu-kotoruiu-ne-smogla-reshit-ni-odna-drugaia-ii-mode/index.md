---
lang: ru
title: GPT-6.2 Astra доказала теорему, которую не смогла решить ни одна другая ИИ-модель, и придумала собственный способ доказательства
teaser: OpenAI сообщила, что GPT-6.2 Astra без помощи человека во время запуска построила формальное доказательство теоремы Смоктунович 2006 года. Проверить его можно машиной; по данным Vals AI, это первое известное доказательство теоремы, записанное на языке Lean. Модель выбрала собственный подход, поскольку в математической библиотеке Mathlib не хватало ключевых оснований исходного доказательства. В тесте Autoform-Hard Astra решила 49 задач из 56 и вышла на первое место, опередив GPT-6.2 Sol и Claude Fable 5.2, у которых по 48 решений.
published_at: '2026-11-23T13:07:42.564043+00:00'
listed_at: '2026-11-23T13:07:52.081299+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/gpt-6-2-astra-solved-a-math-theorem-no-other-ai-could-crack-then-invented-its-own-proof-strategy/
has_cover: true
cover_ref: 1319049682964712486
translation: /news/gpt-6-2-astra-proves-a-theorem-and-devises-its-own-proof-method/
related:
- /news/shtaty-podali-v-sud-na-spacex-iz-za-dipfeikov-grok/
- /news/shchegolevatye-liam-i-noel-eksperimentalnaia-bork-i-boui-obnimaiushchii-sebia-ra/
- /news/liberaly-viktorii-ispolzovali-ii-chtoby-napisat-dzhess-uilson-soboleznovanie-mol/
- /news/kak-notable-capital-gic-i-baillie-gifford-vlozhilis-v-anthropic-eshche-do-ee-ipo/
- /news/roboty-stroiteli-kak-ii-uskorit-stroitelstvo-do-skorosti-iskusstvennogo-intellek/
- /news/glavnyi-nauchnyi-sotrudnik-openai-rassuzhdaet-o-tom-kak-ogranichit-razvitie-ii/
- /news/model-mashinnogo-obucheniia-proshla-vse-testy-no-chto-oni-mogli-upustit/
- /news/pochemu-data-tsentry-okazalis-v-tsentre-protestov-protiv-big-tech/
- /news/analiz-rukovoditeli-data-tsentrov-pochti-120-raz-vstrechalis-s-premerami-shtatov/
- /news/novyi-monitor-api-perplexity-prevrashchaet-razovyi-veb-poisk-v-nepreryvnoe-nabli/
- /news/v-novom-filme-devida-finchera-pokhozhe-polno-ii/
- /news/udastsia-li-sokhranit-khrupkoe-soglasie-po-ii-v-razgar-politicheskoi-goriachki-i/
- /news/soobshchestvo-lean-i-mathlib-ofitsialno-podtverdilo-korrektnost-dokazatelstva-gi/
- /news/spetsialisty-po-bezopasnosti-pokazali-kak-deshevye-ii-servisy-voruiut-kliuchi-i/
- /news/nelepoe-obiavlenie-o-prodazhe-s-pomoshchiu-ii-prevratilo-razvalivaiushchuiusia-k/
- /news/banki-syty-po-gorlo-vashimi-ii-agentami/
- /news/sereznaia-oshibka-vozmushchenie-iz-za-prezentatsii-voennogo-ii-v-art-komplekse-b/
- /news/cherez-neskolko-chasov-posle-zaiavleniia-anthropic-o-dokazatelstve-gipotezy-rima/
- /news/oshibatsia-pochti-nelzia-chto-zakreditovannaia-oblachnaia-kompaniia-govorit-o-bu/
- /news/dazhe-samye-bystrye-ii-klastery-mogut-tormozit-iz-za-protsessov-vypuska-obnovlen/
---

Теорема Смоктунович описывает рост математической системы при умножении её базовых элементов: он либо медленный, либо быстрый, промежуточного варианта нет. Вместо подхода из опубликованных доказательств Astra использовала «ёмкость» — показатель из существующих исследований, который оценивает минимальное число элементов, добавляемых на каждом вычислительном шаге.

```figure
src: fig_0.jpg
caption: "GPT-6.2 Astra построила доказательство вокруг «ёмкости» — метрики, которая ведёт себя как ребро графа"
source: "Источник: [the-decoder.com](https://the-decoder.com/gpt-6-2-astra-solved-a-math-theorem-no-other-ai-could-crack-then-invented-its-own-proof-strategy/)"
```

## Испытание Autoform-Hard

Autoform-Hard — часть набора Meta FAIR AutoformBench, которую составила Vals. В неё вошли 56 задач, пять из которых были исправлены. В исследовании Meta десять моделей не смогли решить эти задачи в пределах выделенного бюджета.

Astra попыталась остановиться через 47 минут, потратив 8 долларов, но система отклонила завершение: нерешённые попытки нельзя отправлять, пока расходы не достигнут 20 долларов. Затем модель девять минут не вводила код, подбирая другую стратегию. На 94-й минуте она выдала доказательство объёмом 1800 строк; общие расходы составили 21,58 доллара.

```cards
- **GPT-6.2 Astra** — 49 решённых задач.
- **GPT-6.2 Sol** — 48 задач.
- **Claude Fable 5.2** — 48 задач.
```

По оценке Dataist, результат показывает, что модель способна не только записать проверяемое доказательство, но и выбрать способ решения, отличный от опубликованного. Однако Astra проверяли на конкретном наборе из 56 задач, а её успех в этой проверке сам по себе не говорит о результатах за её пределами.
