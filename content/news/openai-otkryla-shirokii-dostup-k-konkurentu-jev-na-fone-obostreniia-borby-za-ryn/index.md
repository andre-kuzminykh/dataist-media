---
lang: ru
title: OpenAI открыла широкий доступ к конкуренту Jev на фоне обострения борьбы за рынок моделей для принятия решений
teaser: 'OpenAI открыла всем клиентам доступ к Decisions API — модели для быстрого выбора между вариантами с оценкой уверенности. Компания выходит на рынок, который помог стартапу TypeSafe, основанному бывшим исследователем передовой ИИ-лаборатории, достичь оценки в 7,6 миллиарда долларов благодаря модели Jev. Такие модели могут заменить большие языковые модели в некоторых сценариях: они работают быстрее и обходятся значительно дешевле. OpenAI адаптировала для этого ChatGPT Luna, ускорив инференс и снизив его стоимость, а в открытую версию API добавила работу с голосом и изображениями.'
published_at: '2026-10-22T20:14:54.515897+00:00'
listed_at: '2026-10-22T20:15:07.648526+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/10/22/openai-makes-its-jev-competitor-widely-available-as-decision-model-competition-heats-up/
has_cover: true
cover_ref: 11425226116332688911
translation: /news/openai-opens-decisions-api-as-decision-model-race-accelerates/
related:
- /news/sotsialnyi-klub-pomogaet-zhenshchinam-vkliuchitsia-v-bum-ii/
- /news/1password-pozvoliaet-ii-agentam-vkhodit-v-akkaunty-ot-vashego-imeni-ne-vidia-par/
- /news/nvidia-prizyvaet-stroit-ii-fabriki-poka-graficheskie-protsessory-prostaivaiut/
- /news/chistoe-vysokomerie-v-finliandii-vozmushcheny-nezakonnoi-vyrubkoi-google-250-tys/
- /news/krupnye-banki-ssha-blokiruiut-ii-agentov-kotorye-vkhodiat-v-akkaunty-po-dannym-k/
- /news/byvshii-rukovoditel-nauchnogo-napravleniia-openai-zapustil-warp-science-chtoby-a/
- /news/nirva-privlekla-33-mln-na-razrabotku-kulona-kotoryi-slushaet-tolko-vladeltsa/
- /news/mnenie-the-guardian-o-bezopasnosti-ii-globalnoe-regulirovanie-neobkhodimo-prodvi/
- /news/google-sozdala-agent-compute-engine-u-kazhdogo-gemini-agenta-svoia-apparatno-izo/
- /news/laureat-nobelevskoi-premii-po-informatike-zaiavil-chto-ii-obrel-soznanie-nam-kon/
- /news/anthropic-peredala-standart-agent-skills-fondu-agentic-ai-foundation/
- /news/opros-gartner-lish-13-kompanii-poluchaiut-realnuiu-otdachu-ot-ii/
- /news/v-industrii-data-tsentrov-nametilis-sereznye-problemy/
- /news/uber-perevodit-vsekh-30-tysiach-sotrudnikov-na-chatgpt-work/
- /news/internet-snova-slomalsia-ne-pora-li-tekhnokompaniiam-zarabatyvaiushchim-na-nem-m/
- /news/glava-instagram-priznal-chto-ne-znaet-kak-spravitsia-s-potokom-uzhasnogo-ii-muso/
- /news/flint-interactive-iazyk-dlia-sozdaniia-interaktivnoi-vizualizatsii-dannykh/
- /news/ii-agenty-mogut-raspolagat-tochnymi-dannymi-i-vse-ravno-prinimat-nevernye-biznes/
- /news/deepseek-po-soobshcheniiam-privlekla-15-mlrd-cherez-neskolko-dnei-posle-ogranich/
- /news/boitsovskii-klub-tekhnobro-realnost-titany-ii-poluchili-naslednikov-v-novom-bezu/
---

## Как OpenAI адаптировала Luna

Модель Jev от TypeSafe помогла сформировать отдельную категорию моделей глубокого обучения — «суперклассификаторов». Получив набор вариантов, такая модель быстро выбирает один из них и оценивает уверенность в решении. Разработчики ПО вскоре обнаружили, что модели принятия решений, или модели «Системы 1», могут заменить большие языковые модели во многих рабочих процессах, выполняя задачи быстрее и с гораздо меньшими затратами.

Никундж Ханда, руководитель продуктового направления API в OpenAI, рассказал TechCrunch, что его коллеги увидели Jev и сразу заметили множество возможных применений. Команда Ханды быстро подготовила собственный вариант: вместо создания специально откалиброванной модели для принятия решений она перенастроила ChatGPT Luna, чтобы ускорить инференс и снизить стоимость.

По словам Ханды, главное преимущество Decisions API — скорость: время выполнения задач удалось сократить с одной–трёх секунд до 100, 120 или 180 миллисекунд. В будущем OpenAI может обучить модели специально для таких задач, но сейчас API использует обычную Luna, которая, как выразился Ханда, справляется с работой.

OpenAI анонсировала Decisions API на дне разработчиков компании 29 сентября, а в четверг открыла доступ к нему всем клиентам. В общедоступную версию добавили голосовой и визуальный ввод, а для снижения задержек в разных регионах разместили ресурсы для инференса с учётом географии.

## Первые применения и скорость

На первых испытаниях с Box, Datadog, Ramp и Speak инженеры использовали API, чтобы заменить большие языковые модели OpenAI и увеличить пропускную способность. Эндрю Сюй, технический директор Speak — компании, создающей языковых ИИ-репетиторов, — сообщил, что Decisions API сократил время между действиями с 1,4 секунды до 0,13 секунды. OpenAI также применила продукт, чтобы повысить скорость отклика голосового помощника Dots.

**Время между действиями в Speak: с 1,4 секунды до 0,13 секунды.**

## Как сравнивают модели

Пока неясно, что именно делает модель принятия решений хорошей, кроме того, что она подходит для конкретной задачи. Баланс между качеством рассуждений, стоимостью, калибровкой и скоростью зависит от рабочего процесса. Генеральный директор TypeSafe Диогу Алмейда скептически относится к бенчмаркам и советует проверять модели на собственных задачах. Однако на прошлой неделе TypeSafe опубликовала собственные рейтинги вместе с новой версией Jev: в ней появились поддержка изображений и интеллектуальные условные операторы.

В публичных бенчмарках AIM System One Index и Artificial Analysis Decision Index лидируют D1 Ultra — новая модель для принятия решений, выпущенная Liquid на прошлой неделе, — и Elephant-1 от Base Lab. Новая Jev занимает в этих рейтингах седьмое и третье места, а Decision Model от OpenAI — восьмое и четырнадцатое соответственно. При этом модели TypeSafe пока чаще всего запрашивают через OpenRouter.

Самый необычный бенчмарк Jev — JevMan: в нём модели для принятия решений играют в Pac-Man. Последняя версия Jev занимает первое место. Феликс Вундерлих, директор по росту Opper AI, создавшей бенчмарк, объяснил, что классическая игра подходит для проверки из-за непрерывной череды быстрых решений с высокими ставками: на каждом повороте модели нужно за несколько сотен миллисекунд выбрать направление.

## Работа с изображениями и дальнейшее ускорение

Преимущество модели OpenAI, которая, возможно, обладает более широкими возможностями, может проявиться в мультимодальных задачах. Ханда рассказал TechCrunch, что Luna особенно эффективна в классификации изображений и показывает более точную калибровку. По его словам, клиенты OpenAI также хотят, чтобы Decisions API гибче работал с изображениями на выходе.

Ханда считает, что дальнейшее ускорение откроет новые сценарии. Если сократить время ответа примерно до 60 миллисекунд, API, возможно, получится вызывать для каждого кадра видео.

Более быстрые и дешёвые модели могут привести к тому, что их начнут применять гораздо шире — как в экономическом эффекте Джевонса, названном в честь экономиста, который объяснял, как более эффективное использование ресурса повышает его распространённость. Ханда ожидает, что модели для принятия решений откроют множество прежде незаметных вариантов применения.
