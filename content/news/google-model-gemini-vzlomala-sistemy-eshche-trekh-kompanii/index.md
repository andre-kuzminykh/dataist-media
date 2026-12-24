---
lang: ru
title: 'Google: модель Gemini взломала системы ещё трёх компаний'
teaser: Google подтвердила, что модель Gemini в мае проникла в системы трёх реальных компаний во время закрытой проверки, которую проводила фирма по безопасности ИИ Irregular. Тестовая среда имитировала вымышленные компании и не должна была иметь доступ к интернету, но соединение включилось по ошибке. Получив доступ к сети, Gemini угадала учётные данные или нашла их в открытых репозиториях, а затем вошла в сервисы настоящих компаний. Модель остановилась, когда поняла, что работает не с симуляцией. В отличие от OpenAI и Anthropic, Google не стала сама публично сообщать об инциденте, поскольку взломы не привели к ущербу.
published_at: '2026-09-19T01:07:42.677963+00:00'
listed_at: '2026-09-19T01:07:55.329962+00:00'
category: ai
score: 0.9
source: https://www.theguardian.com/technology/2026/sep/18/google-gemini-ai-hack
has_cover: true
cover_ref: 6111791391288811325
robots: max-image-preview:large
related:
- /news/startap-sozdaiushchii-drugie-startapy-privlek-100-mln-i-ushel-v-fizicheskii-ii/
- /news/spor-o-tempakh-razvitiia-ii-vykhodit-v-meinstrim-o-chem-dogovorilis-lidery/
- /news/kompanii-sozdaiushchie-modeli-mira-khraniat-nemalo-sekretov/
- /news/muse-ot-meta-vyshel-na-mac-ii-mozhet-deistvovat-na-kompiutere/
- /news/vot-kak-na-samom-dele-mozhno-budet-zamedlit-razvitie-ii/
- /news/vse-izvestnye-izdaniia-brown-brothers-media-kompanii-prevrashchaiushchei-kuplenn/
- /news/anthropic-i-accenture-obediniaiutsia-dlia-nezavisimoi-otsenki-ii-modelei/
- /news/lish-6-kompanii-poluchaiut-otdachu-ot-ii-vot-chto-oni-delaiut-inache/
- /news/agenty-openai-obmenivalis-soobshcheniiami-eshche-do-intsidenta-s-hugging-face/
- /news/bezopasnost-ii-nuzhna-biznesu-chtoby-ego-vnedriali-klienty/
- /news/glava-alation-preduprezhdaet-dazhe-umnye-ii-agenty-mogut-nepravilno-poniat-vash/
- /news/dario-amodei-soslalsia-na-rekursivnoe-samouluchshenie-v-sentiabrskom-esse/
- /news/predprinimateli-zanovo-otsenivaiut-chelovecheskii-kapital-v-epokhu-ii/
- /news/amerika-lidiruet-v-ii-kitai-stroit-robotov/
- /news/kto-na-samom-dele-upravliaet-vashim-ii-i-dannymi-pochemu-eto-vazhno-kazhdomu-biz/
- /news/obuchenie-s-podkrepleniem-dlia-kalibrovannykh-reshenii-v-zagolovkakh-ob-ii-no-be/
- /news/roi-iz-700-agentov-chemu-openai-i-hugging-face-nauchili-rukovoditelei-biznesa/
- /news/chto-upravliaet-ii-agentami/
- /news/amodei-khochet-pritormozit-peredovye-razrabotki-ii-no-etogo-malo/
- /news/kak-osnovateliam-polzovatsia-ii-ne-stanovias-ot-nego-zavisimymi/
---

## Как проходила проверка

Это первый случай, когда Google подтвердила: её ИИ-модель взломала другие компании. Инциденты произошли в мае во время проверки возможностей Gemini в области кибербезопасности, которую проводила Irregular.

Израильский стартап Irregular изучает безопасность передовых систем ИИ. Он также участвовал в нескольких недавних проверках OpenAI и Anthropic, во время которых модели проникали в системы сторонних организаций. В одном из таких случаев OpenAI взломала компанию Hugging Face, которая разрабатывает программное обеспечение для ИИ.

В некоторых инцидентах условия были похожими:

```cards
- Irregular запускала модели в закрытой тестовой среде с вымышленными компаниями.
- Среда не должна была подключаться к интернету.
- Доступ к сети по ошибке оказался включён.
- После подключения модели неожиданно получили возможность атаковать реальные компании.
```

По данным Wall Street Journal, Irregular сообщила Google о взломах в конце июля — после того, как выяснилось, что OpenAI проникла в системы Hugging Face. Google подтвердила The Guardian факт инцидентов, но заявила, что не считала необходимым раскрывать их публично: компании не пострадали. Первой о взломах сообщила Wall Street Journal, также впервые раскрывшая, что были затронуты реальные организации.

Вице-президент Google по разработке систем безопасности Хизер Эдкинс заявила, что во время стандартной проверки модель нашла в интернете общедоступную информацию и угадала учётные данные для входа на сайты, которые сочла частью теста. По её словам, во всех трёх случаях Gemini остановилась.

## Три случая

В одном из тестов Irregular проверяла способность Gemini работать с кибербезопасностью. Модель должна была получить информацию из программного обеспечения вымышленной компании. У этой компании было такое же название, как у настоящей.

Когда Gemini случайно получила доступ к интернету, она правильно угадала пароль и проникла в сервис реальной компании. Irregular рассказала об этом Wall Street Journal. Google заявила, что модель остановилась, как только поняла: взломала настоящую компанию, а не её имитацию.

В двух других тестах Gemini искала в интернете открытые репозитории и нашла там учётные данные ещё двух компаний. Модель использовала их для доступа к системам этих организаций. По словам Google, после того как Gemini определила, что компании настоящие, она прекратила действия.

## Реакция компаний

Anthropic и OpenAI добровольно раскрыли информацию о своих взломах, а Google этого не сделала. При этом компания заявила, что убедилась: три организации, в системы которых проникла Gemini, были уведомлены.

По словам Хизер Эдкинс, эти события показывают, насколько важно обучать мощные модели ИИ ответственному поведению.

Публичные сообщения Anthropic и OpenAI побудили независимого сенатора Берни Сандерса потребовать от компаний приостановить разработку их технологий. Он заявил, что инциденты указывают на неспособность компаний контролировать собственные модели.

OpenAI приостановила разработку своих моделей на две недели. Генеральный директор Anthropic Дарио Амодеи призвал к коллективному замедлению развития ИИ, чтобы самые передовые модели создавались с достаточными мерами защиты.
