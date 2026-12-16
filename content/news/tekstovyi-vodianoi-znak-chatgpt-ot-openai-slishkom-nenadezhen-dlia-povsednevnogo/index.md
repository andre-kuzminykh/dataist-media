---
lang: ru
title: Текстовый водяной знак ChatGPT от OpenAI слишком ненадёжен для повседневного использования
teaser: 'OpenAI опубликовала расширенное исследование водяного знака textGrain для текстов GPT-5.4. Система находит его примерно в 90% текстов без изменений, но после случайного удаления 20% слов показатель падает до 47,26%. Замена примерно 6% слов синонимами снижает точность меньше: textGrain обнаруживает 80,37% помеченных текстов. Результаты показывают, что водяной знак трудно надёжно находить после правок, хотя качество ответов с ним в испытанных задачах было близко к качеству текстов без маркировки. Код textGrain опубликован на GitHub по лицензии Apache 2.0.'
published_at: '2026-12-09T21:07:41.353564+00:00'
listed_at: '2026-12-09T21:07:58.358839+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/openais-chatgpt-text-watermark-is-too-unreliable-for-everyday-use/
has_cover: true
cover_ref: 10688194591877975108
translation: /news/openai-s-chatgpt-watermark-struggles-to-withstand-edits/
related:
- /news/paradoks-dzhevonsa-v-ii-pokhozhe-teriaet-silu/
- /news/sozdatel-siri-khochet-zashchitit-onlain-pokupki-ot-moshennichestva-i-obmana/
- /news/tsru-po-soobshcheniiam-vpervye-delitsia-sverkhsekretnymi-razveddannymi-s-chastny/
- /news/issledovanie-mit-podtverdilo-ii-razrushaet-rynok-truda-samym-nelepym-obrazom/
- /news/chatgpt-vtoroi-god-podriad-stanovitsia-samym-skachivaemym-besplatnym-prilozhenie/
- /news/genprokuror-velikobritanii-nasilie-nad-zhenshchinami-i-devochkami-s-primeneniem/
- /news/openai-vychislitelnyi-skachok-vnutrennei-modeli-otkryvaet-zakhvatyvaiushchie-voz/
- /news/milliarder-investor-chamat-palikhapitiia-delaet-stavku-na-arizonu-kak-novyi-tsen/
- /news/agentphone-privlek-45-mln-chtoby-dat-ii-agentam-sobstvennye-nomera-telefonov/
- /news/arkhitektura-poiska-kotoraia-pomogaet-dovesti-ii-do-prodakshena/
- /news/data-tsentr-na-vostoke-londona-profinansiruet-kriptokompaniia-sviazannaia-s-dona/
- /news/openai-podyskivaet-zamenu-semu-altmanu/
- /news/google-zapustila-gemini-agent-dlia-workspace-s-podderzhkoi-anthropic-i-openai-i/
- /news/znakovyi-doklad-predrekal-gibel-chelovechestva-iz-za-ii-k-2030-godu-my-proverili/
- /news/kroshechnyi-rozovyi-gadzhet-amazon-chetyre-dnia-slushal-moi-razgovory-i-razgovor/
- /news/u-saaspocalypse-est-pobediteli-snowflake-databricks-i-crowdstrike-rastut-poka-ko/
- /news/institut-bezopasnosti-ii-kitaiskaia-model-s-otkrytym-kodom-ne-ustupaet-samym-pro/
- /news/vredonosnaia-programma-irana-dlia-vzloma-vodokanalov-ssha-narushala-ikh-rabotu-b/
- /news/novaia-model-reflection-robotics-prizvana-nauchit-robotov-sobirat-elektroniku-s/
- /news/ii-agentov-stanovitsia-vse-bolshe-ne-teriaet-li-vash-biznes-kontrol/
---

## Как правки влияют на обнаружение

При случайном удалении каждой пятой части текста textGrain распознаёт водяной знак в 47,26% случаев. Для сравнения, показатели Google DeepMind SynthID-Text и TextSeal составили 43,45% и 38,78% соответственно. Если заменить синонимами около 6% слов, textGrain обнаружит 80,37% текстов с водяным знаком.

Для повседневного применения таких результатов может быть недостаточно. Они также уступают показателям, о которых заявляет Pangram, однако Pangram тоже хуже справляется с переработанными текстами. При этом системы не во всём сопоставимы: случайное удаление слов, использованное в тесте OpenAI, отличается от редактирования текста с целью изменить его длину.

Авторы исследования описывают компромисс между точностью обнаружения и разнообразием ответов. В textGrain можно постепенно менять степень, с которой водяной знак ограничивает случайный выбор токенов моделью. В проверенных задачах качество помеченных ответов было близким к качеству ответов без водяного знака.

## Почему OpenAI может не стремиться к более строгой проверке

У OpenAI может быть мало причин создавать особенно совершенную систему обнаружения водяных знаков. Многие пользователи, вероятно, применяют ИИ хотя бы для части текстов, даже если такое использование не одобряют.

В опросе пользователей ChatGPT, проведённом в 2023 году, почти 30% респондентов заявили, что стали бы реже пользоваться сервисом, если бы OpenAI ввела водяные знаки, а конкуренты — нет. Опрос уже не новый, но условия использования ChatGPT, по мнению авторов, вряд ли сильно изменились; опасения пользователей могли стать ещё заметнее.

OpenAI могла ввести маркировку лишь там, где этого требует регулирование: в отличие от Anthropic, компания сделала водяной знак обязательным только в Евросоюзе. Впрочем, водяной знак в старых моделях Claude тоже легко обойти.

По оценке Dataist, textGrain помогает обнаруживать водяные знаки в неизменённых текстах, но результаты после правок пока ограничивают его практическую ценность. А обязательность маркировки только в Евросоюзе показывает, что распространение этой технологии зависит не только от её точности, но и от требований к ней.
