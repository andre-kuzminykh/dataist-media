---
lang: ru
title: Claude создаёт интерактивные сайты прямо в графике на canvas, возвращая эпоху Flash с настоящим HTML
teaser: 'Claude научился встраивать текст, кнопки и другие элементы веб-страницы в сложную графику и трёхмерные сцены. Технология HTML-in-Canvas сохраняет их интерактивность: текст можно выделять и копировать, а кнопки — нажимать. Сейчас функция работает в Chrome и Edge начиная с версии 157 и в настольных приложениях Claude начиная с версии 5.11492. Safari и Firefox её пока не поддерживают.'
published_at: '2026-11-16T16:19:24.167213+00:00'
listed_at: '2026-11-16T16:19:40.996670+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/claude-now-builds-interactive-websites-inside-canvas-graphics-reviving-the-flash-era-with-real-html/
has_cover: true
cover_ref: 15626589719721987304
translation: /news/claude-creates-interactive-sites-in-canvas-graphics-with-real-html/
related:
- /news/audible-ispolzuet-ii-chtoby-pomoch-slushateliam-nakhodit-audioknigi/
- /news/ii-dlia-kompanii-srednego-biznesa-ne-umenshennaia-kopiia-korporativnogo-ii/
- /news/issledovanie-pod-egidoi-oon-modeli-ii-slaby-i-nenadezhny-v-voprosakh-klimatologi/
- /news/smogut-li-roboty-perenesti-operatsii-pri-insulte-v-udalennye-bolnitsy/
- /news/ssha-uzhestochaiut-eksportnyi-kontrol-nad-ii-chipami-chtoby-ne-dat-kitaiskim-kom/
- /news/byvshie-rukovoditeli-freshworks-privlekli-53-mln-chtoby-brosit-vyzov-salesforce/
- /news/apple-zapustila-prilozhenie-chtoby-izuchit-kak-liudi-ispolzuiut-ii-dlia-zdorovia/
- /news/indiiskii-startap-bharat-semi-privlek-24-mln-na-posevnom-raunde-i-metit-na-mirov/
- /news/chislo-soobshchenii-o-sozdannykh-ii-materialakh-seksualnogo-nasiliia-nad-detmi-v/
- /news/zachem-skydio-sozdala-bespilotnik-s-asimmetrichnoi-konstruktsiei/
- /news/odin-skomprometirovannyi-mcp-server-mozhet-zastavit-ii-agenta-zloupotrebliat-ins/
- /news/claude-fable-5-2-ot-anthropic-ne-generiruet-izobrazheniia-a-risuet-ikh/
- /news/rezervnyi-bank-avstralii-ii-silnee-vsego-skazyvaetsia-na-molodykh-rabotnikakh-os/
- /news/eta-ii-igrushka-tamagochi-prevrashchaet-obychnye-veshchi-v-kapriznykh-virtualnyk/
- /news/meituan-vypustila-agentnuiu-model-na-16-trln-parametrov-ni-razu-ne-zadeistvovav/
- /news/160-voprosov-vsego-odna-oshibka-nabravshii-vysshii-ball-na-ekzamene-nalogovykh-b/
- /news/gde-byla-sluzhba-bezopasnosti-nvidia/
- /news/ilon-mask-i-drugie-rukovoditeli-it-kompanii-podpisali-petitsiiu-s-prizyvom-vernu/
- /news/glava-anthropic-dario-amodei-priznal-sovershenno-neiasno-chto-budet-dalshe-v-sle/
- /news/ii-agent-ne-obiasnil-zachem-zakazal-svoemu-cheloveku-zamestiteliu-nelepoe-kolich/
---

## Как устроена технология

Обычные HTML-элементы можно нажимать, выделять и читать с помощью программ экранного доступа, но их сложно визуально преобразовывать. Canvas, напротив, позволяет рисовать произвольную графику, однако браузер воспринимает её как плоское изображение: текст внутри нельзя выделить, а ссылки — открыть.

HTML-in-Canvas позволяет размещать настоящие элементы веб-страницы внутри графики на canvas, не теряя возможности взаимодействовать с ними.

Феликс Ризеберг, работающий над Claude в Anthropic, написал в X, что с помощью этой функции Claude может создавать необычные и красивые сайты. Он отметил, что технология напоминает ему эпоху Flash.

На демострационной странице показаны 15 вариантов оформления: сайты в виде узоров для вязания, трёхмерных кубов и слоёв, разнесённых в пространстве. При этом содержимое остаётся настоящим текстом — его можно выделять и копировать.

```facts cols=3
15 | примеров на демострационной странице
157 | версия Chrome и Edge
5.11492 | версия Claude для компьютера
```

## Где работает HTML-in-Canvas

Google разрабатывает HTML-in-Canvas как веб-стандарт, который должен сохранить интерактивность и доступность содержимого. Функция доступна в Chrome и Edge начиная с версии 157, а также в настольных приложениях Claude начиная с версии 5.11492. Safari и Firefox пока её не поддерживают.

Чтобы Claude использовал эту возможность, нужно прямо попросить об этом в промте. Недавно Claude Fable 5.2 также создал фотореалистичную картину, последовательно нанося мазки с помощью написанного им кода на Python.

По оценке Dataist, HTML-in-Canvas позволяет совмещать сложное визуальное оформление с выделяемым текстом и работающими элементами страницы. Пока доступ к функции ограничен браузерами Chrome и Edge и настольными приложениями Claude; Safari и Firefox её не поддерживают.

```video outside
src: "vid_0.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/claude-now-builds-interactive-websites-inside-canvas-graphics-reviving-the-flash-era-with-real-html/)"
```
