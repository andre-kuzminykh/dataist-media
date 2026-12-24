---
lang: ru
title: API GPT-Live-1 от OpenAI позволяет создавать приложения, которые одновременно слушают и говорят
teaser: OpenAI предоставила разработчикам API модели GPT-Live-1, которая одновременно слушает собеседника и отвечает ему — эту функцию называют полным дуплексом. Она уже работает внутри ChatGPT. Разработчики могут подключать к модели разные серверные модели под конкретную задачу и выбирать баланс глубины рассуждения, скорости и стоимости. Использование GPT-Live-1 стоит $0,05 за минуту. Yelp применяет модель для телефонного бронирования и, по словам технического директора Алекса Леви, улучшила обработку звонков.
published_at: '2026-09-10T18:09:13.127071+00:00'
listed_at: '2026-09-10T18:09:28.453101+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/openais-gpt-live-1-api-lets-developers-build-apps-that-talk-and-listen-at-the-same-time/
has_cover: true
cover_ref: 13906214634115627260
translation: /news/openais-gpt-live-1-scores-80-1-on-duplex-32-on-bank-calls/
robots: max-image-preview:large
topics:
- code
- reasoning
- efficiency
related:
- /news/kak-otvetstvenno-ispolzovat-ii-pri-postuplenii-v-kolledzh/
- /news/stoit-li-ispolzovat-ii-dlia-esse-pri-postuplenii-v-kolledzh-vot-chto-govoriat-ek/
- /news/openai-ukrala-matematicheskoe-dokazatelstvo-stoimostiu-1-mln-chetyre-voprosa-kaz/
- /news/kak-osnovateliam-uzhe-segodnia-postroit-ai-native-startap/
- /news/kak-ii-pomogaet-uzhitsia-osoznannosti-i-bezdumnosti-v-chelovecheskom-soznanii/
- /news/meta-zapustila-personalnogo-ii-agenta-muse-sotrudniki-vyiavili-problemy-s-bezopa/
- /news/platforma-dlia-robotov-pri-podderzhke-nvidia-ii-napisal-80-koda-i-sokratil-obuch/
- /news/cnn-tolko-chto-vydal-odin-iz-khudshikh-v-zhizni-khvalebnykh-siuzhetov-ob-ii-aktr/
- /news/u-claude-fable-5-1-menshe-nesushchikh-konstruktsii-chem-u-predshestvennika/
- /news/ii-agenty-zavalivaiut-gossluzhby-novymi-obrashcheniiami/
- /news/salesforce-enterprise-ai-harness-sviazhet-modeli-agentov-i-zadachi-obshchim-kont/
- /news/muse-mozhet-pokupat-pisat-pisma-i-torgovatsia-za-polzovatelei-vse-cherez-whatsap/
- /news/anthropic-stroit-ogromnuiu-sistemu-slezhki-za-aktivistami-protiv-ii-i-ikh-aktsii/
- /news/maven-robotics-khochet-otobrat-u-vas-kontrakt-na-vnedrenie-robotov/
- /news/sleduiushchee-ispytanie-ii-v-zdravookhranenii-integratsiia/
- /news/openai-gpt-6-astra-daet-matematikam-peredyshku-tak-zadumano/
- /news/mat-v-uzhase-ii-instagram-vyiskivaet-v-sotssetiakh-lichnye-dannye-o-ee-malenkikh/
- /news/openai-ne-dvizhetsia-k-snizheniiu-riska-katastroficheskoi-poteri-kontrolia-chlen/
- /news/novaia-model-deepseek-v4-1-flash-snizhaet-potrebnost-ii-agentov-v-pamiati/
- /news/my-nachali-teriat-kontrol-nad-ii-pora-ego-ostanovit/
---

По внутренним бенчмаркам OpenAI, GPT-Live-1 заметно опережает предыдущие модели:

```cards
- В тестах взаимодействия с полным дуплексом модель набрала 80,1% против 45,4% у GPT-Realtime-2.1.
- Задержка при передаче хода разговора сократилась с 1,4 до 0,8 секунды.
- Точность вызова инструментов выросла с 60 до 87%.
- В бенчмарке голосовой поддержки банков GPT-Live-1 получила 32% успешных ответов против 12,4% у предыдущей модели.
```

```facts cols=2
80,1% | полно-дуплексные тесты
0,8 секунды | задержка передачи хода
87% | точность вызова инструментов
32% | банковский бенчмарк
```

GPT-Live-1 также получила 12 новых голосов с разными акцентами, диалектами и языками. Модель сразу предоставляет расшифровки ASR и текст ответов. Подробности опубликованы в документации API.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/09/Yelp-Testimonial.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/openais-gpt-live-1-api-lets-developers-build-apps-that-talk-and-listen-at-the-same-time/)"
```
