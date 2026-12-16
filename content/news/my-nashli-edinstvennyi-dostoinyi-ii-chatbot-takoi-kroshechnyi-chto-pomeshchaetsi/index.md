---
lang: ru
title: Мы нашли единственный достойный ИИ-чатбот — такой крошечный, что помещается на одну дискету MS-DOS
teaser: 'Модель на 367 тысяч параметров занимает всего 380 КБ и помещается на дискету. Она работает на компьютерах с MS-DOS, а для запуска ей нужно 540 КБ памяти. Модель обучили на 3 500 фактах, поэтому её ответы часто неверны: она может правильно назвать китов млекопитающими и Александра Грэма Белла изобретателем телефона, но утверждает, что 17 × 23 = 96. Проект показывает, насколько маленькой может быть языковая модель, хотя её способности пока ограничены.'
published_at: '2026-11-21T20:07:35.561888+00:00'
listed_at: '2026-11-21T20:07:46.556857+00:00'
category: ai
score: 0.8
source: https://futurism.com/artificial-intelligence/ai-model-floppy-disk
has_cover: true
cover_ref: 466534218586286432
translation: /news/a-380-kb-ai-model-runs-on-an-ms-dos-computer/
related:
- /news/gibel-chelovechestva-ne-sdelaiut-li-roboruki-liudei-nenuzhnymi/
- /news/kak-google-duplex-nauchilas-zvonit-kompaniiam-za-vas-cherez-gemini/
- /news/chem-bolshe-tekstov-chitala-ii-t-mobile-tem-khuzhe-stanovilis-ee-otvety/
- /news/openai-znachitelno-uslozhnila-izvlechenie-vnutrennikh-rassuzhdenii-svoikh-noveis/
- /news/federalnye-vlasti-ssha-rassleduiut-problemy-s-bukhgalterskoi-otchetnostiu-nvidia/
- /news/lozh-dzhensena-khuanga-vstrevozhila-sovet-nvidia-eshche-do-ego-otstavki/
- /news/signal-blokiruet-skrinshoty-na-ios-27-i-android-chtoby-ii-agenty-ne-chitali-lich/
- /news/matematik-anthropic-utverzhdaet-chto-dokazal-gipotezu-rimana-s-pomoshchiu-claude/
- /news/zabudte-o-robotakh-buntariakh-po-nastoiashchemu-nas-dolzhny-pugat-tekhnomilliard/
- /news/samyi-nepravilno-poniatyi-grafik-v-sfere-ii-poluchil-krupnoe-obnovlenie/
- /news/chipy-vyderzhat-usloviia-kosmosa-a-vyderzhit-li-ikh-finansirovanie/
- /news/doch-dzhensena-khuanga-tozhe-rabotaet-v-nvidia-po-soobshcheniiam-ona-krichit-na/
- /news/rasprodazha-tekhaktsii-mozhet-usilitsia-prezhde-chem-poiavitsia-povod-pokupat/
- /news/nvidia-vkladyvaet-ne-menee-500-mln-v-diffuzionnye-modeli-inception-chtoby-usilit/
- /news/analiz-bloomberg-vakansii-v-kitae-dlia-rabotnikov-pod-vliianiem-ii-stalo-sokrash/
- /news/stavka-google-na-ii-oborachivaetsia-gromkim-provalom/
- /news/google-obnovila-glavnuiu-stranitsu-eshche-silnee-prevrativ-poisk-v-ii-servis-otv/
- /news/byvshii-predsedatel-sec-geri-gensler-ii-uzhe-v-puzyre-kotoryi-lopnet-i-obernetsi/
- /news/anthropic-zavershila-ipo-i-parallelnoe-chastnoe-razmeshchenie-banki-polnostiu-vy/
- /news/sem-osnovatelei-anthropic-zarabotali-pochti-2-mlrd-na-rekordnom-ipo/
---

## Модель для старого компьютера

О проекте рассказали на Hackaday. Модель написана на Turbo C 2.0 и работает под управлением MS-DOS — операционной системы Microsoft, распространённой на персональных компьютерах в 1980-х и начале 1990-х годов. По словам создателя проекта, для разработки использовалась Anthropic Fable 5.2, а для обучения — Opus 5.5. Получается, что компактную модель создали с помощью более крупных моделей.

В модели 367 000 параметров — намного меньше нескольких миллиардов, которые обычно есть даже у «лёгких» моделей. Её веса занимают 380 КБ и записаны в 8-битном формате. Для работы требуется 540 КБ памяти.

```facts cols=2
367 000 | параметров
380 КБ | размер весов
540 КБ | памяти для запуска
3 500 | фактов для обучения
```

## Верные факты и выдуманный король Франции

У модели ретроинтерфейс. В одном из примеров она правильно отвечает, что киты — млекопитающие, а Александр Грэм Белл изобрёл телефон. Но на вопрос о произведении 17 на 23 модель отвечает числом 96.

На вопрос «Кто король Франции?» она с уверенностью 100% назвала «Антарсе Ньютон». Авторы материала отмечают, что не знают, существовал ли когда-либо человек с таким именем.

По оценке Dataist, проект показывает, что языковую модель можно уместить в объём, подходящий для дискеты, и запустить на компьютере эпохи MS-DOS. Но небольшие размер и требования к памяти не означают надёжных ответов: модель обучена всего на 3 500 фактах и часто выдумывает сведения.
