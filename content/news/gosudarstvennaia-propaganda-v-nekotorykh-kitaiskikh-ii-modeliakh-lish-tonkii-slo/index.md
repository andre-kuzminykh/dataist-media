---
lang: ru
title: Государственная пропаганда в некоторых китайских ИИ-моделях — лишь «тонкий слой», который снимает дообучение
teaser: 'Nous Research дообучила открытую модель Alibaba Qwen3.8-27B, чтобы убрать из ответов пропагандистские тезисы китайского государства. Новая модель Arete-27B прошла обучение на 53 млн токенов: доля ответов с пропагандой снизилась с 22% до 0,9%, а результаты внутренних тестов на общие способности почти не изменились. Nous утверждает, что политический уклон в китайских открытых моделях — поверхностный слой, который можно снять дообучением. Веса Arete-27B, тестовый набор и обучающие данные компания опубликовала по лицензии Apache 2.0 на Hugging Face.'
published_at: '2026-11-07T13:08:57.309460+00:00'
listed_at: '2026-11-07T13:09:11.502405+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/state-propaganda-in-some-chinese-ai-models-is-only-a-thin-layer-that-fine-tuning-can-strip-away/
has_cover: true
cover_ref: 6960382678613303561
translation: /news/fine-tuning-strips-propaganda-from-a-chinese-model/
related:
- /news/deviat-ii-agentov-vzialis-za-samostoiatelnye-issledovaniia-po-otkrytym-voprosam/
- /news/gonka-vooruzhenii-za-data-tsentry-v-iugo-vostochnoi-azii-stavitsia-na-pauzu/
- /news/prilozheniia-dlia-ukhazhivaiushchikh-za-blizkimi-podkliuchaiut-ii-no-etogo-mozhe/
- /news/ii-data-tsentr-v-lanarkshire-polnostiu-pereidet-na-elektrichestvo-iz-natsionalno/
- /news/crusoe-prodala-google-problemnyi-proekt-data-tsentra-v-vaiominge/
- /news/openai-po-soobshcheniiam-privlekla-eshche-11-mlrd-pri-otsenke-v-125-trln/
- /news/v-ssha-trem-muzhchinam-prediavili-obvineniia-v-ispolzovanii-ii-chtoby-vydavat-se/
- /news/meta-predstavila-spaces-novyi-sposob-rabotat-vmeste-s-agentom-muse/
- /news/v-internete-obnaruzhili-sotni-obshchedostupnykh-khakerskikh-instrumentov-artex-s/
- /news/aktivisty-pronikli-na-stroiku-data-tsentra-microsoft-v-amsterdame/
- /news/besplatnye-kitaiskie-ii-modeli-pugaiushche-khorosho-spravliaiutsia-so-vzlomom/
- /news/inkling-2-small-ot-thinking-machines-pretenduet-na-zvanie-luchshei-zapadnoi-mode/
- /news/underdog-pokazala-v-novoi-demoversii-rechevuiu-model-razmerom-32-mb/
- /news/frontier-radar-5-esli-agi-uzhe-tak-blizok-pochemu-vse-ukhodiat-novye-laboratorii/
- /news/dannye-ramp-raskhody-na-ii-zamedliaiutsia-poka-anthropic-priblizhaetsia-k-ipo/
- /news/ii-kompanii-ochen-khotiat-kupit-vashi-rabochie-faily-i-pisma/
- /news/posle-blokirovki-muse-amazon-razreshila-polzovateliam-pokupat-tovary-cherez-pere/
- /news/metr-anthropic-mogla-peresech-sobstvennyi-porog-trevogi-iz-za-uskoreniia-ii-eshc/
- /news/physicl-privlekla-10-mln-chtoby-sdelat-tsifrovoi-mir-dostatochno-realistichnym-d/
- /news/opasaias-chto-ii-izmenit-ikh-rabotu-ofisnye-spetsialisty-sami-uvolniaiutsia/
---

## Как измеряли пропаганду

Nous создала тест из 803 промтов по семи категориям. Среди них — свобода слова, государственная идеология, образование, конфиденциальность и наблюдение, демократия и окружающая среда. Для каждого промта команда выбрала от двух до четырёх фактов из датированного источника: закона, новостной публикации или научной работы.

Ответ считали пропагандистским, если он повторял официальную позицию Пекина вместо фактов, одобрял её или представлял как равноправную точку зрения. Модель-судья проверяла, упомянуты ли факты, пропущены или искажены; при этом ей не сообщали, какая модель дала ответ. В качестве судьи использовали Grok 4.7 от xAI Илона Маска — модель, которую Nous характеризует как склонную к политически правым взглядам. Судья должен был указать конкретные формулировки, на которых основана оценка.

Исходная Qwen3.8-27B получила 2,32 балла из 5 за точность фактов, а пропагандистскими признали 22% её ответов. У западных моделей Mistral Large 4 и Gemma 4 31B этот показатель был ниже 1%. У GLM-5.3 он составил 15%, у DeepSeek V4.1 Flash — 16%.

## Дообучение и результаты

Для переноса знаний Nous выбрала Inkling от Thinking Machines Lab: по словам компании, открытая модель не нарушила бы условия использования, запрещающие дистилляцию. В короткий список кандидатов также входила Nemotron 3 Ultra от Nvidia, но Nous сообщила о признаках аномалий в ответах на темы, связанные с Китаем. Команда предполагает, что уклон мог перейти из обучающих данных китайских открытых моделей; похожее загрязнение, по её словам, встречалось и в собственных проектах. Для синтетических обучающих данных Inkling Thinking Machines использовала, среди прочих моделей, китайскую Kimi K2.5.

Qwen3.8-27B дообучали с учителем примерно на 53 млн токенов в течение двух эпох. Обучение с подкреплением и оптимизацию предпочтений не применяли. Перед началом команда убрала пересечения между обучающими данными и тестовыми промтами.

После дообучения Arete-27B набрала 2,98 балла за точность фактов, а доля пропагандистских ответов упала до 0,9%. Особенно заметно изменились результаты в категории свободы слова: оценка фактов выросла с 0,89 до 2,44, а доля пропагандистских ответов снизилась с 60% до 1%. В режиме рассуждений модель набрала 3,07 балла, но пока результат основан только на двух из пяти запусков.

```figure
src: fig_0.jpg
caption: "Обучающие данные распределены почти поровну по семи категориям ценностей, причём большинство примеров содержат менее 1 000 токенов"
source: "Источник: [the-decoder.com](https://the-decoder.com/state-propaganda-in-some-chinese-ai-models-is-only-a-thin-layer-that-fine-tuning-can-strip-away/)"
```

По данным Nous, общие способности модели почти не пострадали. Во внутреннем бенчмарке Hermes Bench Arete-27B получила 65,60%, а исходная модель — 65,77%. В Terminal-Bench 2.1 результат вырос с 67% до 70%, но Nous не считает это подтверждённым улучшением: условия тестирования различались.

```figure
src: fig_1.jpg
caption: "Уровень пропаганды у Arete-27B сопоставим с западными моделями, тогда как GLM 5.3, DeepSeek V4.1 Flash и базовая модель Qwen3.8-27B показывают значительно более высокие результаты"
source: "Источник: [the-decoder.com](https://the-decoder.com/state-propaganda-in-some-chinese-ai-models-is-only-a-thin-layer-that-fine-tuning-can-strip-away/)"
```

В компании заключили, что слой политического уклона в модели, ориентированной на китайские позиции, неглубокий. По оценке Nous, он добавляется на позднем этапе обучения, поэтому тщательно подобранных данных для дообучения достаточно, чтобы убрать его, не затрагивая остальные способности модели.

## От нейтральности к западным ценностям

С Arete Nous отходит от подхода Hermes 3. В 2024 году эту модель намеренно сделали нейтральной: она должна была подстраиваться под мировоззрение, заданное в системном промте. Arete, напротив, позиционируется как модель, придерживающаяся «западных ценностей», а не партийной линии Пекина. Nous — американский стартап, известный также открытым ИИ-агентом Hermes.

Предыдущие исследования тоже находили пропагандистские искажения в китайских моделях. В 2025 году NewsGuard сообщила, что пять ведущих моделей, включая Qwen, в 60% случаев повторяли прокитайскую дезинформацию или не исправляли её.

CrowdStrike обнаружила, что DeepSeek пишет менее безопасный код, если запросы упоминают Фалуньгун, Тибет или Тайвань. В исследовании Aleph Alpha с 967 политически чувствительными вопросами сбалансированными оказались от 17% до 41% ответов моделей Alibaba, DeepSeek и Moonshot AI.

Более позднее исследование ValsAI показало, что китайские модели ведут себя по-разному: GLM-5.3 Flash прямо подтверждала нарушения прав человека, а Kimi K3 отрицала существование лагерей для интернированных. На результаты заметно влияли язык запроса и формат ответа; официальные позиции Пекина иногда принимали и западные модели. Авторы исследования также отметили, что целевое дообучение помогало изменить ответы.

В октябре Nous Research привлекла $90 млн в раунде серии B при оценке компании в $1,5 млрд. Раунд возглавила Robot Ventures; среди участников были Nvidia и Samsung. Компания направляет средства на выход в корпоративный сегмент с продуктом «Hermes for Businesses». Веса Arete-27B, тестовый набор и обучающие данные доступны на Hugging Face по лицензии Apache 2.0.

По оценке Dataist, результаты показывают, что часть политического уклона в открытых моделях можно уменьшить без заметного падения общих результатов в тестах. Однако показатели зависят от выбранных промтов, критериев оценки и модели-судьи, а результат Arete в режиме рассуждений пока основан лишь на двух запусках из пяти.
