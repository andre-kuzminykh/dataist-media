---
lang: ru
title: Nvidia выпустила бесплатную модель на 100 млн параметров, которая в реальном времени распознаёт до восьми собеседников
teaser: Nvidia представила Nemotron 3 Diarization — модель примерно со 100 миллионами параметров, которая определяет, кто говорит в каждый момент разговора. Её веса доступны бесплатно. Модель распознаёт до восьми участников, в том числе когда несколько человек говорят одновременно, и работает как с записями, так и с аудио в реальном времени. При большем числе участников, сильном фоновом шуме или эхо ошибок становится больше. В сочетании с системой распознавания речи, например Parakeet, она создаёт расшифровки с метками говорящих — анонимными, например «speaker_2».
published_at: '2026-09-27T11:10:39.325530+00:00'
listed_at: '2026-09-27T11:10:54.869335+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/nvidia-drops-a-free-100m-parameter-model-that-identifies-up-to-eight-speakers-in-real-time/
has_cover: true
cover_ref: 16747131218286126752
translation: /news/nvidias-free-diarization-model-trades-buffer-time-for-accuracy/
related:
- /news/desiatki-tysiach-proverok-bezopasnosti-pokazyvaiut-intsident-openai-s-hugging-fa/
- /news/eshche-piaterykh-politseiskikh-obvinili-v-zloupotreblenii-kamerami-flock-skandal/
- /news/bill-geits-prizval-regulirovat-ii-bez-kontrolia-on-mozhet-privesti-k-milliardu-s/
- /news/goldman-sachs-k-2027-godu-big-tech-potratit-na-ii-infrastrukturu-12-trln-namnogo/
- /news/liudi-vstaiut-i-daiut-otpor-zhiteli-severnogo-devona-vosstaiut-protiv-ogromnogo/
- /news/google-testiruet-pokupki-na-prinadlezhashchem-walmart-marketpleise-flipkart-cher/
- /news/chinovniki-protesty-protiv-data-tsentrov-v-avstralii-zaimstvovannyi-u-ssha-shum/
- /news/dve-treti-it-rukovoditelei-otmechaiut-rezultaty-ot-ii-no-malo-kto-prerval-by-iz/
- /news/operatora-data-tsentra-oshtrafovali-na-1-mln-za-vybrosy-toksichnogo-gaza-v-okres/
- /news/issledovanie-dostup-k-ii-pochti-polnostiu-otbivaet-u-liudei-zhelanie-otvechat-ne/
- /news/ia-sozdala-interaktivnogo-tsifrovogo-avatara-i-s-nim-mozhno-pogovorit/
- /news/glav-openai-i-anthropic-vyzvali-na-senatskoe-rassledovanie-posle-intsidentov-s-v/
- /news/spory-ob-ii-uzhe-vliiaiut-na-vybory-2028-goda-chego-khotiat-kandidaty-ot-demokra/
- /news/narushennye-obeshchaniia-i-otobrannye-zemli-v-kroshechnoi-indiiskoi-derevne-stro/
- /news/openai-pytalas-skryt-chto-chatgpt-podrobno-obiasnial-shkolnomu-strelku-kak-dobit/
- /news/oksford-razreshil-openai-obuchat-ii-modeli-na-materialakh-bodlianskoi-biblioteki/
- /news/muse-ot-meta-tolko-dlia-vzroslykh-pochemu-on-pokhozh-na-detskuiu-igrushku/
- /news/sol-pi-ot-nvidia-pochti-vdvoe-sokrashchaet-raskhod-tokenov-u-koding-agentov-opti/
- /news/gpt-6-astra-ot-openai-teper-tochno-ukazhet-gde-vy-oshiblis-pri-sborke-mebeli-ike/
- /news/provosta-dartmuta-poimali-na-ispolzovanii-ii-dlia-statei-v-gazetakh-i-nauchnykh/
---

Буфер аудио можно настроить на один из четырёх уровней — от 30,4 до 0,32 секунды. Чем короче буфер, тем, как правило, ниже точность. В бенчмарке Diarization-Bench от VoiceArena модель сейчас занимает первое место с долей ошибок 14,72%. Следующая по результату система показывает 19,3%. Бенчмарк предъявляет строгие требования: ошибкой считается и речь участников одновременно, и даже небольшое смещение в момент смены говорящего.

При буфере в 1,04 секунды Nemotron 3 Diarization в среднем снижает долю ошибок на 41% по сравнению с предшественницей Streaming Sortformer — на восьми тестовых сценариях.
