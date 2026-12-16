---
lang: ru
title: Даже гендиректор Pangram считает, что люди слишком доверяют ИИ-детектору
teaser: Глава Pangram Макс Сперо предупредил, что результаты детектора текста, созданного ИИ, нельзя считать безошибочными. По его данным, инструмент ошибается менее чем в 2% случаев, когда проверяет полностью сгенерированный текст, но его точность резко падает на материалах, написанных людьми с помощью ИИ. В собственных тестах Pangram правильно распознал как смешанные лишь 65,17% таких текстов. После того как LessWrong отклонил статью компьютерного учёного Эрика С. Рэймонда из-за срабатывания детектора, Рэймонд заявил, что результаты были почти противоположны действительности.
published_at: '2026-12-06T12:07:42.139596+00:00'
listed_at: '2026-12-06T12:07:55.867027+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/pangrams-own-ceo-says-people-trust-the-ai-detector-more-than-they-should/
recent_note: Совсем недавно [NYT заподозрили в публикации текста ИИ](https://dataist.ai/news/the-new-york-times-sluchaino-opublikovala-statiu-napisannuiu-ii/), хотя автор это отрицал, а детектор показал более 70%. Такие оценки легко принять за доказательство — и зря.
has_cover: true
cover_ref: 12273950335538473488
translation: /news/pangrams-ceo-warns-that-people-trust-ai-detectors-too-much/
related:
- /news/ministr-biznesa-velikobritanii-otverg-prizyvy-priniat-novyi-zakon-ob-ii/
- /news/za-1752-sozdali-falshivyi-mini-internet-na-kotorom-obuchaiut-ii-agentov-luchshe/
- /news/model-openai-mozhet-zakryt-glavu-v-matematike-dlinoi-bolee-veka-esli-zaiavlennoe/
- /news/udar-v-spinu-prodavtsy-zakryvaiut-magaziny-na-etsy-v-razgar-rozhdestvenskogo-sez/
- /news/odnogo-uverennogo-no-nevernogo-otveta-dostatochno-chtoby-sotrudniki-otvernulis-o/
- /news/eto-ii-video-raskalyvaet-obshchestvo/
- /news/advokata-poimali-za-chteniem-otvetov-ii-s-telefona-priamo-v-zale-suda/
- /news/anthropic-i-openai-vystupili-s-sovmestnym-zaiavleniem-o-novykh-dostizheniiakh-v/
- /news/kitaiskie-razrabotchiki-vzialis-za-distilliatsiiu-gemini-4-posle-togo-kak-anthro/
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
---

## Точность зависит от того, как написан текст

В публикации в X Сперо отметил, что многие считают детектор Pangram абсолютно точным. Это неверно даже для основного сценария, на котором компания сосредоточила внимание: поиска полностью написанного человеком текста. Сперо оценивает долю ложных срабатываний в таком случае как один на 10 000. Независимые проверки также показали, что Pangram хорошо распознаёт тексты, целиком написанные людьми.

Для полностью сгенерированных ИИ текстов Сперо указывает долю ошибок ниже 2%, если исходный текст, полученный по промту, принимается за эталон. Более подробные промты и несколько раундов обратной связи могут снизить оценку детектора.

Сложнее всего Pangram распознаёт смешанные тексты — когда человек использует ИИ для формулировок, отдельных пунктов или нескольких раундов правок. В собственных тестах компании детектор верно классифицировал как смешанные 65,17% таких текстов. Почти 28% он отнёс к написанным человеком, а около 7% — к полностью созданным ИИ. Если предложения человека и ИИ чередовались, Pangram правильно определил авторство лишь для 75% отдельных токенов.

```figure
src: fig_0.jpg
caption: "Pangram 4 правильно классифицировал как смешанные лишь 65,17 процента смешанных текстов в собственном тесте «WildChat Edits». Почти 28 процентов текстов он пометил как написанные человеком, а чуть меньше 7 процентов — как полностью сгенерированные ИИ"
source: "Источник: [the-decoder.com](https://the-decoder.com/pangrams-own-ceo-says-people-trust-the-ai-detector-more-than-they-should/)"
```

Сперо также признаёт, что детектор может завышать долю текста, созданную ИИ. При этом он указывает на сложность оценки таких случаев: человеку, по его словам, бывает трудно понять, насколько сильно ИИ повлиял на итоговый текст.

## Ошибки в смешанных текстах

Люди используют Pangram, в частности, чтобы обвинять других в применении ИИ без раскрытия этого факта. Поэтому ошибки особенно значимы: текст с частичной помощью ИИ, вероятно, стал обычным явлением, но детектор всё равно выставляет ему оценку, которая нередко оказывается неверной.

На выходных компьютерный учёный Эрик С. Рэймонд раскритиковал Pangram, после чего Сперо ответил ему. LessWrong отклонил публикацию Рэймонда, когда автоматическая проверка Pangram отметила в ней текст, созданный ИИ. Рэймонд утверждает, что написал статью сам, использовав ИИ только для исследования и в общих чертах следуя найденной информации.

По мнению Рэймонда, если бы Pangram работал так, как заявлено, он отметил бы фрагменты, похожие на разговор с ИИ и чужую публикацию в X, а остальной текст определил бы как написанный человеком. Вместо этого результаты, как он считает, оказались почти обратными — с «почти идеальной отрицательной корреляцией».

Рэймонд назвал Pangram совершенно бесполезным и предупредил, что детектор создаёт впечатление авторитетного инструмента, которым на самом деле не является. Недавно Pangram также оказался в центре другой дискуссии в литературной среде.

По оценке Dataist, главный риск здесь — использование вероятностной оценки как доказательства авторства: сам руководитель Pangram признаёт, что на смешанных текстах детектор ошибается заметно чаще. В описанных случаях это уже повлияло на решение LessWrong об отклонении публикации, хотя автор оспаривает вывод проверки.
