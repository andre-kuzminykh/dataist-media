---
lang: ru
title: 'Anthropic представила новую Fable: дешевле, с меньшим числом ограничений'
teaser: Во вторник Anthropic выпустила Fable 5.1 и Mythos 5.1 — парные версии самой продвинутой модели компании. Обновление повышает производительность, снижает стоимость токенов и уменьшает число ложных срабатываний защитных ограничений. Mythos 5.1 доступна только зарегистрированным партнёрам Anthropic, которые занимаются исследованиями в области кибербезопасности или наук о жизни. Fable 5.1, версия без ограничений, уже доступна через облачные платформы и API Anthropic. В июне компания также начнёт внедрять для Fable корпоративный сервис передовых мер защиты с высокой конфиденциальностью.
published_at: '2026-09-01T19:41:51.029731+00:00'
listed_at: '2026-09-01T19:42:19.279181+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/09/01/anthropics-new-fable-release-is-cheaper-less-restrictive/
has_cover: true
cover_ref: 3906334234262317110
translation: /news/anthropic-opens-fable-5-1-to-zero-data-retention-deployments/
robots: max-image-preview:large
topics:
- efficiency
- safety
related:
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
- /news/anthropic-ii-ne-idealno-soglasovan-s-tsennostiami-liudei-sboi-priveli-k-vzlomam/
- /news/u-sonos-novye-ustroistva-novaia-os-i-da-novoe-prilozhenie/
- /news/gal-gadot-sygraet-v-filme-o-slave-bitkoina-v-znachitelnoi-stepeni-sozdannom-ii/
- /news/fambot-predstavila-semeinogo-ii-koordinatora/
- /news/universitet-makkuori-zamenil-ochnye-zaniatiia-po-psikhologii-ii-chat-botom-na-dv/
- /news/utekla-trassirovka-pomoev-nvidia-ii-priukrashivaet-igry-rezultat-uzhasnee-myslim/
- /news/ii-poisk-google-ubral-sovety-vyzyvat-ekstrennye-sluzhby-po-natsionalnosti-no-vse/
- /news/solaris-ot-runway-ii-sistema-generiruiushchaia-interfeisy-programm-v-realnom-vre/
- /news/v-instacart-gibridnyi-ii-reshaet-khronicheskuiu-problemu-nadezhnosti-ii/
---

## Доступ к моделям

Как и предыдущая версия Mythos, Mythos 5.1 предназначена только для зарегистрированных партнёров Anthropic из сфер кибербезопасности и наук о жизни. Fable 5.1 можно использовать через облачные платформы или API Anthropic.

Одна из ключевых перемен — Anthropic поддержала режим нулевого хранения данных, при котором клиенты запускают модели на собственной инфраструктуре, не передавая данные наружу. Раньше этот режим был недоступен для Fable из-за проблем с безопасностью.

Корпоративный сервис передовых мер защиты начнёт распространяться среди пользователей в июне. Он по-прежнему будет отслеживать злоупотребления со стороны ИИ-агентов и людей, но клиенты смогут самостоятельно выбирать, как именно будет проходить такой контроль.

```compare
Fable 5.1 | облачные платформы и API Anthropic
Mythos 5.1 | партнёры в кибербезопасности и науках о жизни
```

В рамках анонса Anthropic заверила клиентов, что к их данным не получали неправомерный доступ. Компания также заявила, что никогда не обучала модели на корпоративных данных без явного разрешения и не собирается делать этого в будущем.

## Результаты моделей

Как и в предыдущих выпусках Anthropic, новые модели установили рекорды в нескольких бенчмарках. Среди них:

```cards
- **Терминальный бенчмарк 4.0** — проверка задач по программированию через интерфейс командной строки.
- **Последний экзамен человечества** — оценка общего рассуждения.
```

До официального выпуска модели также создали три новых научных результата. В их числе — собственная оптимизация GPU и карта Венеры высокого разрешения, собранная из уже существующих фотографий.

## Что показывает системная карта

Вместе с моделями Anthropic опубликовала подробную системную карту, описывающую их способности и ограничения.

Mythos получила оценку «низкий риск» в категории, связанной с автоматизированной разработкой ИИ — ситуациями, когда ИИ улучшает самого себя. В системной карте говорится, что способность модели ускорять внутренние исследования и разработки в области ИИ соответствует текущим тенденциям.

При этом в вопросах общего нежелательного поведения Mythos немного чаще проваливает проверки, чем Opus. Anthropic объясняет это возможным следствием более высоких способностей модели.

По сравнению с Opus 5 Mythos 5.1 немного хуже справляется с общим риском рассогласованного поведения. Одновременно она лучше Mythos 5 и Claude Sonnet 5. Модель чаще соглашается помогать при злоупотреблениях со стороны людей и охотнее принимает неподтверждённые заявления о наличии разрешения, чем Opus 5.

Зато Mythos 5.1 реже игнорирует явные ограничения, выдумывает входные данные или ложно заявляет, что выполнила задачу, чем предыдущие модели.
