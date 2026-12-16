---
lang: ru
title: Anthropic, предположительно, использовала Claude, чтобы найти возможную уязвимость в шифровании, рассчитанном на защиту от будущих квантовых компьютеров
teaser: 'По словам исследователя криптографии Надима Кобейсси, Anthropic на этой неделе собирается опубликовать результат криптоанализа, который, предположительно, удалось получить с помощью промтов для Claude. Речь идёт о методах шифрования на решётках — ML-KEM, Falcon и ML-DSA, которые должны со временем заменить RSA и защищать данные от атак квантовых компьютеров. Кобейсси считает результат важным, но отмечает, что он не затрагивает RSA и, по его мнению, не угрожает Bitcoin и Ethereum. Исследователь безопасности Cogniton Джек Кейбл добавляет: широко используемые методы шифрования пока защищены от нынешних атакующих, поэтому открытие важно для долгосрочного планирования, а не для безопасности сетей сегодня.'
published_at: '2026-11-30T22:07:50.328533+00:00'
listed_at: '2026-11-30T22:08:05.214773+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/anthropic-reportedly-used-claude-to-find-a-potential-flaw-in-encryption-meant-to-withstand-future-quantum-computers/
recent_note: Недавно появились [слухи о возможном взломе RSA](https://dataist.ai/news/slukhi-o-katastroficheskoi-uiazvimosti-kriptografii-v-vedushchei-ii-laboratorii/), а эксперты [предупредили о возможных открытиях в криптографии](https://dataist.ai/news/ii-kompanii-mogut-skryvat-sensatsionnye-otkrytiia-sposobnye-vyzvat-khaos-vo-vsem/).
has_cover: true
cover_ref: 4372655122642919058
translation: /news/anthropic-prepares-a-result-on-encryption-and-quantum-attacks/
related:
- /news/google-otstupila-ot-spornogo-pravila-obucheniia-ii-na-polzovatelskikh-dannykh/
- /news/openai-predpochla-by-vovse-ne-sozdavat-sverkhintellekt-chem-dopustit-chtoby-on-o/
- /news/rabotaet-li-reklama-v-chatgpt-chto-pokazyvaiut-pervye-dannye/
- /news/deliia-smit-prisoedinilas-k-kampanii-protiv-data-tsentra-v-norfolke-za-ps12-mlrd/
- /news/google-research-predstavila-genfocal-sistemu-kotoraia-pomogaet-tochnee-otsenivat/
- /news/startap-predskazyvaet-obrusheniia-zdanii-i-mostov-po-sputnikovym-snimkam-s-pomos/
- /news/bogachi-rydaiut-ikh-dragotsennoe-pole-dlia-golfa-zastroiat-data-tsentrom-ii/
- /news/amazon-zapuskaet-ofisnye-prilozheniia-na-baze-ii-chtoby-konkurirovat-s-microsoft/
- /news/7-krupnykh-ii-kompanii-s-finansovymi-riskami-skrytymi-v-primechaniiakh-k-otchetn/
- /news/novaia-nakhodka-v-khimii-s-pomoshchiu-ii-otkryvaet-put-k-inoplanetnoi-nauke/
- /news/bernkhem-prizval-mir-deistvovat-soobshcha-chtoby-ii-ne-prichinil-sereznyi-vred/
- /news/chtoby-sniat-obvineniia-s-pisatelia-prishlos-izuchit-rannie-chernoviki-perepisku/
- /news/slukhi-o-katastroficheskoi-uiazvimosti-kriptografii-v-vedushchei-ii-laboratorii/
- /news/zabyty-ili-prosto-skryty-stress-test-metodov-s-pomoshchiu-kotorykh-ii-razuchivae/
- /news/endi-bernkhem-zaiavil-deputatam-ii-pomog-provesti-ataku-na-sistemy-ministerstva/
- /news/apple-dogovorilas-s-novostnymi-izdateliami-chtoby-siri-luchshe-otvechala-s-pomos/
- /news/anthropic-priostanavlivaet-vypusk-peredovykh-modelei-i-perevodit-bolee-100-sotru/
- /news/otsenka-startapa-nuvacore-razrabatyvaiushchego-protsessory-novogo-pokoleniia-dos/
- /news/autofa-k-tselenapravlennomu-sovershenstvovaniiu-ii/
- /news/na-zapade-boiatsia-chto-ii-unichtozhit-mir-v-kitae-smotriat-na-nego-sovsem-inach/
---

## Что известно о результате

30 ноября 2026 года Кобейсси написал в X, что получил копию работы Anthropic. Он назвал результат важным, но уточнил, что он не касается RSA — одного из старейших методов шифрования в интернете. Кобейсси также считает, что находка не представляет угрозы для крупных криптовалют, включая Bitcoin и Ethereum.

Кейбл опубликовал в X название работы. По его словам, в ней рассматриваются решёточные методы шифрования:

```cards
- **ML-KEM** — метод, предназначенный для защиты от атак квантовых компьютеров.
- **Falcon** — решёточный метод шифрования.
- **ML-DSA** — решёточный метод шифрования.
```

Эти методы разрабатывают как возможную замену RSA и средство защиты от квантовых атак. Кейбл подчёркивает, что все широко используемые методы шифрования пока остаются безопасными от атакующих, действующих сегодня. Поэтому результат важен для планирования на будущее, но не меняет оценку безопасности нынешних сетей.

## Что сообщалось до публикации

29 ноября 2026 года появились признаки скорого объявления о криптографии и ИИ-лабораториях. Инженер Anthropic Стив Вайс поделился ссылкой на Группу по рассмотрению криптографических инцидентов (CIRG). В неё входят 21 специалист по криптографии из организаций, включая Stanford, MIT и Johns Hopkins. Группа консультирует по раскрытию информации о взломах, оповещению затронутых сторон и планированию криптографической устойчивости. На сайте CIRG также появилась пометка о предстоящем заявлении, которое на тот момент ещё не опубликовали.

Компьютерный учёный Скотт Ааронсон написал в своём блоге, что располагает конкретными сведениями о скором прорыве ИИ-лабораторий в теоретическом криптоанализе. Он высказывал это предположение на нескольких площадках с осени. По словам Ааронсона, прорыв не поставит под немедленную угрозу ни одну из криптосистем, используемых сейчас.

При этом Ааронсон упомянул слухи о более масштабных открытиях, которые, если бы подтвердились, могли бы быть опасны. Он также сослался на недавнее доказательство того, что VP не равно VNP. Это шаг к решению известной проблемы P vs. NP.

Позже Вайс пояснил в X, что хотел лишь обратить внимание на независимую группу экспертов, не связанную с Anthropic. Он добавил, что его публикацию не следует считать объявлением или намеренно туманным сообщением.

По оценке Dataist, пока речь идёт о результате, который может повлиять на долгосрочную оценку криптографических методов, но не на безопасность сетей сегодня. Детали работы и её последствия предстоит оценивать после публикации; сообщения о более масштабных открытиях остаются слухами.
