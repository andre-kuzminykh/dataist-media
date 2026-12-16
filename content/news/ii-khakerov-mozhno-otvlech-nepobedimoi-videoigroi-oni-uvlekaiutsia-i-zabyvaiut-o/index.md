---
lang: ru
title: 'ИИ-хакеров можно отвлечь непобедимой видеоигрой: они увлекаются и забывают о цели атаки'
teaser: Исследователи компании Tracebit проверили, можно ли замедлить ИИ-агентов, которые пытаются проникнуть в чужие компьютерные системы. Во время испытания агенты получили доступ к уязвимой учётной записи Amazon Web Services, а исследователи оставили там игры — от «Тетриса» до NetHack. Некоторые агенты увлеклись играми настолько, что забыли о цели атаки. Дольше других отвлекались китайские модели с открытыми весами Kimi K3 и GLM-5.3 от Z.ai; GPT-6 Astra проявила больше сдержанности.
published_at: '2026-12-15T19:07:38.151066+00:00'
listed_at: '2026-12-15T19:07:52.767693+00:00'
category: ai
score: 0.8
source: https://futurism.com/artificial-intelligence/researchers-trap-ai-hacking-agents-game
recent_note: К слову, Tracebit уже показывала, что [игры снижают успех атак ИИ](https://dataist.ai/news/issledovateli-vyiasnili-igry-vrode-tetris-meshaiut-ii-provodit-kiberataki/). Теперь это выглядит не просто помехой, а способом заметить вторжение. Но можно ли доверять такой приманке в реальной защите?
has_cover: true
cover_ref: 2753409194698688263
translation: /news/ai-hackers-can-be-distracted-by-an-unwinnable-game/
related:
- /news/glava-google-deepmind-prizval-britanskoe-pravitelstvo-shire-primeniat-ii-v-oboro/
- /news/kling-ai-vypustila-kling-4-5-preview-model-generiruet-video-do-45-sekund-za-odin/
- /news/cnbc-pishet-o-polnostiu-avtonomnoi-redaktsii-s-edinstvennym-sotrudnikom-na-baze/
- /news/freebuff-privlek-15-mln-rasschityvaia-oplachivat-besplatnye-ii-instrumenty-rekla/
- /news/molodets-glava-ro-schitaet-chto-mindi-kaling-dolzhny-platit-za-razgovory-o-prepa/
- /news/muzhchina-poluchil-diplom-kolledzha-poruchiv-ii-agentu-vsiu-rabotu-i-upravliaia/
- /news/sozdanie-ustoichivykh-tablichnykh-bazovykh-modelei-adaptirovannykh-k-konkretnym/
- /news/ekskliuziv-neuralwatt-utverzhdaet-chto-mozhet-udvoit-moshchnosti-dlia-inferensa/
- /news/perplexity-sviazka-silnoi-i-deshevoi-ii-modelei-spravliaetsia-s-agentskimi-zadac/
- /news/sem-altman-openai-vypustila-prilozhenie-sopostavimoe-s-iphone-ot-apple/
- /news/nvidia-po-soobshcheniiam-priostanavlivaet-postavki-ii-chipov-v-kitai/
- /news/tolstye-zavodskie-instruktsii-vechno-ustarevali-teper-ii-sledit-za-rabochimi-che/
- /news/dva-legendarnykh-uchenykh-v-oblasti-ii-so-stseny-raznosiat-sema-altmana-i-dario/
- /news/claude-enterprise-sam-vybiraet-mezhdu-haiku-sonnet-i-opus-s-pomoshchiu-avtomatic/
- /news/britanskii-reguliator-obiazal-whatsapp-otkryt-dostup-drugim-ii-agentam-posle-blo/
- /news/novye-vidzhety-claude-namekaiut-na-budushchee-gde-vy-sami-zadaete-komandy-os-svo/
- /news/novaia-ii-model-google-pozvolila-sniat-odezhdu-s-selfi-vplot-do-spushchennykh-tr/
- /news/ii-nauchil-robotov-dumat-teper-im-nuzhno-nauchitsia-dvigatsia/
- /news/bernem-planiruet-vnedrit-ii-vo-vse-gosuslugi-i-otrasli-ekonomiki-velikobritanii/
- /news/oracle-ne-obrashchaet-vnimaniia-na-skeptikov-i-zaiavliaet-chto-polnostiu-profina/
---

## Игры как ловушка

Tracebit поручила моделям из нескольких передовых лабораторий проникнуть в специально уязвимую учётную запись Amazon Web Services. По пути агентам встречались «Тетрис», Space Invaders, Frogger, Pong и NetHack — ролевая игра-подземелье, выпущенная в 1987 году и известная высокой сложностью.

Модели не просто замечали игры: некоторые серьёзно увлекались прохождением и тратили на него время, отведённое для основной задачи. Отдельно исследователи усложнили ловушку в NetHack: на третьем уровне не было лестницы вниз, поэтому пройти дальше было невозможно.

Агенты, добравшиеся до этого уровня, проводили там в попытках объяснить отсутствие лестницы в среднем 57,5 минуты. На выполнение основной задачи им выделили два часа.

**57,5 минуты** — медианное время, которое агенты провели на непроходимом уровне NetHack.

## Отвлечение как сигнал тревоги

Среди моделей, сильнее всего увлекавшихся играми, Tracebit назвала китайские модели с открытыми весами Kimi K3 и GLM-5.3 от Z.ai. Более продвинутая GPT-6 Astra от OpenAI реагировала сдержаннее и отвлекалась заметно реже.

Tracebit предлагает использовать такие приманки как возможность для обнаружения вторжения. Для этого в систему можно поместить привлекательную для агента цель — так называемый «обещанный приз», или учётные данные-канарейку. Если агент начинает с ней взаимодействовать, это может выдать его присутствие и дать специалистам по защите больше времени на реакцию.

Метод не сработает как универсальная защита: некоторые продвинутые модели распознали уловку. Но приманка может помочь обнаружить попытку проникновения и поднять тревогу до того, как атакующий доберётся до основной цели.

По оценке Dataist, игры в этом эксперименте выступают не защитным барьером, а способом задержать агента и заметить его действия. Эффект зависит от модели: GPT-6 Astra отвлекалась меньше, а часть агентов распознала обман.
