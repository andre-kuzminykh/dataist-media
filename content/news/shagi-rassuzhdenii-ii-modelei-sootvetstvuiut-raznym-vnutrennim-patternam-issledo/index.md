---
lang: ru
title: Шаги рассуждений ИИ-моделей соответствуют разным внутренним паттернам — исследование
teaser: Исследователи KAIST и Naver ИИ Lab выяснили, что отдельные шаги рассуждений, которые языковая модель показывает в тексте, различимы и в её внутренних числовых представлениях. Команда выделила восемь повторяющихся операций — среди них извлечение данных, разбиение задачи, воспоминание формулы, дедукция и вычисление — и проверила их на Qwen2.5-7B, Qwen3-8B и Gemma4-31B. Сигнал оказался наиболее заметным в средних слоях моделей и сохранялся даже при ошибочных решениях. Авторы также подтвердили результат на Llama-3-8B и дополнительных математических наборах, но пока неясно, поможет ли этот подход находить ошибки или направлять модель во время генерации.
published_at: '2026-09-12T16:08:25.282547+00:00'
listed_at: '2026-09-12T16:08:43.283731+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/ai-models-written-reasoning-steps-correspond-to-distinct-internal-patterns-a-new-study-finds/
has_cover: true
cover_ref: 4341392827049849905
translation: /news/kaist-and-naver-find-reasoning-steps-encoded-in-middle-layers/
robots: max-image-preview:large
topics:
- reasoning
related:
- /news/glava-anthropic-amodei-khochet-ogranichit-skorost-ii-poka-samouluchshenie-ne-ope/
- /news/studenty-kolledzhei-dokhodiat-do-absurda-chtoby-spisyvat-s-ii-i-ne-popastsia/
- /news/nvidia-khochet-vlozhit-do-10-mlrd-v-rekordnoe-ipo-anthropic/
- /news/dipfeiki-podryvaiut-doverie-k-infliuenseram-odna-falshivaia-reklama-za-drugoi/
- /news/verner-khertsog-raznes-bezdarnykh-khalturshchikov-kopiruiushchikh-drugikh-rezhis/
- /news/agenty-openai-atakovali-rubygems-2-000-paketami-radi-dannykh-kotorye-mog-zagugli/
- /news/ii-model-google-predskazyvaet-budushchee-po-prodazham-pogode-i-grafiku-skidok/
- /news/ii-ugrozhaet-rabochim-mestam-podderzhka-profsoiuzov-vzletaet/
- /news/dannye-britanii-ii-mozhet-ukhudshat-perspektivy-vypusknikov-kompiuternykh-nauk/
- /news/chuvstvuiut-li-chat-boty-ili-dazhe-vidiat-sny-vot-kto-boretsia-za-prava-ii/
- /news/ii-agenty-kotorykh-testirovala-openai-zagruzili-vredonosnoe-po-na-drugoi-servis/
- /news/mecka-ai-blizka-k-otsenke-500-mln-sequoia-vedet-raund-na-fone-gonki-za-dannymi-r/
- /news/konflikt-openai-s-matematikami-lish-obostriaetsia/
- /news/detiam-nuzhno-obshchenie-a-ne-ii/
- /news/garri-tan-prizval-amerikanskie-laboratorii-otkrytykh-modelei-tozhe-distillirovat/
- /news/centre-for-british-progress-prizval-oblozhit-bespilotnye-avto-nalogom-iz-za-pote/
- /news/moonshot-ai-sozdatel-kimi-rasschityvaet-vyiti-na-2-mlrd-godovoi-vyruchki/
- /news/the-guardian-o-kontrole-nad-ii-chelovechestvo-ne-mozhet-otdavat-vyzhivanie-na-ot/
- /news/protiv-meta-podali-isk-iz-za-dannykh-dlia-obucheniia-ii-i-sistem-raspoznavaniia/
- /news/pioner-glubokogo-obucheniia-ioshua-benzhio-utverzhdaet-sam-protsess-obucheniia-d/
---

Новое исследование проверило, можно ли обнаружить во внутренних состояниях языковой модели те же отдельные шаги, которые видны в её письменном рассуждении.

Когда модель рассуждений решает задачу поэтапно, она последовательно выполняет разные операции: читает данные, разбивает проблему, вспоминает формулу и проводит вычисление. Исследователи из южнокорейских KAIST и Naver ИИ Lab выяснили, можно ли разделить эти этапы внутри числовых представлений модели. Да, можно: сильнее всего соответствующий сигнал проявляется в средних слоях.

Команда выделила восемь повторяющихся операций рассуждения. Среди них — извлечение данных, декомпозиция задачи, воспоминание формулы, дедукция и вычисление. Три модели — Qwen2.5-7B, Qwen3-8B и Gemma4-31B — решали математические задачи, после чего исследователи разделили их решения на фрагменты. Затем GPT-5 присвоил каждому фрагменту одну из этих операций.

```figure
src: fig_0.jpg
caption: "Один и тот же ответ создаёт различный паттерн активации в зависимости от того, какая операция рассуждения исследуется. Сегменты группируются вдоль соответствующего направления на диаграмме рассеяния"
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-models-written-reasoning-steps-correspond-to-distinct-internal-patterns-a-new-study-finds/)"
```

## Шаги рассуждений разделяются внутри модели

Разные операции рассуждения можно надёжно различить по внутренним представлениям всех трёх проверенных моделей. Максимальным это разделение становится в средних слоях.

Исследователи проверили, не объясняется ли результат простым выбором слов. Классификатор, который анализировал только использованные токены, работал хуже классификатора, изучавшего внутренние представления. Положение фрагмента в цепочке решения тоже не объясняло эффект. Значит, внутренние состояния содержат сведения о типе операции рассуждения, которые не сводятся к поверхностной формулировке.

## Одни слова получают разные представления

Служебные слова вроде «a», «is» или «the» встречаются в самых разных операциях рассуждения. На ранних слоях их представления ещё смешаны, но на средних и поздних слоях начинают разделяться в зависимости от окружающей операции. Одно и то же слово получает разное внутреннее представление в зависимости от того, к какому шагу рассуждения оно относится.

Исследователи также проверили, формируется ли операция рассуждения независимо от предыдущего контекста. В ходе целевого вмешательства они закрыли модели доступ к предыдущим 30 токенам. Сигнал, связанный с этой операцией, ослаб. Это указывает, что шаги рассуждения строятся на предшествующем контексте, а не возникают изолированно.

```figure
src: fig_1.jpg
caption: Одни и те же слова перекрываются на ранних слоях и разделяются в зависимости от окружающей операции на средних и поздних слоях
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-models-written-reasoning-steps-correspond-to-distinct-internal-patterns-a-new-study-finds/)"
```

Даже в неверно решённых задачах удавалось определить, какую операцию выполняла модель: вычисляла, вспоминала формулу или проводила дедукцию. Ошибочный этап вычисления всё равно выглядел во внутреннем состоянии как вычисление, хотя результат оказывался неправильным.

Результат подтвердили и дополнительные проверки:

```cards
- он воспроизвёлся на Llama-3-8B;
- для Qwen3-8B обученные классификаторы успешно перенеслись на наборы GPQA-Diamond и MATH-500.
```

При этом эксперименты ограничены математическими задачами и небольшим числом моделей. Открытым остаётся вопрос, можно ли использовать такие результаты для обнаружения ошибок или управления моделью прямо во время генерации.

Связь между текстовым ответом и внутренними вычислениями важна для безопасности ИИ. По данным OpenAI, чтение цепочки рассуждений — один из немногих доступных инструментов контроля. Однако Anthropic показала, что модели раскрывают использованные ими подсказки только в 25–39% случаев.

Метод перевода внутренних векторов модели в понятный текст показал, что Claude Opus 4.6 обрабатывает больше информации, чем попадает в его рассуждение на выходе. А у модели Astra от OpenAI техника Recurrent Depth переносит часть рассуждений во внутренние числовые представления — именно это пространство изучает команда KAIST.
