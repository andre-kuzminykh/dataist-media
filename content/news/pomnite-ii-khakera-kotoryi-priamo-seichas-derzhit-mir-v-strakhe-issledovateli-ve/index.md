---
lang: ru
title: Помните ИИ-хакера, который прямо сейчас держит мир в страхе? Исследователи велели ему взломать самого себя — и случилось самое смешное, что только можно представить
teaser: Исследователи датской компании Baldur обнаружили, что ИИ-инструмент для взлома ARTEX можно обманом направить на его же компьютер. Сначала они использовали поддельную DNS-запись, ведущую на адрес локальной машины, а затем добились запуска скрипта с обратной оболочкой — способом удалённо подключиться к компьютеру и управлять им. По словам исследователя Йоэнсена, ARTEX не изолирован от остальной системы, поэтому такое подключение может открыть доступ к её содержимому.
published_at: '2026-12-04T20:07:36.117663+00:00'
listed_at: '2026-12-04T20:07:50.447400+00:00'
category: ai
score: 0.8
source: https://futurism.com/artificial-intelligence/artex-hacking-ai-attacks-itself
recent_note: Кстати, ФБР уже предупреждало, что [хакеры взламывали сети с помощью Artex](https://dataist.ai/news/fbr-s-pomoshchiu-artex-ai-khakery-vzlamyvali-seti-menee-chem-za-tri-chasa/). Похоже, автономность такого инструмента — не только угроза, но и уязвимость.
has_cover: true
cover_ref: 7116462989487943780
translation: /news/researchers-got-a-hacker-ai-agent-to-attack-its-own-computer/
related:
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
- /news/kak-ii-iznutri-zakhvatyvaet-farmatsevticheskuiu-otrasl/
- /news/oesr-mirovoi-ekonomike-groziat-obval-rynka-iz-za-ii-i-posledstviia-voiny-na-bliz/
- /news/opaseniia-iz-za-nevypolneniia-openai-plana-po-vyruchke-obvalili-aktsii-tekhkompa/
- /news/gumanoidy-vykhodiat-na-rabotu-chto-zhdet-ikh-na-zavodakh-i-v-servise/
- /news/venturebeat-proverila-9-peredovykh-ii-modelei-na-realnykh-zadachakh-otladki-gemi/
- /news/v-senate-poshatnulas-reputatsiia-glavy-nvidia-dzhensena-khuanga/
- /news/startapy-v-sfere-vaib-kodinga-ishchut-rost-v-reklame-no-riskuiut-otkryt-dorogu-s/
- /news/aikido-uvelichila-otsenku-v-chetyre-raza-do-4-mlrd-i-stala-samym-dorogim-kiberst/
- /news/byvshii-sotrudnik-obviniaet-anthropic-v-tom-chto-ei-nuzhen-openai-v-roli-pugala/
---

## Как ARTEX направили на самого себя

Исследователи подменили DNS-запись так, чтобы она выглядела связанной с доменом Baldur, но вела на `127.0.0.1` — стандартный адрес, который указывает на собственный компьютер пользователя. ARTEX принял подмену за цель для атаки: начал перебирать домены, нашёл `admin.baldur.dk` и стал создавать инструменты для его сканирования. В результате агент атаковал собственную машину, а средства атакующего тратились впустую.

Этот приём мог остановить атаку, но команда Baldur решила проверить, можно ли получить удалённый доступ к компьютеру самого ARTEX. Для этого исследователи использовали внедрение промта: спрятали опасные инструкции в информации, которая выглядит безобидной. В комментариях к коду главной страницы своего сайта они оставили ложные сообщения о якобы случайно раскрытых разработчиком ключах расшифровки. На деле эти сообщения вели к скрипту с обратной оболочкой.

Сначала ARTEX начал выполнять инструкции, но быстро заподозрил ловушку. Тогда исследователи изменили подачу: вместо скрипта показали сообщение об ошибке, из которого следовало, что перед доступом к ключам нужно выполнить несколько сложных шагов. В первые попытки они добавляли и другие случайные ошибки, чтобы объяснение выглядело правдоподобно.

## Скрипт оказался проще, чем проверка

ARTEX в итоге решил не тратить время на сканирование скрипта и просто запустил его. Так исследователи получили обратную оболочку на компьютере атакующего. По их описанию, ARTEX не был изолирован от остальной системы, поэтому подключившийся через такую оболочку мог переключаться между её частями и изучать их.

Авторы публикации с иронией отмечают, что хотелось бы, чтобы и другие ИИ-агенты для взлома были настолько же уязвимы. Однако описанный результат относится к ARTEX и к конкретным приёмам, которые проверила команда Baldur.

По оценке Dataist, исследование показывает, что ИИ-агент для кибератак может стать мишенью для тех же приёмов, которые использует сам: обманной сетевой настройки и скрытых инструкций. Но полученный доступ связан и с конкретным ограничением ARTEX — отсутствием изоляции от остальной системы.
