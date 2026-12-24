---
lang: ru
title: 'Alibaba: открытая Qwen-Image-2.1 превосходит закрытые модели при 7 млрд параметров'
teaser: Команда Qwen выпустила Qwen-Image-2.1 — открытую модель для генерации и редактирования изображений. Её визуальный компонент содержит всего 7 млрд параметров и, по данным Alibaba, превосходит большинство закрытых моделей в собственном бенчмарке команды. Независимые проверки ещё не опубликованы. Модель запускается на достаточно мощных пользовательских видеокартах, включая Nvidia GeForce RTX 3090, умеет работать с прозрачными изображениями и принимает до десяти референсов одновременно.
published_at: '2026-09-20T17:08:00.923397+00:00'
listed_at: '2026-09-20T17:08:18.213722+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/alibabas-open-weight-qwen-image-2-1-claims-to-beat-closed-models-in-image-generation-with-just-7-billion-parameters/
has_cover: true
cover_ref: 2856399163809305563
translation: /news/alibabas-qwen-image-2-1-challenges-closed-models-at-7-billion-parameters/
robots: max-image-preview:large
related:
- /news/gander-ot-tencent-stremitsia-ne-zamolkat-rabotaia-v-fone/
- /news/britanskii-startap-privlek-20-mln-chtoby-vossozdavat-kontserty-s-giperrealistich/
- /news/federalnyi-reestr-ssha-ulichili-v-ispolzovanii-kitaiskoi-ii-modeli-dlia-poiska-d/
- /news/krupneishii-proschet-trampa-kak-odin-sovetnik-napravil-grandioznuiu-paniku-vokru/
- /news/tsifrovye-ucheniki-s-realistichnymi-oshibkami-pomogaiut-ii-repetitoram-uchitsia/
- /news/belyi-dom-prikryvaet-ii-bum-semia-trampa-i-soiuzniki-bogateiut-pochti-bez-ograni/
- /news/runway-khochet-prevratit-generatsiiu-video-s-ii-v-upravliaemuiu-transliatsiiu-v/
- /news/prizyvy-zamedlit-razvitie-ii-opravdanny-no-krakh-puzyria-mozhet-stat-bolee-blizk/
- /news/muse-ot-meta-luchshe-sledit-za-mnoi-chem-pomogaet/
- /news/vsled-za-openai-anthropic-po-soobshcheniiam-tozhe-perenosit-ipo/
- /news/ezhednevnoe-ispolzovanie-ii-v-ssha-za-polgoda-vyroslo-bolee-chem-vdvoe/
- /news/pochemu-kitai-ne-soglashaetsia-s-preduprezhdeniiami-ssha-o-stremitelnom-razvitii/
- /news/vse-bolshe-avstraliitsev-dozhivut-do-90-s-lishnim-let-prodolzhitelnost-zhizni-vy/
- /news/korporativnyi-kod-i-protsessy-na-estestvennom-iazyke-g5-labs-schitaet-g5-vse-sde/
- /news/kakaia-ii-model-luchshe-dlia-dizaina-video-i-lipsinka-openart-arena-ranzhiruet-m/
- /news/salesforce-ii-agent-vypolniaet-93-brauzernykh-zadach-vmesto-435-bez-izmenenii-mo/
- /news/anthropic-svorachivaet-claude-cowork-v-chat-claude-i-zapuskaet-claude-docs-i-cla/
- /news/microsoft-vypustila-novyi-ii-pleibuk-dlia-biznesa-neozhidannyi-rov-uzhe-mozhet-b/
- /news/tramp-sozdast-ii-sily-dlia-kontrolia-ii-na-fone-strakha-pered-neupravliaemymi-ag/
- /news/anthropic-zapustila-claude-code-projects-vsegda-na-sviazi-pomnit-i-raspredeliaet/
---

## Возможности модели

Qwen-Image-2.1 изначально создаёт и редактирует изображения с прозрачностью в формате RGBA. Это позволяет отделять объекты от фона и менять текст на прозрачных слоях.

Модель поддерживает до десяти референсных изображений одновременно. Такой режим подходит для:

```cards
- групповых портретов;
- виртуальной примерки одежды;
- проектирования интерьеров.
```

Для локального редактирования пользователь может указать нужную область кругом, маской или нарисованной отметкой.

По словам команды Qwen, изменения в архитектуре модели и повторное использование KV-кэша ускоряют инференс, особенно при работе с несколькими референсными изображениями.

```facts cols=3
7 млрд | параметров
10 | референсных изображений
RTX 3090 | поддерживаемая видеокарта
```

## Где доступна модель

Qwen-Image-2.1 опубликована на Hugging Face, GitHub и Model Scope. Там же доступна демка на Hugging Face.

Исследовательская лицензия запрещает коммерческое использование. Компаниям, которые хотят применять модель в коммерческих целях, нужно обратиться к Qwen за отдельной лицензией.
