---
lang: ru
title: GPT-6 Astra от OpenAI расшифровала нацистское радиосообщение за 10 часов — спустя 83 года
teaser: 'Модель OpenAI GPT-6 Astra помогла расшифровать 82-символьное радиосообщение вермахта, отправленное 10 июля 1941 года. Его автор, немецкий солдат из города Розенау, просил сообщить маршрут марша и немедленно ответить по радио. Сообщение, зашифрованное на машине Enigma, оставалось нерасшифрованным 83 года. Коуч по разработке продуктов в Bloomberg LP Картер Леффен утверждает, что вариант GPT-6 Astra Extra High справился с задачей примерно за десять часов: изучал архивы, сопоставлял неясные буквы, создавал симулятор Enigma, писал код для криптоанализа и проверял разные ключи.'
published_at: '2026-09-17T10:09:10.982368+00:00'
listed_at: '2026-09-17T10:09:27.751495+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/openais-gpt-6-astra-decrypts-a-nazi-radio-message-in-ten-hours-that-went-unsolved-for-83-years/
has_cover: true
cover_ref: 11014554569723492018
translation: /news/gpt-6-astra-helps-break-an-enigma-message-unread-for-83-years/
robots: max-image-preview:large
related:
- /news/krupnye-ii-kompanii-khotiat-kontrolirovat-put-k-trudoustroistvu-universitetam-ne/
- /news/el-gor-realnyi-risk-ii-ne-data-tsentry/
- /news/openai-raskryla-sluchai-trevozhnogo-povedeniia-ii-i-obeshchala-novyi-plan-raskry/
- /news/islandskaia-treble-privlekla-18-mln-na-razvitie-platformy-simuliatsii-golosa/
- /news/neuzheli-ii-deistvitelno-mozhet-unichtozhit-chelovechestvo-shest-ekspertov-razbi/
- /news/snap-vnov-pytaetsia-opravdat-svoi-umnye-ochki-za-2200/
- /news/ii-modeli-obshchaiutsia-na-siurrealisticheskom-dialekte-smeshivaia-poeziiu-i-tek/
- /news/poka-politiki-dogoniaiut-tekhnobossy-skhodiatsia-nam-mozhet-ostatsia-lish-desiat/
- /news/openai-sozdala-novyi-freimvork-dlia-raskrytiia-nezhelatelnogo-povedeniia-ii/
- /news/ii-startap-byvshego-glavy-infosys-privlek-eshche-53-mln/
- /news/vashington-poka-ne-budet-regulirovat-ii/
- /news/apple-po-soobshcheniiam-razrabatyvaet-korporativnyi-ii-server-na-sobstvennykh-ch/
- /news/retsenziia-no-big-deal-neuzheli-ii-pogubit-chelovechestvo-sitkomom-do-smerti-ot/
- /news/anthropic-obediniaet-claude-chat-cowork-i-drugie-servisy-v-odnom-produkte/
- /news/ochki-tsukerberga-dlia-izvrashchentsev-zakleimili-meta-po-soobshcheniiam-gotovit/
- /news/laboratorii-ii-khotiat-vnutrennikh-auditorov-no-snachala-im-stoit-zaperet-vkhodn/
- /news/ia-obuchil-mozg-mukhi-pridumyvat-idei-dlia-statei-wired/
- /news/fon-der-liaien-ii-agenty-vyrvavshiesia-iz-sredy-lish-predvestie-griadushchego/
- /news/88-chasovoe-matematicheskoe-dokazatelstvo-openai-kuda-ukhodit-ekonomiia-biznesa/
- /news/ii-vzlomal-370-letnii-shifr/
---

```facts cols=2
82 | символа в сообщении
83 | года без расшифровки
10 | часов работы модели
159 | квинтиллионов дневных настроек Enigma
```

10 июля 1941 года немецкий солдат передал короткое радиосообщение, зашифрованное на машине Enigma. Он сообщил, что находится в городе Розенау, запросил инструкции для маршрута марша и попросил немедленно ответить по радио. Сообщение из 82 символов никто не мог расшифровать в течение 83 лет.

Согласно подробному разбору случая, это сделал Картер Леффен из Bloomberg LP в Нью-Йорке, использовав OpenAI GPT-6 Astra. Вариант GPT-6 Astra Extra High работал над задачей около десяти часов. Модель занималась поиском исторических архивов, сравнением неуверенно распознанных букв, созданием симулятора Enigma, написанием кода для криптоанализа, параллельными экспериментами, проверкой разных ключей и сопоставлением результатов.

Сообщение с обозначением MVUEH хранилось в архиве перехваченных радиограмм немецкой армии и числилось нерасшифрованным. Enigma была одним из главных шифровальных устройств своего времени. Впервые её взломал в 1932 году польский математик Мариан Реевский.

## Как нашли ключ к сообщению

У Enigma было около 159 квинтиллионов возможных дневных настроек, поэтому перебрать их все напрямую было невозможно. Первые подходы не сработали: ключи, известные для того же дня, не подошли, а автоматический поиск не дал полезных результатов.

Переломным моментом стало уже расшифрованное сообщение, отправленное в тот же день. В нём дважды подряд встречалось название города «Розенау». Леффен и его ИИ-агенты предположили, что это название может быть и в нерасшифрованной радиограмме, и использовали его для поиска.

Помогла и известная слабость Enigma: машина не могла зашифровать букву самой в себя. Если в исходном тексте стояла R, в соответствующей позиции шифротекста не могло быть R. Это сразу позволило исключить множество вариантов.

В одной из позиций все условия совпали. Команда вычислила соответствующие настройки машины, после чего оставшиеся 68 символов сложились в связный немецкий текст. В нём были фразы «Sofort Funkantwort» («немедленный ответ по радио») и «Angabe des Marschweges» («указать маршрут марша»). Сохранённый отдельно заголовок сообщения подтвердил найденные настройки.

В расшифровке также обнаружились ошибки, которые, вероятно, допустил сам радист: например, «BTTE» вместо «BITTE» и «WASCHBBSCH» вместо предположительного имени отправителя «Waschbusch». Леффен считает эти ошибки признаком подлинности расшифровки: искусственно составленный результат, скорее всего, был бы написан без опечаток.

## Роль ИИ-агентов

GPT-6 Astra и несколько специализированных ИИ-агентов использовались Леффеном как инструменты на разных этапах работы. Одни анализировали исторические источники, другие писали поисковые программы, третьи сравнивали результаты с уже расшифрованными сообщениями. Леффен задавал цели и решал, как продолжать работу.

По его словам, сам взлом кода не был самой трудной частью проекта: на создание сайта с описанием задачи и решения он потратил в 99 раз больше усилий, чем на расшифровку.

Весь код, данные поиска и рабочий трёхмерный симулятор Enigma доступны для скачивания на странице проекта. Эти материалы позволяют проверить вычисления и повторить последовательность поиска ключа, но не доказывают историческую принадлежность сообщения и не подтверждают, что найденное решение единственное.

Работа опирается на криптоаналитические исследования Фроде Вейеруда, Джеффа Салливана и Олафа Оствальда. Окончательная оценка расшифровки зависит от независимой проверки опубликованных материалов экспертами.
