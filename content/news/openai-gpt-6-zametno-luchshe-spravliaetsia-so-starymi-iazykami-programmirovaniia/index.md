---
lang: ru
title: 'OpenAI: GPT-6 заметно лучше справляется со старыми языками программирования, такими как COBOL и Fortran'
teaser: 'OpenAI повысила результаты своих новых моделей на задачах с языками программирования, для которых мало обучающего кода, включая COBOL, Fortran и Visual Basic. По данным компании, эти языки поддерживают критически важную инфраструктуру: IBM оценивает, что COBOL используется более чем в 40% систем онлайн-банкинга и в 95% операций с банкоматами. В тесте MultiLangBench GPT-6 Astra набрала в среднем 87,4% на 20 языках — против примерно 38% у GPT-5.6 Terra. В бенчмарке миграции кода GPT-6.1 Sol достигла точности 97,9% при высоком уровне рассуждений.'
published_at: '2026-10-20T20:15:00.048125+00:00'
listed_at: '2026-10-20T20:15:13.402989+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/openai-says-gpt-6-is-much-better-with-legacy-programming-languages-such-as-cobol-and-fortran/
has_cover: true
cover_ref: 6749432206042909897
translation: /news/openais-gpt-6-1-sol-scores-86-6-on-cobol-migration/
related:
- /news/krupnyi-zastroishchik-data-tsentrov-arendoval-plavuchuiu-tiurmu-dlia-rabochikh-p/
- /news/anthropic-usilila-zashchitu-claude-ot-atak-distilliatsii/
- /news/google-prisoedinilas-k-amazon-v-borbe-za-razrabotchikov-ii-prilozhenii-oplot-nvi/
- /news/elevenlabs-vypustila-dve-modeli-preobrazovaniia-rechi-v-rech-dlia-dialogov-s-ii/
- /news/claude-prolozhila-dlia-marsokhoda-pervyi-marshrut-na-marse-splanirovannyi-ii/
- /news/erik-shmidt-kak-soobshchaetsia-vladeet-primerno-vdvoe-menshei-dolei-anthropic-ch/
- /news/ia-tekhnicheskii-direktor-ii-vse-eshche-nuzhdaetsia-v-vashei-ekspertize/
- /news/sem-altman-kak-soobshchaetsia-predlozhil-tri-stsenariia-bezopasnosti-ii-odin-iz/
- /news/hugging-face-torchtpu-zapuskaem-pytorch-na-tpu-nativno/
- /news/project-deal-anthropic-proverila-kak-claude-vedet-sebia-na-vnutrennem-rynke/
- /news/muse-ot-meta-nabrala-10-mln-skachivanii-v-ssha-za-40-dnei-takoi-rubezh-pokorili/
- /news/mistral-ai-vypustila-voxtral-3-polnyi-stek-golosovykh-ii-agentov-kotorye-slushai/
- /news/altk-evolve-kak-obuchennaia-pamiat-vyvodit-model-bez-peredovykh-ii-vozmozhnostei/
- /news/stsenarii-budushchego-nashei-ekonomiki/
- /news/amulia-vishvanat-byvshaia-sotrudnitsa-nvidia-i-nyneshnii-venchurnyi-investor-fiz/
- /news/rasteniia-peredaiut-signaly-s-pomoshchiu-elektrichestva-startap-sozdal-ii-model/
- /news/kak-ii-i-kvantovye-tekhnologii-pomogaiut-proiasnit-glavnye-zagadki-chelovechestv/
- /news/ne-stanet-li-eto-dlia-kriptokrossvordov-momentom-deep-blue/
- /news/ii-agent-vstupil-v-rassylku-vedushchikh-internet-issledovatelei-khaos-s-otvetami/
- /news/eksperty-preduprezhdaiut-liudi-mogut-stat-pustymi-obolochkami-pod-kontrolem-ii/
---

OpenAI разработала два теста, чтобы измерить прогресс моделей.

## Проверка на 20 языках

MultiLangBench предлагает моделям с нуля создать совместимый с SQLite движок базы данных. При максимальном уровне рассуждений GPT-6 Astra в среднем проходит 87,4% тестов на 20 языках. Для GPT-5.6 Terra показатель составляет около 38%.

```figure
src: fig_0.jpg
caption: "Средний процент успешного прохождения тестов MultiLangBench на 20 языках программирования. GPT-6 Astra и GPT-6.1 Sol показывают результат около 87 процентов, тогда как более старые модели, такие как GPT-5.6 Terra, достигают максимум около 38 процентов"
source: "Источник: [the-decoder.com](https://the-decoder.com/openai-says-gpt-6-is-much-better-with-legacy-programming-languages-such-as-cobol-and-fortran/)"
```

GPT-6 Luna набрала 40,3% — немного выше результата GPT-5.6 Terra, равного 37,9%, но при значительно меньшей стоимости.

## Перенос кода с COBOL

В бенчмарке миграции COBOL нужно перевести на C++, Java, Kotlin, Python или Rust. GPT-6.1 Sol показала точность 86,6% при низком уровне рассуждений. Для GPT-5.6 Sol результат составил 5,4%. При повышении уровня рассуждений точность GPT-6.1 Sol вырастает до 97,9%.
