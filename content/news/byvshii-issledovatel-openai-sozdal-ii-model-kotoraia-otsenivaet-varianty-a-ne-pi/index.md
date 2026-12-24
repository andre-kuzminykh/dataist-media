---
lang: ru
title: Бывший исследователь OpenAI создал ИИ-модель, которая оценивает варианты, а не пишет текст
teaser: Стартап TypeSafe AI представил модель Jev, которая не пишет ответы, письма или код, а быстро оценивает заранее заданные варианты внутри других программ. Разработчики формулируют вопросы и допустимые ответы, после чего Jev присваивает вариантам оценки и вероятности. Модель создал сооснователь и гендиректор компании Диогу Алмейда, ранее работавший в OpenAI и входивший в число авторов исследования InstructGPT, заложившего основу ChatGPT. TypeSafe заявляет о задержке ответа от 70 до 500 миллисекунд и цене $0.042 за миллион входных токенов; выходные данные компания не тарифицирует.
published_at: '2026-09-16T16:09:58.559395+00:00'
listed_at: '2026-09-16T16:10:18.792311+00:00'
category: ai
score: 0.85
source: https://the-decoder.com/former-openai-researcher-builds-an-ai-model-that-judges-options-instead-of-writing-text/
has_cover: true
cover_ref: 9227893228669763856
translation: /news/typesafes-jev-picks-options-instead-of-writing-at-0-per-output-token/
robots: max-image-preview:large
topics:
- code
related:
- /news/strakh-chto-ii-unichtozhit-chelovechestvo-vzvintil-aktsii-otdelnykh-kompanii/
- /news/krestnyi-otets-ii-schitaet-chto-regulirovanie-tekhnologii-blizko-k-povorotu-po-s/
- /news/novyi-assistent-mozilla-smart-window-rabotaet-na-modeliakh-mistral/
- /news/ii-i-pravda-vykashivaet-vakansii-dlia-nachinaiushchikh-spetsialistov-pokazyvaiut/
- /news/data-tsentry-vyzyvaiut-ogromnyi-rost-sverkhtoksichnykh-khimikatov-zagriazniaiush/
- /news/pochemu-preduprezhdenie-byvshego-issledovatelia-anthropic-ob-ii-apokalipsise-pro/
- /news/shotlandiia-vvodit-obiazatelnuiu-ekologicheskuiu-otsenku-dlia-novykh-data-tsentr/
- /news/amazon-zapustila-v-indii-alexa-s-podderzhkoi-khindi/
- /news/izdatel-mirror-sokratit-220-rabochikh-mest-v-redaktsii-chitateli-perekhodiat-na/
- /news/pochti-kazhdyi-piatyi-issledovatel-ii-uzhe-v-2024-m-dopuskal-vymiranie-iz-za-ii/
- /news/pravitelstvo-ssha-podvodit-amerikantsev-v-sfere-ii/
- /news/krisefulli-anthropic-dogovorilas-o-data-tsentre-za-31-mlrd-v-zapadnom-kvinslende/
- /news/ia-sozdal-mamu-i-razgovarivaiu-s-nei-ii-prizraki-i-smerteslop-meniaiut-to-kak-my/
- /news/oni-borolis-protiv-data-tsentrov-teper-ballotiruiutsia-v-mestnye-organy-vlasti/
- /news/k-2035-godu-data-tsentry-ssha-mogut-potrebliat-bolshe-gaza-chem-germaniia-i-iapo/
- /news/dzhensen-khuang-ii-ne-nuzhno-regulirovat-ostavte-bezopasnost-nam/
- /news/aeo-startap-profound-stal-edinorogom-i-privlek-180-mln-v-series-d-cherez-7-mesia/
- /news/leiboristov-obvinili-v-tom-chto-oni-brosaiut-tvortsov-pod-avtobus-oslabliaia-zas/
- /news/bum-ii-data-tsentrov-stalkivaetsia-s-gorodami-izranennymi-tiazheloi-promyshlenno/
- /news/luiza-kheig-velikobritaniia-dolzhna-prislushatsia-k-preduprezhdeniiam-ekspertov/
---

## Сортировка запросов вместо ответов клиентам

В документации TypeSafe приводит пример с интернет-магазином. Клиент пишет, что с него дважды списали деньги за заказ, и просит вернуть второй платёж. Прежде чем кто-то займётся обращением, его нужно классифицировать:

```cards
- Это вопрос об оплате, доставке или возврате?
- Клиент хочет вернуть деньги или только получить объяснение?
```

Разработчик подключает программу магазина к Jev, задаёт эти вопросы и перечисляет допустимые ответы. С каждым новым сообщением программа передаёт модели текст клиента. В ответ приходит не письмо, а, например, метка «проблема с платежом» и вероятность того, что клиент требует возврата денег.

Дальше программа магазина применяет заранее заданные правила:

```cards
- вопросы об оплате направляются в бухгалтерию;
- запросы на возврат денег помечаются для дальнейшей обработки;
- если классификация неясна, обращение проверяет сотрудник.
```

Jev выполняет оценку, а программа решает, что делать с результатом.

При этом модель сама не подтверждает факт двойного списания и не возвращает деньги. Это нужно отдельно проверить по реальным транзакциям. После подтверждения статуса другой чат-бот может сообщить его клиенту. Для одной только сортировки обращения чат-бот не требуется.

## Ответы за доли секунды

TypeSafe заявляет, что Jev отвечает за 70–500 миллисекунд — это во много раз быстрее даже самых быстрых современных языковых моделей. Модель не генерирует текст шаг за шагом, а, по словам компании, вычисляет несколько результатов параллельно. Если добавить в один запрос новые вопросы, время ответа увеличится лишь незначительно.

Короткая задержка может позволить проверять каждый ответ ИИ-помощника ещё до его отправки. Например:

```cards
- не противоречит ли черновик предыдущей переписке;
- не обещает ли он возврат денег, который не зарегистрирован в аккаунте клиента.
```

TypeSafe описывает такие проверки в примерах пайплайнов. Компания также называет возможные применения в продажах и обслуживании клиентов:

```cards
- определение намерения купить товар;
- сортировка обращений по темам;
- оценка момента, когда к работе нужно подключить человека.
```

Обычные языковые модели тоже умеют выдавать заранее заданные категории и структуры данных. У OpenAI для этого есть Structured Outputs. Поэтому одного структурированного формата ответа недостаточно, чтобы Jev отличалась от конкурентов. Модели нужно выполнять такие задачи не только быстрее или дешевле, но и с достаточно высоким качеством.

Опубликованные тесты производительности имеют ограничения. TypeSafe сравнила четыре созданных ею пайплайна, а в качестве ориентира использовала ответы других ИИ-моделей, а не независимо проверенные правильные решения. GPT-6 Astra в оценке также не участвовала.

При этом сама модель стоит недорого:

```facts cols=3
70–500 мс | заявленная задержка ответа
$0.042 | цена за миллион входных токенов
$0 | стоимость выходных данных
```

## Отсутствие галлюцинаций не исключает ошибок

TypeSafe продвигает Jev как модель, которая не способна галлюцинировать. Но это обещание относится только к структуре допустимого ответа: модель не выдаст вариант за пределами заранее заданного набора. Ошибочный выбор среди разрешённых вариантов всё равно возможен.

Jev предназначена для того, чтобы сделать экономичнее множество небольших оценок, выполняемых в фоне. Достаточно ли надёжны такие оценки, компаниям предстоит проверить самостоятельно на своих задачах. Пока разработчики получают доступ к модели через список ожидания.

```video outside
src: "https://the-decoder.de/wp-content/uploads/2026/09/TypeSafe-Jev-g4FBJpKG573R4zYuoY3HLJIMCu4.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/former-openai-researcher-builds-an-ai-model-that-judges-options-instead-of-writing-text/)"
```
