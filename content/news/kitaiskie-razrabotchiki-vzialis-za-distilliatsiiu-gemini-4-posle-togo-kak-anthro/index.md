---
lang: ru
title: Китайские разработчики взялись за дистилляцию Gemini 4 после того, как Anthropic и OpenAI закрыли доступ к своим моделям
teaser: Китайские разработчики пытаются перенести возможности новых моделей Google Gemini 4 Carbon и Gemini 4 Neon в собственные системы с помощью дистилляции — обучения одной модели на ответах другой. После того как Anthropic и OpenAI усилили защиту Claude и GPT-6 Astra от таких попыток, разработчики обратились к Google. Google DeepMind заметила необычные схемы доступа, блокирует подозрительные учётные записи, в том числе корпоративные, и готовит дополнительные меры защиты. По данным The Information, пока попытки китайских компаний дистиллировать Gemini дали мало результатов.
published_at: '2026-12-05T17:08:52.391059+00:00'
listed_at: '2026-12-05T17:09:10.085234+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/chinese-ai-developers-target-googles-gemini-4-for-distillation-after-anthropic-and-openai-lock-down-their-models/
has_cover: true
cover_ref: 3609648360120224822
translation: /news/chinese-developers-turn-to-distilling-googles-gemini-4/
related:
- /news/novye-apple-watch-podslushivaiut-lichnye-razgovory-i-peredaiut-ikh-ii/
- /news/nas-obedinil-ves-politicheskii-spektr-v-londone-proshel-marsh-za-regulirovanie-i/
- /news/youtube-iskliuchit-polnostiu-sozdannye-ii-pesni-iz-vyplat-za-muzykalnye-podpiski/
- /news/tumannye-posty-v-sotssetiakh-podogrevaiut-paniku-iz-za-shifrovaniia-na-fone-razv/
- /news/noveishie-ii-modeli-openai-teper-mogut-bez-pomoshchi-cheloveka-vzlamyvat-slozhny/
- /news/openai-oprovergla-goloslovnoe-zaiavlenie-martina-shkreli-o-dokazatelstve-p-bqp-s/
- /news/goldman-sachs-dannye-o-zaniatosti-pokazyvaiut-chto-ii-nachinaet-otbirat-rabotu-u/
- /news/nashe-budushchee-v-rukakh-pomeshannykh-tekhnobro-s-maniei-velichiia-no-my-mozhem/
- /news/5-zaprosov-k-claude-kotorye-vdvoe-sokratiat-vashu-rabochuiu-nagruzku/
- /news/tsmc-vlozhit-eshche-100-mlrd-v-zavody-v-arizone-vsem-nuzhny-chipy/
- /news/modeli-s-otkrytymi-vesami-ot-amazon-i-salesforce-meniaiut-ekonomiku-ii/
- /news/openai-ogranichila-nezavisimykh-otsenshchikov-zaiavil-rukovoditel-apollo-researc/
- /news/qwen4-35b-a3b-vpechatliaet-kompaktnaia-bystraia-i-nedorogaia-model-s-otkrytymi-v/
- /news/bogateishie-investory-mira-delaiut-ii-kliuchevym-napravleniem-samykh-riskovannyk/
- /news/pomnite-ii-khakera-kotoryi-priamo-seichas-derzhit-mir-v-strakhe-issledovateli-ve/
- /news/qwen3-8-27b-ot-alibaba-stala-samoi-populiarnoi-modeliu-na-hugging-face-po-chislu/
- /news/ii-i-sila-sposobnaia-preobrazit-obshchestvo/
- /news/black-forest-labs-vypustila-flux-3-1-image-redaktirovanie-izobrazhenii-razmerom/
- /news/audiodvoinik-spotify-wrapped-vyzyvaet-voprosy-o-privatnosti-dannykh/
- /news/v-posledniuiu-minutu-v-10-letnii-plan-bernema-dobavliaiut-bolshe-mer-po-razvitii/
---

## Как ограничивают извлечение рассуждений

Anthropic сообщила, что сократила извлечение внутренних токенов рассуждений из Claude на 90–99% и заблокировала десятки тысяч учётных записей. После этого разработчики переключились на OpenAI, но извлекать внутренние рассуждения стало сложнее и из GPT-6.2 Astra, и из GPT-6.2 Sol: компания усилила их защиту.

В автоматических внутренних тестах прежние промты позволяли получить защищённые рассуждения GPT-6.2 Astra в 0,2% случаев. Для GPT-6 Astra этот показатель составлял 54%. OpenAI также заявляет, что каждую неделю блокирует от тысяч до десятков тысяч учётных записей, связанных с скоординированными кампаниями.

Google сталкивалась с масштабными попытками дистилляции ещё до того, как Anthropic и OpenAI усилили защиту. В сентябрьском отчёте Google Threat Intelligence Group описала скоординированные кампании против Gemini: каждая включала более 100 миллионов промтов. Для них использовали прокси-инфраструктуру, скомпрометированные учётные данные и фальшивые аккаунты. В феврале Google сообщила о кампании, в которой было отправлено более 100 000 промтов для извлечения внутренних шагов рассуждений Gemini.

## Ограничения замедляют разработку

Ранее The Information сообщало, что меры США, направленные на замедление прогресса Китая в сокращении разрыва с ведущими американскими моделями, уже влияют на отрасль. Помимо защиты от дистилляции, США ужесточают контроль за экспортом чипов и удалённым доступом к дата-центрам. По данным издания, многие проекты из-за этого задерживаются.

Исследователи DeepSeek оценивали внутри компании, что без дистилляции отставание от ведущих американских моделей может вырасти до девяти месяцев. Прежде они оценивали его в три-шесть месяцев.

По оценке Dataist, дистилляция остаётся способом быстрее перенимать возможности передовых моделей, но доступ к ним становится менее надёжным: Google уже блокирует учётные записи, а конкуренты ограничили извлечение внутренних рассуждений. Насколько это повлияет на китайские разработки, зависит и от других ограничений — в том числе на экспорт чипов и доступ к дата-центрам.
