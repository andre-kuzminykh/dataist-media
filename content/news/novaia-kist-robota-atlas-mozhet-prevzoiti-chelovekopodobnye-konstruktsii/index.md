---
lang: ru
title: Новая кисть робота Atlas может превзойти человекоподобные конструкции
teaser: Boston Dynamics представила новую кисть для робота Atlas. Предыдущая версия с тремя пальцами умела выполнять необычные для машины задачи, но не подходила для выпуска десятков и сотен тысяч экземпляров. В новой конструкции компания поставила в приоритет надёжность, прочность и доступную стоимость. Кисть не похожа на человеческую, зато рассчитана на массовое производство и ремонт, а её форму можно использовать для обучения на человеческих демонстрациях.
published_at: '2026-10-01T15:11:58.269675+00:00'
listed_at: '2026-10-01T15:12:15.772413+00:00'
category: robotics
score: 0.9
source: https://spectrum.ieee.org/robust-robot-hand
has_cover: true
cover_ref: 10131987680101090892
translation: /news/boston-dynamics-redesigns-atlass-hand-for-mass-production/
related:
- /news/anthropic-dobivaetsia-prava-obuchat-modeli-na-kontente-iz-avstralii-s-vozmozhnos/
- /news/startap-v-sfere-kiberbezopasnosti-nashel-bolee-13-000-skrinshotov-iz-vnutrennikh/
- /news/vysokopostavlennyi-rukovoditel-bbc-posmotrel-polnostiu-sozdannyi-ii-epizod-dokto/
- /news/photon-ustroila-pokhorony-mobilnykh-prilozhenii-teper-u-nee-est-45-mln-chtoby-za/
- /news/ii-obygral-silneishego-igroka-v-stratego-pokonchiv-s-odnim-iz-poslednikh-oplotov/
- /news/satlyt-osnovannaia-byvshim-prodakt-menedzherom-google-i-spacex-privlekla-8-mln-n/
- /news/openai-presekla-kampaniiu-po-krazhe-rassuzhdenii-svoikh-modelei-no-na-azure-ulov/
- /news/analitiki-preduprezhdaiut-data-tsentry-mogut-stat-bomboi-zamedlennogo-deistviia/
- /news/kak-stareishii-ii-startap-pytaetsia-zashchitit-sebia-ot-puzyria-iznutri/
- /news/ii-nauchilsia-chitat-mysli-i-vosstanavlivat-uvidennoe-po-snimkam-mozga/
- /news/ii-chat-boty-snimaiut-khidzhaby-s-izobrazhenii-musulmanok-po-prosbe-polzovatelei/
- /news/zabudte-o-sverkhrazume-iz-za-oshibki-ii-v-etom-mesiatse-mir-edva-ne-okazalsia-na/
- /news/barclays-masshtabiruet-claude-chtoby-modernizirovat-rabotu-i-uluchshit-obsluzhiv/
- /news/znakomtes-robot-kotoryi-zabotitsia-o-74-letnei-vere-u-nee-doma/
- /news/golosovoi-ii-startap-elevenlabs-udvoil-otsenku-do-22-mlrd/
- /news/kak-ii-mozhet-rezko-usilit-ugrozy-vyboram-v-iugo-vostochnoi-azii/
- /news/novye-tovarnye-rekomendatsii-instinct-vyzyvaiut-u-chasti-polzovatelei-ottorzheni/
- /news/gevin-niusom-podpisal-zakony-zashchishchaiushchie-rabotnikov-kalifornii-ot-ugroz/
- /news/glava-khedzh-fonda-pozhertvoval-carnegie-mellon-university-3-mlrd-istoricheskii/
- /news/sekret-destro-ai-soglasovat-rabotu-liudei-i-robotov/
---

## Почему кисть не похожа на человеческую

На фоне почти пугающе человекоподобных кистей других компаний, создающих гуманоидных роботов, новая кисть Atlas выглядит неуклюжей. Некоторые роботы с более похожими на человеческие руками впечатляюще справляются с ловкими манипуляциями. Впечатляют и сами движения: тонкие, плавные механические копии человеческих рук выглядят как научная фантастика. Отчасти так и есть.

«При разработке кисти приходится идти на жёсткие компромиссы», — рассказал IEEE Spectrum Альберто Родригес, директор по поведению роботов в Boston Dynamics. По его словам, многие современные конструкции жертвуют надёжностью и простотой производства. Если уместить всё необходимое для работы в корпусе человеческой кисти, результат, как правило, будет хрупким или дорогим — а часто и тем и другим сразу. Пока такие кисти подходят главным образом для исследований и демо.

При разработке новой кисти Boston Dynamics пошла на компромиссы, чтобы получить конструкцию, которая:

```cards
- способна выполнять множество полезных задач, в том числе работать с инструментами;
- прочна и надёжна;
- поддаётся точному компьютерному моделированию;
- пригодна для массового производства и ремонта при стабильно низкой стоимости;
- достаточно близка по форме к человеческой руке, чтобы обучать робота на человеческих демонстрациях.
```

Внешнее сходство с человеческой кистью в этот список не вошло. Родригес объяснил, что отказаться от мизинца было просто: его команда провела день, примотав мизинцы к безымянным пальцам, и согласилась, что так будет лучше.

Но зачем тогда добавлять четвёртый палец, если предыдущая версия обходилась тремя? Дело не только в ещё одном пальце: конструкцию полностью переработали, почти вдвое увеличив число степеней свободы — с 7 до 13.

```figure
src: fig_0.jpg
source: "Источник: [spectrum.ieee.org](https://spectrum.ieee.org/robust-robot-hand)"
```

«Мы добавили пальцам возможность расходиться в стороны: один палец должен уметь двигаться относительно другого. Ещё нужно было предусмотреть захват рукоятки инструмента с курком», — рассказал Родригес. Это важно для работы с распространёнными инструментами, например дрелями и сварочными горелками. По его словам, в Boston Dynamics считают, что кисть сможет выполнять все необходимые задачи в обозримом будущем.

Пальцы новой кисти могут расходиться шире, чем у человека. Родригес отметил, что с помощью обучения с подкреплением можно находить полезные способы использовать эти дополнительные движения, превосходящие человеческие возможности.

## Конструкция для надёжности и выпуска

Надёжность, возможность массового производства и стоимость связаны между собой. В кисти Atlas всего 13 степеней свободы — меньше, чем у других, более человекоподобных конструкций. Поэтому Boston Dynamics может использовать меньше приводов, но сделать их крупнее и мощнее.

Приводы встроены непосредственно в суставы по схеме прямого привода. Передача позволяет двигателям проворачиваться под внешним усилием и реагировать на силу и контакт. Каждый блок привода выполнен отдельным модулем, который легко заменить. Между суставами нет хрупких сухожилий или тросов, которые могут растянуться и порваться.

«Сейчас мы выясняем, что нужно изменить в деталях конструкции, чтобы производить 100 000 таких кистей в год», — сказал Родригес.

Не все компании, разрабатывающие гуманоидных роботов, выберут такие же компромиссы, как Boston Dynamics: в конструкции кистей остаётся место для разных решений. Но для массового выпуска гуманоидов с руками придётся принять непростые ограничения, чтобы выполнить обещания отрасли.
