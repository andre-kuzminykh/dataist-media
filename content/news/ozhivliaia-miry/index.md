---
lang: ru
title: Оживляя миры
teaser: 'OpenAI представила предварительный показ возможностей GPT‑Ada — модели из программы OpenAI Voyager, которая пишет код и работает с профессиональными 3D-инструментами. С её помощью можно создавать персонажей, окружение и движения камеры, а затем редактировать каждый элемент отдельно. В OpenAI показали анимационные сцены с физическими симуляциями: например, модель рассчитала движение ткани шарфа и воды, а для рендера молний просчитала более 12 миллионов световых путей. Компания рассчитывает, что такие инструменты помогут отдельным художникам и небольшим командам браться за проекты, которые раньше были им не по силам.'
published_at: '2026-12-24T15:07:55.898997+00:00'
listed_at: '2026-12-24T15:08:17.438272+00:00'
category: ai
score: 0.9
source: https://openai.com/index/animating-worlds/
recent_note: К слову, [GPT-Ada создала редактируемые 3D-миры](https://dataist.ai/news/openai-predstavila-gpt-ada-eksperimentalnuiu-ii-model-uskoriaiushchuiu-razrabotk/) и [самостоятельно решила задачу по покеру](https://dataist.ai/news/gpt-ada-ot-openai-reshila-zadachu-nad-kotoroi-ekspert-bezuspeshno-bilsia-godami/). Похоже, Voyager проверяет, насколько далеко модель может зайти без постоянных подсказок.
has_cover: true
cover_ref: 9612687252008230976
translation: /news/openai-shows-gpt-ada-for-creating-editable-animation/
related:
- /news/priznaki-masshtabnogo-otpora-ii-stanoviatsia-vse-zametnee/
- /news/gumanoidnye-roboty-otkhodiat-ot-khodby-na-dvukh-nogakh/
- /news/anthropic-trebuet-ot-soiskatelei-grantov-claude-otkazatsia-ot-pretenzii-iz-za-ne/
- /news/pomozhet-li-perenos-data-tsentrov-v-more-izbezhat-vreda-kotoryi-oni-nanosiat-na/
- /news/v-kremnievoi-doline-pereosmyslivaiut-dukhovnost-i-nachinaiut-s-papy-rimskogo/
- /news/god-kogda-internet-perestal-trevozhitsia-i-poliubil-falshivyi-kontent/
- /news/ii-vyzyvaet-u-liudei-ostryi-pristup-shoka-ot-budushchego/
- /news/matematiki-prizyvaiut-boikotirovat-issledovatelia-anthropic-iz-za-millionov-potr/
- /news/chatgpt-i-codex-prevrashchaiut-tekstovye-zaprosy-v-mnogosloinye-stereodorozhki-a/
- /news/kak-plokhie-ii-boty-lishaiut-publiku-dostupa-k-kulturnym-arkhivam-velikobritanii/
- /news/palo-alto-networks-kupit-terra-security-chtoby-protivostoiat-ugrozam-ii-dlia-kib/
- /news/neooblachnyi-poezd-podoshel-k-razvilke/
- /news/sem-altman-predlagaet-sozdat-federalnoe-agentstvo-bezopasnost-ii-trebuet-vnimani/
- /news/zapisi-federalnykh-kamer-nabliudeniia-mogut-raskryt-pravdu-o-smertiakh-na-granit/
- /news/vnutri-anthropic-ii-agenty-zadaiut-temp-a-liudi-pytaiutsia-za-nimi-pospet/
- /news/chto-takoe-data-tsentr-i-pochemu-oni-vdrug-povsiudu/
- /news/cloudflare-v-dekabre-chislo-obrashchenii-po-kiberatakam-podskochilo-na-3-000-na/
- /news/pokolenie-z-otvechaet-na-ii-pomoi-omerzeniem-burnym-i-vsepogloshchaiushchim/
- /news/google-creative-lab-otkryla-iskhodnyi-kod-vosmi-navykov-obuchaiushchikh-ii-agent/
- /news/ot-etikh-ii-video-infliuenserov-u-vas-stranno-perevernetsia-zheludok/
---

## Что умеет GPT‑Ada

Один из первых участников OpenAI Voyager — GPT‑Ada, модель, способная писать код и управлять профессиональными 3D-инструментами. Она создаёт персонажей, окружение и движения камеры для анимационных фильмов. Художники могут независимо менять эти составляющие на протяжении производства: пробовать разные варианты и сохранять детали сцены, которые хотят оставить.

OpenAI показала несколько анимационных зарисовок о разных этапах работы — от создания детализированных окружений и анимации персонажей до выбора композиции, освещения и движения камеры. Компания объясняет, что модели используют код для симуляции взаимодействий между объектами, светом и материалами, а также учитывают, как изменения одной части сцены влияют на остальные.

Та же 3D-сцена может пригодиться за пределами анимации. В качестве примера OpenAI приводит игровую разработку: GPT‑Ada превратила мир анимационного фильма в игру, где можно исследовать окружение и взаимодействовать с персонажами за пределами исходного сюжета.

```video outside
src: vid_0.mp4
poster: "https://cdn.openai.com/ctf-cdn/c1b47b69-e43f-4295-9a17-7978682536d5/8f12a07c-6c81-4a96-8cd7-44ce49e0be62.webp"
caption: Материалы сцены Фильм Материалы сцены Фильм Материалы сцены Фильм
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

## Физика сцены и её детали

В одной из сцен красный шарф переносят с рыночного прилавка на рога горного козла. GPT‑Ada рассчитала силы, действующие на ткань, а физическая симуляция — её поведение на протяжении всего пути, включая момент, когда шарф цепляется за рога. Разработчики также показали код для моделирования ткани, движения камеры и узора шарфа.

```figure
src: fig_0.jpg
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

В сцене с городом подо льдом модель смоделировала подводные течения на сетке из 9 миллионов ячеек, чтобы рассчитать движение пузырьков в следе подъёмника. Она также проследила, как свет преломляется и отражается на обеих поверхностях стеклянного окна. Для этой сцены показаны фрагменты кода ограждений, станции, камеры и ледяных стен.

```figure
src: fig_1.jpg
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

```figure
src: fig_2.jpg
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

В другой зарисовке капля росы становится отправной точкой для вида на город в облаках. Чтобы показать, как капля срывается с листа, модель рассчитала действие силы тяжести и поверхностного натяжения с разрешением 0,14 миллиметра. В симуляции также учли, как ветер меняет изгиб листа. Для этой сцены представлены фрагменты кода листа, камеры и капли.

```figure
src: fig_3.jpg
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

```figure
src: fig_4.jpg
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

В сцене с двумя птицами, устроившими гнездо внутри ржавеющей машины, GPT‑Ada визуализировала гнездовой материал из четырёх типов смоделированных волокон. У каждого были свои жёсткость и сопротивление воздуха. Среди показанных фрагментов кода — детали корпуса, крепежа и капли дождя.

```figure
src: fig_5.jpg
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

```figure
src: fig_6.jpg
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

Ещё одна сцена показывает космическую станцию, падающую сквозь облака Юпитера. GPT‑Ada рассчитала более 12 миллионов световых путей, чтобы отобразить, как молнии освещают облака. Модель также определила скорость и вращение паруса в момент, когда он отрывается, и смоделировала его падение.

```figure
src: fig_7.jpg
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

```video outside
src: vid_1.mp4
poster: "https://cdn.openai.com/ctf-cdn/c1b47b69-e43f-4295-9a17-7978682536d5/42e61e1b-9fe5-4525-85a8-70744d173024.webp"
caption: Материалы сцены Фильм Материалы сцены Фильм Материалы сцены Фильм
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

## Как художник меняет сцену

Художники могут работать с GPT‑Ada поэтапно: передавать визуальные идеи, описывать замысел, оценивать результат и уточнять отдельные детали промтами. В одной из анимаций модель попросили представить мир с точки зрения динозавра. Затем меняли освещение, погоду, ракурсы камеры и внешний вид животного. Продолжать работу можно в диалоге или вручную редактировать сцену.

```figure
src: fig_8.jpg
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

OpenAI также показала, как модели могут подбирать звуковые эффекты к происходящему на экране с учётом времени и физики движений. Художники могут пробовать разные звуки с помощью промтов, а затем вручную уточнять отдельные детали. В разделе «The Manta Express» компания обозначила звуковую дорожку как временную шкалу.

```figure
src: fig_9.jpg
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

```video outside
src: vid_2.mp4
poster: "https://cdn.openai.com/ctf-cdn/c1b47b69-e43f-4295-9a17-7978682536d5/ddf27b4f-1453-423f-8fef-6bd9f8524c35.webp"
caption: Материалы сцены Фильм Материалы сцены Фильм Материалы сцены Фильм
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

## Что планирует OpenAI

Аниматоры участвовали в работе над исследованием с самого начала: они помогали определить, где модели полезны, а где пока уступают. Дальше OpenAI хочет изучить, как эти возможности помогут отдельным художникам и небольшим командам браться за проекты, которые прежде были им недоступны, и свободнее экспериментировать во время производства.

```figure
src: fig_10.jpg
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

Компания продолжит развивать возможности вместе с партнёрами через OpenAI Voyager. Программа даёт отдельным компаниям и исследовательским организациям ранний доступ к самым продвинутым моделям OpenAI. Компания предлагает заинтересованным в применении моделей для анимации и кино организациям связаться с ней.

По оценке Dataist, GPT‑Ada сочетает создание 3D-сцены с симуляцией её физических и световых взаимодействий, а отдельное редактирование элементов оставляет художнику возможность менять результат. Однако показ OpenAI описывает исследовательскую работу и ранний доступ для избранных организаций: компания пока не сообщает, насколько широко инструмент станет доступен.

```video outside
src: "https://cdn.openai.com/ctf-cdn/c1b47b69-e43f-4295-9a17-7978682536d5/f4a158b1-b47f-409a-b4b3-b7d9e0b686db.mp4"
poster: "https://cdn.openai.com/ctf-cdn/c1b47b69-e43f-4295-9a17-7978682536d5/36438ed9-9deb-47dc-b9cb-d3ff38be20f2.webp"
caption: Материалы сцены Фильм Материалы сцены Фильм Материалы сцены Фильм
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

```video outside
src: "https://cdn.openai.com/ctf-cdn/c1b47b69-e43f-4295-9a17-7978682536d5/795282bf-eaa8-4ecb-927d-ff68d15e8aec.mp4"
poster: "https://cdn.openai.com/ctf-cdn/c1b47b69-e43f-4295-9a17-7978682536d5/12935239-69c4-4285-b2c2-b4bb0df56cbd.webp"
caption: Материалы сцены Фильм Материалы сцены Фильм Материалы сцены Фильм
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

```video outside
src: "https://cdn.openai.com/ctf-cdn/c1b47b69-e43f-4295-9a17-7978682536d5/87e7172f-bce7-4513-abfc-2a6eb5c76e61.mp4"
poster: "https://cdn.openai.com/ctf-cdn/c1b47b69-e43f-4295-9a17-7978682536d5/6195aced-556f-43ec-b9b6-3909b30f5320.avif"
caption: Осветите долину на закате. Покройте долину деревьями. Устройте ливень. Пронесите красную пыль по дюнам. Добавьте снег и пернатый гребень. Добавьте медные шипы на гребень. Дайте динозавру три рога. Добавьте ему изогнутый рог и воротник. Раскрасьте отметины в синий цвет. Приблизьте глаз. Сделайте динозавра механическим
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

```video outside
src: "https://cdn.openai.com/ctf-cdn/c1b47b69-e43f-4295-9a17-7978682536d5/2270bfe8-ddcf-4f5e-9d16-d3a881aca90a.mp4"
poster: "https://cdn.openai.com/ctf-cdn/c1b47b69-e43f-4295-9a17-7978682536d5/4107dbe2-26a2-481b-aab0-06c7022a0d59.webp"
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```

```video outside
src: "https://cdn.openai.com/ctf-cdn/c1b47b69-e43f-4295-9a17-7978682536d5/e4decfd1-b7f3-4e69-b4a1-4569a4951156.mp4"
poster: "https://cdn.openai.com/ctf-cdn/c1b47b69-e43f-4295-9a17-7978682536d5/b1b48395-9d92-4108-94f8-c1a9d0251563.webp"
source: "Источник: [openai.com](https://openai.com/index/animating-worlds/)"
```
