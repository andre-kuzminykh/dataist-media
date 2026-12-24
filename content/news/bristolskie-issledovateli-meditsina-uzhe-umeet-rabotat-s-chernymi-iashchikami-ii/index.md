---
lang: ru
title: 'Бристольские исследователи: медицина уже умеет работать с чёрными ящиками — ИИ может учиться'
teaser: Исследователи из University of Bristol предложили системно проверять надёжность медицинских ИИ-систем по аналогии с тем, как медицина оценивает новые лекарства. Их подход под названием Learning Ensemble требует заранее описывать ограничения системы и данные для обучения, проверять одинаково ли хорошо она работает на разных группах пациентов и соответствует ли её применение реальной клинической задаче. Это должно помочь выявлять случаи, когда ИИ ориентируется на случайные особенности снимков или неверно оценивает риск для пациента.
published_at: '2026-09-21T20:11:14.274942+00:00'
listed_at: '2026-09-21T20:11:30.549670+00:00'
category: ai
score: 0.85
source: https://the-decoder.com/bristol-researchers-say-medicine-already-knows-how-to-handle-black-boxes-and-ai-could-learn-from-it/
has_cover: true
cover_ref: 7515538067953733235
translation: /news/bristol-researchers-propose-a-safety-label-for-medical-ai/
robots: max-image-preview:large
related:
- /news/sotni-reisov-vstali-na-vostochnom-poberezhe-vlasti-zapuskaiut-ii-dlia-aviadispet/
- /news/ii-poshliny-i-redkie-mineraly-chego-zhdat-ot-sammita-trampa-i-si-tszinpina/
- /news/amazon-zablokirovala-ii-agenta-meta-muse-v-onlain-magazine/
- /news/ii-agent-meta-zablokirovali-na-amazon-com/
- /news/nauchnaia-panel-oon-net-uverennosti-chto-liudi-sokhraniat-kontrol-nad-ii-agentam/
- /news/priznaki-krizisa-v-flock-sotrudnikam-predlagaiut-vyplaty-za-ukhod/
- /news/s-tabby-byvshii-bukhgalter-s-pomoshchiu-ii-delaet-bukhgalterov-nenuzhnymi/
- /news/postavshchikov-uslug-v-velikobritanii-prizvali-perestat-polagatsia-na-chat-botov/
- /news/ona-umerla-u-granitsy-san-diego-kamera-nabliudeniia-byla-u-vsekh-na-vidu/
- /news/xai-predstavila-grok-4-7-po-nizkoi-tsene-no-testy-pokazali-bolshoi-razryv-s-clau/
- /news/pochemu-ia-ne-boius-chto-ii-nas-vsekh-ubet-i-vam-tozhe-ne-stoit/
- /news/ssha-potratili-milliardy-na-nabliudenie-za-granitsei-pochemu-liudei-ne-nakhodiat/
- /news/bytedance-zapustila-dramagic-ii-platformu-dlia-korotkikh-serialov-ot-stsenariia/
- /news/kak-retrochimera-uluchshaet-prognozirovanie-sinteza-malykh-molekul-v-bolshikh-ma/
- /news/4-sposoba-ustranit-vyiavlennye-nami-sboi-u-virtualnoi-steny-na-granitse-ssha/
- /news/softbank-planiruet-zaniat-bolee-11-mlrd-cherez-riskovannye-obligatsii-radi-doli/
- /news/kak-my-sozdali-pervuiu-podrobnuiu-kartu-smertei-u-virtualnoi-steny-na-granitse-s/
- /news/ssha-i-kitai-zapustiat-dialog-po-ii-s-mekhanizmom-bezopasnosti-pered-sammitom-tr/
- /news/est-android-smartfon-google-schitaet-chto-vam-skoree-vsego-zakhochetsia-noutbuk/
- /news/populiarnyi-kosmicheskii-sait-vydumal-inzhenera-nasa-i-publikoval-ii-shlak-pod-e/
---

Медицинские ИИ-системы нередко хорошо проходят первые испытания, но затем теряют точность в клиниках. Причина в том, что они могут цепляться за особенности обучающих данных, не связанные с диагнозом.

Медицина сталкивается с похожей неопределённостью при работе с лекарствами, механизм действия которых в организме изучен не полностью. Тем не менее для таких препаратов разработаны процедуры, позволяющие применять их надёжно. Каждое лекарство сопровождается структурированным пакетом сведений: в нём указано, при каких условиях оно работает, включая дозировку, время приёма и подходящие группы пациентов. Именно этот пакет превращает химическое соединение в предсказуемую терапию.

Бристольские исследователи предлагают создать похожий пакет сведений и для разработчиков медицинского ИИ.

## Инструмент из трёх частей

Предложенный подход Learning Ensemble охватывает три области, которые разработчики должны описать и проверить до начала применения системы на пациентах.

```steps cols=3
Ограничения и данные
Надёжность для групп пациентов
Соответствие клинической цели
```

```cards numbered
1. **Ограничения системы и обучающие данные.** Нужно указать, для каких врачей или клиник предназначена система, на каком оборудовании она работает и на каких данных о пациентах обучалась. Значение этих сведений показало исследование 2021 года. ИИ-система должна была выявлять инфекцию COVID по рентгеновским снимкам, но вместо признаков заболевания в лёгких находила случайные детали изображений, которые совпадали с диагнозом в обучающей выборке. После внедрения в другой клинике система перестала работать.
2. **Надёжность для разных групп пациентов.** Средней точности недостаточно: система может показывать хороший результат в целом и регулярно ошибаться на отдельных группах. Другое исследование 2021 года показало, что ИИ-системы для анализа рентгеновских снимков значительно реже обнаруживали заболевания у недостаточно обслуживаемых групп населения. Их внедрение могло бы особенно навредить пациентам, которые и без того получают менее качественную медицинскую помощь.
3. **Соответствие реальной клинической задаче.** Технически работающая система всё равно может оказаться бесполезной в клинике. Например, одна ИИ-система относила пациентов с астмой и пневмонией к группе с низким риском смерти. В обучающих данных такие пациенты действительно чаще выживали, но это происходило потому, что отделения неотложной помощи лечили их особенно интенсивно. Для сортировки новых пациентов по уровню риска такой результат оказался непригоден.
```

Авторы рассматривают свою работу как отправную точку. Создание надёжной медицинской ИИ-системы на практике по-прежнему требует длительных испытаний и исправлений, специальных знаний, внешней проверки и постоянной настройки. Предложенный фреймворк должен дать разработчикам общий язык и структуру, чтобы обнаруживать проблемы на более раннем этапе.
