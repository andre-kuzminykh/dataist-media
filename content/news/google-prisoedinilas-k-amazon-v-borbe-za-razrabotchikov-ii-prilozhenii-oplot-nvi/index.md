---
lang: ru
title: Google присоединилась к Amazon в борьбе за разработчиков ИИ-приложений — оплот Nvidia
teaser: 'Google выпустила TorchTPU — открытую версию PyTorch, с которой ИИ-приложения можно запускать на фирменных чипах Tensor Processing Units и в Google Cloud. Перенести существующие приложения можно простой сменой настроек, без переписывания кода. Днём ранее Amazon представила TorchNeuron для своих чипов Trainium и облака AWS. Обе компании пытаются ослабить зависимость разработчиков от Nvidia: её графические процессоры стали стандартом для ИИ-приложений.'
published_at: '2026-10-20T19:16:13.355083+00:00'
listed_at: '2026-10-20T19:16:25.605034+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/10/20/google-has-joined-amazon-in-attacking-nvidias-stronghold-with-ai-app-developers/
has_cover: true
cover_ref: 1229782938331524124
translation: /news/google-and-amazon-make-pytorch-easier-to-move-beyond-nvidia/
related:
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
- /news/yelp-teper-mozhet-pozvonit-v-restoran-za-vas-i-uznat-skolko-zhdat-stolik/
- /news/s-sozhaleniem-soobshchaem-gatgpt-imenno-to-chto-vy-podumali/
- /news/soosnovatel-figma-dilan-fild-schitaet-chto-mcp-dalek-ot-idealnogo-protokola/
---

## PyTorch и зависимость от Nvidia

PyTorch — популярный открытый инструментарий, которым разработчики ИИ-приложений и стартапы пользуются для создания, обучения и запуска моделей. По некоторым оценкам, на нём построены 85% ИИ-приложений.

Изначально PyTorch разработала Meta, тогда ещё Facebook, в 2016 году — задолго до того, как стало понятно, насколько сильно большие языковые модели повлияют на индустрию. Графические процессоры Nvidia уже тогда были стандартным оборудованием для исследований в области ИИ, поэтому многие возможности PyTorch создавались специально для работы с ними. В 2022 году Meta передала PyTorch Linux Foundation — некоммерческой организации, которая управляет рядом крупных проектов с открытым исходным кодом.

## TorchTPU и TorchNeuron

TorchTPU позволяет запускать ИИ-приложения на чипах Google TPU — тензорных процессорах для задач ИИ. С его помощью уже существующие приложения на PyTorch можно перенести на TPU, а значит, и в Google Cloud. Для этого достаточно изменить настройки: переписывать приложение не нужно.

В понедельник Amazon объявила о выпуске собственной версии PyTorch — TorchNeuron. Она позволяет переносить ИИ-приложения на разработанный Amazon чип Trainium и в облако AWS без переписывания кода. Amazon также намерена ослабить зависимость PyTorch от Nvidia: компания передаёт основному проекту код, который отделяет разные возможности фреймворка от чипов Nvidia. Это должно упростить работу PyTorch с оборудованием других производителей по умолчанию.

## Инструменты для перехода на чипы Google

По нескольким направлениям Google может пойти дальше Amazon. Компания сообщила, что напрямую работала с Meta, Hugging Face, Inferact — создателем vLLM, RadixArk — создателем SGLang, и другими партнёрами. Их цель — добиться, чтобы возможности TorchTPU и библиотеки кода хорошо работали с популярными инструментами для разработки ИИ, как это происходит в исходном PyTorch.

Кроме того, Google выпустила специальный набор инструментов TPU agent suite. Он помогает переносить приложения на чипы и в облако Google, а также находить и исправлять ошибки в процессе. Компания обновила и LiteRT — свой инструмент для запуска ИИ на телефонах, ноутбуках и встроенных устройствах, — чтобы он лучше работал с ИИ-приложениями на PyTorch.

## Зависимость от Nvidia сохраняется

Разработчики не обязательно массово откажутся от оборудования Nvidia только потому, что переносить приложения на альтернативные чипы и облачные платформы стало проще. Однако Amazon и Google явно работают над тем, чтобы ослабить преимущество Nvidia в индустрии ИИ.
