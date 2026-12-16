---
lang: ru
title: Как швейцарский стартап превратил 50 тысяч нейросетей в обучающие данные для одной модели ИИ
teaser: Стартап Weight Space Labs из швейцарского Санкт-Галлена представил Theta — модель, обученную на весах 50 тысяч других нейросетей. Она умеет сжимать сеть примерно вдвое и восстанавливать её из сжатого представления, группировать модели по функциям и ускорять обучение новых сетей. В одном испытании небольшая модель для распознавания изображений достигла целевой точности почти втрое быстрее обычного обучения. Однако качество восстановления зависит от размера Theta, а способность создавать новые модели по текстовому описанию пока не подтверждена результатами.
published_at: '2026-12-10T13:07:57.734016+00:00'
listed_at: '2026-12-10T13:08:10.406568+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/how-a-swiss-startup-turned-50000-neural-networks-into-training-data-for-a-single-ai-model/
has_cover: true
cover_ref: 3634529562331805746
translation: /news/how-a-swiss-startup-turned-50000-neural-networks-into-training-data/
related:
- /news/meta-perenesla-podkhod-s-bazovymi-modeliami-iz-sovremennogo-ii-v-issledovanie-mo/
- /news/ii-startap-privlekaet-robotov-chtoby-oslabit-khvatku-kitaia-v-proizvodstve/
- /news/gribnaia-ferma-za-10-mln-funtov-v-pinvine-vustershir-proizvodit-griby-mirovogo-k/
- /news/startap-valkai-v-sfere-razrabotki-lekarstv-s-pomoshchiu-ii-otsenili-v-15-mlrd-po/
- /news/novaia-stranitsa-explore-v-claude-pomozhet-nakhodit-artefakty-kolleg/
- /news/ii-ataki-zatronuli-sistemy-strakhovaniia-po-bezrabotitse-kak-minimum-v-17-shtata/
- /news/karl-pei-nothing-ne-namerena-ogranichivatsia-roliu-dogoniaiushchei-na-rynke-ii-u/
- /news/osnovatel-fig-prodavshego-kompaniiu-amazon-privlek-41-mln-chtoby-vnedrit-vaib-ko/
- /news/byvshii-rukovoditel-produkta-x-zapustil-startap-foil-dlia-zashchity-tsifrovoi-in/
- /news/dannye-venturebeat-claude-operedil-gemini-v-programmirovanii-58-protiv-5/
- /news/amazon-ispytyvaet-v-tekhase-robota-dostavshchika-kotoryi-umeet-podnimatsia-po-le/
- /news/nvidia-predupredila-investorov-o-vozmozhnykh-finansovykh-posledstviiakh-skandala/
- /news/elizabet-uorren-predlagaet-sazhat-rukovoditelei-ii-kompanii-kotorye-podvergaiut/
- /news/gemini-4-carbon-pochti-dognala-liudei-po-prirostu-posle-trenirovok-v-earthborne/
- /news/opros-s-kazhdym-godom-amerikantsy-vse-silnee-nenavidiat-ii/
- /news/world-mechanics-privlekla-30-mln-chtoby-izuchat-ii-upravliaiushchii-robotami/
- /news/senator-respublikanets-khouli-vnes-zakonoproekt-o-moratorii-na-data-tsentry-perv/
- /news/prodvinutye-polzovateli-openai-raskhoduiut-ogromnoe-kolichestvo-vody-i-energii/
- /news/tekstovyi-vodianoi-znak-chatgpt-ot-openai-slishkom-nenadezhen-dlia-povsednevnogo/
- /news/paradoks-dzhevonsa-v-ii-pokhozhe-teriaet-silu/
---

Theta анализирует веса — числа, в которых закодировано то, чему обучилась нейросеть. Weight Space Labs называет её первой базовой моделью для нейросетей. Идея сжатого представления напоминает работу генераторов изображений вроде Stable Diffusion: вместо отдельных пикселей они используют сжатое пространство, где небольшие изменения дают осмысленный результат. Theta создаёт такое пространство для параметров нейросетей.

```figure
src: fig_0.jpg
caption: "Theta группирует модели по функциям, восстанавливает сжатые сети и ускоряет обучение небольших сетей"
source: "Источник: [the-decoder.com](https://the-decoder.com/how-a-swiss-startup-turned-50000-neural-networks-into-training-data-for-a-single-ai-model/)"
```

## На каких моделях обучали Theta

Для обучения отобрали 50 тысяч моделей из более чем трёх миллионов публикаций на Hugging Face. Команда использовала собственную систему оценки, учитывавшую, среди прочего, число скачиваний, отметки «нравится» и качество документации. В выборку вошли модели для работы с языком, изображениями, распознаванием речи, аудио, временными рядами и обучением с подкреплением.

```figure
src: fig_1.jpg
caption: Weight Space Labs отобрала 50 000 моделей из более чем трёх миллионов загрузок на Hugging Face для обучения Theta
source: "Источник: [the-decoder.com](https://the-decoder.com/how-a-swiss-startup-turned-50000-neural-networks-into-training-data-for-a-single-ai-model/)"
```

Очень крупные языковые модели в набор не включили: у большинства участников не более трёх миллиардов параметров. Саму Theta выпустили в вариантах на 200 миллионов, 1 миллиард и 3 миллиарда параметров. Обучение крупнейшей версии заняло около 10 дней на одном сервере с восемью графическими ускорителями Nvidia H100.

Theta автоматически объединяет модели со схожими функциями: например, языковые модели оказываются в одной группе, а варианты одной базовой модели — рядом. Это может упростить поиск на платформах вроде Hugging Face и помочь проследить происхождение модели.

```figure
src: fig_2.jpg
caption: "Без обучения с учителем Theta распределяет языковые, визуальные и аудиомодели по отдельным кластерам"
source: "Источник: [the-decoder.com](https://the-decoder.com/how-a-swiss-startup-turned-50000-neural-networks-into-training-data-for-a-single-ai-model/)"
```

## Точность зависит от размера модели

Сжатие ухудшает качество работы сети. ResNet-50 обычно правильно классифицирует три изображения из четырёх, но после обработки Theta справляется лишь с тремя из пяти. Несколько коротких шагов донастройки возвращают точность примерно к двум третям. По словам команды, метод работает и с сетями, которых не было в обучающей выборке, а также с небольшой языковой моделью.

Две меньшие версии Theta на некоторых сетях для распознавания изображений дают непригодный результат; крупнейшая восстанавливает их хотя бы частично. По оценке разработчиков, сравнение показывает, что увеличение Theta улучшает результат сильнее, чем более длительное обучение той же модели.

```figure
src: fig_3.jpg
caption: "Theta-3B показывает наилучшие результаты как при восстановлении, так и при обучении"
source: "Источник: [the-decoder.com](https://the-decoder.com/how-a-swiss-startup-turned-50000-neural-networks-into-training-data-for-a-single-ai-model/)"
```

## Обучение в сжатом пространстве

Команда использовала Theta и для обучения новых нейросетей, хотя изначально модель для этого не создавали. Вместо непосредственной настройки весов исследователи перемещали сеть в сжатом пространстве Theta. Небольшая модель для распознавания изображений достигла целевого результата почти втрое быстрее, чем при обычном обучении; для двух других сетей ускорение было значительно скромнее.

Затем исследователи заменили декодер Theta случайным отображением. Небольшая модель для распознавания изображений всё равно обучалась быстрее обычного, а две другие стали обучаться медленнее.

Для сравнения агент на основе Claude Opus 5.5 записывал веса той же сети напрямую. Он набрал меньше половины целевой точности и использовал во много раз больше вычислительных ресурсов.

```figure
src: fig_4.jpg
caption: "С Theta небольшая визуальная сеть достигает целевого показателя почти втрое быстрее, тогда как сеть, написанная языковой моделью, значительно не дотягивает до цели"
source: "Источник: [the-decoder.com](https://the-decoder.com/how-a-swiss-startup-turned-50000-neural-networks-into-training-data-for-a-single-ai-model/)"
```

Weight Space Labs рассчитывает, что со временем Theta сможет напрямую создавать работающие нейросети и в значительной мере избавит от обычного обучения. Сейчас модель принимает текстовое описание желаемой сети, но в анонсе нет подтверждений, что она уже умеет генерировать новые модели. Следующий шаг команды — увеличить Theta и донастроить её для создания моделей под конкретные наборы данных или сжатия крупных моделей в меньшие специализированные версии.

В начале ноября исследователи MIT показали, что GPT-6 Astra от OpenAI может читать и выборочно переписывать веса других моделей. Weight Space Labs считает этот подход слишком затратным: языковой модели приходится воспринимать каждый вес как текст, а для крупных сетей это быстро превращается в миллионы токенов. Theta обрабатывает тот же объём данных с гораздо меньшими вычислительными затратами.

Все три версии Theta доступны на Hugging Face, а примеры кода опубликованы на GitHub.

По оценке Dataist, Theta предлагает способ работать с нейросетями через их сжатое представление, но пока её преимущества подтверждены лишь отдельными испытаниями. Восстановление может снизить точность, а генерация новых моделей остаётся планом, а не доказанной возможностью.
