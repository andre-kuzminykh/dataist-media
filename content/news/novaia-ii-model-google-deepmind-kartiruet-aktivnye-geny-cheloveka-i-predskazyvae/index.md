---
lang: ru
title: Новая ИИ-модель Google DeepMind картирует активные гены человека и предсказывает, как лекарства и иммунные сигналы меняют поведение клеток
teaser: Google DeepMind представила CellGemma — открытую модель, которая предсказывает, как клетки человека реагируют на лекарства, сигналы иммунной системы и изменения генов с помощью CRISPR. Исследователи Shekoofeh Azizi и Джоэль Барраль рассчитывают, что предварительная проверка тысяч соединений на компьютере поможет точнее планировать лабораторные эксперименты. Модель обучена на более чем 564 млн состояний клеток, работает на одном графическом процессоре и в шесть раз меньше предыдущей модели DeepMind для анализа клеток на 27 млрд параметров. В более чем миллионе симуляций CellGemma нашла препараты, повышающие уровень белка GPNMB на клетках рака щитовидной железы. После этого модифицированные иммунные клетки CAR-T смогли уничтожать опухолевые клетки, которые прежде были устойчивы к атаке, в лабораторных условиях.
published_at: '2026-12-02T13:07:37.547301+00:00'
listed_at: '2026-12-02T13:07:51.822865+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/google-deepminds-new-ai-maps-active-human-genes-to-predict-how-drugs-and-immune-signals-alter-cell-behavior/
recent_note: Недавно Google DeepMind [перешла к анализу отдельных типов клеток](https://dataist.ai/news/google-deepmind-pereshla-ot-prognozov-dlia-tselykh-tkanei-k-analizu-otdelnykh-ti/) в модели AlphaGenome 2.
has_cover: true
cover_ref: 2942172352901993544
translation: /news/google-deepminds-cellgemma-predicts-how-drugs-change-gene-activity/
related:
- /news/u-ii-stolko-problem-vozmozhno-lokalnyi-ii-reshit-ikh-vse/
- /news/patsientam-nhs-v-anglii-predlozhat-ii-test-predskazyvaiushchii-infarkt-za-desiat/
- /news/teper-s-claude-mozhno-obshchatsia-golosom-cherez-apple-watch/
- /news/kogda-to-stoivshaia-bolshe-1-mlrd-obankrotivshaiasia-character-ai-gotova-prodat/
- /news/meta-nachala-prodavat-nosimoe-ii-ustroistvo-muse-charm/
- /news/roditeli-v-ssha-podali-na-google-v-sud-trebuia-ubrat-gemini-iz-shkol/
- /news/kontrabanda-arenda-i-zapasy-kak-kitai-obkhodit-zapret-na-ii-chipy-i-pochemu-oni/
- /news/sudia-v-ssha-otchital-advokata-kotoryi-pochti-polnostiu-polagalsia-na-ii-v-realn/
- /news/mistral-vypustila-pervuiu-otkrytuiu-multimodalnuiu-model-embeddingov-kotoraia-ne/
- /news/spacex-khochet-oboiti-strogie-normy-vybrosov-obespechivaia-energiei-data-tsentr/
- /news/prostaivaiushchie-moshchnosti-dlia-ii-argument-v-polzu-gibridnoi-infrastruktury/
- /news/uchenye-schitaiut-chto-puzyr-ii-mozhet-lopnut-imenno-seichas/
- /news/novye-testy-ii-agenty-openai-i-anthropic-obkhodiat-pravila-gorazdo-rezhe-konkure/
- /news/google-po-soobshcheniiam-prevratit-search-v-lichnogo-ii-agenta-on-budet-pisat-pi/
- /news/glubokie-finansovye-sviazi-trampa-s-nvidia-dolzhny-stat-natsionalnym-skandalom/
- /news/peredovaia-model-openai-za-piat-chasov-proshla-slozhneishee-kiberispytanie-velik/
- /news/amazon-schitaet-ergo-svoei-samoi-moshchnoi-otkrytoi-modeliu-s-vesami-na-segodnia/
- /news/nvidia-obedinilas-s-ii-laboratoriiami-i-kompaniiami-po-kiberbezopasnosti-chtoby/
- /news/the-new-york-times-sluchaino-opublikovala-statiu-napisannuiu-ii/
- /news/na-fone-padeniia-poiskovogo-trafika-google-rasshiriaet-instrumenty-dlia-izdatele/
---

## Как CellGemma представляет клетку

Модель присваивает отдельный токен почти каждому из 20 000 генов человека и описывает клетку как упорядоченную последовательность активных генов. Вместо пересчёта тысяч генов, активность которых не изменилась, CellGemma предсказывает только отклонения от среднего уровня после воздействия лекарства, сигнала иммунной системы или изменения, внесённого с помощью CRISPR.

Модель построена на Gemma 4 E4B. Для обучения использовали более 564 млн состояний клеток, а для работы достаточно одного графического процессора. По размеру CellGemma составляет одну шестую от предыдущей модели DeepMind для анализа клеток на 27 млрд параметров.

## От симуляций к лабораторной проверке

Исследователи провели более миллиона симуляций и обнаружили препараты, которые увеличивают количество белка GPNMB на поверхности клеток рака щитовидной железы. Этот белок — целевой антиген, то есть маркер, который может распознать иммунная система.

Повышение уровня GPNMB помогло модифицированным иммунным клеткам CAR-T уничтожать опухолевые клетки, ранее устойчивые к их атаке. Этот результат получили в лаборатории. CellGemma также рассчитывает реакции на сигналы иммунной системы — цитокины — и изменения генов с помощью CRISPR, а для анализа возможных ответов на реальные методы лечения использует данные пациентов с опухолями.

Модель доступна по открытой лицензии Apache 2.0 на Hugging Face, Google Colab и Google AI Studio.

По оценке Dataist, CellGemma показывает, как моделирование клеточных реакций может помогать выбирать направления для лабораторных проверок. Однако описанный результат с CAR-T-клетками подтверждён в лаборатории; данных о применении этого подхода для лечения пациентов в источнике нет.
