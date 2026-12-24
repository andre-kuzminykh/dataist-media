---
lang: ru
title: Новая голосовая модель Meta продолжает разговор, пока языковая модель выполняет сложную работу
teaser: Meta открыла разработчикам доступ к Muse Realtime Voice — голосовой модели, которая лежит в основе речевых функций ИИ-агента Muse. Она принимает устную речь и отвечает синтетическим голосом, а сложные задачи передаёт языковой модели или агенту разработчика. Пока те работают, модель продолжает разговор и использует полученный результат в следующем ответе. По данным Meta, ответы должны приходить за несколько сотен миллисекунд.
published_at: '2026-12-18T13:07:36.694267+00:00'
listed_at: '2026-12-18T13:07:55.298832+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/metas-new-voice-model-keeps-talking-while-a-text-model-does-the-heavy-lifting/
recent_note: Muse уже [появился на умных очках Meta](https://dataist.ai/news/muse-poiavilsia-na-umnykh-ochkakh-meta-v-ssha/), а теперь его голосовые функции открывают разработчикам. Похоже, Meta строит вокруг Muse целую голосовую экосистему.
has_cover: true
cover_ref: 3014841271162689065
translation: /news/metas-new-voice-model-keeps-the-conversation-going-during-complex-tasks/
related:
- /news/duolingo-sdelala-stavku-na-ii-i-nekotorye-predannye-polzovateli-v-iarosti-udalia/
- /news/neuteshitelnaia-arifmetika-metana-na-fone-buma-data-tsentrov/
- /news/perplexity-vstupila-v-borbu-za-rynok-ii-kodinga-s-agentami-ne-priviazannymi-k-od/
- /news/nous-research-vypustila-hermes-mobile-dlia-iphone-i-android-no-podpiska-cherez-m/
- /news/britanskoe-mvd-proverialo-ii-dlia-opredeleniia-vozrasta-na-foto-detei-bezhentsev/
- /news/google-s-ianvaria-2027-goda-zapretit-ii-agentam-dostup-k-svoim-reklamnym-platfor/
- /news/sovet-direktorov-nvidia-potrebovali-publichno-dat-pokazaniia-o-kontrabande-chipo/
- /news/thinking-machines-zapustila-ogranichennyi-predprosmotr-svoei-ii-modeli-realnogo/
- /news/ambitsii-indii-v-sfere-glubokikh-tekhnologii-stalkivaiutsia-s-ostorozhnostiu-mes/
- /news/po-isku-grok-posovetoval-pokonchit-s-soboi-muzhchine-proigravshemu-vse-nakopleni/
- /news/hsbc-ne-puskaet-ii-agentov-k-schetam-klientov/
- /news/sud-zapretil-obankrotivsheisia-character-ai-prodavat-kitaiskoi-kompanii-sokroven/
- /news/mercor-priznala-chto-klienty-priostanovili-proekty-posle-intsidenta-s-bezopasnos/
- /news/eksperty-po-ii-khotiat-proveriat-peredovye-laboratorii-s-pomoshchiu-vy-ugadali-e/
- /news/google-vypustila-gemini-live-1-i-gemini-live-duplex-1-dlia-golosovykh-i-videodia/
- /news/latnik-potrebuet-otkliuchat-chipy-i-gpu-kotorye-kontrabandoi-vvoziat-v-kitai/
- /news/novaia-funktsiia-quick-write-v-claude-pozvoliaet-nadiktovyvat-tekst-pochti-v-liu/
- /news/glava-microsoft-ai-liudi-liagushki-v-medlenno-nagrevaiushcheisia-vode/
- /news/proizvodstvo-nebolshikh-trub-mozhet-stat-bolshim-biznesom-esli-autofac-sumeet-eg/
- /news/mistral-schitaet-chto-ee-novye-ii-modeli-s-otkrytymi-vesami-dostatochno-deshevy/
---

## Как работает модель

Перед каждым ответом Muse Realtime Voice выполняет простой этап рассуждения. Если запрос требует более сложной обработки, модель поручает её языковой модели или собственному агенту разработчика. Результат обработки затем учитывается в следующем ответе голосовой модели.

## Результаты и доступ

В индексе Artificial Analysis Speech-to-Speech модель набрала 87 баллов. Meta тестировала её с текстовой моделью Muse Ember; обработка одного часа входящего аудио обошлась в $1,41. Лидирует в индексе Gemini Live Duplex 1 от Google с результатом 91 балл.

Разработчикам доступны более 200 голосов. Модель обучали на данных более чем на 70 языках, а для 11 из них, включая немецкий, Meta провела расширенную проверку.

Muse Realtime Voice доступна через Meta Model API, а также на платформах LiveKit и Pipecat. В сентябре Meta выпустила Muse Voice Transcribe — модель реального времени, которая расшифровывает разговоры, различает говорящих и определяет конец предложения.

По оценке Dataist, Muse Realtime Voice сочетает быстрые голосовые ответы с передачей сложной обработки другим моделям или агентам. Однако результат в индексе Artificial Analysis зависит от выбранной текстовой модели: опубликованная оценка получена с Muse Ember, а стоимость указана для входящего аудио.

```video outside
src: "vid_0.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/metas-new-voice-model-keeps-talking-while-a-text-model-does-the-heavy-lifting/)"
```
