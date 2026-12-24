---
lang: ru
title: Meta теперь поручает ИИ-агентам рутину при настройке WhatsApp Business
teaser: Meta объявила, что теперь компании смогут поручать выбранным ИИ-агентам настройку и управление обменом сообщениями в WhatsApp Business. Раньше разработчикам приходилось переключаться между Developer Console, Meta Business Manager, справочником API и редактором. Теперь достаточно описать задачу в чате с ИИ-агентом. Возможность работает через новый WhatsApp Business Tools MCP — MCP-сервер, который подключает Claude, Cursor, Codex или ChatGPT к WhatsApp Business Platform.
published_at: '2026-09-15T20:15:38.867493+00:00'
listed_at: '2026-09-15T20:15:51.337797+00:00'
category: ai
score: 0.85
source: https://techcrunch.com/2026/09/15/meta-now-lets-ai-agents-handle-the-boring-parts-of-whatsapp-business-setup/
has_cover: true
cover_ref: 5310803266140671417
translation: /news/metas-new-mcp-server-lets-agents-set-up-whatsapp-business/
robots: max-image-preview:large
topics:
- agents
- code
related:
- /news/berni-sanders-i-stiv-bennon-prizvali-ogranichit-ii-na-sammite-za-cheloveka/
- /news/ne-vse-ubezhdeny-chto-predlozhennoe-krupnymi-ii-kompaniiami-zamedlenie-i-pravda/
- /news/obkhod-uzkikh-mest-inferensa-retrieve-for-train-uskoriaet-slozhnyi-ii-poisk/
- /news/google-zapuskaet-gemini-3-8-live-vyzov-gpt-live-1-ot-openai-za-doliu-tseny/
- /news/ii-nauchilsia-poproshainichat-agenty-klianchat-20-grozia-otkliucheniem-poroi-pod/
- /news/berni-sanders-kongress-ssha-spit-za-rulem-iz-za-ii-politika-ssha-onlain/
- /news/ii-aktrisa-tilli-norvud-skazala-mne-vse-zhizni-vazhny/
- /news/u-ii-laboratorii-problema-doveriia-k-dannym-ikh-pravila-ee-ne-reshili/
- /news/meta-usilivaet-stavku-na-podpiski-novymi-tarifami-s-uporom-na-ii/
- /news/openai-anthropic-i-google-uzhe-neskolko-nedel-obsuzhdaiut-bezopasnost-ii/
- /news/kollektivnyi-isk-meta-stroit-universalnuiu-sistemu-raspoznavaniia-lits-na-foto-p/
- /news/vash-agent-blestiashche-spravilsia-s-zadachei-povtorit-li-on-uspekh/
- /news/byvshie-rukovoditeli-tiktok-sozdali-prilozhenie-kotoroe-uchit-pozirovat-dlia-fot/
- /news/posle-preduprezhdenii-ob-opasnosti-ii-bill-geits-stavit-1-mlrd-na-ego-polzu/
- /news/pochemu-za-desiat-let-preduprezhdeniia-o-kontse-sveta-ne-zamedlili-gonku-ii/
- /news/ii-modeliam-ne-khvataet-dannykh-o-biologii-openai-platit-za-ikh-sozdanie/
- /news/chatgpt-priamo-pytaetsia-ubedit-polzovatelia-chto-tot-neprav-khotia-sam-oshibsia/
- /news/rannii-sotrudnik-anthropic-i-eks-glava-operatsii-metr-nashli-kak-obuzdat-ii-agen/
- /news/agility-robotics-novyi-robot-digit-5-mozhet-rabotat-riadom-s-liudmi-bez-ograzhde/
- /news/ii-agenty-raskhoduiut-neprilichno-mnogo-elektrichestva/
---

## Настройка через ИИ-агента

Раньше процесс требовал переходить между несколькими инструментами и сервисами Meta. Теперь разработчик может попросить выбранного ИИ-агента настроить обмен сообщениями в WhatsApp Business, просто описав ему нужные действия.

Это стало возможным благодаря WhatsApp Business Tools MCP — MCP-серверу, напрямую соединяющему агента для программирования с WhatsApp Business Platform.

Meta расширяет существующий набор MCP-серверов. Ранее компания предлагала инструменты для управления рекламой и контроля настроек приложений, а теперь добавила сервер для подключения бизнеса к WhatsApp.

MCP-серверы, через которые ИИ-агенты могут безопасно взаимодействовать с сервисами, также предлагают:

```cards
- PayPal
- Stripe
- GitHub
- Notion
- Slack
- Salesforce
- Atlassian
- X
- Google
- Microsoft
```

## Что делает ИИ-агент

ИИ-агент берёт на себя значительную часть технических действий при настройке WhatsApp Business:

```cards
- создаёт аккаунт WhatsApp Business компании;
- добавляет и подтверждает её номер телефона;
- регистрирует номер для доступа к Cloud API;
- проверяет условия использования бизнеса;
- выполняет другие действия, необходимые для настройки.
```

Компании также смогут описать нужный шаблон сообщений, чтобы агент создал его, или попросить изменить уже существующий шаблон. Кроме того, ИИ-агент позволит тестировать сообщения и вебхуки, а также отслеживать операции, которые раньше могли незаметно завершаться с ошибкой:

```cards
- проверку условий использования;
- платёжный метод;
- проверку бизнеса.
```

Во время настройки и конфигурации можно использовать и другой MCP-сервер Meta — Meta Social Technologies MCP. Он помогает находить конечные точки API, искать сведения в документации и устранять ошибки, сообщила компания.
