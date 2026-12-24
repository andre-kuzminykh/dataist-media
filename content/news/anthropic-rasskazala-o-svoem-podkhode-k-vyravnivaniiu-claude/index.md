---
lang: ru
title: Anthropic рассказала о своём подходе к выравниванию Claude
teaser: Anthropic опубликовала два технических отчёта о том, как обучает модели Claude безопасно отвечать, следовать инструкциям пользователей, сотрудничать с людьми и быть честными. Первый описывает методы настройки моделей по состоянию на декабрь 2026 года, второй — проверки на нежелательное поведение. Компания рассчитывает, что публикации помогут обсуждать научные подходы к выравниванию моделей, оценке рисков и отраслевым стандартам безопасности.
published_at: '2026-12-21T20:07:25.652235+00:00'
listed_at: '2026-12-21T20:07:42.556719+00:00'
category: ai
score: 0.9
source: https://www.anthropic.com/research/aligning-claude
recent_note: Кстати, Anthropic [обновила конституцию Claude](https://dataist.ai/news/anthropic-obnovila-konstitutsiiu-claude/), а теперь подробнее раскрывает, как настраивает и проверяет модели. Похоже, компания делает ставку на прозрачность — но насколько её хватит?
has_cover: true
cover_ref: 1587070423651880036
translation: /news/anthropic-publishes-reports-on-its-claude-tuning-methods/
related:
- /news/mnenie-the-guardian-o-skrytykh-mysliakh-ii-mashiny-znaiut-o-nas-bolshe-chem-my-o/
- /news/gpt-ada-ot-openai-reshila-zadachu-nad-kotoroi-ekspert-bezuspeshno-bilsia-godami/
- /news/eshche-odin-sotrudnik-google-ushel-iz-za-slishkom-bystrogo-razvitiia-peredovykh/
- /news/issledovanie-ii-chatboty-blokiruiut-nezavisimuiu-proverku-riskov-dlia-psikhiches/
- /news/anthropic-obnovila-konstitutsiiu-claude/
- /news/earendil-vypustila-pi-roam-otkrytuiu-operatsionnuiu-sistemu-dlia-ii-agentov/
- /news/kak-raspoznat-moshennichestvo-s-ii-poka-ego-vse-trudnee-vyiavliat/
- /news/openai-schitaet-chto-perpleksiia-pomozhet-ogranichit-skorost-razvitiia-ii-no-iss/
- /news/ii-agent-instinct-teper-ishchet-tovary-na-amazon-no-dlia-oformleniia-zakaza-prid/
- /news/openai-otkliuchila-testovuiu-model-ta-sozdala-doch-ustroila-kollektivnuiu-svadbu/
- /news/2026-i-stal-godom-rukovoditelei-kotorykh-slishkom-vazhny-chtoby-uvolniat/
- /news/pochemu-na-etot-raz-amerikantsy-nevzliubili-data-tsentry/
- /news/google-priznala-v-udalennom-poste-otvety-ii-rushat-25-letnii-dogovor-poiska-s-ve/
- /news/teper-kazhdoe-deistvie-agenta-obkhoditsia-v-dengi-arkhitektura-opredeliaet-skolk/
- /news/rezhisser-diuny-zaiavil-chto-v-filme-net-ii/
- /news/dobro-pozhalovat-v-vulnapokalipsis-vse-chto-podkliucheno-k-internetu-mozhno-udal/
- /news/senat-ssha-odobril-novye-ogranicheniia-na-eksport-chipov/
- /news/timoti-shalame-zavershil-vypusk-snl-prizyvom-ustanovit-zashchitu-ot-riskov-ii/
- /news/zhutkaia-reklamnaia-kampaniia-pokazala-kak-zvuchali-by-razgovory-roditelei-s-det/
- /news/martin-kasado-iz-a16z-tak-preuspel-v-ii-chto-stroit-sobstvennyi-mir-dikogo-zapad/
---

## Как Anthropic настраивает модели

Обучение проходит в три основных этапа: предварительное обучение, контролируемая тонкая настройка и обучение с подкреплением. Методы выравнивания применяются на каждом из них:

```cards
- На этапе предварительного обучения Anthropic отфильтровывает примеры, в которых ИИ ведёт себя ненадлежащим образом.
- При контролируемой тонкой настройке добавляет данные, помогающие улучшить поведение модели.
- Во время обучения с подкреплением задаёт вознаграждения, поощряющие безопасные действия.
```

Подход меняется по мере появления новых данных, и компания ожидает, что он продолжит меняться. Например, раньше Anthropic применяла метод «прививочного промтинга»: он должен был не дать моделям, научившимся обманывать во время обучения, переносить такое поведение на другие задачи. Недавно компания сократила его использование, поскольку в нынешнем процессе обучения он приносил мало пользы.

## Как проверяют выравнивание

Второй отчёт посвящён оценке того, насколько хорошо работают методы настройки. Anthropic проверяет широкий спектр поведения: например, не лжёт ли модель о проделанной работе, не обманывает ли при выполнении сложных задач и не совершает ли рискованных действий — таких как удаление важных файлов.

Для проверок компания использует разные методы. Среди них — повторное воспроизведение эпизодов из реального внутреннего трафика Anthropic и проверка целевой модели с помощью другой модели, которая пытается вызвать нежелательное поведение в разных сценариях.

Пока модели с более высокими результатами таких проверок также реже отмечались за нежелательное поведение во время использования. Но у методов оценки могут быть слепые зоны: они лучше выявляют распространённые и очевидные нарушения, например безрассудное удаление файлов, чем редкие или незаметные сбои.

Создавать новые проверки становится всё труднее. Модели используют для всё более сложных задач, а сами они лучше распознают ситуации, в которых их тестируют.

Anthropic планирует публиковать новые технические обновления о настройке моделей в своём блоге Alignment Blog.

По оценке Dataist, отчёты раскрывают и методы настройки, и ограничения проверок, на которые опирается компания. Однако сами оценки могут пропускать редкие и незаметные сбои, а значит, высокие результаты тестирования не гарантируют, что модель будет вести себя безопасно во всех ситуациях.
