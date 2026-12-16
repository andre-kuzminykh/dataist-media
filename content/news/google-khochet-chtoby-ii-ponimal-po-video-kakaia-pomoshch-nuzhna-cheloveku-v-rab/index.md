---
lang: ru
title: Google хочет, чтобы ИИ понимал по видео, какая помощь нужна человеку в работе
teaser: Google и исследователи из Стэнфорда, Оксфорда и нескольких университетов США представили StreamVibe — видеоагента, который сам решает, когда заговорить. Его задача — наблюдать, например, как человек готовит или собирает мебель, и вмешиваться только при необходимости. StreamVibe рассчитан и на расплывчатые просьбы вроде «Помоги мне, если возникнут трудности». Испытания показывают, насколько сложно современным моделям выполнять такую задачу.
published_at: '2026-11-01T14:07:59.428117+00:00'
listed_at: '2026-11-01T14:08:16.902435+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/google-wants-video-ai-to-understand-what-people-need-as-they-workgoogle-researchers-are-teaching-a-video-assistant-when-to-offer-help/
has_cover: true
cover_ref: 3022453205425954718
translation: /news/google-trains-streamvibe-vl-to-know-when-video-needs-an-assistant/
related:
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
- /news/microsoft-predlagaet-dobrovolnoe-uvolnenie-chetverti-sotrudnikov-sokhraniaia-kom/
- /news/openai-privlekla-lish-11-mlrd-iz-zaplanirovannykh-30-mlrd-krupnye-investory-osty/
---

Большинство существующих видеоассистентов понимают чёткие команды — например, сообщить, когда закипит вода, — и редко замечают невысказанные намерения. Им также трудно отслеживать уже выполненные действия: из-за этого они повторяют советы или отвечают с опозданием. Если пользователь меняет просьбу на ходу, ассистент часто продолжает следовать первоначальной.

## Три части более внимательного ассистента

Чтобы измерить эту проблему, команда собрала бенчмарк примерно из 4 100 примеров: это более 183 часов записей повседневной жизни и работы с программами. Gemini 2.5 Flash предлагала, когда стоит помочь и что сказать, а четыре оценщика должны были единогласно одобрить каждый пример. В тесте три этапа: чёткие инструкции, расплывчатые цели и просьбы, которые меняются со временем. В одном сценарии человек разбирает игрушечный экскаватор, просит сообщать о ходе работы, а через три минуты вместо этого просит проверить качество.

```figure
src: fig_0.jpg
caption: "StreamVibe различает явно выраженные, невысказанные и меняющиеся намерения пользователя в ходе выполнения задачи"
source: "Источник: [the-decoder.com](https://the-decoder.com/google-wants-video-ai-to-understand-what-people-need-as-they-workgoogle-researchers-are-teaching-a-video-assistant-when-to-offer-help/)"
```

Затем исследователи обучили StreamVibe-VL — модель, которая, по-видимому, основана на Qwen3.5-9B от Alibaba. Каждую секунду она решает, промолчать или ответить. На втором этапе обучения с подкреплением модель учат сдерживаться, чтобы она не перебивала постоянно. Отдельная система памяти отслеживает невыполненные просьбы и завершённые шаги, но решение о том, говорить ли и что именно сказать, принимает сама модель.

```figure
src: fig_1.jpg
caption: "Отдельная система отслеживает запросы и статус задачи, а сама модель решает, когда и что сказать"
source: "Источник: [the-decoder.com](https://the-decoder.com/google-wants-video-ai-to-understand-what-people-need-as-they-workgoogle-researchers-are-teaching-a-video-assistant-when-to-offer-help/)"
```

## Все модели теряют нить разговора при непрерывной работе

По данным исследователей, StreamVibe-VL на 10,7% улучшает выбор времени ответа и его качество по сравнению с другими моделями. Система памяти, как предполагается, дополнительно повышает качество инициативного взаимодействия на 12,3% и сокращает число лишних вмешательств.

StreamVibe-VL заметно превосходит базовую модель и другие модели с открытыми весами, хотя принадлежащая Google Gemini 3.8 Flash показывает более высокие результаты в нескольких тестах. Как утверждают авторы, специализированное обучение не ухудшает общее понимание видео.

```figure
src: fig_2.jpg
caption: "Чем длиннее видео, тем значительно реже модели правильно выбирают момент для ответа; система в основном сокращает число ненужных прерываний"
source: "Источник: [the-decoder.com](https://the-decoder.com/google-wants-video-ai-to-understand-what-people-need-as-they-workgoogle-researchers-are-teaching-a-video-assistant-when-to-offer-help/)"
```

Когда моделям нужно лишь в отдельные моменты решить, уместно ли отвечать на запрос, они часто выбирают верно. Но при обработке целого видео, где приходится учитывать собственные предыдущие ответы, результаты всех проверенных систем резко падают: ошибки накапливаются, а один из ключевых показателей качества содержания ответов снижается до 61,5% с учётом истории самой системы. В видео длиннее пяти минут модели редко выбирают подходящий момент для ответа и особенно плохо отслеживают изменившиеся инструкции на протяжении долгого времени.

В примере из статьи и страницы проекта показан урок по превращению фотографии в чёрно-белое изображение в GIMP. Модель для сравнения JoyAI говорит, что готовое изображение уже сохранено, хотя пользователь ещё даже не открыл его. StreamVibe-VL подсказывает следующий шаг вовремя: выбрать «Цвета», а затем «Обесцветить». В пошаговом уроке по приготовлению рулетиков из тостового хлеба с джемом другие модели лишь описывают происходящее на экране — например, как хлеб расплющивают. StreamVibe-VL советует сначала срезать корочку.

```figure
src: fig_3.jpg
caption: "В то время как модели для сравнения часто лишь описывают происходящее в видео, StreamVibe предлагает конкретные следующие шаги"
source: "Источник: [the-decoder.com](https://the-decoder.com/google-wants-video-ai-to-understand-what-people-need-as-they-workgoogle-researchers-are-teaching-a-video-assistant-when-to-offer-help/)"
```

Исследователи признают, что реальные ситуации, вероятно, сложнее условий их теста. В дальнейшей работе команда изучит, как со временем влияют друг на друга предпочтения пользователя и окружающая обстановка.

Google уже некоторое время разрабатывает системы, которые активно анализируют видео. В сентябре компания представила для Gemini агентный анализ видео: модель сама выбирает, какие сцены изучить внимательнее. Недавно Google также показала Gemini 4 Argon, способную отслеживать длинные последовательности действий в видео с роботами и находить ошибки. Ассистент StreamVibe должен понимать, что происходит в каждый момент, и распознавать, когда его помощь действительно нужна.

В бенчмарке ProactiveBench модели часто гадают или отказываются отвечать вместо того, чтобы задать конкретный вопрос, если визуальной информации не хватает. Отдельный бенчмарк на понимание видео выявил серьёзные слабости в пространственных и временных рассуждениях. А исследователи Microsoft показали, что сам разговор может ухудшать работу автономных ИИ-агентов.

```video outside
src: "vid_0.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/google-wants-video-ai-to-understand-what-people-need-as-they-workgoogle-researchers-are-teaching-a-video-assistant-when-to-offer-help/)"
```
