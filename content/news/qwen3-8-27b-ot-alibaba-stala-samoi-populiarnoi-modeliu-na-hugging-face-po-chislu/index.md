---
lang: ru
title: Qwen3.8-27B от Alibaba стала самой популярной моделью на Hugging Face по числу лайков
teaser: Модель Alibaba Qwen3.8-27B собрала почти 19 000 лайков с момента выхода в августе — это рекорд Hugging Face. В осеннем отчёте платформы о состоянии открытых моделей говорится, что по результатам бенчмарков они отстают от закрытых на два-пять месяцев. Открытые модели быстро догоняют их в программировании, но пока заметно уступают в исследовательских задачах. Отчёт также фиксирует рост числа репозиториев, созданных ИИ-агентами, и наборов данных для робототехники. Отдельно в нём отмечено, что чипы Nvidia использовались для обучения более 40% самых скачиваемых моделей.
published_at: '2026-12-04T19:08:02.204817+00:00'
listed_at: '2026-12-04T19:08:18.019586+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/alibabas-qwen3-8-27b-becomes-hugging-faces-most-liked-model/
recent_note: Кстати, [Nous Research убрала пропаганду из Qwen3.8-27B](https://dataist.ai/news/gosudarstvennaia-propaganda-v-nekotorykh-kitaiskikh-ii-modeliakh-lish-tonkii-slo/) — та же модель теперь лидирует по лайкам. Похоже, открытые модели ценят не только за качество, но и за возможность менять их под себя.
has_cover: true
cover_ref: 3156122653355201579
translation: /news/alibabas-qwen3-8-27b-sets-a-hugging-face-record-for-likes/
related:
- /news/ii-i-sila-sposobnaia-preobrazit-obshchestvo/
- /news/black-forest-labs-vypustila-flux-3-1-image-redaktirovanie-izobrazhenii-razmerom/
- /news/audiodvoinik-spotify-wrapped-vyzyvaet-voprosy-o-privatnosti-dannykh/
- /news/v-posledniuiu-minutu-v-10-letnii-plan-bernema-dobavliaiut-bolshe-mer-po-razvitii/
- /news/es-i-vosem-korporatsii-zapuskaiut-programmu-razvitiia-chipov-i-promyshlennogo-ii/
- /news/commitment-tuning-kak-obuchat-modeli-rassuzhdeniia-bez-razmechennykh-tsepochek-r/
- /news/bill-geits-preduprezhdaet-bespretsedentnaia-volna-kiberatak-s-pomoshchiu-ii-obru/
- /news/vse-pytaiutsia-perekhitrit-drug-druga-kak-ii-meniaet-rynok-truda-dlia-soiskatele/
- /news/poka-tramp-ne-reguliruet-ii-shtaty-berut-na-sebia-vedushchuiu-rol-v-etoi-borbe/
- /news/matematicheskie-teksty-sozdannye-ii-polny-oshibok-liudi-pytaiutsia-ispravit-ikh/
- /news/kak-ii-iznutri-zakhvatyvaet-farmatsevticheskuiu-otrasl/
- /news/oesr-mirovoi-ekonomike-groziat-obval-rynka-iz-za-ii-i-posledstviia-voiny-na-bliz/
- /news/opaseniia-iz-za-nevypolneniia-openai-plana-po-vyruchke-obvalili-aktsii-tekhkompa/
- /news/gumanoidy-vykhodiat-na-rabotu-chto-zhdet-ikh-na-zavodakh-i-v-servise/
- /news/venturebeat-proverila-9-peredovykh-ii-modelei-na-realnykh-zadachakh-otladki-gemi/
- /news/v-senate-poshatnulas-reputatsiia-glavy-nvidia-dzhensena-khuanga/
- /news/startapy-v-sfere-vaib-kodinga-ishchut-rost-v-reklame-no-riskuiut-otkryt-dorogu-s/
- /news/aikido-uvelichila-otsenku-v-chetyre-raza-do-4-mlrd-i-stala-samym-dorogim-kiberst/
- /news/byvshii-sotrudnik-obviniaet-anthropic-v-tom-chto-ei-nuzhen-openai-v-roli-pugala/
- /news/ii-prochat-budushchee-v-shopinge-no-na-chernuiu-piatnitsu-pochti-nikto-ne-iskal/
---

Три из пяти моделей с наибольшим числом лайков на Hugging Face теперь созданы в Китае. Но в рейтинге платформы есть и модель, которая почти два года удерживается среди лидеров: Flux.1-dev от Black Forest Labs из Фрайбурга занимала первое или второе место во всех четырёх срезах отчёта. Hugging Face связывает новый интерес к её репозиторию с обновлениями и анонсами, в том числе Flux 3. По числу производных моделей Black Forest Labs уступает только Qwen и моделям Google. Почти все производные от Flux — адаптеры, небольшие дополнения для настройки стиля изображений.

```figure
src: fig_0.jpg
caption: Qwen3.8-27B возглавила рейтинг за октябрь
source: "Источник: [the-decoder.com](https://the-decoder.com/alibabas-qwen3-8-27b-becomes-hugging-faces-most-liked-model/)"
```

## Открытые модели сокращают отставание

На независимом бенчмарке разработки программного обеспечения DeepSWE модели GLM-5.3 от Z.ai и Kimi K3 от Moonshot AI решают почти столько же задач, сколько Claude Fable 5. При этом одна задача с GLM-5.3 обходится примерно на 70% дешевле.

В исследовательских задачах разрыв больше. В октябре Artificial Analysis добавила такие тесты в свой индекс Intelligence Index: теперь они формируют четверть его итоговой оценки. Лучшие открытые модели набирают на этих тестах немногим больше половины баллов Claude Opus 5.5.

Оценки отставания меняются в зависимости от того, какие модели и возможности сравнивают. Ранее в этом году Epoch AI оценивала средний разрыв между американскими моделями и китайскими, почти все из которых открытые, в семь месяцев. В июле Британский институт безопасности ИИ оценил отставание открытых моделей от передовых в кибервозможностях в четыре-семь месяцев. В 2025 году оно составляло шесть-десять месяцев. Новые ограничения США для китайских разработчиков ИИ могут замедлить дальнейшее сокращение разрыва.

```figure
src: fig_1.jpg
caption: "Открытые модели, такие как Kimi K3.1 Pro, достигают результатов, которых ведущие проприетарные модели достигли несколькими месяцами ранее"
source: "Источник: [the-decoder.com](https://the-decoder.com/alibabas-qwen3-8-27b-becomes-hugging-faces-most-liked-model/)"
```

## ИИ-агенты создают всё больше репозиториев

В сентябре больше всего репозиториев среди агентов для программирования создал Claude Code, за ним шёл Codex. В целом такие агенты создали каждый седьмой новый репозиторий за месяц.

Инструменты для агентов и серверы MCP теперь дают около пятой части новых Spaces — небольших веб-приложений на Hugging Face. В 2024 году их доля составляла 3%. Вместе эти инструменты стали крупнейшей категорией новых Spaces.

По данным OpenRouter, программное обеспечение с агентами, например OpenClaw и Hermes, направляет около трети запросов к открытым моделям. Чаще всего выбирают недорогие быстрые модели от DeepSeek и Z.ai.

```html
<figure class="my-10 md:my-14 fade-in max-w-4xl mx-auto w-full"><div class="arxiv-chart flex flex-col items-center"><img src="https://dataist.ai/news/qwen3-8-27b-ot-alibaba-stala-samoi-populiarnoi-modeliu-na-hugging-face-po-chislu/fig_2.jpg" alt="На Claude Code приходилось 36 процентов репозиториев, созданных агентами, с апреля по сентябрь" class="w-full object-contain rounded-lg">
<p class="text-sm md:text-base text-gray-800 dark:text-gray-300 mt-5 text-center font-mono max-w-3xl leading-relaxed">На Claude Code приходилось 36 процентов репозиториев, созданных агентами, с апреля по сентябрь</p><figure class="my-10 md:my-14 fade-in max-w-4xl mx-auto w-full"><div class="arxiv-chart flex flex-col items-center"><img src="https://dataist.ai/news/qwen3-8-27b-ot-alibaba-stala-samoi-populiarnoi-modeliu-na-hugging-face-po-chislu/fig_5.jpg" alt="На диаграмме отдельно показаны модели, обученные на чипах Nvidia, и модели, обученные на другом оборудовании или на оборудовании, которое не указано" class="w-full object-contain rounded-lg"><p class="text-sm md:text-base text-gray-800 dark:text-gray-300 mt-5 text-center font-mono max-w-3xl leading-relaxed">На диаграмме отдельно показаны модели, обученные на чипах Nvidia, и модели, обученные на другом оборудовании или на оборудовании, которое не указано</p><p class="text-xs md:text-sm text-gray-500 dark:text-gray-400 mt-2 text-center font-mono">Источник: <a href="https://the-decoder.com/alibabas-qwen3-8-27b-becomes-hugging-faces-most-liked-model/" target="_blank" rel="noopener nofollow" class="underline hover:no-underline">the-decoder.com</a></p></div></figure>
<p class="text-xs md:text-sm text-gray-500 dark:text-gray-400 mt-2 text-center font-mono">Источник: <a href="https://the-decoder.com/alibabas-qwen3-8-27b-becomes-hugging-faces-most-liked-model/" target="_blank" rel="noopener nofollow" class="underline hover:no-underline">the-decoder.com</a></p>
</div></figure>
```

## Наборы данных для робототехники набирают популярность

С 2022 по 2026 год робототехника поднялась с 40-го на второе место среди категорий наборов данных Hugging Face. Выше неё — только генерация текста. Тысячи людей теперь собирают данные с помощью собственных роботов. В месячном выражении загрузки наборов данных для робототехники достигли 15-кратного уровня прошлого года.

Растёт и объём научных данных. С января по ноябрь исследователи поделились примерно в 4,4 раза большим числом наборов данных, чем за тот же период 2025 года.

```figure
src: fig_3.jpg
caption: "В отчёте отслеживаются такие области, как медицина, математика и наблюдение за Землёй"
source: "Источник: [the-decoder.com](https://the-decoder.com/alibabas-qwen3-8-27b-becomes-hugging-faces-most-liked-model/)"
```

```figure
src: fig_4.jpg
caption: "С января по конец ноября 2026 года исследователи загрузили примерно в 4,4 раза больше научных наборов данных, чем за тот же период 2025 года"
source: "Источник: [the-decoder.com](https://the-decoder.com/alibabas-qwen3-8-27b-becomes-hugging-faces-most-liked-model/)"
```

## Nvidia лидирует в обучении моделей, сделку проверяют в США

Чипы Nvidia использовались для обучения 41,6% из примерно 3 600 самых скачиваемых моделей на Hugging Face. Около половины моделей не раскрывают, на каком оборудовании их обучали. Среди тех, кто раскрыл эту информацию, Nvidia заметно опережает других производителей. Nemotron 3.5 Lightning от Nvidia также стала самой скачиваемой западной моделью среди вышедших этой осенью.

В отчёте не упоминается планируемая покупка Hugging Face компанией Nvidia примерно за $12,9 млрд. О сделке объявили в сентябре; Nvidia рассчитывает закрыть её в первой половине 2027 года. Генеральный директор Nvidia Дженсен Хуанг пообещал, что Hugging Face останется открытой для производителей любого оборудования, а разработчики смогут обучать и запускать модели без чипов Nvidia. Министерство юстиции США проверяет, не позволит ли контроль над крупной платформой распространения ИИ Nvidia навредить конкурентам.

По оценке Dataist, данные отчёта показывают две параллельные тенденции: открытые модели становятся конкурентоспособнее в программировании, а Hugging Face всё активнее используют для разработки с ИИ-агентами и робототехники. При этом в исследовательских задачах открытые модели пока отстают, а покупка платформы Nvidia ещё проходит проверку антимонопольных органов.
