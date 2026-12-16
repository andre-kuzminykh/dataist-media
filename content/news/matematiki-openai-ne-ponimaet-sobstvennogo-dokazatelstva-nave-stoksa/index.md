---
lang: ru
title: 'Математики: OpenAI не понимает собственного доказательства Навье — Стокса'
teaser: 'В начале сентября OpenAI представила 166-страничное возможное решение задачи Навье — Стокса и заявила, что доказательство следует подходу испанских математиков Диего Кордобы и Луиса Мартинеса-Сороа. Однако несколько групп экспертов не согласны с этим описанием: по их мнению, сходство с прежними работами лишь поверхностное, а сам подход отличается. Институт Клэя проверяет доказательство с момента публикации. Позже OpenAI выложила ещё около 400 результатов — публикация вызвала недовольство математиков, которые сочли, что она обесценивает их область.'
published_at: '2026-10-17T09:08:46.045179+00:00'
listed_at: '2026-10-17T09:08:56.520559+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/mathematicians-say-openai-doesnt-understand-its-own-navier-stokes-proof/
has_cover: true
cover_ref: 1373095077516611091
translation: /news/openais-navier-stokes-proof-faces-questions-about-its-methods/
related:
- /news/gendirektor-replit-kompaniia-bolshe-ne-sotrudnichaet-s-anthropic/
- /news/gartner-k-2028-godu-agenty-podorozhaiut-v-piat-raz-dazhe-esli-tokeny-stanut-desh/
- /news/indiia-stala-ocherednoi-stranoi-soobshchivshei-o-samovolnykh-deistviiakh-ii-agen/
- /news/keti-zakhariiu-sviazali-so-startapom-po-dobyche-redkozemelnykh-metallov-s-ii-vse/
- /news/jev-stala-modeliu-ii-kotoruiu-v-vercel-vnedriali-bystree-vsekh/
- /news/kak-flesh-pamiat-sokrashchaet-bespoleznye-vychisleniia-na-gpu-iz-za-povtornogo-r/
- /news/chatgpt-prevratilsia-v-polnotsennogo-pomoshchnika-dlia-chrome-chitaet-otkrytye-v/
- /news/google-research-kak-ii-agentov-uchat-rabotat-s-biologicheskoi-realnostiu-osnova/
- /news/novyi-freimvork-uchit-ii-modeli-proveriat-i-ispravliat-rassuzhdeniia-drug-druga/
- /news/kitai-uzhestochaet-eksportnyi-kontrol-na-modeli-s-otkrytymi-vesami-i-23-kliuchev/
- /news/pervaia-ii-model-elorian-rassuzhdaet-s-pomoshchiu-izobrazhenii-a-ne-tolko-ob-izo/
- /news/openai-dast-issledovatelskim-laboratoriiam-do-30-besplatnykh-mest-v-rosalind-aca/
- /news/mark-uolberg-o-tom-kak-pravilno-primeniat-ii-v-kino-i-pochemu-on-ne-protiv-tsifr/
- /news/mozhet-chat-botam-ne-stoit-govorit-ia-i-mne/
- /news/gemini-4-argon-blizhe-k-peredovym-modeliam-ii-chem-liubaia-model-google-za-posle/
- /news/interpretiruemost-ii-blizka-k-proryvu-novoe-esse-razdelilo-issledovatelei/
- /news/glava-replit-budushchee-raboty-samoupravliaemaia-kompaniia/
- /news/reflection-khochet-potesnit-kitaiskie-otkrytye-modeli-ne-desheviznoi-tokenov-a-i/
- /news/eksperty-po-ii-uzhe-gotoviatsia-k-kontsu-sveta-esli-ii-vyvedet-iz-stroia-vsiu-fi/
- /news/tokenizers-v1-izmerili-skorost-kodirovaniia-dekodirovaniia-i-masshtabirovaniia/
---

По сообщению Scientific American, математики из нескольких групп экспертов оспаривают заявления OpenAI. Гонсало Као-Лабора из EPFL считает, что при подробном разборе обнаруживается другой подход, а сходство с работами Кордобы и Мартинеса-Сороа заметно лишь на поверхности.

Возможное доказательство записано на языке формальной верификации Lean. Он проверяет каждый логический шаг, но сам по себе не делает текст понятным человеку. Институт математики Клэя проверяет работу с момента её публикации.

Ещё до публикации математик Нью-Йоркского университета Тристан Бакмастер обвинил OpenAI в том, что компания опиралась на результаты его работы и работы Левента Альпёге из Anthropic, полученные с помощью общедоступных моделей. OpenAI это отрицала и заявила, что не использовала данные Бакмастера. По словам Камилло Де Леллиса из Института перспективных исследований, окончательно установить правду, вероятно, невозможно: языковые модели работают как «чёрные ящики».

В начале октября OpenAI опубликовала ещё около 400 результатов — математическое сообщество едва успевает их разбирать. Компания разместила их на GitHub в виде несистематизированной подборки. Многих математиков это возмутило: они сочли, что такой способ публикации обесценивает их область.

## Вклад ИИ-агентов остаётся неясным

Есть и другая сторона работы OpenAI, которую компания, похоже, не до конца понимает сама. Для поиска решения задачи Навье — Стокса она задействовала около 10 000 экземпляров модели примерно на 88 часов и использовала 130 миллиардов токенов. По словам исследователя OpenAI Ноама Брауна, никто не знает, какой вклад этот масштабный рой ИИ-агентов внёс в результат.

Поведение системы при таком числе агентов ещё не изучали: систематические сравнительные тесты с тысячами агентов слишком дороги. Никто не проверял, сколько времени понадобилось бы одному агенту, чтобы решить ту же задачу. Кроме того, почти невозможно определить, какое конкретное преимущество дают 10 000 агентов по сравнению с 1 000.

Браун считает, что на мультиагентную схему приходится менее 10% успеха. Такие системы новые и заметные, поэтому им достаётся непропорционально много внимания. По его мнению, важнее сама базовая модель: она способна долго выполнять задачи и работать параллельно.
