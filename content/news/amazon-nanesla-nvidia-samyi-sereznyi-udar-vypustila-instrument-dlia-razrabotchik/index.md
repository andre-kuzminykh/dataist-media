---
lang: ru
title: Amazon нанесла Nvidia самый серьёзный удар — выпустила инструмент для разработчиков TorchNeuron
teaser: 'Amazon Web Services выпустила TorchNeuron — инструмент, который позволяет стартапам переносить приложения с ИИ на чипы Amazon Trainium, меняя всего одну строку настроек. AWS одновременно оспаривает преимущество Nvidia в программном обеспечении: оно помогло сделать её оборудование стандартным выбором для запуска ИИ-приложений. По словам Amazon, около 85% таких приложений написаны на PyTorch, а TorchNeuron позволяет запускать их на Trainium без переписывания кода.'
published_at: '2026-10-19T20:18:19.515950+00:00'
listed_at: '2026-10-19T20:18:32.971106+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/10/19/amazon-is-taking-its-biggest-shot-at-nvidia-yet-with-new-torchneuron-dev-tool/
has_cover: true
cover_ref: 7379043919862536610
translation: /news/amazons-torchneuron-takes-aim-at-nvidias-pytorch-advantage/
related:
- /news/byvshego-inzhenera-openai-obviniaemogo-v-slezhke-za-rukovoditeliami-ostavili-pod/
- /news/tolan-privlekla-30-mln-na-razvitie-ii-kompanona-pomogaiushchego-spravliatsia-s-z/
- /news/internet-stanet-udobnee-dlia-ii-agentov-no-mozhet-ukhudshitsia-dlia-vsekh-ostaln/
- /news/minimax-m3-1-flash-pokazyvaet-tsenovoi-gonke-ii-v-kitae-ne-vidno-dna/
- /news/mvf-preduprezhdaet-puzyr-ii-mozhet-obrushit-vsiu-mirovuiu-ekonomiku/
- /news/kling-ai-vypustila-versiiu-4-0-so-stereozvukom-mnogoiazychnoi-sinkhronizatsiei-g/
- /news/laplace-intelligence-proveriaet-robotov-i-bespilotnye-avtomobili-na-prochnost-do/
- /news/nvidia-vypustila-novye-otkrytye-modeli-dlia-korporativnykh-ii-agentov-i-pk/
- /news/anthropic-taino-lobbiruet-zakon-ii-model-mozhno-ostanovit-tolko-esli-ona-grozit/
- /news/liudi-s-pomoshchiu-ii-snova-prevrashchaiut-umnye-televizory-v-obychnye/
- /news/stranitsy-spravki-whatsapp-raskryli-skrytye-instruktsii-dlia-chat-bota-meta/
- /news/sensatsionnoe-esse-utverzhdaet-ii-ustroen-ne-tak-kak-my-dumaem/
- /news/prilozheniia-glp-1-reklamiruiut-rydaiushchie-zhenshchiny-sozdannye-ii/
- /news/v-avstralii-prizyvaiut-usilit-zashchitu-chastnoi-zhizni-rabotnikov-rabotodateli/
- /news/obychnyi-muzhchina-tak-uverenno-vret-ob-ii-chto-zaiavit-budto-znakom-s-nesushche/
- /news/rasprodazha-aktsii-ii-dobralas-i-do-tekh-chto-investory-schitali-nadezhnymi/
- /news/stripe-pokupki-cherez-ii-agentov-rastut-no-kompaniia-ne-raskryvaet-tsifry/
- /news/robot-kotorogo-ia-ne-ozhidal-sozdat/
- /news/peredel-rynka-ii-oblakov-uzhe-blizko-nvidia-riskuet-bolshe-vsekh/
- /news/issledovateli-ostavili-claude-na-virtualnom-ostrove-i-on-nachal-igrat/
---

## Как TorchNeuron работает с PyTorch

PyTorch — бесплатный набор инструментов с открытым исходным кодом для разработки, обучения и запуска моделей ИИ. TorchNeuron совместим с PyTorch и, по словам Amazon, позволяет запускать написанные на нём приложения на Trainium после изменения одной строки конфигурации.

Около 85% приложений с ИИ написаны на PyTorch, утверждает Amazon. Изначально этот инструмент разработала Facebook, а с 2022 года он входит в Linux Foundation, которая поддерживает проекты с открытым исходным кодом. Nvidia годами добивалась того, чтобы её программная платформа CUDA — инфраструктура для запуска приложений на графических процессорах Nvidia и другом оборудовании компании — без сбоев поддерживала приложения на PyTorch. В результате оборудование Nvidia стало тесно связано с этим набором инструментов и фактически превратилось в вариант по умолчанию.

TorchNeuron создан на основе PyTorch, поэтому разработчикам, знакомым с PyTorch, не придётся осваивать отдельный инструмент. Amazon — не первая компания, которая пытается упростить запуск приложений на собственных чипах через эту платформу: пользователи PyTorch могут переносить приложения на графические процессоры AMD и даже чипы Apple, просто изменив настройки.

## Зачем стартапам облако AWS

Amazon утверждает, что перенос на Trainium не только прост, но и открывает стартапам доступ ко всей облачной инфраструктуре компании. AWS считает это более выгодным вариантом, чем неооблака, многие из которых связаны с Nvidia и её оборудованием: например, Coreweave, Nebius и Firmus.

Колин Брэйс, вице-президент по программному обеспечению в AWS Annapurna Labs — подразделении, которое разрабатывает собственные чипы Amazon, — рассказал TechCrunch по электронной почте, что, работая на AWS, разработчики используют не отдельного поставщика вычислительных мощностей и не собирают вокруг него остальную инфраструктуру. По его словам, на AWS уже есть всё необходимое, чтобы перевести проект от прототипа к полноценному продукту: основатели могут быстро начать работу и наращивать мощности по мере необходимости.

AWS также заявляет, что её облако поможет стартапам сэкономить: один и тот же чип обслуживает и обучение модели, и инференс — запуск готовой модели, например для ответа на вопрос пользователя, — а инфраструктура для стартапов тесно связана с облаком. Поэтому Amazon рассчитывает на экономию, даже если цена за токен у AWS не самая низкая.

Брэйс объяснил ценность Trainium сочетанием цены и производительности, а также тем, что одна платформа используется и для обучения, и для инференса, что снижает затраты на весь рабочий процесс. В качестве примера он привёл Deepgram: компания перешла на Trainium, используя PyTorch, и теперь обрабатывает на 70% больше аудио на каждый доллар при точности, пригодной для производства. Deepgram предлагает голосовые приложения с ИИ и конкурирует с ElevenLabs.

## Amazon хочет изменить сам PyTorch

Amazon собирается не только упростить разработчикам перенос приложений на своё облако. Компания также намерена сделать PyTorch менее привязанным к Nvidia и передать для этого изменения в основной проект PyTorch.

В публикации о запуске TorchNeuron Amazon сообщила, что работает с сообществом PyTorch над удалением кода, который привязывает фреймворк к конкретным чипам. Цель — сделать PyTorch менее зависимым от оборудования для всех разработчиков, а не только для пользователей Trainium.

Такой подход выгоден компаниям, продающим оборудование и облачные услуги в конкуренции с Nvidia. Однако PyTorch задуман в том числе для того, чтобы скрывать сложности запуска кода ИИ на разных устройствах. Пока неясно, даст ли ослабление привязки к Nvidia больше выбора и снизит ли расходы разработчиков, как обещает Amazon, или, напротив, усложнит настройку.

Если Amazon удастся существенно отделить PyTorch от Nvidia, последствия для производителя графических процессоров могут выйти за рамки конкуренции с другими поставщиками чипов. Брэйс назвал главной задачей устранение зависимости, из-за которой у разработчиков прежде фактически не было полноценного выбора.
