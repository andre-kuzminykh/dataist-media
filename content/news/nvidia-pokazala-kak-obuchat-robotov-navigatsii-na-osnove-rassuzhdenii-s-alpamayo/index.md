---
lang: ru
title: NVIDIA показала, как обучать роботов навигации на основе рассуждений с Alpamayo
teaser: 'NVIDIA представила Alpamayo 2 Edge for Robotics — модель зрение–язык–действие с 2 млрд параметров для навигации роботов в помещениях и на улице. Она строит маршрут по изображениям с камер и инструкциям на естественном языке; в тестах на навигацию модель показала наивысшую долю успешно выполненных задач среди сравниваемых, хотя была самой компактной. NVIDIA также опубликовала рецепты дообучения для гуманоидов и внедорожного вождения: после трёх эпох на 60 сценариях ошибка предсказания траектории снизилась на 67%, а схема с несколькими экспертами уменьшила ошибку на бездорожье на 13,0% и восстановила 5,6% точности на дороге.'
published_at: '2026-12-03T15:08:03.142644+00:00'
listed_at: '2026-12-03T15:08:29.672716+00:00'
category: robotics
score: 0.9
source: https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/
recent_note: Недавно NVIDIA [представила GR00T 2](https://dataist.ai/news/gr00t-2-ot-nvidia-smotrit-video-s-liudmi-a-zatem-predstavliaet-sebia-robotom/), модель, которая переносит движения людей из видео на роботизированную руку.
has_cover: true
cover_ref: 10390435864660525250
translation: /news/nvidia-shows-how-alpamayo-trains-robots-for-reasoning-based-navigation/
related:
- /news/antiutopicheskii-servis-ii-dlia-rasstavanii-okazalsia-reklamnoi-aktsiei/
- /news/mistral-ai-primenila-arkhitekturu-iazykovykh-modelei-dlia-rascheta-fiziki-avtomo/
- /news/v-niu-iorke-vveli-moratorii-na-data-tsentry-no-ogromnyi-proekt-mogut-vse-zhe-pos/
- /news/glava-arm-soglasoval-kompensatsionnyi-paket-na-sotni-millionov-posle-otkaza-ot-p/
- /news/art-basel-miami-2026-khudozhniki-osmysliaiut-nastuplenie-ii-i-peredovykh-tekhnol/
- /news/ne-ignoriruite-eto-openai-anthropic-i-microsoft-srochno-prizvali-pereiti-na-pere/
- /news/bum-ii-v-evrope-mozhet-privesti-k-vybrosam-na-urovne-belgii-za-god/
- /news/openai-peredumala-otkliuchat-cursor-posle-novoi-sdelki-so-spacex/
- /news/kitai-uzhestochaet-kontrol-nad-potokom-vulgarnykh-i-odnotipnykh-ii-mikrodram/
- /news/novaia-zhaloba-o-narushenii-prav-cheloveka-kasaetsia-vybrosov-openai/
- /news/instagram-uzhestochaet-pravila-dlia-realistichnogo-kontenta-sozdannogo-ii-bez-po/
- /news/amazon-ubiraet-igrushki-s-ii-posle-serii-intsidentov-v-dukhe-chaki/
- /news/kak-sudam-otsenivat-dipfeikovye-dokazatelstva-federalnyi-sudia-predlagaet-plan-d/
- /news/perplexity-poimala-avtonomnogo-ii-khakera-pytavshegosia-ukrast-tokeny/
- /news/ne-panikuite-ii-poka-slishkom-leniv-chtoby-uluchshat-samogo-sebia/
- /news/aws-vpervye-pozvolit-zapuskat-claude-lokalno-v-infrastrukture-kompanii/
- /news/google-predstavila-gemini-4-live-i-live-translate-golosovye-modeli-v-tri-raza-de/
- /news/gendirektor-sonar-tarik-shaukat-ii-fabrikam-po-prezhnemu-nuzhna-pomoshch-liudei/
- /news/iz-za-pravil-premii-pridumannykh-do-epokhi-ii-clay-mathematics-institute-ne-znae/
- /news/politiki-speshno-dobivaiutsia-zapreta-kompaniiam-obuchat-ii-na-vashei-rabochei-p/
---

## Навигация за пределами автомобилей

NVIDIA развивает Alpamayo для гуманоидов, промышленной техники, автономных мобильных роботов и четвероногих роботов. Навигация — первый этап работы над системой автономного управления, основанной на рассуждениях и рассчитанной на разные типы роботов.

```figure
src: fig_0.jpg
source: "Источник: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

```figure
src: fig_1.mp4
source: "Источник: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

Alpamayo 2 Edge for Robotics продолжает архитектуру модели для автомобилей Alpamayo 2 Edge. Её обучали на реальных и синтетических данных о навигации. Модель воспринимает обстановку и пространственные отношения, а затем предсказывает путевые точки по изображениям с камер и инструкциям на естественном языке. Каждая точка задаётся координатами x и y и углом поворота yaw; для исполнения маршрута нужен совместимый контроллер движения.

Модель поддерживает до четырёх камер — переднюю, заднюю, левую и правую. Набор камер и история наблюдений настраиваются под датчики и задачи конкретного робота. Вместе с уже доступными методами оптимизации это позволяет выполнять инференс в реальном времени на NVIDIA Jetson Thor.

В тестах сравнивали навигацию из комнаты в комнату, перемещение между разными комнатами и достижение объектов-целей. Доля успеха показывает, какой процент эпизодов закончился выполнением задачи. Отдельно проверяли навигацию к объектам знакомых и незнакомых категорий. Alpamayo 2 Edge for Robotics с 2 млрд параметров показала наивысшую долю успеха во всех четырёх оценках, оставаясь самой компактной среди сравниваемых моделей.

```figure
src: fig_2.jpg
caption: Alpamayo 2 Edge для робототехники лидирует в тестах навигации из комнаты в комнату и через несколько комнат
source: "Источник: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

```figure
src: fig_3.jpg
caption: Alpamayo 2 Edge для робототехники лидирует в тестах навигации к заданному объекту
source: "Источник: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

```video outside
src: "vid_0.mp4#t=0.1"
caption: Эпизод обучения навигации гуманоидного робота
source: "Источник: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

## Как дообучали гуманоидного робота

Для навигации гуманоид получает историю кадров с камеры на голове робота и инструкцию. Модель оценивает сцену относительно цели и предсказывает восемь будущих путевых точек. Отдельный контроллер всего тела превращает их в согласованные движения. По мере перемещения новые кадры поступают в модель, которая строит следующий набор точек: так замыкается цикл между навигацией и исполнением.

В качестве среды оценки использовали VLN-CE — бенчмарк следования инструкциям в смоделированных помещениях. В отличие от навигации по заранее заданному графу, здесь робот движется в непрерывном пространстве. За физику гуманоидного робота отвечал MuJoCo, а предсказанные точки исполнял контроллер всего тела SONIC. Оценка шла в замкнутом цикле: камера передавала обновлённые наблюдения, и модель каждый раз строила новый маршрут.

Дообучение проверяли на примерах перемещения робота Unitree G1 по сценам Matterport3D. Успехом считалось достижение цели, заданной инструкцией. Для подготовки модели предлагалось выполнить следующие шаги.

```cards numbered
1. **Загрузить модель и проверить её параметры.** После настройки среды из каталога модели загружают Alpamayo2EdgeRoboticsConfig. В выводе проверяют тип модели, поддерживаемые типы роботов и число точек на один прогноз. Пример кода показывает, как получить конфигурацию из переменной окружения `EDGE_ROBOTICS_MODEL`.
```

```prompt Системный код
import os

from alpamayo2_edge_robotics.config import Alpamayo2EdgeRoboticsConfig

config = Alpamayo2EdgeRoboticsConfig.from_pretrained(os.environ["EDGE_ROBOTICS_MODEL"])
print("model type:          ", config.model_type)
print("embodiments:         ", config.embodiment_names)
print("waypoints:           ", config.action_horizon, "per prediction, each [forward_m, left_m, yaw_rad]")
```

Модель предсказывает восемь точек, каждая из которых содержит положение по x и y и угол yaw: размер выхода — 8 × 3. Горизонт прогноза зависит от временного интервала между точками. Координаты выражены в метрах в системе координат корпуса робота, а угол — в радианах.

```cards numbered
2. **Измерить исходный результат.** Для этого запускают оценку VLN-CE из корня репозитория инференса. В ней используются симулятор, данные VLN-CE и контроллер SONIC.
```

```prompt Команды
bash data/g1/setup.sh
bash evaluation/VLN-CE/scripts/eval_g1.sh "$EDGE_ROBOTICS_MODEL"
```

```cards numbered
3. **Подготовить записи маршрутов.** В репозитории есть набор данных `data/g1/dataset`: 1 992 эпизода с маршрутами Unitree G1 по сценам Matterport3D, оформленные в формате LeRobot. В каждом эпизоде есть инструкция на естественном языке, поза робота и его головной камеры на каждом шаге, а также восемь будущих путевых точек в формате модели. Изображений в наборе нет: кадры нужно отрисовать из собственной копии сцен Matterport3D.
```

```prompt Команда
export DATASET_DIR=/path/to/rendered_dataset
"$HABITAT_PYTHON" -m a2e_robotics_rendering render-lerobot \
    --dataset data/g1/dataset --scenes "$VLNCE_DATA_ROOT/scene_datasets" --out "$DATASET_DIR" \
    --gpus 0,1,2,3,4,5,6,7
```

Команда заново записывает набор данных, добавляя кадры для каждого шага. На восьми графических процессорах обработка занимает около шести минут и требует около 15 ГБ места на диске. Скрипт визуализации позволяет выбрать эпизод и создать файл MP4 с кадрами камеры на голове, инструкцией и видом со стороны на маршрут робота. Такой ролик помогает сопоставить наблюдения и команду с движениями в записи.

```prompt Команда
"$HABITAT_PYTHON" data/g1/episode_video.py --episode-index 501 --out sample.mp4
```

```cards numbered
4. **Дообучить модель на маршрутах гуманоидов.** Рецепт дообучения использует инфраструктуру SFT для Alpamayo 2 Edge. Модель берёт начальные параметры из контрольной точки для робототехники, получает на вход инструкции и историю кадров с камеры на голове, а в качестве целевых ответов — записанные будущие точки маршрута. Перед запуском нужно подготовить отрисованный набор данных, обучить модель и экспортировать результат в контрольную точку, совместимую с пакетом инференса.
```

```prompt Команды
# After the recipe README's Installation section, before its prepare command:
export MODEL_DIR="$EDGE_ROBOTICS_MODEL"        # the checkpoint of Step 1
export DATASET_DIR=/path/to/rendered_dataset   # the dataset rendered in Step 3

# After the prepare step, train:
torchrun --standalone --nproc_per_node 8 -m alpamayo2edge_robotics_sft.train \
  --config-name sft_indoor \
  model.pretrained_model_name_or_path="$EDGE_ROBOTICS_MODEL" \
  data.prepared_dir="$PREPARED_DIR" \
  paths.output_dir="$OUTPUT_DIR/run"
```

Запуск загружает настройки для навигации гуманоидов и начинает обучение с учителем. Во время обучения можно следить за потерями модели. Описание рецепта содержит инструкции по настройке среды, требованиям к оборудованию и изменению параметров обучения.

```cards numbered
5. **Сравнить модель до и после дообучения.** Для контрольной точки после обучения повторяют оценку VLN-CE, не меняя эпизоды, начальные условия, контроллер SONIC и настройки физики MuJoCo. Запуск сохраняет результаты в отдельный каталог.
```

```prompt Команда
bash evaluation/VLN-CE/scripts/eval_g1.sh "$EXPORT_DIR" --out outputs/g1-eval-finetuned
```

Сравнение доли успешно выполненных задач показывает, стал ли робот чаще безопасно достигать цели. Видеозаписи прохождения одного и того же маршрута с одинаковой инструкцией и начальной позицией помогают проверить, как робот следует пути, реагирует на повороты и подходит к цели.

```cards numbered
6. **Подготовить модель к запуску на устройстве.** Для развёртывания дообученной модели на NVIDIA Jetson Thor можно взять за основу рецепт ускорения Alpamayo 2 Edge. Он описывает экспорт модели, квантование и оптимизацию инференса; конфигурацию нужно адаптировать к контрольной точке и целевой платформе.
```

```video outside
src: "vid_1.mp4#t=0.1"
caption: Эффективность навигации гуманоидного робота до и после дообучения
source: "Источник: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

## Внедорожное вождение

Alpamayo 2 Edge можно адаптировать для внедорожных задач — от подъезда к объекту с остановкой до движения по склонам и пересечённому рельефу. NVIDIA проверила модель в двух симуляциях на базе NVIDIA Isaac Sim: в карьере и на горнодобывающем участке. Динамику машин моделировала NVIDIA Newton.

### Подъезд и остановка в карьере

Для проверки поведения при подъезде к объекту и остановке в карьере подготовили эталонные траектории. Alpamayo 2 Edge оценивали в замкнутой симуляции без дообучения на эту задачу: прогнозируемые траектории направляли движение машины и влияли на следующие наблюдения.

Модель не обучалась на внедорожных наборах данных, но справилась с навигацией в симуляции при разном освещении, угле подъезда, расстоянии до цели и направлении движения. В условиях низкого солнца, яркого солнца и облачности средняя минимальная ошибка смещения среди шести прогнозов (minADE@6) составила 0,335 м, а минимальная ошибка в конечной точке (minFDE@6) — 0,828 м. Обозначение «@6» означает, что для каждой метрики выбирали наименьшую ошибку из шести предсказанных траекторий.

```video
src: "vid_3.mp4#t=0.1"
caption: "Навигация с замкнутым контуром без предварительного обучения с Alpamayo 2 Edge в Isaac Sim при изменении освещения, угла приближения и расстояния (ускорение в 2 раза)"
source: "Источник: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

NVIDIA сообщила, что разработчики могут адаптировать модель к своим задачам с помощью опубликованного рецепта SFT. В качестве примера компания указала Caterpillar: по её данным, производитель использовал симулированные и реальные записи для дообучения Alpamayo 2 Edge для одной из своих строительных машин.

### Дообучение для горнодобывающей площадки

На горнодобывающей площадке склоны и перепады рельефа требовали адаптации модели. В NVIDIA Isaac Sim создали около 60 сценариев с эталонными траекториями, меняя начальные позиции, углы подъезда, освещение и другие условия. Для дообучения контрольной точки Alpamayo 2 Edge использовали рецепт SFT. В симуляции после обучения машина стала лучше достигать цели.

После трёх эпох на 60 сценариях средняя ошибка minADE на проверочных данных снизилась на 67%: с 1,61 до 0,53 м. Эти результаты показывают, что для адаптации модели к бездорожью можно использовать сравнительно небольшой набор данных. Рецепт SFT предназначен для переноса подхода на другие типы техники и условия.

```video
src: "https://developer.download.nvidia.com/devblogs/Epoch3_StableLighting.mp4#t=0.1"
caption: "Навигация с замкнутым контуром после дополнительного обучения Alpamayo 2 Edge: прогнозируемые траектории и рассуждения по мере приближения транспортного средства к неподвижному грузовику"
source: "Источник: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

### Как объединяли модели для дороги и бездорожья

Дообучение модели для бездорожья может ухудшить её результаты на дороге — исходной области применения. В отдельном эксперименте NVIDIA проверила, может ли схема «смесь экспертов» (MoE) объединить навыки двух моделей с помощью обучаемых маршрутизаторов. В качестве внедорожного эксперта взяли контрольную точку Alpamayo 2 Edge, дообученную на наборе TartanDrive.

Модели сравнивали по minADE@6 — минимальной средней ошибке смещения по шести прогнозам за первые пять секунд. Для каждого наблюдения выбирали траекторию с наименьшей средней ошибкой по координатам x и y. Чем меньше ошибка в метрах, тем точнее прогноз.

На 3 144 проверочных наблюдениях из TartanDrive 2.0 MoE снизила minADE на 13,0% относительно исходной модели. На 1 055 проверочных наблюдениях из набора NVIDIA Physical AI Open Datasets for autonomous vehicles MoE уменьшила ошибку на 5,6% относительно внедорожного эксперта. По данным эксперимента, схема вернула часть точности движения по дороге, сохранив улучшения для бездорожья.

```figure
src: fig_4.jpg
caption: "Валидация Alpamayo 2 Edge: minADE@6 на TartanDrive. Сравнение исходного чекпойнта для вождения, эксперта SFT для бездорожья и MoE"
source: "Источник: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

```figure
src: fig_5.jpg
caption: "Валидация Alpamayo 2 Edge: minADE@6 на открытых наборах данных NVIDIA Physical AI для автономных транспортных средств. Сравнение исходного чекпойнта для вождения, эксперта SFT для бездорожья и MoE"
source: "Источник: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

Для сравнения исходную модель, внедорожный эксперт после SFT и вариант MoE оценивали на одинаковых наблюдениях с совпадающими настройками выборки внутри каждого набора данных. В TartanDrive использовали две физические стереокамеры и по пять последовательных кадров с каждой. В дорожном наборе применялась исходная конфигурация из шести камер и 22 изображений. В обоих случаях использовали 20 предыдущих поз и обучали и оценивали только траектории — без навигационных инструкций и обучения на цепочках причинно-следственных связей (CoC). Для оценки генерировали шесть вариантов траектории с помощью исходного десятишагового метода согласования потоков Эйлера.

Видеопримеры показывают сравнение предсказаний. На дорожном наборе MoE точнее внедорожного эксперта повторяет записанную траекторию, а на TartanDrive превосходит исходную модель Alpamayo 2 Edge.

```video
src: "vid_5.mp4#t=0.1"
caption: "Прогнозирование траектории на бездорожье по образцам данных TartanDrive. В этом примере MoE точнее следует записанной траектории, чем базовая модель Alpamayo 2 Edge"
source: "Источник: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

```video
src: "vid_6.mp4#t=0.1"
caption: "Прогнозирование траектории на дороге по открытым наборам данных NVIDIA Physical AI для автономных транспортных средств. В этом примере MoE точнее следует записанной траектории, чем эксперт SFT для бездорожья"
source: "Источник: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

Полный рабочий процесс — обучение эксперта, настройка маршрутизатора, калибровка и оценка — описан в рецепте обучения MoE для Alpamayo 2 Edge.

```video outside
src: "https://developer.download.nvidia.com/devblogs/humanoid_nav_video_3.mp4#t=0.1"
caption: Гуманоидный робот следует инструкциям по навигации в помещении с помощью Alpamayo 2 Edge для робототехники
source: "Источник: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

## Материалы и авторы

Для навигации гуманоидов NVIDIA рекомендует использовать рецепт дообучения и контрольную точку Alpamayo 2 Edge for Robotics, а результаты сравнивать в одинаковых условиях замкнутой оценки. Для внедорожного вождения опубликованы рецепты SFT и MoE. Рецепт ускорения Alpamayo 2 Edge предлагается как отправная точка для развёртывания на целевой платформе.

Дополнительные материалы доступны в Jetson AI Lab и NVIDIA Alpamayo Developer Hub. Информация о семействе моделей опубликована на странице обзора NVIDIA Alpamayo, а обсуждения реализации проходят на форуме разработчиков Alpamayo. О модели также рассказывали на прямой трансляции тематических сессий NVIDIA GTC в Вашингтоне.

В подготовке публикации участвовали Юй Ван, Шухань Тан, Юйсинь Чэнь, Юйсяо Чэнь, Вэньянь Цун, Чжэн Лянь, Юлун Цао, Вэньцзе Ло, Янь Ван, Борис Иванович, Марко Павоне и Вонсик Хан.

По оценке Dataist, результаты показывают, как одну модель можно адаптировать к разным роботам и условиям с помощью демонстраций и специализированных экспертов. Однако приведённые показатели получены в симуляциях и на конкретных наборах данных; источник не сообщает, как эти результаты переносятся на другие реальные сценарии.
