---
lang: ru
title: Anthropic разрабатывает систему для подтверждения подлинности моделей ИИ
teaser: Anthropic работает над открытой системой FlashProve, которая должна криптографически подтверждать, какая модель ИИ создала конкретный ответ. Такой способ проверки позволит пользователям убедиться, что они получили результат именно от той модели, которую ожидали. Исследователи также опубликовали техническую спецификацию и рабочий код на GitHub, но внедрять систему в Anthropic или других лабораториях пока не планируют.
published_at: '2026-11-03T23:07:24.126077+00:00'
listed_at: '2026-11-03T23:07:36.630081+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/11/03/anthropic-is-working-on-a-system-to-prove-ai-models-identity/
has_cover: true
cover_ref: 2748940781043486023
translation: /news/anthropic-is-developing-a-way-to-verify-which-model-produced-a-response/
related:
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
- /news/za-pokornostiu-zvezd-ii-kompaniiam-stoit-mrachnaia-prichina/
- /news/google-otkliuchit-poisk-dlia-shkol-zapreshchaiushchikh-ii/
- /news/apple-ogranichila-dostup-k-prilozheniiam-dlia-znakomstv-i-ii-kompanonam-polzovat/
- /news/openai-naniala-byvshego-ministra-armii-ssha-rasshiriaia-podderzhku-obeikh-partii/
- /news/vse-bolshe-priznakov-togo-chto-ii-sokrashchaet-zaniatost-na-rynke-truda/
- /news/nvidia-podtalkivaet-oblachnykh-klientov-k-sokrashcheniiu-biznesa-s-kitaem/
- /news/message-threads-ot-anthropic-sokrashchaet-vremia-do-pervogo-tokena-na-35-v-dlinn/
- /news/samaia-griaznaia-elektrostantsiia-britanii-mozhet-zapitat-krupneishii-v-strane-i/
- /news/kak-obratnaia-teoriia-igr-mozhet-uderzhat-ii-agentov-v-ramkakh/
---

## Как работает FlashProve

FlashProve создаёт проверяемое доказательство того, что результат получен от определённой модели. По замыслу разработчиков, это будет похоже на цифровую подпись электронного письма: получатель сможет проверить, кто именно отправил сообщение, а пользователь — какая модель сформировала ответ.

Система должна противостоять подмене одной модели другой. В том числе она может помешать лаборатории, которая создала и запустила модель, незаметно заменить её более дешёвой, чтобы сократить расходы, или более дорогой — чтобы завысить показатели.

FlashProve также может помочь проверять заявления сторонних компаний о том, какая модель выполнила задачу. Например, разработчик может утверждать, что проверил библиотеку программного обеспечения на уязвимости с помощью передовой модели для кибербезопасности. Компания — что её бизнес-план одобрила подходящая модель. Система должна дать пользователю возможность проверить такие утверждения.

## Отпечатки без раскрытия весов

Для работы FlashProve лабораториям нужно публиковать «отпечаток» каждой выпущенной модели. Его можно будет сопоставить с конкретным результатом и проверить криптографически.

Отпечаток не раскрывает веса модели — внутренние числовые параметры, которые определяют её поведение. Их сохраняют в тайне, в частности, Anthropic и OpenAI. Поэтому лаборатории смогут публиковать отпечатки, не раскрывая веса, и применять систему в том числе к коммерческим моделям.

Разработчики также проектируют FlashProve как лёгкую систему, чтобы проверку можно было проводить на локальном устройстве.

```steps cols=3
Публикация отпечатка модели
Сопоставление с ответом
Криптографическая проверка
```

## Исследование продолжается

Вместе с объявлением исследователи выложили на GitHub подробную техническую спецификацию и рабочий код для разных частей системы. Материалы доступны по лицензии с открытым исходным кодом.

Разработка FlashProve продолжается. Anthropic подчёркивает, что опубликованные результаты отражают промежуточную работу, а не завершённую исследовательскую программу. Компания не объявляла о планах внедрять систему ни у себя, ни в других лабораториях; исследователи надеются, что другие специалисты изучат опубликованные материалы и смогут их улучшить.

По оценке Dataist, FlashProve предлагает способ проверять происхождение ответов, не раскрывая веса коммерческих моделей. Пока это исследовательская разработка: сроков внедрения нет, а её практическая применимость зависит от того, будут ли лаборатории публиковать отпечатки своих моделей.
