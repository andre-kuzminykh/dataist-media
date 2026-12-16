---
lang: ru
title: Adobe проверяет, смогут ли ИИ-агенты пользоваться инструментами редактирования как профессионалы в Photoshop
teaser: Adobe Research и Калифорнийский университет в Сан-Диего создали EditAgent — систему, которая делит запрос на шаги, подбирает инструменты для каждой задачи и сравнивает варианты по измеримым показателям. В испытании на 600 правках EditAgent превзошёл другие ИИ-агенты и помог улучшить редакторы изображений, но потребовал примерно в десять раз больше вычислений, чем одиночный редактор. Проверенные результаты система также использовала для создания обучающих данных, которые улучшили модели для редактирования.
published_at: '2026-11-01T15:08:03.524090+00:00'
listed_at: '2026-11-01T15:08:17.784066+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/adobe-is-testing-how-well-ai-agents-can-use-editing-tools-like-a-photoshop-professional-would/
has_cover: true
cover_ref: 3158241964170879836
translation: /news/adobes-editagent-shows-why-image-editing-agents-need-better-checks/
related:
- /news/khudozhnitsa-ii-prisvaivaet-iskusstvo-korennykh-narodov-avstralii-i-shtampuet-de/
- /news/google-khochet-chtoby-ii-ponimal-po-video-kakaia-pomoshch-nuzhna-cheloveku-v-rab/
- /news/issledovanie-kitaiskie-ii-modeli-slozhnee-chem-prosto-rupory-pravitelstva/
- /news/sboi-ii-raspoznavaniia-lits-vse-chashche-privodiat-k-lozhnym-obvineniiam-pokupat/
- /news/chatboty-uvodiat-turistov-s-marshruta-i-eto-mozhet-zakonchitsia-opasno/
- /news/v-chatgpt-openai-obedinit-chat-i-work-bezlimitnaia-oplata-za-zaprosy-ukhodit-v-p/
- /news/sudia-razreshila-prodolzhit-isk-naacp-protiv-xai-iz-za-zagriazneniia-ot-data-tse/
- /news/glava-apple-my-ne-khotim-vypuskat-ii-funktsii-tolko-radi-samogo-ii/
- /news/sovety-po-pchelovodstvu-i-restlingu-uchat-ii-sabotirovat-nadzor/
- /news/vnedrenie-vodianykh-znakov-anthropic-ostavliaet-lazeiku-v-dvukh-starykh-modeliak/
- /news/pora-nakonets-v-sportzal-ii-roboty-uzhe-tam-kachaiutsia/
- /news/otkrytye-ii-modeli-desheveiut-i-stanoviatsia-luchshe-kak-polzovatsia-imi-ne-opla/
- /news/v-okruge-albaneze-rastet-nedovolstvo-khudozhniki-greindlera-obedinilis-protiv-be/
- /news/openai-planiruet-obuchat-modeli-na-dannykh-sessii-kiberbezopasnosti-daybreak-blu/
- /news/sem-altman-razgnevannym-matematikam-potok-ii-materiala-nikuda-ne-denetsia/
- /news/izvrashchentsy-s-pomoshchiu-ii-razdevaiut-znamenitostei-na-snimkakh-paparatstsi/
- /news/ii-vash-novyi-pomoshchnik-v-liubvi-kak-chat-boty-meniaiut-znakomstva/
- /news/zhutkii-novyi-stiler-ispolzuet-ii-chtoby-sobirat-dose-na-zhertv/
- /news/google-deepmind-sozdala-globalnuiu-kartu-lesov-po-sputnikovym-dannym-i-s-pomoshc/
- /news/muse-ot-meta-mozhet-perevernut-tselye-otrasli-no-poka-etogo-ne-proizoshlo/
---

ИИ-агенты для редактирования изображений обычно разбивают сложный запрос на шаги и повторяют неудачные действия теми же инструментами. Затем отдельная модель оценивает результат на глаз.

Исследователи Adobe Research и Калифорнийского университета в Сан-Диего представили EditAgent — систему, которая работает ближе к профессионалу в Photoshop. Она подбирает инструмент под задачу и сравнивает результат с оригиналом по числовым показателям.

## Почему универсальный редактор ошибается

В испытании на 600 правках пять специалистов вслепую оценивали результаты. Универсальный редактор Flux-2-Klein-9B в 42,7% случаев не выдавал пригодное изображение. Специализированные инструменты исправляли примерно две трети таких ошибок — особенно при повышении резкости, повороте и масштабировании. Повторные попытки с тем же редактором почти не помогали.

Исследователи сравнили два подхода: улучшать изображение шаг за шагом или сразу создавать несколько вариантов. При последовательной доработке накапливаются небольшие ошибки: каждый новый этап опирается на уже изменённое изображение. В 78,5% случаев, когда специалисты выбирали один из вариантов, они предпочитали параллельно созданные версии исходника. При этом агенту требовалось вдвое меньше проходов оценки. EditAgent построили с учётом этих двух результатов.

```figure
src: fig_0.jpg
caption: "Вместо того чтобы снова и снова пробовать один и тот же редактор, EditAgent параллельно создаёт варианты разными способами, а неизменённая языковая модель сравнивает их все одновременно"
source: "Источник: [the-decoder.com](https://the-decoder.com/adobe-is-testing-how-well-ai-agents-can-use-editing-tools-like-a-photoshop-professional-would/)"
```

## Числа помогают языковой модели выбирать результат

EditAgent разбивает запрос на шаги и на каждом этапе сравнивает универсальный редактор с подходящими специализированными инструментами. Затем стандартная языковая модель за один проход оценивает все варианты.

Для каждого варианта она получает запись проверки: увеличенный фрагмент изменённой области, карту изменений и измеренные показатели яркости и цвета. Например, фотографию нужно было слегка осветлить. Числа показали, что универсальный редактор пересветил изображение и сделал цвета теплее, а специализированный инструмент уложился в заданные рамки.

```figure
src: fig_1.jpg
caption: EditAgent разбивает запрос на зависимые шаги и создаёт несколько вариантов для каждого шага. Языковая модель выбирает лучший на основе данных проверки
source: "Источник: [the-decoder.com](https://the-decoder.com/adobe-is-testing-how-well-ai-agents-can-use-editing-tools-like-a-photoshop-professional-would/)"
```

Исследователи проверили этот подход на своём бенчмарке из 600 правок. Модель-судья выбирала лучший вариант из нескольких, а команда считала, как часто её выбор совпадал с оценкой специалистов, признавших изображение пригодным. Для сравнения использовали модели вроде EditScore, дообученные на человеческих оценках правок.

Без записи проверки ни одна из семи языковых моделей не сравнялась с лучшей моделью, дообученной на оценках людей. С такой записью все семь превзошли каждую из дообученных моделей. Qwen3.8-27B выбирала пригодный результат в 81,3% случаев, а EditScore-72B — в 74,8%. По мнению исследователей, на выбор модели-судьи может сильнее влиять доступная ей информация, чем способ её обучения.

```figure
src: fig_2.jpg
caption: "Ошибки, которые языковая модель не замечает, просто глядя на изображение целиком, выявляются при увеличении фрагментов и анализе измеряемых характеристик изображения"
source: "Источник: [the-decoder.com](https://the-decoder.com/adobe-is-testing-how-well-ai-agents-can-use-editing-tools-like-a-photoshop-professional-would/)"
```

После каждого раунда EditAgent проверяет, не отменили ли последующие правки предыдущие. В примере из статьи просьба «впустить больше дневного света» случайно сделала прозрачным окно, которое до этого было матовым. Агент обнаружил конфликт и исправил его.

EditAgent улучшил редакторы с открытыми весами Qwen-Image-Edit-2511 и Flux-2-Klein-9B на трёх бенчмарках и обошёл семь других ИИ-агентов. На бенчмарке EdiVal вариант Qwen после третьего раунда редактирования немного превзошёл коммерческие модели Seedream 4.0 и GPT-Image-1.5. При этом системе нужно примерно в десять раз больше вычислений, чем одиночному редактору, а её результаты зависят от подключённых инструментов.

```figure
src: fig_3.jpg
caption: "При наличии данных проверки каждая протестированная стандартная языковая модель превосходит самую сильную дообученную модель оценки EditScore-72B, результат которой составляет 74,8 процента"
source: "Источник: [the-decoder.com](https://the-decoder.com/adobe-is-testing-how-well-ai-agents-can-use-editing-tools-like-a-photoshop-professional-would/)"
```

```figure
src: fig_4.jpg
caption: "Проверка после каждого этапа гарантирует, что последующие правки незаметно не отменят предыдущие изменения"
source: "Источник: [the-decoder.com](https://the-decoder.com/adobe-is-testing-how-well-ai-agents-can-use-editing-tools-like-a-photoshop-professional-would/)"
```

## Агент создаёт данные для обучения редакторов

Исследователи используют EditAgent и как источник обучающих данных. Поскольку система сохраняет только проверенные результаты, она создала около 26 000 примеров для обучения. Редакторы, дообученные на этих данных, показали лучшие результаты на всех трёх бенчмарках. А обучение на данных, напрямую созданных FLUX, напротив, ухудшило результаты FLUX. Со временем такие улучшения могут компенсировать высокие вычислительные затраты EditAgent.

В июне Adobe добавила ИИ-агентов в Photoshop, Premiere и другие приложения Creative Cloud, начав с публичной бета-версии. Пользователь описывает желаемый результат, а агент выполняет отдельные шаги. Умение выбирать подходящие инструменты и проверять собственную работу напрямую важно для продуктов Adobe.

Позже Black Forest Labs заменила универсальную модель, которую проверяли в статье. Новая Flux 3 Image Klein содержит 5,6 млрд параметров — меньше, чем Flux 2 Klein, — но, по внутренним тестам Black Forest Labs, превосходит все остальные модели с открытыми весами и даже коммерческую Flux 2 Pro.
