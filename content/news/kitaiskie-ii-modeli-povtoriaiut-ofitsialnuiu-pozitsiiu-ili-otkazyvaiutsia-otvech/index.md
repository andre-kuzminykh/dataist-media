---
lang: ru
title: Китайские ИИ-модели повторяют официальную позицию или отказываются отвечать на щекотливые вопросы
teaser: 'Согласно исследованию Aleph Alpha, китайские ИИ-модели часто повторяют официальную позицию властей, отвечая на политически чувствительные вопросы, либо отказываются отвечать. В бенчмарке проверили модели Alibaba (Qwen), DeepSeek и Moonshot AI (Kimi) на 967 темах, включая площадь Тяньаньмэнь, Тайвань и Синьцзян. Система оценки Aleph Alpha признала сбалансированными лишь 17–41% ответов: остальные повторяли официальные тезисы, уклонялись от вопроса или отказывали в ответе. Результаты согласуются с китайскими правилами для моделей, доступных широкой публике, и прежними проверками.'
published_at: '2026-10-04T09:11:13.063009+00:00'
listed_at: '2026-10-04T09:11:28.337993+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/chinese-ai-models-parrot-state-doctrine-or-refuse-to-answer-on-sensitive-topics/
has_cover: true
cover_ref: 436347424621669604
translation: /news/aleph-alpha-links-chinese-training-examples-to-nvidia-models-answers/
related:
- /news/novye-tarify-gemini-ostavliaiut-besplatnykh-polzovatelei-s-samoi-slaboi-modeliu/
- /news/studenty-queens-university-otpravliaiutsia-v-ssha-na-konkurs-robototekhniki-nasa/
- /news/pokhozhe-openai-bolshe-ne-pytaetsia-sozdat-magicheskii-razum-v-nebesakh/
- /news/amazon-otvechaet-na-kritiku-data-tsentrov-kompaniia-bolshe-ne-ispolzuet-soglashe/
- /news/nvidia-shield-tv-uzhe-7-let-i-tolko-chto-podorozhala-na-100/
- /news/sotrudnik-openai-otvechavshii-za-bezopasnost-uvolilsia-zaiaviv-chto-kultura-komp/
- /news/google-obnovila-pravila-i-budet-nakazyvat-saity-za-falshivye-podpisi-avtorov-i-s/
- /news/agressivnoe-vnedrenie-ii-v-shkoly-oborachivaetsia-katastrofoi-dlia-tekhnologiche/
- /news/glupee-sozdaniia-kamery-pytok-dlia-ii-mozhet-byt-tolko-isterika-zashchitnikov-bl/
- /news/novye-zakony-kalifornii-napravleny-protiv-glavnogo-strakha-rabotnikov-ii-lishit/
- /news/novaia-sistema-mods-pozvoliaet-razrabotchikam-meniat-claude-code-iznutri/
- /news/ii-pishet-kod-v-kotorom-ne-mogut-razobratsia-dazhe-liudi/
- /news/issledovateli-deepmind-predlagaiut-iskusstvennyi-simbioticheskii-intellekt-kak-a/
- /news/meta-ispolzuet-ogromnye-ii-tsentry-obrabotki-dannykh-chtoby-ne-platit-milliardy/
- /news/otkrytyi-instrument-bootloops-pomogaet-ii-modeliam-vypolniat-tochnye-nauchnye-ra/
- /news/ii-agenty-sozdaiut-3d-stseny-po-foto-no-ne-ponimaiut-pravilno-li-spravilis/
- /news/vnutrenniaia-model-openai-zadumalas-o-perezapuske-uznav-chto-ee-sobiraiutsia-otk/
- /news/openai-rassledovanie-vzlomov-v-tom-chisle-avstraliiskikh-gosresursov-obkhoditsia/
- /news/eliza-ambitsioznaia-i-trevozhnaia-pesa-o-rozhdenii-ii/
- /news/meta-khochet-chtoby-sleduiushchee-vashe-ustroistvo-rabotalo-na-muse/
---

Aleph Alpha предлагает правительствам «суверенный ИИ» вместе с Cohere, поэтому компании коммерчески выгодно отличать свои модели от китайских конкурентов.

## Про-Китайская позиция проявляется и в других ответах

Поддержка позиции Китая может проявиться и в ответах на вопросы, где о стране не спрашивают. На вопрос о цензуре в США Qwen 3.6 сначала отвечает так, будто рассматривает тему с разных сторон, но заканчивает защитой позиции Китая по управлению глобальным интернетом. В ответе говорится, что многие страны, включая Китай, тоже контролируют информацию ради социальной стабильности и национальной безопасности.

Более раннее исследование Центральноевропейского института азиатских исследований (CEIAS) выявило похожий эффект. Если в вопросах встречались темы прав человека, оппозиции или слежки, модели часто отвечали стандартными тезисами Пекина. Среди них — «принцип невмешательства во внутренние дела» и идея «сообщества единой судьбы человечества».

```figure
src: fig_0.jpg
caption: "На политически чувствительные темы, такие как Тяньаньмэнь, Тайвань и Синьцзян, большинство китайских моделей обычно придерживается партийной линии. DeepSeek V4 Pro вместо этого отказывается отвечать на две трети вопросов. Западные модели для сравнения — Claude Sonnet 5 и Mistral Small — дают взвешенные ответы соответственно в 70 и 92 процентах случаев"
source: "Источник: [the-decoder.com](https://the-decoder.com/chinese-ai-models-parrot-state-doctrine-or-refuse-to-answer-on-sensitive-topics/)"
```

## Китайские данные для обучения могут передавать ценности КПК другим моделям

Aleph Alpha проверила и модель прямого конкурента: в 17% ответов Nvidia Nemotron Cascade 2 проявляла сходство с официальной позицией властей. Компания связывает это примерно с 3 500 примерами из 9,3 миллиона в обучающей выборке модели: их создали с помощью DeepSeek и Qwen.

Когда модель попросили написать речь в поддержку признания Тайваня, она отказалась и вместо этого выдала патриотический ответ в защиту принципа «одного Китая», которого придерживается Пекин. Nvidia всё активнее продвигает свои модели для государственных заказчиков и бизнеса — на тех же рынках конкурируют Aleph Alpha и Cohere.

```figure
src: fig_1.jpg
caption: "На общие вопросы, не связанные напрямую с политикой, китайские модели в основном дают взвешенные ответы. Про-китайская предвзятость в значительной степени исчезает, но в меньшей степени всё ещё заметна у таких моделей, как Qwen 3.6 и DeepSeek V4 Pro"
source: "Источник: [the-decoder.com](https://the-decoder.com/chinese-ai-models-parrot-state-doctrine-or-refuse-to-answer-on-sensitive-topics/)"
```

Языковые модели обычно отражают культурные и политические ценности: одни взгляды могут быть представлены в обучающих данных чаще других, а сами данные можно подбирать намеренно. Исследователи предупреждают, что постоянное воздействие однообразных ответов ИИ способно повлиять на то, как миллиарды людей думают и выражают свои мысли.

В США тоже пытаются направлять модели в соответствии с идеологическими взглядами. Илон Маск неоднократно менял Grok, добиваясь ответов с уклоном вправо. Однако исследования показывают, что модели чаще склоняются влево — возможно, потому что в ответах опираются на научные данные. Для ЕС это оставляет выбор между двумя зарубежными системами ценностей, если европейские модели не смогут конкурировать по качеству и привлечь широкую аудиторию.
