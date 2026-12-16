---
lang: ru
title: 'Google DeepMind выпустила Gemini Titanium: новая модель для киберзащиты находит более 100 уязвимостей нулевого дня за 48 часов'
teaser: Google DeepMind выпустила Gemini Titanium — модель для киберзащиты, доступную пока только проверенным организациям. За 48 часов работы пять исследователей и исследовательских групп нашли с её помощью более 100 ранее неизвестных уязвимостей в важных интернет-системах. В коде Chromium на C++ Titanium выявила в пять раз больше подтверждённых уязвимостей, чем неназванные конкурирующие модели. Google также сообщила о результатах тестов для расследования инцидентов, автоматизированного поиска уязвимостей и защиты других ИИ-систем.
published_at: '2026-12-16T19:09:18.794921+00:00'
listed_at: '2026-12-16T19:09:33.087423+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/google-deepmind-bringt-gemini-titanium-neues-cybersecurity-modell-findet-uber-100-zero-days-in-48-stunden/
recent_note: Кстати, Google уже [поручала агентам эксперименты с Gemini](https://dataist.ai/news/ii-agenty-upravliaiut-chastiu-vychislenii-deepmind-dlia-eksperimentov-s-gemini-n/), но защита теперь выходит на первый план. Возможности ИИ в кибербезопасности лучше держать под строгим контролем.
has_cover: true
cover_ref: 8317636608263099990
translation: /news/google-introduces-gemini-titanium-for-finding-cyber-vulnerabilities/
related:
- /news/ii-mozhet-obednit-obychnykh-liudei-i-dazhe-nyneshnikh-vysokooplachivaemykh-spets/
- /news/cognition-kupila-zellic-eto-uzhe-vtoraia-sdelka-v-sfere-kiberbezopasnosti-menee/
- /news/ii-agenty-pytaiutsia-delat-pokupki-no-mnogie-riteilery-im-meshaiut/
- /news/anthropic-ii-poka-ne-lishaet-amerikantsev-raboty/
- /news/u-aktsii-nvidia-poiavilsia-novyi-risk-klienty-dolshe-platiat-za-pokupki/
- /news/ikh-uvolili-na-volne-buma-ii-no-oni-vse-eshche-delaiut-stavku-na-tekhnologii/
- /news/openai-preduprezhdaet-ii-mozhet-lishit-liudei-samostoiatelnosti-i-prizyvaet-zame/
- /news/mirovye-lidery-preduprezhdaiut-katastrofa-iz-za-ii-mozhet-proizoiti-cherez-mesia/
- /news/ramp-privlekla-3-mlrd-pochti-vdvoe-uvelichiv-otsenku-kompanii-za-polgoda/
- /news/pochemu-nekotorye-radikalnye-pessimisty-nadeiutsia-chto-ii-kak-mozhno-skoree-pri/
- /news/kak-anthropic-razvivaet-standart-model-hardware-standard-vmeste-s-arm/
- /news/issledovateli-s-pomoshchiu-ii-vyiavili-priznaki-oshibok-i-vozmozhno-nauchnogo-mo/
- /news/robot-dlia-ping-ponga-proryv-v-razrabotke-gumanoidov/
- /news/adobe-pozvolit-otkliuchat-generativnyi-ii-v-photoshop-i-lightroom/
- /news/chetyre-shtata-trebuiut-nadzora-za-bezopasnostiu-ii-i-podaiut-v-sud-na-amerikans/
- /news/vibe-koding-prevratil-prilozhenie-v-grelku-dlia-ruk-s-vnushitelnym-preduprezhden/
- /news/dipfeik-i-ii-musor-novye-poniatiia-v-britanskom-zhestovom-iazyke/
- /news/masshtabnaia-ekspansiia-meta-v-data-tsentry-nachalas-s-trudnostei/
- /news/issledovanie-data-tsentry-v-ssha-na-novom-gaze-mogut-vybrasyvat-stolko-zhe-skolk/
- /news/ia-nikogo-ne-predavala-mira-murati-o-sozdanii-konkurenta-openai-i-o-tom-kak-ee-i/
---

## Доступ ограничен, а результаты включают уязвимости Chromium

Все уязвимости, обнаруженные за 48 часов, по данным Google, уже прошли процедуру ответственного раскрытия. При работе с кодовой базой Chromium на C++ модель встроили в CodeMender — автоматизированного ИИ-агента для поиска уязвимостей. Среди находок были 140 ранее неизвестных уязвимостей в разных компонентах.

Команда Google Security Operations проверила Titanium в семи испытаниях на реальных оповещениях клиентов и смоделированных инцидентах. Модель правильно обработала 85,2% реальных оповещений и достигла точности 79,9% в анализе первопричин смоделированных инцидентов. По словам Google, она работала в 2,3 раза быстрее предыдущей модели-лидера.

Google ограничила доступ, поскольку возможности модели могут использоваться и для атак. Titanium предлагают через Fairwind Beacon — новый уровень программы Fairwind с более строгими правилами. Он доступен проверенным операторам критической инфраструктуры, правительствам союзных стран и уполномоченным исследователям безопасности. Прежний базовый уровень Fairwind по-прежнему открыт проверенным компаниям и командам безопасности.

## Семь направлений киберзащиты

Google обучила Titanium по семи направлениям: четыре основаны на существующих подходах, а три появились в модели Gemini впервые.

На SEC-bench Pro Titanium находила логические ошибки с вероятностью 92,2% с первой попытки. В бенчмарке ExploitBench PLUS, который проверяет, может ли модель практически использовать уязвимость, результат составил 63,5%. Кроме того, Titanium выполнила все задания предыдущей версии ExploitBench V8.

В автоматизированных тестах на проникновение по принципу «чёрного ящика» модель не получает предварительных сведений о целевой системе. На WebExploitBench v1.2 и внутреннем бенчмарке Google она превзошла Gemini 4 Neon на 14,6 процентного пункта. По данным Google, Titanium также установила новый рекорд в CWE-Bench v2, где проверяют автоматизированное исправление уязвимостей.

Модель обучали и обратной разработке вредоносных программ и запутанного кода. На SRE-Bench она показала результат 99,2%. В задачах по обеспечению безопасности корпоративных сетей Titanium заняла первое место в публичном рейтинге PostExploitBench, использовав на 40% меньше вызовов инструментов, чем Neon. Этот бенчмарк оценивает, может ли модель самостоятельно перемещаться между несколькими компьютерами в разных сетях. Во внутреннем тесте Google по анализу инцидентов Titanium использовала на 16% меньше вызовов инструментов, чем Neon.

Отдельно Google настраивала модель на самостоятельный поиск уязвимостей в других ИИ-системах, даже если в них уже есть защитные механизмы. В двух внутренних тестах Titanium успешно справилась с косвенными внедрениями промтов в 65,3% случаев, а с кибератаками типа «джейлбрейк» — в 58,4%.

Google также заявляет, что Titanium устойчивее к атакам. В первом тесте Gray Swan на косвенное внедрение промта атакующим не удалось добиться успеха ни разу: результат составил 0,0%. В более новом бенчмарке Indirect Prompt Injection бенчмарк 2.0 атакующим давали 15 попыток, и они добивались успеха в 0,3% случаев. Против Gemini 4 Neon атаки проходили более чем в семь раз чаще — в 2,3% случаев.

```facts cols=2
92,2% | SEC-bench Pro
99,2% | SRE-Bench
85,2% | реальные оповещения
0,3% | успех атак в Indirect Prompt Injection бенчмарк 2.0
```

## Поэтапный запуск и цены

Первая группа выбранных партнёров и операторов инфраструктуры уже получила доступ к Titanium через Fairwind Beacon. Google планирует подключить дополнительные одобренные организации и государственные ведомства через API в Gemini for Business. Цена составит $6 за миллион входных токенов и $30 за миллион выходных.

В ближайшие недели Google собирается предоставить партнёрам Fairwind Beacon доступ к Titanium в CodeMender. В дальнейшем компания намерена предлагать модель организациям за пределами Fairwind Beacon через ИИ-агентов, подобных CodeMender.

По оценке Dataist, заявленные результаты охватывают и поиск уязвимостей, и защиту от атак на ИИ-системы, но пока доступны лишь ограниченному кругу проверенных организаций. Расширение через Gemini for Business и CodeMender должно сделать модель доступнее, хотя Google описывает этот запуск как поэтапный.
