---
lang: ru
title: Главный научный сотрудник OpenAI рассуждает о том, как ограничить развитие ИИ
teaser: Главный научный сотрудник OpenAI Якуб Пачоцки предложил использовать перплексию как общий показатель прогресса ИИ. По его замыслу, компании могли бы договориться о пороговом значении и не переходить его, пока не достигнут конкретного этапа в понимании и контроле поведения моделей. Это позволило бы установить общие ограничения на скорость развития ИИ.
published_at: '2026-11-22T22:12:34.772923+00:00'
listed_at: '2026-11-22T22:12:43.473898+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/11/22/openais-chief-scientist-has-thoughts-on-how-to-limit-ai-development/
has_cover: true
cover_ref: 11213008436419114694
translation: /news/openai-chief-scientist-proposes-a-way-to-limit-ai-development/
related:
- /news/model-mashinnogo-obucheniia-proshla-vse-testy-no-chto-oni-mogli-upustit/
- /news/pochemu-data-tsentry-okazalis-v-tsentre-protestov-protiv-big-tech/
- /news/analiz-rukovoditeli-data-tsentrov-pochti-120-raz-vstrechalis-s-premerami-shtatov/
- /news/novyi-monitor-api-perplexity-prevrashchaet-razovyi-veb-poisk-v-nepreryvnoe-nabli/
- /news/v-novom-filme-devida-finchera-pokhozhe-polno-ii/
- /news/udastsia-li-sokhranit-khrupkoe-soglasie-po-ii-v-razgar-politicheskoi-goriachki-i/
- /news/soobshchestvo-lean-i-mathlib-ofitsialno-podtverdilo-korrektnost-dokazatelstva-gi/
- /news/spetsialisty-po-bezopasnosti-pokazali-kak-deshevye-ii-servisy-voruiut-kliuchi-i/
- /news/nelepoe-obiavlenie-o-prodazhe-s-pomoshchiu-ii-prevratilo-razvalivaiushchuiusia-k/
- /news/banki-syty-po-gorlo-vashimi-ii-agentami/
- /news/sereznaia-oshibka-vozmushchenie-iz-za-prezentatsii-voennogo-ii-v-art-komplekse-b/
- /news/cherez-neskolko-chasov-posle-zaiavleniia-anthropic-o-dokazatelstve-gipotezy-rima/
- /news/oshibatsia-pochti-nelzia-chto-zakreditovannaia-oblachnaia-kompaniia-govorit-o-bu/
- /news/dazhe-samye-bystrye-ii-klastery-mogut-tormozit-iz-za-protsessov-vypuska-obnovlen/
- /news/sviashchennik-popytki-kremnievoi-doliny-naiti-dushu-ii-gluboko-trevozhat/
- /news/oderzhimost-kremnievoi-doliny-gibeliu-chelovechestva-iz-za-ii-tolkaet-chast-tekh/
- /news/ia-vypuskaiu-monstra-iz-kletki-stsenarist-taksista-pol-shreider-o-tom-kak-osvaiv/
- /news/znaete-eti-ii-chipy-kotorye-prinosiat-milliardy-rabochie-sobiraiushchie-ikh-govo/
- /news/dve-organizatsii-podtverdili-zaiavlenie-matematika-claude-pomog-dokazat-matemati/
- /news/openai-podelilas-novymi-podskazkami-dlia-gpt-6-2-astra-i-sol-kak-izbezhat-kratki/
---

## Как измерять темп прогресса

Обсуждения замедления развития ИИ обострились после того, как бывший исследователь OpenAI и Anthropic заявил, что компании «играют нашими жизнями». В заявке Anthropic на IPO также говорилось, что технология может нести «катастрофические или экзистенциальные риски для общества».

Затем глава Anthropic Дарио Амодеи опубликовал план по регулированию темпов развития передовых моделей. Его, по-видимому, поддержали глава OpenAI Сэм Альтман и глава SpaceX Илон Маск. Среди предложений Амодеи — общие стандарты безопасности и ограничения на скорость неконтролируемого прогресса ИИ.

Чтобы ограничивать эту скорость, нужно договориться, как её измерять. Пачоцки считает, что для этого может подойти перплексия — показатель, не связанный с одноимённой компанией. Альтман назвал публикацию Пачоцки одной из важнейших работ OpenAI за последнее время.

## Что показывает перплексия

Бенчмарки, оценивающие способности ИИ в прикладных задачах, быстро устаревают по мере развития технологии. Перплексия, напротив, по словам Пачоцки, сохраняет информативность: она показывает, насколько хорошо модель в среднем предсказывает следующий токен. Чем ниже показатель, тем точнее предсказания.

В публикации приведён график снижения перплексии моделей OpenAI начиная с GPT-3.5. Пачоцки отмечает, что GPT-4 с показателем около 0,91 уже эффективно использовала рассуждения по цепочке. Это подтолкнуло исследователей целенаправленно выявлять такую способность и создавать современные модели рассуждения. Когда показатель опустился ниже 0,8, появились преобразующие способности в таких областях, как кибербезопасность и математика.

```steps cols=3
Измерять перплексию
Согласовать порог
Ограничить дальнейший прогресс
```

Пачоцки предлагает сделать перплексию общей мерой общего интеллекта, на основе которой компании смогут установить совместные ограничения. При этом они должны будут договориться не преодолевать выбранный порог, пока способность понимать и отслеживать поведение ИИ не достигнет конкретного уровня.

По оценке Dataist, предложение связывает ограничения на развитие моделей с измеримым показателем, но само по себе не задаёт ни порог перплексии, ни критерии готовности систем контроля. Эти параметры компаниям ещё предстоит согласовать.
