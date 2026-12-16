---
lang: ru
title: Microsoft заявила, что её новая ИИ-модель ставит диагнозы лучше врачей
teaser: В исследовании Microsoft, опубликованном в журнале Science, модель MAI-DxO ставила диагнозы более чем вдвое точнее врачей общей практики. Её проверяли на 304 клинико-патологических случаях из New England Journal of Medicine и 325 обращениях в отделения неотложной помощи из базы MIMIC-IV-ED. Модель задавала вопросы и выбирала анализы по ходу разбора, а не получала готовое описание случая. Однако испытания проходили на подготовленных медицинских материалах, поэтому их результаты пока не доказывают, что ИИ справится лучше врача в реальной клинике.
published_at: '2026-10-25T11:08:59.976797+00:00'
listed_at: '2026-10-25T11:09:11.692990+00:00'
category: ai
score: 0.9
source: https://futurism.com/artificial-intelligence/microsoft-new-ai-better-real-doctors
has_cover: true
cover_ref: 2096734697541546867
translation: /news/microsofts-ai-diagnostician-beats-doctors-in-controlled-tests/
related:
- /news/chemu-protivniki-data-tsentrov-v-ssha-mogut-nauchitsia-u-drugikh-stran/
- /news/soosnovatel-anthropic-dzhek-klark-perenes-prognoz-o-samouluchshenii-ii-na-2027-g/
- /news/byvshii-glava-google-erik-shmidt-nazval-openai-i-anthropic-sovremennymi-kolonial/
- /news/openai-predlagaet-skidki-do-90-chtoby-peremanit-krupneishikh-klientov-anthropic/
- /news/openmobile-2-dokazal-otkrytye-ii-agenty-dlia-smartfonov-mogut-sopernichat-s-zakr/
- /news/sinteticheskii-dvoinik-pochemu-futbolist-sbornoi-avstralii-krishtian-volpato-sta/
- /news/troe-uvolennykh-issledovatelei-po-bezopasnosti-openai-govoriat-chto-im-tak-i-ne/
- /news/esli-zastavit-vybrat-ii-model-grok-podderzhivaet-respublikantsev-a-model-openai/
- /news/ii-srazu-povyshaet-effektivnost-mladshikh-patentnykh-iuristov-no-mozhet-nezametn/
- /news/novaia-ii-model-block-dessa-obuchalas-tolko-na-chelovecheskoi-rechi-i-raspoznaet/
- /news/banki-gotoviatsia-k-posledstviiam-bespretsedentnoi-katastrofy-vyzvannoi-ii/
- /news/my-rassledovali-character-ai-i-obnaruzhili-nastoiashchii-koshmar-teper-kompaniia/
- /news/istoriia-s-php-pokazyvaet-kak-ii-delaet-uiazvimosti-opasnee-dlia-ekspluatatsii/
- /news/milliardery-ot-ii-vlivaiut-dengi-v-politiku-chtoby-vliiat-na-vybory-no-eto-obora/
- /news/data-tsentr-po-sosedstvu-na-peredovoi-novoi-bitvy-davida-s-goliafom-v-mire-tekhn/
- /news/za-kulisami-sovet-direktorov-meta-sporit-s-markom-tsukerbergom-iz-za-ego-nekontr/
- /news/dzhon-khili-obeshchaet-zadeistvovat-biudzhet-chtoby-ukrepit-bezopasnost-velikobr/
- /news/novaia-norma-ii-obnaruzhil-opasnuiu-uiazvimost-na-70-saitov-v-mire/
- /news/openai-bolshe-ne-budet-obuchat-modeli-na-zhivom-internete-iz-za-sereznykh-riskov/
- /news/v-tretem-sezone-goluboi-planety-ostaviat-bolee-mutnye-kadry-chtoby-dokazat-ikh-p/
---

## Как проходили испытания

Рецензируемое исследование проверяло Microsoft AI Diagnostic Orchestrator, или MAI-DxO. В отличие от прежних работ, модель должна была разбирать случаи последовательно, как это делает врач, а не сразу получать всю информацию о пациенте.

Испытания проходили в контролируемых условиях, поэтому практическая польза модели для реальной медицины остаётся предметом споров. Тем не менее Microsoft объявила результаты победой. Генеральный директор лаборатории ИИ компании Мустафа Сулейман сказал The Verge, что эпоха улучшения здравоохранения с помощью ИИ «наконец наступила». По его словам, уже в следующем году появятся впечатляющие внедрения интеллектуальных систем, которые существенно изменят оказание медицинской помощи.

## Точность и стоимость

Исследователи проверили DxO на двух наборах данных: 304 клинико-патологических случаях из *New England Journal of Medicine* и 325 случаях поступления из отделения неотложной помощи в стационар из базы MIMIC-IV-ED. Получилась почти равная смесь историй болезни и обращений в неотложную помощь.

В первой группе точность диагнозов DxO составила 83,2%. Врачи общей практики, которым разрешили пользоваться справочными материалами и которые разбирали те же случаи, показали 36,1%. Во второй группе результат ИИ составил 80,3%, а врачей — 46,8%.

Оценивали не только точность диагнозов, но и предполагаемую стоимость обследований, необходимых для их постановки. По данным Microsoft, DxO в целом справлялась с этим за половину или даже за треть расходов на обследования у врачей.

**Точность диагнозов:**

```facts cols=2
83,2% | DxO, клинико-патологические случаи
36,1% | врачи, клинико-патологические случаи
80,3% | DxO, неотложная помощь
46,8% | врачи, неотложная помощь
```

## Что модель не проверяет

Если результаты подтвердятся, они покажут возможности ИИ в медицинских задачах. Но работа врача не сводится к анализу симптомов. Одна из сложных частей — помочь пациенту рассказать, что с ним происходит, и выяснить детали, которые он сам мог не счесть важными.

Исследователи попытались учесть эту сторону работы: DxO действовала поэтапно. Получив первоначальную жалобу пациента, модель формулировала предварительный диагноз, выбирала уточняющие вопросы и решала, какие обследования назначить, учитывая их стоимость. В прежних исследованиях, отмечают авторы, диагноз не проверяли как последовательный процесс сбора информации, который одновременно учитывает точность и стоимость обследования: вместо этого всю историю болезни передавали модели одним промтом.

При этом взаимодействие врача и пациента удалось смоделировать лишь частично. DxO общалась с «агентом-посредником», который передавал ей запрошенные сведения из истории болезни. Иными словами, диагноз ставил ИИ, а пациента изображал другой ИИ. Кроме того, подробные истории болезни, которые модель анализировала, до этого подготовили люди — врачи.

Ранее по теме: стартап применил на пациенте вирус, разработанный с помощью ИИ.
