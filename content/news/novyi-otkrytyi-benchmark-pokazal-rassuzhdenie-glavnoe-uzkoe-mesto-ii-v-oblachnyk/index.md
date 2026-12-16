---
lang: ru
title: 'Новый открытый бенчмарк показал: рассуждение — главное узкое место ИИ в облачных операциях'
teaser: 'CloudOpsBench — открытый бенчмарк для проверки ИИ-агентов на типичных задачах облачного DevOps: от исправления сервисов и удаления ресурсов до ограничения доступа, установки обновлений и закрытия проектов. В версии 1.0 — 45 задач для AWS, подготовленных опытными инженерами DevOps. Лучший результат показала Claude Fable 5.1 — 60%, GPT-6 Astra решила 53% задач. По данным команды Мичиганского университета под руководством Энг Чэня, около 80% ошибок связаны с рассуждением: агенты неверно оценивают масштаб задачи, проверяют не все нужные сервисы или останавливаются раньше времени. Ещё примерно 20% ошибок — неправильные действия, некоторые из которых могут необратимо повредить инфраструктуру.'
published_at: '2026-11-04T17:12:44.756338+00:00'
listed_at: '2026-11-04T17:12:59.290868+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/new-open-source-benchmark-reveals-reasoning-as-the-biggest-bottleneck-for-ai-in-cloud-operations/
has_cover: true
cover_ref: 2621906203339481636
translation: /news/a-new-benchmark-finds-reasoning-is-ais-main-cloud-operations-bottleneck/
related:
- /news/kak-nvidia-factory-operations-blueprint-koordiniruet-ii-agentov-pri-rassledovani/
- /news/pravitelstvu-albaneze-grozit-povtorenie-skandala-robodebt-iz-za-algoritmov-i-ii/
- /news/britanskie-vlasti-obeshchali-ekonomike-ps400-mlrd-ot-ii-eta-tsifra-v-osnovnom-vz/
- /news/byvshii-top-menedzher-meta-nazval-ii-agenta-muse-bezumnym-riskom-dlia-privatnost/
- /news/khoroshie-pesiki-mrachnyi-antiutopicheskii-vzlet-robotov-sobak/
- /news/canva-sokratit-ili-perevedet-na-drugie-mesta-bolee-1-200-sotrudnikov-v-ramkakh-m/
- /news/data-tsentry-perekhodiat-na-starye-aviatsionnye-dvigateli-poka-podkliuchenie-k-e/
- /news/aktsii-tekhnologicheskikh-kompanii-ssha-otygrali-poteri-posle-rasprodazhi-iz-za/
- /news/anthropic-razrabatyvaet-sistemu-dlia-podtverzhdeniia-podlinnosti-modelei-ii/
- /news/krestnyi-otets-ii-dzheffri-khinton-vozmozhno-liudiam-bylo-by-luchshe-bez-ii/
- /news/ballistic-ventures-teda-shliaina-ishchet-490-mln-na-novye-fondy-na-fone-buma-kib/
- /news/google-polzovatsia-poiskom-bez-ii-nevozmozhno/
- /news/openai-gpt-6-astra-sproektirovala-ustroistvo-s-nulia-menshe-chem-za-nedeliu/
- /news/za-rekordnym-kvartalom-palantir-skryvaetsia-trevozhnyi-signal/
- /news/razvitie-bolshikh-iazykovykh-modelei-operezhaet-issledovaniia-prizvannye-ego-obi/
- /news/ii-startap-fal-udvoil-otsenku-do-16-mlrd-na-fone-rastushchego-sprosa/
- /news/sem-altman-khvastaetsia-ii-uzhe-umnee-samykh-vydaiushchikhsia-uchenykh-issledova/
- /news/novaia-vkladka-netflix-na-baze-ii-podberet-chto-posmotret-pod-nastroenie/
- /news/anthropic-predstavila-instrument-s-kotorym-nachalnik-mozhet-sledit-za-vashimi-ch/
- /news/ii-agenty-upravliaiut-teleskopom-allen-telescope-array-i-ishchut-vnezemnoi-razum/
---

```figure
src: fig_0.jpg
caption: "Ни одна модель не справляется со всеми задачами, и в большинстве случаев узким местом оказывается способность рассуждать"
source: "Источник: [the-decoder.com](https://the-decoder.com/new-open-source-benchmark-reveals-reasoning-as-the-biggest-bottleneck-for-ai-in-cloud-operations/)"
```

## Где ошибаются агенты

CloudOpsBench проверяет, могут ли агенты выполнять задачи в облаке, а не только знать, как они решаются. Результаты показывают, что даже лучшие модели не справляются со значительной частью заданий: Claude Fable 5.1 выполнила 60%, а GPT-6 Astra — 53%.

Команда под руководством Энг Чэня из Мичиганского университета связывает основную долю провалов с рассуждением. Примерно в 80% случаев агент неверно определяет, насколько широко нужно проверять систему, пропускает важные сервисы или завершает работу до того, как задача действительно решена. Около 20% ошибок возникают из-за неверных действий; некоторые из них способны привести к необратимым последствиям для инфраструктуры.

## Проверка в AWS и планы развития

Все задания выполняются одинаково в реальном облаке AWS и в его эмуляторе. Авторы планируют расширить бенчмарк, добавив поддержку GCP, Azure и OCI. Проект опубликован на GitHub под лицензией Apache 2.0; вместе с ним доступен подробный анализ ошибок.

По оценке Dataist, результаты CloudOpsBench показывают, что успех в облачных операциях зависит не только от правильности отдельных действий: агенту нужно проверить весь контекст задачи и убедиться, что работа завершена. При этом примерно пятая часть ошибок связана именно с неверными действиями, некоторые из которых могут повредить инфраструктуру без возможности восстановления.
