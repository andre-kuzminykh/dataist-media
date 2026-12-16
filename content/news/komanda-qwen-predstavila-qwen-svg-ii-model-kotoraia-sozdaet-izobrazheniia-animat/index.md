---
lang: ru
title: Команда Qwen представила Qwen-SVG — ИИ-модель, которая создаёт изображения, анимацию, текст и звук в виде кода
teaser: Команда Qwen компании Alibaba представила Qwen-SVG — модель, которая создаёт изображения, анимацию, субтитры и звук в виде кода внутри одного файла, воспроизводимого в браузере. Для графики она использует векторные контуры и ключевые кадры, а для речи и музыки — математическое представление звуковых волн. Alibaba показала примеры от превращения фотографий в векторную графику до мультсцен со звуком, но не опубликовала результаты бенчмарков, размер модели и сведения о данных для обучения.
published_at: '2026-12-11T18:07:47.016406+00:00'
listed_at: '2026-12-11T18:08:01.642631+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/alibabas-qwen-team-unveils-qwen-svg-an-ai-model-that-generates-images-animation-text-and-sound-as-code/
has_cover: true
cover_ref: 11931575122602466105
translation: /news/alibaba-introduces-qwen-svg-for-code-based-image-and-sound-generation/
related:
- /news/startap-v-dukhe-spacex-privlek-320-mln-na-okhlazhdenie-data-tsentrov/
- /news/data-tsentr-ilona-maska-v-tennessi-vybrasyvaet-shleif-zagriazneniia-vozdukha-zam/
- /news/10-let-ot-znakovoi-nauchnoi-raboty-do-milliona-obsledovanii-glaz-s-pomoshchiu-ii/
- /news/seks-narkotiki-i-dopusk-k-gostaine-chem-opasna-natsionalizatsiia-ii/
- /news/dolzhny-li-rukovoditeli-ii-kompanii-popadat-v-tiurmu-esli-ikh-tekhnologii-ispolz/
- /news/ii-vse-aktivnee-vnedriaiut-v-eko-no-pomogaet-li-on-neizvestno/
- /news/ii-vot-vot-porodit-nevidannoe-prezhde-neravenstvo-v-dokhodakh/
- /news/ii-agent-instinct-zapustil-sobstvennoe-prilozhenie-pered-udaleniem-iz-whatsapp/
- /news/issledovanie-swiss-re-pokazalo-khoroshie-rezultaty-waymo-no-kakikh-issledovanii/
- /news/aktsii-nvidia-polnostiu-rasteriali-rost-vyzvannyi-vozvrashcheniem-khuanga/
- /news/za-shumikhoi-vokrug-nvidia-teriaiutsia-glavnye-voprosy-o-chipovoi-voine-ssha-s-k/
- /news/anthropic-obnovila-otsenki-riskov-nesoglasovannosti-ii-i-avtomatizatsii-ii-razra/
- /news/inzhener-google-uvolilsia-nazvav-tempy-razvitiia-ii-bezrassudnymi/
- /news/anthropic-zapustila-claude-duet-bolee-chem-v-150-stranakh-bez-lista-ozhidaniia/
- /news/google-vypustila-gemini-transcribe-1-i-gemini-transcribe-live-1-nizhe-tseny-mens/
- /news/instinct-dobavila-svoego-ii-agenta-v-google-messages-s-podderzhkoi-rcs/
- /news/black-forest-labs-vypustila-flung-8b-svoiu-pervuiu-iazykovuiu-model-na-baze-tekh/
- /news/gemini-v-chrome-teper-avtomaticheski-primeniaet-sokhranennye-ii-navyki/
- /news/neirolekt-ponimaet-tolko-ii-i-eto-problema-dlia-liudei/
- /news/sud-velikobritanii-postanovil-vesa-ii-modeli-ne-iavliaiutsia-nezakonnoi-kopiei/
---

## Как Qwen-SVG описывает графику и движение

Мультимодальные модели обычно переводят изображения и звук во внутренние числовые представления, которые трудно напрямую интерпретировать. Qwen-SVG вместо этого кодирует текст, изображения, видео и звук программными инструкциями: код определяет, что отобразить, и позволяет редактировать каждый элемент. Поэтому создание разных медиа для модели становится одной задачей по программированию.

В блоге команда Qwen показала фотографию, превращённую в векторную графику, анимированную бабочку и мультсцену с движением, субтитрами и голосом. Каждый пример можно скачать в формате SVG.

```figure
src: fig_0.jpg
caption: "Qwen-SVG превращает фотографию в векторную графику. Контуры передаются линиями, а градиенты воспроизводят цвета цветов и чая"
source: "Источник: [the-decoder.com](https://the-decoder.com/alibabas-qwen-team-unveils-qwen-svg-an-ai-model-that-generates-images-animation-text-and-sound-as-code/)"
```

Объекты модель рисует контурами и простыми фигурами, а для света, теней и материалов использует градиенты. Именованные группы объединяют объекты и их части: в коде, например, можно найти струны гитары или отдельные дольки апельсина. По словам команды, прежние подходы к SVG в основном подходили для простых значков, тогда как Qwen-SVG создаёт интерьеры, уличные сцены и натюрморты, а также переводит фотографии в векторный формат.

В отчёте приведены 15 фотографий и их векторных версий — вплоть до отдельных струн на гитаре и конфет.

```figure
src: fig_1.jpg
caption: "Пятнадцать фотографий рядом с их SVG-реконструкциями, вплоть до струн на гитаре и отдельных конфет"
source: "Источник: [the-decoder.com](https://the-decoder.com/alibabas-qwen-team-unveils-qwen-svg-an-ai-model-that-generates-images-animation-text-and-sound-as-code/)"
```

Для анимации модель применяет SVG-анимацию или ключевые кадры CSS: перемещает, поворачивает и масштабирует объекты. Чтобы показать жест, она может подменить рисунок части тела другим — например, использовать два варианта положения руки.

```figure
src: fig_2.jpg
caption: Код задаёт движение бабочки всего в нескольких точках времени. Остальное рассчитывает браузер
source: "Источник: [the-decoder.com](https://the-decoder.com/alibabas-qwen-team-unveils-qwen-svg-an-ai-model-that-generates-images-animation-text-and-sound-as-code/)"
```

## Текст и каллиграфия

Обычный набор текста Qwen-SVG хранит как текстовый элемент: в нём указаны символы, шрифт, положение и интервалы. Благодаря этому слова и расположение надписей остаются редактируемыми.

Каллиграфию модель описывает иначе — строит контуры символов в виде SVG-путей. Если изменить контрольные точки этих путей, изменится форма букв.

```figure
src: fig_3.jpg
caption: Стандартные надписи остаются редактируемым текстом. Для каллиграфии Qwen-SVG описывает контуры и порядок штрихов
source: "Источник: [the-decoder.com](https://the-decoder.com/alibabas-qwen-team-unveils-qwen-svg-an-ai-model-that-generates-images-animation-text-and-sound-as-code/)"
```

## Звук в виде математических волн

Для аудио команда разработала формат CodeAudio. Он разбивает речь, звуковые эффекты или музыку на короткие перекрывающиеся временные окна, каждое из которых задаётся суммой косинусных волн. В основе метода — модифицированное дискретное косинусное преобразование, или MDCT, которое также используют аудиокодеки вроде AAC.

```figure
src: fig_4.jpg
caption: CodeAudio разбивает звук на короткие перекрывающиеся фрагменты и сохраняет каждый из них в виде строки кода
source: "Источник: [the-decoder.com](https://the-decoder.com/alibabas-qwen-team-unveils-qwen-svg-an-ai-model-that-generates-images-animation-text-and-sound-as-code/)"
```

Для каждого окна код задаёт время начала, вклад каждой частоты и громкость. Фоновый шум Qwen-SVG описывает отдельно в 11 частотных полосах, а JavaScript-декодер восстанавливает звуковую волну при воспроизведении.

Авторы сравнивают CodeAudio с кривыми Безье, которые задают округлые формы векторной графики: изменение контрольной точки меняет кривую. В CodeAudio изменение отдельного коэффициента корректирует конкретную волну. В примере команды замена значения с -3 на -6 увеличивает амплитуду тона частотой 429,7 герца в четыре раза. Речевой фрагмент с чуть более чем 73 000 отсчётов занимает 107 строк кода.

```figure
src: fig_5.jpg
caption: Коэффициент CodeAudio работает как контрольная точка в векторной графике. Он регулирует одну волну
source: "Источник: [the-decoder.com](https://the-decoder.com/alibabas-qwen-team-unveils-qwen-svg-an-ai-model-that-generates-images-animation-text-and-sound-as-code/)"
```

## Девять задач и пока без сравнений

В отчёте описаны девять задач: создание каллиграфии, изображений, анимации и звука по текстовому описанию, превращение фотографий и видео в анимированную векторную графику, а также объединение анимации и звука в одной сцене. В одном примере модель получает фотографию и промт, а затем создаёт анимацию, где девочка опускает книгу в коробку с глухим стуком. Среди аудиопримеров — речь на английском и китайском языках, мультяшные звуковые эффекты, флейта и кларнет.

Команда не опубликовала бенчмарки или сравнения с другими моделями и не выпустила веса Qwen-SVG. Неизвестно, планирует ли Alibaba сделать их открытыми. В отчёте также нет сведений о базовой модели, данных для обучения и размере модели. Авторы рассматривают код как возможную основу нового подхода к мультимодальному пониманию и генерации.

Чуть меньше года назад Alibaba представила Qwen-Image-Layered, которая разделяет изображения на отдельные редактируемые слои. Qwen-Image-3.0, напротив, по-прежнему создаёт инфографику и газетные страницы как растровые изображения. Ранее на этой неделе Google выпустила Nano Banana 3: она может разделить изображение максимум на шесть слоёв и экспортировать его в SVG.

По оценке Dataist, Qwen-SVG переносит редактирование медиа в сам код: элементы изображения, движение и звук описываются в одном формате. Пока заявленные возможности показаны на примерах, а отсутствие бенчмарков, весов и сведений об обучении не позволяет оценить качество модели и сравнить её с другими системами.
