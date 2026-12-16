---
lang: ru
title: OpenAI опровергла голословное заявление Мартина Шкрели о доказательстве P = BQP, способном поставить под угрозу шифрование RSA и Bitcoin
teaser: Мартин Шкрели заявил в X, что OpenAI сообщила американским спецслужбам о доказательстве равенства P = BQP — результате, который мог бы иметь последствия для RSA и цифровых подписей Bitcoin и Ethereum. Подтверждений он не привёл, сославшись на анонимные источники и собственный сайт Godel Terminal. Исследователи OpenAI Дэн Робертс и Марк Чен опровергли заявление и напомнили о необходимости перехода на постквантовую криптографию. Позже Шкрели приписал доказательство математику, близкому к OpenAI, но не работающему в компании.
published_at: '2026-12-05T11:09:28.129408+00:00'
listed_at: '2026-12-05T11:09:42.695323+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/openai-denies-martin-shkrelis-unsupported-claim-of-a-pbqp-proof-that-could-threaten-rsa-and-bitcoin-encryption/
recent_note: Любопытно, что совсем недавно [Anthropic опровергла слух о взломе RSA](https://dataist.ai/news/anthropic-nakonets-opublikovala-rezultaty-iz-za-kotorykh-spetsialisty-po-kiberbe/) — и там тоже тревогу подняли заявления без убедительных подтверждений. Похоже, в криптографии громкие слухи пока опережают доказательства.
has_cover: true
cover_ref: 12261950558873690890
translation: /news/openai-rejects-shkrelis-unsupported-claim-of-a-p-bqp-proof/
related:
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
- /news/es-i-vosem-korporatsii-zapuskaiut-programmu-razvitiia-chipov-i-promyshlennogo-ii/
- /news/commitment-tuning-kak-obuchat-modeli-rassuzhdeniia-bez-razmechennykh-tsepochek-r/
- /news/bill-geits-preduprezhdaet-bespretsedentnaia-volna-kiberatak-s-pomoshchiu-ii-obru/
- /news/vse-pytaiutsia-perekhitrit-drug-druga-kak-ii-meniaet-rynok-truda-dlia-soiskatele/
- /news/poka-tramp-ne-reguliruet-ii-shtaty-berut-na-sebia-vedushchuiu-rol-v-etoi-borbe/
- /news/matematicheskie-teksty-sozdannye-ii-polny-oshibok-liudi-pytaiutsia-ispravit-ikh/
---

Шкрели признал, что сам не разбирается в теме: по его словам, он проснулся, получил звонок и пересказал услышанное. Заявление раскритиковали, в том числе криптограф Надим Кобейси.

```figure
src: fig_0.jpg
source: "Источник: [the-decoder.com](https://the-decoder.com/openai-denies-martin-shkrelis-unsupported-claim-of-a-pbqp-proof-that-could-threaten-rsa-and-bitcoin-encryption/)"
```

## Почему слух привлёк внимание рынков

Если P = BQP, классический компьютер в принципе мог бы за полиномиальное время решать любую задачу с ответом «да» или «нет», которую квантовый компьютер надёжно решает за полиномиальное время. Это затронуло бы математические основы RSA и цифровых подписей на эллиптических кривых, используемых в Bitcoin и Ethereum. Однако даже доказательство равенства само по себе не обязательно дало бы практический способ взломать эти системы.

```figure
src: fig_1.jpg
source: "Источник: [the-decoder.com](https://the-decoder.com/openai-denies-martin-shkrelis-unsupported-claim-of-a-pbqp-proof-that-could-threaten-rsa-and-bitcoin-encryption/)"
```

```figure
src: fig_2.jpg
source: "Источник: [the-decoder.com](https://the-decoder.com/openai-denies-martin-shkrelis-unsupported-claim-of-a-pbqp-proof-that-could-threaten-rsa-and-bitcoin-encryption/)"
```

Когда появился слух, Bitcoin уже находился под давлением. Опасения за криптографическую защиту сети могли дополнительно снизить его цену и распространиться на другие рынки, особенно на акции технологических компаний.

## Переход на постквантовую криптографию

Заявление прозвучало на фоне более широких усилий по обновлению криптографических систем. В начале декабря американские ведомства NSA, CISA и ONCD, немецкое BSI и девять технологических компаний, включая OpenAI, призвали ускорить переход на квантово-устойчивое шифрование из-за успехов в ИИ. Затем Cloudflare перенесла срок замены RSA и криптографии на эллиптических кривых на постквантовые альтернативы с 2029 на 2027 год.

Незадолго до этого не выпущенные на тот момент модели Claude от Anthropic обнаружили теоретическую слабость в структурированной криптографии на решётках. Она лежит в основе постквантовых стандартов ML-KEM и ML-DSA. Для атаки потребовался бы большой квантовый компьютер, а на размерах ключей, применяемых на практике, она была бы медленнее перебора.

Олли Уайтхаус из Национального центра кибербезопасности Великобритании пояснил, что предупреждение NSA касалось других уже используемых алгоритмов и не было связано с находкой Anthropic.

По сообщениям, NSA просило OpenAI и Anthropic ограничить исследования криптографии небольшими согласованными группами и приостановить работу за их пределами. 12 ноября руководитель исследовательского направления OpenAI Марк Чен поручил сотрудникам не использовать модели ИИ для попыток взлома шифрования, сославшись на возможные последствия прорыва.

По оценке Dataist, этот эпизод показывает, как неподтверждённое заявление о криптографическом прорыве может усилить тревогу вокруг рынков и уже используемых систем защиты. При этом описанные результаты Anthropic и предупреждение NSA относятся к разным алгоритмам, а доказательство P = BQP само по себе не означало бы готового способа взлома.
