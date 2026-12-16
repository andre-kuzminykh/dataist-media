---
lang: ru
title: Maple привлекла $5,3 млн на ИИ-продукты, которые защищают данные даже от самой компании
teaser: 'Стартап Maple привлёк $5,3 млн на развитие ИИ-продуктов, которые, по замыслу компании, не дают ей доступа к пользовательским данным. Деньги пойдут, в частности, на облачного ИИ-агента, способного продолжать работу, даже когда компьютер пользователя выключен. Maple уже предлагает чат-бот и настольное приложение Maple Work: последнее может управлять компьютером, работать с файлами и приложениями и выполнять задачи в браузере. Данные обрабатываются в защищённой аппаратной среде, а стартап планирует выйти на корпоративный рынок с пилотными проектами в следующем году.'
published_at: '2026-11-25T05:09:17.855841+00:00'
listed_at: '2026-11-25T05:09:33.027341+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/11/24/maple-raises-5-3m-to-build-ai-products-that-protect-your-data-even-from-itself/
has_cover: true
cover_ref: 4050464656285618640
translation: /news/maple-raises-5-3-million-for-ai-products-that-protect-data-from-the-company/
related:
- /news/walmart-i-meta-dostaviat-skidki-k-chernoi-piatnitse-v-ii-agent-muse/
- /news/dazhe-luchshie-ii-agenty-ne-spravliaiutsia-s-povsednevnymi-zadachami/
- /news/zonnenfeld-iz-ielia-nvidia-vredit-promyshlennomu-potentsialu-ssha-a-ne-ukrepliae/
- /news/albaneze-obrechen-net-no-mir-pogruzilsia-v-khaos-i-emu-predstoit-razobratsia-so/
- /news/soavtor-openai-o1-noam-braun-sovetuet-perspektivnym-studentam-brosit-uchebu-ii-z/
- /news/tidal-zapretit-i-udalit-milliony-ii-trekov-na-fone-nashestviia-muzykalnogo-ii-mu/
- /news/pinterest-pozvolit-roditeliam-ogranichivat-ii-kontent-v-lente-podrostkov/
- /news/ii-agenty-proveriaiut-sobstvennyi-kod/
- /news/anthropic-sdk-mcp-skachivaiut-bolee-700-mln-raz-v-mesiats-kompaniia-rasshiriaet/
- /news/snowflake-izuchaet-kak-sotrudniki-szhigaiut-biudzhety-na-ii/
- /news/aktsii-anthropic-upali-nizhe-tseny-ipo-posle-zaiavleniia-o-reshenii-samoi-izvest/
- /news/velikobritaniia-preduprezhdaet-kiberataki-s-primeneniem-ii-obnazhaiut-mnogoletni/
- /news/rasprodazha-aktsii-tekhnologicheskikh-kompanii-vozobnovilas-a-eiforiia-iz-za-voz/
- /news/glava-novartis-ii-sokratit-razrabotku-lekarstv-na-chetyre-goda-no-ne-vylechit-vs/
- /news/meta-dobavila-ii-assistenta-muse-priamo-v-lichnye-soobshcheniia-instagram/
- /news/nemetskie-issledovateli-prizvali-pereosmyslit-informatiku-kak-nauku-o-kompiutera/
- /news/pochemu-investor-crusoe-delaet-stavku-na-solnechnuiu-energiiu-i-akkumuliatory-dl/
- /news/anthropic-ustroila-lovushku-chtoby-podtolknut-ii-agentov-k-narusheniiam/
- /news/dlia-data-tsentrov-stroiat-sobstvennye-gazovye-elektrostantsii/
- /news/ii-reshil-samuiu-znamenituiu-zadachu-matematiki-teper-liudiam-trudno-poniat-doka/
---

## Как Maple обрабатывает данные

Maple строит бизнес на том, чтобы пользователям не приходилось выбирать между удобством ИИ-сервисов и приватностью. По словам сооснователя и генерального директора Марка Сумана, компания стремится сделать защиту данных проверяемой: пользователи могут изучить открытый исходный код и проверить, какой код работает на серверах. Такой подход должен избавить их от необходимости просто верить обещаниям Maple.

В отличие от сервисов, чьи политики предусматривают сбор личной информации, а иногда и обучение на ней, Maple пытается устроить работу так, чтобы у самой компании не было доступа к исходным данным. Сервис предлагает привычный чат, где пользователи задают вопросы и получают ответы. Модели работают в доверенной среде выполнения — на сервере с аппаратным шифрованием в центре обработки данных в США. Для европейских клиентов Maple использует партнёра с серверами в Европе.

Данные сначала шифруются на устройстве пользователя паролем, известным только ему. В защищённой среде они расшифровываются для обработки ИИ, а затем снова шифруются тем же паролем и отправляются обратно. По словам Сумана, Maple не получает доступа к исходным данным ни во время передачи, ни при хранении. Если систему взломают или государственные органы потребуют данные, компания сможет передать только зашифрованный файл.

```figure
src: fig_0.jpg
source: "Источник: [techcrunch.com](https://techcrunch.com/2026/11/24/maple-raises-5-3m-to-build-ai-products-that-protect-your-data-even-from-itself/)"
```

Среди моделей, которые доступны в приложении, — версии DeepSeek, Kimi, GLM, Inkling от Thinking Machines, Gemma от Google и GPT OSS от OpenAI. Пользователи могут выбирать модели самостоятельно или переключаться между быстрой и более мощной.

## Приложения и планы развития

Вышедшее настольное приложение Maple Work добавляет к чату функции ИИ-агента: оно может управлять компьютером, работать с файлами и приложениями, а также пользоваться браузером. Внутри приложения есть магазин интеграций, где можно подключить, например, Gmail и календарь. Maple Work также может запускать субагента внутри другого приложения с ИИ — например, Claude или Codex, — если оно поддерживает протокол Agent Client Protocol (ACP). Так пользователи могут поручить задачу выбранному приложению, передав ему только необходимые для неё сведения.

```figure
src: fig_1.jpg
source: "Источник: [techcrunch.com](https://techcrunch.com/2026/11/24/maple-raises-5-3m-to-build-ai-products-that-protect-your-data-even-from-itself/)"
```

После привлечения $5,3 млн Maple намерена создать облачного ИИ-агента, который сможет продолжать работу без включённого компьютера пользователя. Такой продукт должен помочь компании конкурировать с потребительскими ИИ-сервисами Meta Muse, Instinct и другими агентами, работающими через чат.

Посевной раунд с превышением спроса возглавила Epic Ventures. В нём также участвовали Draper Associates, Planetary VC и Epoch VC. До этого Maple получила менее $1 млн на ангельском раунде. На фоне интереса инвесторов компания планирует привлечь финансирование серии A в первой половине 2027 года.

Стартап основал в 2023 году Энтони Роннинг, нынешний технический директор Maple, ранее работавший в сфере оборонных технологий, безопасности и сетей. Изначально компания занималась финтехом с упором на приватность. Марк Суман присоединился к Роннингу в августе 2024 года — тогда появилась идея Maple AI. В январе следующего года приложение стало доступно публике.

До Maple Суман шесть лет работал в Apple над ИИ и машинным обучением, уделяя особое внимание компьютерному зрению. В Apple он занимался задачей защиты личности пользователей при применении таких технологий. Роннинг стал сооснователем и техническим директором проекта.

В следующем году Maple намерена начать пилотные проекты для корпоративных клиентов. Компания предложит собственный вариант хранения данных без их сохранения: большую часть информации клиентов Maple не хранит, а ту, которую необходимо сохранить, шифрует. Сейчас стартап проходит проверку на соответствие требованиям SOC 2 и аудит безопасности.

Maple не раскрыла число зарегистрированных клиентов, но сообщила о росте в 60 раз за последние три месяца. Компания получает выручку от подписок по ценам, сопоставимым с предложениями других поставщиков ИИ-моделей: план Pro стоит $20 в месяц, а планы Max и Max Plus — $100 и $200 соответственно. В стартапе, работающем в Остине и Сан-Франциско, четыре человека; компания активно нанимает сотрудников.

```figure
src: fig_2.jpg
source: "Источник: [techcrunch.com](https://techcrunch.com/2026/11/24/maple-raises-5-3m-to-build-ai-products-that-protect-your-data-even-from-itself/)"
```

```figure
src: fig_3.jpg
source: "Источник: [techcrunch.com](https://techcrunch.com/2026/11/24/maple-raises-5-3m-to-build-ai-products-that-protect-your-data-even-from-itself/)"
```

По оценке Dataist, Maple пытается сделать приватность свойством архитектуры сервиса: данные должны оставаться недоступными компании даже при обработке и хранении. Пока стартап развивает потребительские продукты и готовится к корпоративным пилотам, но число клиентов он не раскрывает, а заявленный рост не показывает масштаб аудитории.
