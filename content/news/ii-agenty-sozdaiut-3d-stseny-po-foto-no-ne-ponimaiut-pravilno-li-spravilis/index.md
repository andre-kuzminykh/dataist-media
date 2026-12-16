---
lang: ru
title: ИИ-агенты создают 3D-сцены по фото, но не понимают, правильно ли справились
teaser: LEGO-Anything — проект исследователей из Университета Мэриленда и AWS — превращает одну фотографию в редактируемую 3D-сцену для Blender. ИИ-агент пишет код, проверяет результат и дорабатывает его шаг за шагом. В бенчмарке LEGO-Bench все шесть конфигураций GPT почти всегда выдавали рабочую сцену, но точность лучшей модели, GPT-6 Astra, составила 53,4% для помещений и 39,6% для улиц. Исследователи также обнаружили, что модели плохо оценивают собственные результаты. Плагин LEGO-Plugin повысил показатели всех шести моделей, но точность реконструкции пока остаётся ограниченной.
published_at: '2026-10-03T09:11:01.768881+00:00'
listed_at: '2026-10-03T09:11:19.598109+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/ai-agents-build-3d-scenes-from-photos-but-have-no-idea-if-they-got-it-right/
has_cover: true
cover_ref: 9404001562174460258
translation: /news/lego-anything-turns-photos-into-3d-code-but-accuracy-lags/
related:
- /news/vnutrenniaia-model-openai-zadumalas-o-perezapuske-uznav-chto-ee-sobiraiutsia-otk/
- /news/openai-rassledovanie-vzlomov-v-tom-chisle-avstraliiskikh-gosresursov-obkhoditsia/
- /news/eliza-ambitsioznaia-i-trevozhnaia-pesa-o-rozhdenii-ii/
- /news/meta-khochet-chtoby-sleduiushchee-vashe-ustroistvo-rabotalo-na-muse/
- /news/sift-ot-mit-snizhaet-zatraty-na-otsenku-ii-agentov-dlia-programmirovaniia/
- /news/shon-parker-perestraivaet-stability-ai-vokrug-muzyki/
- /news/soosnovatel-anthropic-po-soobshcheniiam-priznalsia-religioznym-lideram-chto-boit/
- /news/ii-generator-suno-teper-sozdaet-rech-s-podkhodiashchei-fonovoi-muzykoi/
- /news/google-obviniaiut-v-nezakonnoi-vyrubke-ogromnogo-lesa-radi-novogo-data-tsentra/
- /news/v-ssha-arestovali-zhitelia-kalifornii-po-podozreniiu-v-kontrabande-v-kitai-serve/
- /news/cloudflare-s-novoi-modeliu-clef-liudiam-bolshe-ne-nuzhno-kontrolirovat-rabotu-ii/
- /news/apple-uzhestochit-kontrol-nad-full-disk-access-v-macos-iz-za-novykh-riskov-sviaz/
- /news/vlasti-dzhordzhii-ekstrenno-soveshchaiutsia-iz-za-ii-raskryvaiushchego-tainu-gol/
- /news/claude-frontier-academy-100-mln-na-podgotovku-10-000-inzhenerov/
- /news/circuit-breaker-labs-khochet-sdelat-ii-bezopasnee-dlia-vashikh-detei-i-dlia-vas/
- /news/da-oni-iz-nichego-poiavilis-razmeshchenie-firmus-na-milliardy-vyzyvaet-voprosy-n/
- /news/eti-spetsialisty-po-ii-khotiat-otkryto-zanimatsia-issledovaniiami-ot-kotorykh-mn/
- /news/papa-lev-xiv-ne-v-vostorge-ot-iskusstva-sozdannogo-ii/
- /news/ataka-openai-na-medicare-vyiavila-tekhnologicheskii-dolg-avstralii-ego-pogasheni/
- /news/absurdnoe-pereimenovanie-ii-trampom-stalo-proverkoi-loialnosti-tekhnorukovoditel/
---

3D-реконструкция по одной фотографии особенно полезна, когда результат — исполняемая программа, которую можно изучать, редактировать и проверять. На этой идее построен LEGO-Anything, разработанный исследователями из Университета Мэриленда и AWS.

Метод называется Image-to-Code. ИИ-агент получает изображение и пишет код для Blender — популярной программы для 3D-графики. Он не создаёт сцену за один шаг: агент пишет код, запускает его, изучает результат и вносит изменения, пока сцена не станет похожа на исходное изображение.

Поскольку результат представлен программой, в ней явно заданы объекты, геометрия, расположение и положение камеры. Сцену можно запускать, проверять и изменять, как обычный код.

```figure
src: fig_0.jpg
caption: LEGO-Anything поручает кодирующему агенту написать исполняемую программу Blender по одной фотографии. Полученную сцену можно редактировать и запрашивать для задач анализа изображений
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-agents-build-3d-scenes-from-photos-but-have-no-idea-if-they-got-it-right/)"
```

## Как устроен LEGO-Bench

Чтобы измерить качество работы агентов, команда создала LEGO-Bench. Бенчмарк включает 208 изображений из 104 сцен — помещений и открытых пространств — и использует 443 зарегистрированных объекта.

По словам исследователей, обычные фотографии не дают точной 3D-модели для сравнения, а простые синтетические сцены выглядят нереалистично. LEGO-Bench занимает промежуточное положение: изображения создаются на основе профессионально построенных сцен симулятора. На входе они выглядят естественно, а точная геометрия, глубина и соответствие объектов остаются скрытыми и служат эталоном для автоматической оценки. Сложность сцен можно повышать, не меняя освещение и настройки камеры.

Бенчмарк оценивает каждую сцену по трём направлениям:

```cards
- **Пригодность** — получен ли вообще рабочий файл сцены.
- **Реконструкция** — насколько точно восстановлена видимая геометрия.
- **Внешний вид** — насколько результат похож на оригинал: сцену повторно отображают и попиксельно сравнивают с исходным изображением.
```

```figure
src: fig_1.jpg
caption: "LEGO-Bench оценивает сцены по корректности, геометрической точности и визуальному сходству с оригиналом"
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-agents-build-3d-scenes-from-photos-but-have-no-idea-if-they-got-it-right/)"
```

## Рабочая сцена — ещё не точная реконструкция

Все шесть проверенных конфигураций GPT почти всегда создавали рабочую сцену, но точность сильно различалась. Лучший результат показала GPT-6 Astra: 53,4% на сценах помещений и 39,6% на уличных сценах. Более слабые конфигурации набирали около 15%.

Чем сложнее сцена, тем ниже точность; открытые пространства давались моделям хуже интерьеров. Увеличение бюджета на рассуждение заметно улучшило результаты вариантов GPT-6. Например, в подмножестве тестов с офисами результат Astra вырос с 32,3 до 61,8%.

```figure
src: fig_2.jpg
caption: "GPT-6 Astra ближе всех к эталонным изображениям. Более старые модели часто ошибаются с ракурсами камеры, освещением или целыми объектами"
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-agents-build-3d-scenes-from-photos-but-have-no-idea-if-they-got-it-right/)"
```

Чтобы понять причины ошибок, исследователи изучили последовательность действий агентов. Чаще всего мешали неудачные первые попытки, изменения, отменявшие предыдущий прогресс, и ненадёжная самооценка.

Особенно показателен последний пункт. Когда моделям предлагали выбрать, какая из двух версий лучше соответствует оригиналу, их оценки геометрии оказывались около уровня случайного выбора или ниже. По сути, агент не может надёжно определить, стала ли его сцена лучше. Исследователи считают, что доработку нужно основывать на конкретных измерениях, а не на собственной оценке модели.

```figure
src: fig_3.jpg
caption: "Даже GPT-6 Astra в конце процесса портит собственную сцену, и результат падает с 33,9 до 4,4 процента"
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-agents-build-3d-scenes-from-photos-but-have-no-idea-if-they-got-it-right/)"
```

На этой идее основан LEGO-Plugin — расширение, которому не требуется дополнительное обучение. Оно привязывает начальную сцену к исходному изображению, заменяет ненадёжную самооценку конкретными измерениями и защищает уже достигнутый прогресс от изменений, которые ухудшают результат.

Плагин улучшил показатели всех шести моделей. Самый большой прирост получили слабые агенты — до 62,7%. Лучшая модель прибавила лишь около двух процентных пунктов.

```figure
src: fig_4.jpg
caption: "При оценке геометрии модели показывают результаты почти на уровне случайного угадывания, даже оценивая собственные сцены"
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-agents-build-3d-scenes-from-photos-but-have-no-idea-if-they-got-it-right/)"
```

## Для задач компьютерного зрения точности пока не хватает

Затем команда проверила, можно ли использовать реконструированные сцены для стандартных задач компьютерного зрения. Поскольку каждая сцена — исполняемая программа, из неё можно напрямую получать данные для обнаружения объектов, сегментации и оценки глубины.

Без дополнительного обучения сцены дали пригодные, но не выдающиеся результаты во всех трёх задачах. Лучше всего сработало обнаружение объектов: реконструированные сцены достигли примерно половины результата специализированной модели DINO. В сегментации и оценке глубины отставание от специализированных моделей, таких как SAM 3 и Depth Anything 3, оказалось больше.

Авторы отмечают, что исполняемые сцены, созданные современными агентами для программирования, показывают перспективу, но пока недостаточно точны. Между рабочим результатом и достоверной реконструкцией остаётся заметный разрыв.

```figure
src: fig_5.jpg
caption: Плагин улучшает результаты всех протестированных моделей. Больше всего выигрывают более слабые агенты
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-agents-build-3d-scenes-from-photos-but-have-no-idea-if-they-got-it-right/)"
```

Заметное преимущество GPT-6 Astra в LEGO-Bench согласуется с другими наблюдениями. Исследователь ИИ Йоав Арцци считает, что модель совершила большой скачок в пространственном понимании, и предполагает, что её обучали на больших объёмах 3D-данных, например на сценах Blender.

Разработчики 3D-программ уже готовятся к появлению таких агентов. Unity выпустила официальные плагины для Claude Code и Codex. Другие подходы обходятся без кода и реконструируют сцены непосредственно внутри модели — так работает модель мира Atlas от World Labs. Google DeepMind выбрала ещё один путь: GenCeption использует видеомодель для оценки глубины и сегментации и достигает в этих задачах результатов, сопоставимых со специализированными моделями.
