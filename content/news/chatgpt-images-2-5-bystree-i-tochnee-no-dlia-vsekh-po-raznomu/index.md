---
lang: ru
title: 'ChatGPT Images 2.5: быстрее и точнее, но для всех — по-разному'
teaser: OpenAI выпустила две модели ChatGPT Images 2.5 — GPT-Image-2.5 Flare и GPT-Image-2.5 Sunburst. Компания обещает более точную обработку деталей, естественное освещение, тонкие текстуры и ускорение генерации до 50% по сравнению с Images 2.0. Модели лучше сохраняют объекты с референсных фотографий и надёжнее выполняют последовательные правки. В ChatGPT появились инструменты Sketch, шаблоны и возможность делиться промтами, но пока неясно, какая из двух моделей используется в обычном режиме Chat.
published_at: '2026-09-09T16:09:27.403772+00:00'
listed_at: '2026-09-09T16:09:52.308390+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/chatgpt-images-2-5-faster-more-precise-but-not-the-same-for-everyone/
has_cover: true
cover_ref: 15913641432407281953
translation: /news/openai-ships-two-image-models-and-wont-say-which-one-you-get/
robots: max-image-preview:large
topics:
- efficiency
- safety
related:
- /news/aws-privlekaet-qualcomm-dlia-ii-inferensa-a-qualcomm-proektiruet-chipy-v-aws-bed/
- /news/sequoia-usilivaet-stavku-na-cymphony-ii-agenty-sozdaiut-novye-riski-bezopasnosti/
- /news/unichtozhit-li-ii-chelovechestvo-uchenye-i-politiki-sporiat-o-ego-riskakh/
- /news/facebook-zapolonili-zhutkie-ii-video-s-nasiliem-nad-detmi-meta-pochti-ne-udaliae/
- /news/startap-iz-teni-schitaet-chto-tolko-chto-pobedil-defitsit-pamiati/
- /news/uchenyi-anthropic-veroiatnost-gibeli-chelovechestva-ot-ii-v-etom-desiatiletii-vy/
- /news/desiatki-gumanoidnykh-robotov-sobralis-na-protest-marshirovali-i-razmakhivali-pl/
- /news/suno-zameniaet-ii-modeli-novoi-obuchennoi-na-litsenzirovannoi-muzyke-poka-mnozha/
- /news/spor-openai-o-dokazatelstve-zadachi-tysiacheletiia-mozhno-li-doveriat-ii-laborat/
- /news/ml-intern-ot-hugging-face-pozvoliaet-liubomu-zapuskat-ml-eksperimenty-v-chate/
- /news/sotrudniki-trevozhatsia-chto-ii-zamenit-ikh-dazhe-kogda-ikh-mesta-ne-pod-ugrozoi/
- /news/ii-podrugi-dobiraiutsia-do-detei-pora-obsudit-chto-eto-mozhet-znachit-dlia-malch/
- /news/data-tsentry-britanii-sozdadut-lish-25-rabochikh-mest-iz-prognoza-tekhsektora-an/
- /news/what-should-my-children-do-deniela-sasskinda-retsenziia-za-tekhnologii-v-klasse/
- /news/ii-shkola-podkliuchaet-detei-k-kardiomonitoru-pered-klassom-poka-zvuchit-kritika/
- /news/cognition-otsenili-v-48-mlrd-investory-ne-zhdut-odnogo-pobeditelia-v-ii-razrabot/
- /news/khakery-kradut-tokeny-claude-u-podpischikov/
- /news/muse-novyi-personalnyi-ii-agent-meta-trebuet-doveriia-polzovatelei/
- /news/meta-predstavila-ii-agenta-muse-doveriat-li-emu-polzovateli/
- /news/emili-oberg-ii-fotosemka-provalilas-emu-nikogda-ne-obresti-chelovecheskii-vkus/
---

OpenAI сообщает, что пользователи создают через ChatGPT Images и модели GPT-Image в API больше 3 млрд изображений в неделю. В ChatGPT Images 2.5 компания переработала генерацию: изображения должны получать более естественное освещение и точные текстуры.

Модели лучше сохраняют объекты с исходных фотографий и надёжнее следуют инструкциям при нескольких последовательных правках. По данным OpenAI, более быстрая версия сокращает задержку генерации максимум на 50% по сравнению с Images 2.0.

## Две модели для разных задач

OpenAI добавила обе модели в API. GPT-Image-2.5 Flare назначена вариантом по умолчанию для большинства задач: она должна выдавать изображения более высокого качества, чем GPT-Image-2, при задержке на 50% ниже. GPT-Image-2.5 Sunburst рассчитана на более сложную работу с изображениями и точнее управляет правками, но генерирует результат дольше.

Для обеих моделей действуют одинаковые тарифы:

```cards
- 8 долларов за 1 млн входных токенов изображения;
- 30 долларов за 1 млн выходных токенов.
```

Одинаковые ставки не означают одинаковую цену изображения: расход токенов зависит от модели и выбранного уровня качества. В Images 2.5 появились уровни «xhigh» и «max», которые находятся выше прежнего максимума «high».

Для изображения размером 1024×1024 стоимость составляет примерно:

```cards
- уровень «low» — 0,006 доллара, столько же стоил предыдущий вариант;
- уровень «high» — около 0,053 доллара;
- уровень «max» — примерно 0,21 доллара при расходе около 7 024 выходных токенов.
```

Уровень «max» в Images 2.5 стоит столько же, сколько «high» у GPT-Image-2. Пока у Images 2.5 нет более дешёвого пакетного тарифа. В ранних тестах Sunburst обычно обходилась дороже Flare за одно изображение, несмотря на одинаковые цены токенов, вероятно из-за более долгого рассуждения. В отличие от предыдущего запуска, OpenAI не приводит среднюю стоимость одного изображения.

Неясно и то, как OpenAI распределяет пользователей ChatGPT между двумя моделями. В объявлении и документации не указано, когда ChatGPT выбирает более быструю Flare, а когда — более точную Sunburst. В API модель можно выбрать вручную, но в интерфейсе ChatGPT такой настройки пока нет.

В тестах различие в основном проходило между режимами Chat и Work. В Work промты действительно меняли только указанные элементы независимо от настроек рассуждения. Именно такие точечные правки стали одним из главных направлений обновления моделей. В Chat при последующих генерациях продолжали меняться дополнительные детали даже при высоком уровне рассуждения. Более сильная модель иногда, по всей видимости, включалась только в режиме «6 Pro».

```video outside
embed: "https://www.youtube-nocookie.com/embed/6l7ble9P74o"
title: видео
source: "Источник: [the-decoder.com](https://the-decoder.com/chatgpt-images-2-5-faster-more-precise-but-not-the-same-for-everyone/)"
```

## Правки без лишних изменений

Главный фокус новой модели — редактирование. Она должна менять только запрошенные элементы и оставлять остальную часть изображения без изменений, в том числе при сложных объектах и фонах. В длинных диалогах предыдущие правки должны сохраняться, а качество — не снижаться после нескольких этапов редактирования.

OpenAI показывает это на примере перепланировки комнаты: старая модель меняла дополнительные детали после каждой правки, а новая сохраняла изображение стабильным на протяжении нескольких итераций.

Быстрый тест в ChatGPT Work с GPT-6 Astra (Max) показал, как это работает. Сначала использовался следующий промт, затем авторы по очереди меняли небольшую деталь — цвет банана — и крупный объект — большую кошку:

> A hyper-realistic DSLR photo. A monkey holding a pink banana is sitting on a tiger in the foreground. In the background, a HORSE is RIDING AN ASTRONAUT. The astronaut is underneath, like a living “spacesuit horse saddle,” and the HORSE is clearly on top, in control, as the rider. Make it 100% unambiguous: the HORSE is the rider and the ASTRONAUT is being ridden, NOT the other way around. High resolution, sharp focus, realistic lighting.

Промт задаёт гиперреалистичную фотографию, где обезьяна с розовым бананом сидит на тигре, а на заднем плане лошадь скачет верхом на астронавте. Он отдельно подчёркивает, что лошадь должна быть всадником, а астронавт — тем, на ком едут. Также промт требует высокого разрешения, резкости и реалистичного освещения.

Авторы отдельно отмечают, что в их тестах это, вероятно, лучший вариант изображения лошади, скачущей на астронавте, созданный моделью OpenAI. Для сравнения показан результат Image 2.0 в варианте Thinking.

В режиме Chat изменения цвета банана каждый раз затрагивали и другие части изображения. В режиме «6 Pro» изображение сохранило согласованность в одном запуске, но не в другом. По мере завершения распространения обновления поведение может измениться.

Images 2.5 также должна лучше обрабатывать сложные визуальные инструкции, точнее отображать сведения о реальном мире, работать с прозрачным фоном и создавать более сложные макеты.

В предыдущем материале авторы просили ChatGPT оформить текст как разворот журнала 1980-х годов. Результат выглядел так.

```figure
src: fig_4.jpg
source: "Источник: [the-decoder.com](https://the-decoder.com/chatgpt-images-2-5-faster-more-precise-but-not-the-same-for-everyone/)"
```

```figure
src: fig_5.jpg
source: "Источник: [the-decoder.com](https://the-decoder.com/chatgpt-images-2-5-faster-more-precise-but-not-the-same-for-everyone/)"
```

```figure
src: fig_0.jpg
caption: GPT-Images-2 (версия с рассуждением)
source: "Источник: [the-decoder.com](https://the-decoder.com/chatgpt-images-2-5-faster-more-precise-but-not-the-same-for-everyone/)"
```

GPT-Images-2.5 через Astra (Max) создала подробный журнал с примером изображения по промту про обезьяну и астронавта. Были получены более слабый и более сильный варианты, причём модель сохранила исходную инструкцию даже в менее качественном результате.

```figure
src: fig_1.jpg
source: "Источник: [the-decoder.com](https://the-decoder.com/chatgpt-images-2-5-faster-more-precise-but-not-the-same-for-everyone/)"
```

Затем модели поручили исправить специально внесённую ошибку: над изображениями на первой странице было написано GPT-Images-2.5 вместо 2.0. Она исправила это по команде и сохранила остальные элементы. Такой же результат получился при переводе по короткой инструкции `Create a US English version.`

```figure
src: fig_2.jpg
source: "Источник: [the-decoder.com](https://the-decoder.com/chatgpt-images-2-5-faster-more-precise-but-not-the-same-for-everyone/)"
```

Для сравнения авторы проверили результат в обычном ChatGPT Chat. Более слабая модель во время перевода тоже меняла другие детали. В одном случае, однако, она точнее изобразила действующего генерального директора Microsoft.

```figure
src: fig_3.jpg
source: "Источник: [the-decoder.com](https://the-decoder.com/chatgpt-images-2-5-faster-more-precise-but-not-the-same-for-everyone/)"
```

## Рисование, шаблоны и общие промты

В ChatGPT OpenAI добавляет к новым моделям несколько функций. Главная из них называется «Sketch». Она позволяет рисовать прямо в ChatGPT и использовать набросок как визуальный шаблон для готового изображения. Функция запускается командой `@Sketch` и, по словам OpenAI, подходит для схем, планировок комнат и плакатов.

Шаблоны представляют собой готовые промты для быстрого начала работы с разными форматами:

```cards
- плакаты;
- логотипы;
- инфографика;
- миниатюры;
- иллюстрации;
- рекламные объявления.
```

Они заменяют пустой холст готовой структурой и уточняют требования с помощью целевых вопросов. Пользователи также могут оставлять комментарии прямо на изображениях и делиться использованными промтами, чтобы другие могли повторить идею со своими фотографиями и деталями. В качестве примера OpenAI приводит ставший вирусным промт для портретов в стиле 1980-х.

```video outside
embed: "https://www.youtube-nocookie.com/embed/A7MSwdXj86k"
title: видео
source: "Источник: [the-decoder.com](https://the-decoder.com/chatgpt-images-2-5-faster-more-precise-but-not-the-same-for-everyone/)"
```

## Обе модели возглавили рейтинг Arena

В рейтинге Arena для преобразования текста в изображение новые модели пока занимают первые два места:

```cards
- GPT-Image-2.5 Sunburst — 1421 балл;
- GPT-Image-2.5 Flare — 1399 баллов;
- GPT-Image-2 — 1381 балл.
```

У первых двух результатов стоит пометка «Preliminary», а количество голосов пока невелико: около 3 100 за Sunburst и 2 900 за Flare. Предыдущая модель GPT-Image-2 получила около 78 700 голосов.

```facts cols=3
1421 | GPT-Image-2.5 Sunburst
1399 | GPT-Image-2.5 Flare
1381 | GPT-Image-2
```

Следом расположились mai-image-2.6 от Microsoft с 1331 баллом, grok-imagine-image-2.0 от SpaceXAI с 1315 баллами, а также несколько моделей от Reve, Meta, Google и Bytedance. Поскольку оценки двух новых моделей OpenAI предварительные, их позиции могут измениться по мере поступления новых голосов.

## Водяной знак вместе с Google DeepMind

Для маркировки происхождения изображений OpenAI по-прежнему использует отраслевой стандарт C2PA, который встраивает метаданные для отслеживания. Чтобы сделать такую маркировку устойчивее, компания также добавляет невидимый водяной знак SynthID от Google DeepMind в ChatGPT, Codex и API.

OpenAI подчёркивает, что единого решения для маркировки происхождения нет, поэтому применяет несколько уровней защиты.

Images 2.5 уже доступна по всему миру пользователям ChatGPT, ChatGPT Work и Codex на компьютерах, мобильных устройствах и в веб-версии, включая бесплатный тариф. OpenAI обещает сокращённое время ожидания и более высокие лимиты использования. Тесты показывают, что в режиме Chat сейчас используется более слабая модель.

```video outside
embed: "https://www.youtube-nocookie.com/embed/imPtIEAEHSU"
title: видео
source: "Источник: [the-decoder.com](https://the-decoder.com/chatgpt-images-2-5-faster-more-precise-but-not-the-same-for-everyone/)"
```
