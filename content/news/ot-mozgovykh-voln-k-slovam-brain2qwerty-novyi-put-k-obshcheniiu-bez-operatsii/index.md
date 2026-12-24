---
lang: ru
title: 'От мозговых волн к словам: Brain2Qwerty — новый путь к общению без операции'
teaser: Исследовательская команда представила Brain2Qwerty v2 — систему, которая в реальном времени переводит неинвазивно записанную мозговую активность в предложения. Модель обучили на данных девяти добровольцев и примерно 22 000 предложений, записанных с помощью МЭГ во время набора текста. Точность распознавания слов достигла 61%, а у лучшего участника — 78%. Команда также открыла исходный код обучения версий v1 и v2, а Basque Center on Cognition, Brain, and Language выпускает набор данных для v1.
published_at: '2026-08-31T01:46:12.592829+00:00'
listed_at: '2026-08-31T01:46:50.494360+00:00'
category: ai
score: 0.9
source: https://ai.meta.com/blog/brain2qwerty-brain-ai-human-communication/
has_cover: true
cover_ref: 6947944365059118465
translation: /news/brain2qwerty-v2-reaches-61-word-accuracy-with-no-implant/
robots: max-image-preview:large
topics:
- code
related:
- /news/predstavliaem-claude-sonnet-5/
- /news/generiruite-traektorii-tsepochki-rassuzhdenii-i-avtometki-s-nvidia-alpamayo-2-su/
- /news/nvidia-obkhodit-amd-do-piati-raz-v-novom-teste-ii-agentov/
- /news/zapanikovavshie-tekhnoglavy-pytaiutsia-smenit-ritoriku-ob-ii-tsodakh/
- /news/znakomtes-muse-image-i-muse-video/
- /news/kitaiskie-avtoproizvoditeli-vsled-za-tesla-staviat-na-robotov-kak-na-novyi-istoc/
- /news/musk-bystree-narastit-vypusk-gazovykh-turbin-no-est-problema-zagriazneniia/
- /news/meta-bytedance-i-youtube-kontroliruiut-94-rynka-vertikalnogo-video-obemom-150-ml/
- /news/samye-strashnye-katastrofy-ii-nagrianut-bez-preduprezhdeniia/
- /news/pochemu-samye-goriachie-novinki-sredi-nosimykh-ustroistv-khotiat-chtoby-ikh-igno/
- /news/nastroeniia-vokrug-ii-portiatsia-otzyvy-rabotnikov-pokazyvaiut-rastushchee-nedov/
- /news/mit-preduprezhdaet-ii-uzhe-vypolniaet-pochti-liubye-zadaniia-bakalavriata-vuz-ob/
- /news/kak-ii-modeli-meta-zapuskaiut-pervuiu-volnu-proektov-missii-genesis/
- /news/planetarnyi-dvizhok-prognozirovaniia-earth-ai-avtomatiziruet-globalnye-modeli/
- /news/generalist-dostigla-otsenki-v-3-mlrd-soobshchaiut-istochniki/
- /news/neocloud-lambda-privlekla-1-mlrd-dolgovogo-finansirovaniia-na-novye-chipy/
- /news/ii-zastavliaet-vrachei-sprashivat-chto-nam-ostaetsia/
- /news/openai-otkliuchaet-cursor-posle-sdelki-spacex-iz-za-prezhnikh-narushenii-dogovor/
- /news/uchenye-dali-12-letnim-ii-repetitora-naverniaka-vy-znaete-chto-oni-s-nim-delali/
- /news/pereosmyslit-nezavisimost-kak-ii-meta-meniaet-robotov-universiteta-pittsburga/
---

```figure
src: fig_0.mp4
source: "Источник: [ai.meta.com](https://ai.meta.com/blog/brain2qwerty-brain-ai-human-communication/)"
```

В прошлом году команда представила Brain2Qwerty v1 — исследование по переводу мозговой активности в текст без хирургического импланта. Теперь появилась версия v2: сквозной конвейер, который расшифровывает предложения в реальном времени по неинвазивным записям мозга и приближается по точности к методам, для которых требуется операция.

Чтобы ускорить исследования в нейронауке, авторы открывают полный код обучения Brain2Qwerty v1 и v2. Партнёр проекта, Basque Center on Cognition, Brain, and Language (BCBL), также публикует набор данных для v1.

Такая технология может помочь миллионам людей с повреждениями мозга, из-за которых они теряют способность общаться. Инвазивные методы — стереотаксическая электроэнцефалография и электрокортикография — уже показывали, что нейропротез, передающий сигналы системе расшифровки на базе ИИ, способен восстановить коммуникацию. Однако масштабировать такие решения сложно. Неинвазивный подход должен помочь сократить этот разрыв.

```figure
src: fig_1.jpg
source: "Источник: [ai.meta.com](https://ai.meta.com/blog/brain2qwerty-brain-ai-human-communication/)"
```

Brain2Qwerty v2 обучали примерно на 22 000 предложений от девяти добровольцев. Каждый участник проводил по 10 часов в устройстве для магнитоэнцефалографии (МЭГ) и в это время активно набирал текст.

Вместо заранее спроектированных конвейеров для поиска отдельных нейронных событий команда использовала сквозное глубокое обучение. Система расшифровывает данные непосредственно из исходных мозговых сигналов.

```figure
src: fig_2.jpg
source: "Источник: [ai.meta.com](https://ai.meta.com/blog/brain2qwerty-brain-ai-human-communication/)"
```

Файн-тюнинг больших языковых моделей на нейронных данных позволяет учитывать смысловой контекст. Благодаря этому система связывает зашумлённые записи мозга с последовательным языком.

Для поиска оптимизаций конвейера расшифровки команда привлекла ИИ-агентов. При этом итоговые настройки обучения инженеры выбрали вручную.

```figure
src: fig_3.jpg
source: "Источник: [ai.meta.com](https://ai.meta.com/blog/brain2qwerty-brain-ai-human-communication/)"
```

Brain2Qwerty v2 восстанавливает связные предложения из зашумлённых нейронных сигналов. Точность распознавания слов составила **61%** — против 8% у других неинвазивных методов. Для лучшего участника показатель достиг **78%**: более половины всех предложений система расшифровывала с одной ошибкой в слове или без неё.

```facts cols=2
22 000 | предложений для обучения
61% | точность слов
8% | точность других неинвазивных методов
78% | результат лучшего участника
```

Авторы также обнаружили, что точность расшифровки растёт логарифмически вместе с объёмом данных. Это указывает на возможность сократить оставшийся разрыв с хирургическими методами за счёт дальнейшего увеличения набора данных.

Работа входит в программу по созданию открытых базовых моделей мозга. В неё уже входят модель Tribev2 для кодирования восприятия, NeuralSet для обработки мозговых данных в больших масштабах и NeuralBench для систематической оценки моделей.

Команда развивает проект вместе с сообществом. В рамках инициативы Digital Brain Project она недавно создала фонд на $5 миллионов для поддержки открытых наборов данных. Авторы рассчитывают, что открытая работа поможет быстрее выявлять, диагностировать и лечить неврологические заболевания, чем исследования, ведущиеся изолированно.

```video outside
src: "https://video-bru2-1.xx.fbcdn.net/o1/v/t2/f2/m69/AQMFBDob3P46pJNLYmzETyt0b-vf34GSI9Xgb121nGNATas5I58coH9_U6DszbgZ0A9xQhbyictKBBByrbzGWudV.mp4?strext=1&_nc_cat=107&_nc_sid=8bf8fe&_nc_ht=video-bru2-1.xx.fbcdn.net&_nc_ohc=4g0ZR0aEG6QQ7kNvwFnkrKt&efg=eyJ2ZW5jb2RlX3RhZyI6Inhwdl9wcm9ncmVzc2l2ZS5GQUNFQk9PSy4uQzMuMTI4MC5hc2ljX2hxMl9oZF9wcm9ncmVzc2l2ZSIsInhwdl9hc3NldF9pZCI6MTU3MzU2NjIxMDk2NzMzMywiYXNzZXRfYWdlX2RheXMiOjY1LCJ2aV91c2VjYXNlX2lkIjoxMDYyNiwiZHVyYXRpb25fcyI6MTAsInVybGdlbl9zb3VyY2UiOiJ3d3cifQ%3D%3D&ccb=17-1&_nc_gid=CT1_MeL5unqe5FbiOe3IgQ&_nc_ss=7820f&_nc_zt=28&oh=00_AQJcpI1wzCPtYwkBPjCVF5hOAtAGteFkUw-GK-hJu2O3uA&oe=6A9ACA43&bitrate=3977235&tag=asic_hq2_hd_progressive"
poster: "https://scontent-bru2-1.xx.fbcdn.net/v/t15.5256-10/732068558_4374549919484016_2087299503952942598_n.jpg?_nc_cat=107&ccb=1-7&_nc_sid=b07905&_nc_ohc=phXG5g-GcmgQ7kNvwHmK19O&_nc_oc=Adr4rmjt8unj-3fv_mAJW3kDHB7JavWym1-8fMA96sUh1oeFnFkQ_w3G_PEI8uRK72g&_nc_zt=23&_nc_ht=scontent-bru2-1.xx&_nc_gid=CT1_MeL5unqe5FbiOe3IgQ&_nc_ss=7820f&oh=00_AQJv2hnoVO1WDtoGAUSLa22xjanKpUawetGEFhGcr4XHGw&oe=6A9ABE7B"
source: "Источник: [ai.meta.com](https://ai.meta.com/blog/brain2qwerty-brain-ai-human-communication/)"
```
