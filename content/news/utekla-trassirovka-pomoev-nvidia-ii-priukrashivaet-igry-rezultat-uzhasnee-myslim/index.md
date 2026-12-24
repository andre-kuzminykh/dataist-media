---
lang: ru
title: 'Утекла «трассировка помоев» Nvidia: ИИ приукрашивает игры — результат ужаснее мыслимого'
teaser: 'Утечка незавершённой версии DLSS 5 от Nvidia показала, как функция на основе ИИ меняет графику видеоигр. В демонстрационных роликах моддеров классическая Halo: Combat Evolved получила пятнистые цвета, дешёвый эффект HDR и пугающе гиперреалистичные лица, а персонаж Cloud Strife из Final Fantasy превратился в «приукрашенную» версию самого себя. Обработка также резко снижает производительность: в Final Fantasy VII Rebirth частота кадров упала вдвое, а в GTA V — с 90 до 29 кадров в секунду. Функция пока официально не выпущена, но утечка усилила критику технологии, которую игроки уже прозвали «трассировкой помоев».'
published_at: '2026-09-01T14:10:03.085493+00:00'
listed_at: '2026-09-01T14:10:42.406310+00:00'
category: ai
score: 0.8
source: https://futurism.com/artificial-intelligence/nvidia-slop-tracing-leak
has_cover: true
cover_ref: 13563853288496573323
translation: /news/nvidias-leaked-dlss-5-build-cut-gta-v-from-90-frames-to-29/
robots: max-image-preview:large
topics:
- vision
related:
- /news/ii-poisk-google-ubral-sovety-vyzyvat-ekstrennye-sluzhby-po-natsionalnosti-no-vse/
- /news/solaris-ot-runway-ii-sistema-generiruiushchaia-interfeisy-programm-v-realnom-vre/
- /news/v-instacart-gibridnyi-ii-reshaet-khronicheskuiu-problemu-nadezhnosti-ii/
- /news/obzory-ii-google-o-vyborakh-neprozrachny-ispolzuiut-malo-istochnikov-i-inogda-pr/
- /news/nadbavka-za-chelovecheskoe/
- /news/pochemu-sdelka-nvidia-po-pokupke-hugging-face-stavka-na-vsiu-ekosistemu-ii/
- /news/esli-sozdaesh-nechto-namnogo-umnee-sebia-luchshe-chtoby-ono-bylo-na-tvoei-storon/
- /news/ot-billa-geitsa-do-berni-sandersa-bolshinstvo-schitaet-gonku-ii-gubitelnoi-ostan/
- /news/apple-predstavila-shokiruiushchie-dokazatelstva-protiv-eks-sotrudnika-iz-za-kraz/
- /news/u-pentagona-poiavilis-sobstvennye-versii-chatgpt-i-grok/
- /news/na-techbbq-snova-i-snova-sprashivali-kto-na-samom-dele-kontroliruet-ii-v-evrope/
- /news/brosivshii-garvardskuiu-shkolu-prava-privlek-6-mln-na-blue-voice-harvey-dlia-pol/
- /news/vzlom-hugging-face-mozhet-ukazyvat-na-problemy-s-kulturoi-bezopasnosti-v-openai/
- /news/nedovolstvo-data-tsentrami-ofitsialno-vstrevozhilo-sema-altmana/
- /news/timesfm-3-bazovaia-model-dlia-mnogomernogo-prognozirovaniia-bez-doobucheniia/
- /news/tramp-protivniki-data-tsentrov-khotiat-ostatsia-otstalymi-i-bednymi/
- /news/instagram-priznala-polzovateli-chasto-ne-otlichaiut-ii-profili-ot-nastoiashchikh/
- /news/clipto-s-pomoshchiu-ii-ishchet-terabaity-video-otsenka-250-mln/
- /news/kak-sokratit-klimaticheskii-ushcherb-data-tsentrov/
- /news/gigapath-flash-i-gigatime-flash-k-otkrytiiam-v-masshtabe-populiatsii-s-effektivn/
---

## Что показала утечка

Когда Nvidia представила DLSS 5, использующую ИИ для масштабной переработки игровой графики, игроки уже понимали, к чему это может привести. Ранее опубликованные официальные демонстрационные ролики выглядели странно, плохо сочетались с исходной стилистикой игр и выдавали характерный «налёт ИИ».

Игроки прозвали технологию «трассировкой помоев» — по аналогии с графической технологией Nvidia для трассировки лучей. Критика оказалась настолько сильной, что Nvidia пришлось подключить к защите функции генерального директора компании Jensen Huang, который в последнее время в основном продвигает ИИ и уделяет меньше внимания игровому направлению.

После случайной утечки незавершённой версии функции энтузиасты получили возможность проверить, насколько плохо она может работать. Результат оказался гораздо более пугающим, чем ожидали.

В одном из широко разошедшихся видео показана сцена из классической игры **Halo: Combat Evolved** 2001 года. С включённым нелегально полученным DLSS 5 изображение выглядит так, будто ролик пропустили через четырнадцать последовательных этапов сжатия, превратив в пережаренную шутку. Цвета стали пятнистыми и близкими к дешёвому HDR, а лица получили тревожно гиперреалистичные детали.

Настройки в этом примере выкрутили на максимум. При этом, по словам тестировщика, даже в лучших условиях технология убирает исходные особенности изображения и делает игру «невероятно безликой».

## Цена обработки

ИИ-функция Nvidia, судя по тестам, также заметно снижает частоту кадров. The Verge заметило пользователя, который запустил её в игре **Final Fantasy VII Rebirth** 2024 года: производительность упала вдвое. В **GTA V** другой тестировщик получил снижение с 90 до 29 кадров в секунду.

```facts cols=2
50% | падение частоты кадров в Final Fantasy VII Rebirth
90→29 | кадров в секунду в GTA V
```

Отдельно разошёлся пример с Cloud Strife — культовым персонажем Final Fantasy. Впрочем, результат лишь отдалённо напоминает самого Cloud: скорее он выглядит как человек, который нарядился в его образ и нанёс слишком много грима. Поэтому о персонаже сказали, что его «приукрасили» — он стал выглядеть «чересчур приукрашенным».

## Реакция Nvidia

DLSS 5 пока не вышла официально, а многие опубликованные примеры намеренно доводят функцию до абсурда.

Тем не менее они показывают, насколько сильно обработка с помощью ИИ может подавлять исходную стилистику игры, заменяя её дешёвым и вычурным изображением. Это заметно расходится с первоначальной подачей технологии. После анонса DLSS в марте Jensen Huang назвал её «моментом GPT для графики».

По мере того как критика не стихала, Huang стал говорить менее восторженно: он заявил, что тоже не любит «помои от ИИ», но настаивал, что DLSS 5 работает иначе.
