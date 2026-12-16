---
lang: ru
title: 'OpenMobile-2 доказал: открытые ИИ-агенты для смартфонов могут соперничать с закрытыми моделями'
teaser: 'Проект OpenMobile-2 обучает открытых ИИ-агентов для смартфонов в среде с более чем 110 симулированными приложениями. Исследователи выяснили, что разнообразие приложений важнее объёма данных: при одинаковом объёме обучения доля успешных задач в незнакомых приложениях выросла с 60,7% до 67,5%. На реальных устройствах Android старшая модель набрала 59,6 балла в SPA-Bench — это лучший результат среди открытых моделей.'
published_at: '2026-10-25T07:09:00.250192+00:00'
listed_at: '2026-10-25T07:09:13.067657+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/openmobile-2-proves-open-source-smartphone-agents-can-rival-proprietary-models/
has_cover: true
cover_ref: 2536435943992110508
translation: /news/openmobile-2-finds-app-variety-matters-more-than-training-volume/
related:
- /news/sinteticheskii-dvoinik-pochemu-futbolist-sbornoi-avstralii-krishtian-volpato-sta/
- /news/troe-uvolennykh-issledovatelei-po-bezopasnosti-openai-govoriat-chto-im-tak-i-ne/
- /news/esli-zastavit-vybrat-ii-model-grok-podderzhivaet-respublikantsev-a-model-openai/
- /news/ii-srazu-povyshaet-effektivnost-mladshikh-patentnykh-iuristov-no-mozhet-nezametn/
- /news/novaia-ii-model-block-dessa-obuchalas-tolko-na-chelovecheskoi-rechi-i-raspoznaet/
- /news/banki-gotoviatsia-k-posledstviiam-bespretsedentnoi-katastrofy-vyzvannoi-ii/
- /news/my-rassledovali-character-ai-i-obnaruzhili-nastoiashchii-koshmar-teper-kompaniia/
- /news/istoriia-s-php-pokazyvaet-kak-ii-delaet-uiazvimosti-opasnee-dlia-ekspluatatsii/
- /news/milliardery-ot-ii-vlivaiut-dengi-v-politiku-chtoby-vliiat-na-vybory-no-eto-obora/
- /news/data-tsentr-po-sosedstvu-na-peredovoi-novoi-bitvy-davida-s-goliafom-v-mire-tekhn/
- /news/za-kulisami-sovet-direktorov-meta-sporit-s-markom-tsukerbergom-iz-za-ego-nekontr/
- /news/dzhon-khili-obeshchaet-zadeistvovat-biudzhet-chtoby-ukrepit-bezopasnost-velikobr/
- /news/novaia-norma-ii-obnaruzhil-opasnuiu-uiazvimost-na-70-saitov-v-mire/
- /news/openai-bolshe-ne-budet-obuchat-modeli-na-zhivom-internete-iz-za-sereznykh-riskov/
- /news/v-tretem-sezone-goluboi-planety-ostaviat-bolee-mutnye-kadry-chtoby-dokazat-ikh-p/
- /news/glavnyi-khit-rozhdestvenskikh-prodazh-dzhensen-khuang-igraet-s-ocharovatelnymi-r/
- /news/claude-code-protiv-obolochki-na-100-strok-rezultat-odinakovyi/
- /news/novaia-biznes-model-ii-glavnyi-siurpriz-muse-ot-meta/
- /news/anthropic-ee-nevypushchennaia-model-moshchnee-mythos-5-1-i-luchshe-soglasovana-s/
- /news/kitaiskaia-model-kimi-k3-1-pro-vplotnuiu-priblizilas-k-claude-opus-5-5/
---

Одного увеличения объёма данных недостаточно, чтобы улучшить работу ИИ-агентов со смартфонами. При том же объёме обучения важнее, сколько разных приложений агент успел изучить.

Агенты, которые самостоятельно работают с приложениями, учатся главным образом на практике. Но нужные для обучения данные в основном находятся у крупных компаний. Поэтому открытые модели отстают, пишут исследователи из Нанкинского университета, компании SenseTime и нескольких других университетов.

OpenMobile-2 должен помочь сократить этот разрыв. Команда выпускает две модели агентов: на базе Qwen3.5 с 9 миллиардами параметров и Qwen3.6 с 27 миллиардами параметров. Вместе с ними исследователи публикуют среду обучения, данные и инструкции для воспроизведения эксперимента. По словам авторов, модель входит в число лидеров среди современных агентов для смартфонов.

## Зачем воссоздавать приложения

Обучать агента на реальных приложениях сложно: нужны учётные записи, настоящие покупки обходятся дорого, а состояние приложений нельзя сбросить. Поэтому исследователи воссоздали 35 популярных в основном в Китае приложений, среди которых Taobao, JD, DiDi и Meituan, а также Slack и Google Drive, которыми пользуются по всему миру. Вместе с уже существующими симуляциями и приложениями в эмуляторе Android эта среда охватывает более 110 приложений.

Проверяющие сравнивали воссозданные приложения с оригиналами и дорабатывали их, пока рабочие сценарии и интерфейсы не совпадали. Заказы, бюджеты и планы поездок сохраняются между сеансами, а данные можно передавать между приложениями через буфер обмена. Каждая симуляция автоматически возвращается к исходному состоянию. Агент видит только снимки экрана и не имеет доступа к внутренним данным приложений — так имитируется взаимодействие обычного пользователя.

```html
<figure class="my-10 md:my-14 fade-in max-w-4xl mx-auto w-full"><div class="arxiv-chart flex flex-col items-center"><img src="https://dataist.ai/news/openmobile-2-dokazal-otkrytye-ii-agenty-dlia-smartfonov-mogut-sopernichat-s-zakr/fig_0.jpg" alt="В гибридном режиме агент сочетает обычные действия на экране с функциями, которые приложение предоставляет напрямую в качестве инструментов" class="w-full object-contain rounded-lg">
<p class="text-sm md:text-base text-gray-800 dark:text-gray-300 mt-5 text-center font-mono max-w-3xl leading-relaxed">В гибридном режиме агент сочетает обычные действия на экране с функциями, которые приложение предоставляет напрямую в качестве инструментов</p><figure class="my-10 md:my-14 fade-in max-w-4xl mx-auto w-full"><div class="arxiv-chart flex flex-col items-center"><img src="https://dataist.ai/news/openmobile-2-dokazal-otkrytye-ii-agenty-dlia-smartfonov-mogut-sopernichat-s-zakr/fig_1.jpg" alt="Для каждого пересобранного приложения исследователи заранее определяют, какое действие изменяет какое состояние, а затем автоматически проверяют результат" class="w-full object-contain rounded-lg"><p class="text-sm md:text-base text-gray-800 dark:text-gray-300 mt-5 text-center font-mono max-w-3xl leading-relaxed">Для каждого пересобранного приложения исследователи заранее определяют, какое действие изменяет какое состояние, а затем автоматически проверяют результат</p><p class="text-xs md:text-sm text-gray-500 dark:text-gray-400 mt-2 text-center font-mono">Источник: <a href="https://the-decoder.com/openmobile-2-proves-open-source-smartphone-agents-can-rival-proprietary-models/" target="_blank" rel="noopener nofollow" class="underline hover:no-underline">the-decoder.com</a></p></div></figure>
<p class="text-xs md:text-sm text-gray-500 dark:text-gray-400 mt-2 text-center font-mono">Источник: <a href="https://the-decoder.com/openmobile-2-proves-open-source-smartphone-agents-can-rival-proprietary-models/" target="_blank" rel="noopener nofollow" class="underline hover:no-underline">the-decoder.com</a></p>
</div></figure>
```

На основе этой среды команда создала около 11 600 примеров рабочих сценариев и более 2 000 практических заданий с автоматической проверкой результата. Примеры генерировала Gemini 3.1 Pro от Google, использованная как модель-учитель. Получается, OpenMobile-2 в некоторой степени учится на закрытой системе.

## Результаты на реальных смартфонах

Обе модели улучшили результаты на известных бенчмарках. В AndroidWorld старшая модель поднялась с 67,1 до 79,9 балла, а младшая — с 54,3 до 74. Предыдущая версия, OpenMobile-1, набрала в том же тесте 64,7 балла. В более сложном бенчмарке MobileWorld, где задания длиннее и охватывают несколько приложений, результат старшей модели вырос с 35,9 до 50,4 балла.

```figure
src: fig_2.jpg
caption: "OpenMobile-2-27B набирает 79,9 балла в AndroidWorld и уступает только Gemini 3.1 Pro в SPA-Bench на реальных устройствах"
source: "Источник: [the-decoder.com](https://the-decoder.com/openmobile-2-proves-open-source-smartphone-agents-can-rival-proprietary-models/)"
```

Самый заметный рост исследователи получили на реальных устройствах Android: результат старшей модели в SPA-Bench увеличился с 31,9 до 59,6 балла. По словам команды, это лучший показатель среди открытых моделей.

```figure
src: fig_3.jpg
caption: Большее разнообразие приложений в обучающей выборке повышает эффективность на незнакомых приложениях. После гибридного обучения модели чаще решают задачи с помощью инструментов и тратят на это меньше шагов
source: "Источник: [the-decoder.com](https://the-decoder.com/openmobile-2-proves-open-source-smartphone-agents-can-rival-proprietary-models/)"
```

Разнообразие обучающей среды оказалось важнее общего объёма данных. Исследователи оставили объём данных неизменным и увеличили только число приложений, с которыми практиковался агент. Доля успешных задач в незнакомых приложениях выросла с 60,7% до 67,5%. При одинаковом бюджете данных разнообразие приложений оказалось полезнее дополнительных примеров из нескольких приложений.

Обучение с подкреплением дало лишь небольшой прирост, в основном в средах, похожих на обучающие. В AndroidWorld старшая модель после такого обучения даже показала немного худший результат: 79,9 балла вместо 80,8.

## Прямые команды помогают обходить меню

В экспериментальной части исследования агенты не ограничиваются касаниями и свайпами. Более 50 симулированных приложений поддерживают прямые команды, например «добавить в корзину»: с ними агенту не нужно проходить через меню. Он может свободно переключаться между командами и обычной навигацией в зависимости от доступных возможностей.

Без специального обучения это почти не помогает: модели обычно не замечают быстрые команды. После обучения агенты начинают использовать их эффективно — решают до 10,3 процентного пункта больше задач и делают примерно на пять шагов меньше. По словам исследователей, этот навык также переносится на инструменты, с которыми модели не сталкивались во время обучения.

На позднем этапе обучения с подкреплением агент получал дополнительное поощрение, если за попытку хотя бы раз использовал прямую команду. При этом награда всё равно зависела от того, выполнено ли задание. Если агент заявлял об успехе, которого на самом деле не было, его штрафовали. Пока такие интерфейсы есть только в симулированных приложениях; сами исследователи называют этот подход экспериментальным.

Часть результатов получена на собственном бенчмарке команды из 215 заданий. Почти половина из них охватывает несколько приложений. Выполнение проверяет не языковая модель, а программа: она сравнивает сохранённые данные приложения до и после каждой попытки. Авторы также проверили, пересекаются ли обучающие и тестовые задания, и обнаружили лишь небольшое сходство.

В исследовании 2025 года Microsoft Research уже отмечала, что агенты, работающие через API, надёжнее, а агенты с графическим интерфейсом — гибче. Мобильные приложения приводились как типичный пример среды, где внешних интерфейсов нет. Oppo выбрала другой путь: её открытый агент X-OmniClaw работает на реальных устройствах и повторяет ранее показанные маршруты в приложениях вроде Taobao и Meituan через диплинки, вместо того чтобы снова переходить по меню. Среди закрытых моделей Google встроила управление смартфоном непосредственно в Gemini 3.5 Flash.
