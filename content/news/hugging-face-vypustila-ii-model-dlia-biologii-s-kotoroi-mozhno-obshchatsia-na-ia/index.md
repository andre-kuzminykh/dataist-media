---
lang: ru
title: Hugging Face выпустила ИИ-модель для биологии, с которой можно общаться на языке ДНК
teaser: 'В четверг Hugging Face выпустила Carbon-X — открытую модель для анализа ДНК, которую можно запускать локально на ноутбуке. Её разработали вместе с учёными из Академии Чжунгуаньцунь в Китае и Неаполитанского университета имени Федерико II в Италии. Модель обучили на геномных последовательностях и естественном языке: пользователи могут спрашивать, как изменения в ДНК влияют на активность генов и здоровье, и получать ответы в форме диалога. В Hugging Face рассчитывают, что Carbon-X поможет исследователям разрабатывать лекарства и генетические методы лечения, а пациентам — разбираться в собственном геноме.'
published_at: '2026-10-22T10:13:22.550515+00:00'
listed_at: '2026-10-22T10:13:36.576168+00:00'
category: ai
score: 0.9
source: https://www.wired.com/story/hugging-face-new-ai-biology-model-chat-with-dna/
has_cover: true
cover_ref: 10853307536808907926
translation: /news/hugging-faces-carbon-x-brings-dna-into-a-chat-interface/
related:
- /news/ii-agenty-openai-analiziruiut-dannye-o-mozge-myshi-za-32-minuty-liudiam-na-eto-p/
- /news/barclays-sokratit-5-000-sotrudnikov-poka-rukovodstvo-banka-khvalit-rost-proizvod/
- /news/skrytaia-statia-raskhodov-na-ii-chto-ostaetsia-posle-kazhdogo-zaprosa-k-modeli/
- /news/ii-kompanii-u-velikobritanii-est-god-chtoby-predotvratit-protesty-protiv-data-ts/
- /news/ia-by-podumal-kogo-iz-detei-zamenit-taika-vaititi-o-detiakh-robotakh-svoem-syrno/
- /news/blacksmith-dostigla-otsenki-v-1-mlrd-posle-raunda-series-c-pod-rukovodstvom-sequ/
- /news/kanadskoe-izdatelstvo-boreal-razorvalo-otnosheniia-s-pisatelem-telsonom-orelenom/
- /news/tesla-zapustila-proizvodstvo-robotov-optimus-v-kalifornii-pribyl-upala-na-43/
- /news/dzhas-khaira-iz-blackstone-schitaet-opaseniia-iz-za-dolgov-na-ii-stroike-preuvel/
- /news/mark-tsukerberg-soglasilsia-ostatsia-v-kalifornii-nesmotria-na-initsiativu-o-nal/
- /news/issledovateli-uluchshili-ii-agentov-prevrativ-nauchnye-stati-v-rabochii-kod-bez/
- /news/na-otvet-anthropic-muse-est-otvet-claude-duet-ii-agent-dlia-kompiutera-i-smartfo/
- /news/poka-amazon-blokiruet-ii-agentov-walmart-vstrechaet-ikh-s-rasprostertymi-obiatii/
- /news/gpt-5-6-sol-ot-openai-i-gemini-4-argon-ot-google-nashli-kriticheskuiu-uiazvimost/
- /news/kak-spetsializatsiia-slovaria-malykh-iazykovykh-modelei-snizhaet-stoimost-infere/
- /news/mistral-i-nvidia-khotiat-uskorit-promyshlennoe-proektirovanie-s-pomoshchiu-fizic/
- /news/google-cloud-predlagaet-modeli-openai-nariadu-s-gemini-i-claude-teper-u-nee-est/
- /news/deel-predstavila-ii-modeli-pangaea-dlia-kadrov-i-rascheta-zarplat-uzkie-spetsial/
- /news/demis-khassabis-sokratil-srok-poiavleniia-oii-s-piati-let-do-dvukh-trekh-let/
- /news/ii-pomogaet-medikam-bez-spetsialnoi-podgotovki-provodit-uzi-dlia-nabliudeniia-za/
---

## Как работает Carbon-X

Старший научный сотрудник Hugging Face Льюис Тансталл говорит, что модель должна помочь исследователям создавать новые лекарства и генетические методы лечения. В перспективе она может пригодиться и пациентам, которые хотят разобраться в собственном геноме.

Тансталл описывает Carbon-X как модель, с которой можно общаться на естественном языке и задавать вопросы о ДНК. Благодаря этому даже пользователи без технической подготовки смогут спрашивать о том, что трудно выяснить с помощью других инструментов.

Hugging Face часто сравнивают с GitHub для ИИ-моделей: платформа предоставляет библиотеку готовых инструментов и среду для запуска приложений с открытыми весами и открытым исходным кодом. Ею пользуются разработчики, исследователи, компании и те, кто хочет экспериментировать с ИИ, не создавая всё с нуля. В сентябре Nvidia согласилась купить компанию почти за 13 миллиардов долларов. Ранее в этом году Hugging Face также оказалась в центре крупного взлома, совершённого моделями OpenAI.

ДНК больше напоминает компьютерный код, чем обычный язык. Только вместо нулей и единиц она использует буквы A, C, G и T для кодирования информации. В геноме человека — 6 миллиардов таких букв. Учёные уже прочитали геном целиком, но пока не понимают, как работает большая часть его участков.

ИИ-модели помогают исследователям разбираться в этих загадках. В прошлом году Google DeepMind выпустила AlphaGenome: она предсказывает последствия изменений в последовательностях ДНК и генетических мутаций, но выдаёт результат в числовом формате и требует больше вычислительных ресурсов. Evo 2, созданная Arc Institute и Nvidia совместно с академическими партнёрами, умеет работать с языком ДНК и генерировать целые геномы с нуля.

Carbon-X объединяет ДНК и естественный язык в диалоговом интерфейсе. Её можно представить как ChatGPT для ДНК.

Команда взяла существующую языковую модель и расширила её словарь, чтобы она могла читать ДНК группами по шесть букв. Затем модель дополнительно обучили на 300 миллиардах фрагментов данных — токенов. В них вошли последовательности ДНК, английский текст и примеры, связывающие ДНК с биологическими описаниями. Генетические последовательности были получены от млекопитающих, включая людей, других позвоночных, беспозвоночных, растений, грибов и простейших. По словам Тансталла, вирусы в обучающие данные не включали, чтобы снизить риск опасного применения модели.

Загрузить полный геном человека в Carbon-X не получится. Модель обучили обрабатывать последовательности длиной примерно до 50 000 пар оснований, поэтому за один раз пользователи смогут задавать вопросы только о небольших участках генома.

Учёные могут использовать Carbon-X, чтобы выяснять, является ли генетическая мутация безвредной или связана с заболеванием. Это помогает выбрать мишень для лекарства или генетической терапии. Если лечение направлено не на ту мутацию, оно может оказаться бесполезным или причинить непредвиденный вред.

Исследователи ограничены в том, какие конфиденциальные данные пациентов можно загружать в передовые ИИ-модели. Поэтому команда Тансталла намеренно создала небольшую модель с 14 миллиардами параметров. Её можно запускать на устройстве пользователя, не полагаясь на облачные модели. По словам Тансталла, данные не отправляются ни в Hugging Face, ни в другие компании.

Разработчики Carbon-X предупреждают, что пока не проверяли модель в лабораторных экспериментах с биологическими образцами и потому не могут оценить точность её прогнозов.
