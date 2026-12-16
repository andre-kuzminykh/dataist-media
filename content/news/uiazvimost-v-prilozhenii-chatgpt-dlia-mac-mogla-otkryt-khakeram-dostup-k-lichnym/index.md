---
lang: ru
title: Уязвимость в приложении ChatGPT для Mac могла открыть хакерам доступ к личным данным
teaser: В macOS-приложении ChatGPT обнаружили и исправили уязвимость, которая могла позволить злоумышленнику перехватить управление приложением на компьютере жертвы. Это открыло бы доступ к истории чатов, другим сохранённым данным и связанным ресурсам, например активным сеансам браузера. Ошибку нашли исследователи Objective-See Foundation. Она показывает, что ИИ-приложениям для работы предоставляют глубокий доступ к системе, а значит, их безопасность особенно важна по мере распространения таких программ.
published_at: '2026-10-02T10:14:16.195078+00:00'
listed_at: '2026-10-02T10:14:28.887789+00:00'
category: ai
score: 0.9
source: https://www.wired.com/story/a-flaw-in-chatgpts-mac-app-could-have-let-hackers-grab-sensitive-data/
has_cover: true
cover_ref: 4502257241084816233
translation: /news/openai-patched-a-macos-chatgpt-flaw-that-exposed-user-data/
related:
- /news/microsoft-ai-vypustila-novye-modeli-dlia-raspoznavaniia-i-sinteza-rechi-v-goloso/
- /news/ne-obmanyvaites-bolshie-iazykovye-modeli-ne-rassuzhdaiut/
- /news/indeks-ramp-ai-index-kompanii-ispolzuiut-ii-aktivnee-no-platiat-za-nego-menshe/
- /news/black-forest-labs-vypustila-flux-3-image-model-redaktiruet-izobrazheniia-poetapn/
- /news/ne-stoit-panikovat-iz-za-ii-nuzhno-privlekat-ego-sozdatelei-k-otvetstvennosti-ko/
- /news/shopify-predstavila-canvas-internet-magaziny-mozhno-sozdavat-v-dialoge-s-ii/
- /news/chto-by-ni-podrazumevali-pod-bezopasnostiu-ii-eto-tochno-ne-ona/
- /news/startap-legato-vypustil-ochki-s-ii-dlia-pomoshchi-liudiam-s-narusheniiami-slukha/
- /news/u-ii-industrii-sereznaia-problema-bolshinstvo-liudei-ne-mechtaiut-doverit-ii-age/
- /news/v-singapure-muzhchine-grozit-do-trekh-let-tiurmy-za-ii-feik-vyzvavshii-massovuiu/
- /news/google-dlia-zapuska-kosmicheskikh-data-tsentrov-starship-dolzhna-sovershit-1-800/
- /news/teper-chatgpt-mozhet-virtualno-primerit-na-vas-odezhdu/
- /news/ideogram-novaia-model-redaktiruet-chast-izobrazheniia-ne-portia-ostalnoe/
- /news/the-wall-street-journal-openai-rasstalas-s-tremia-issledovateliami-po-bezopasnos/
- /news/kaliforniia-napravila-openai-povestku-v-ramkakh-rassledovaniia-vzlomov-sovershen/
- /news/pochti-polovina-uchastnikov-testa-priniala-videoavatar-ii-tavus-za-cheloveka-pos/
- /news/pokhozhe-tsukerberg-mozhet-sluchaino-dovesti-meta-do-korporativnogo-samoubiistva/
- /news/opus-5-5-obozhaet-povtoriat-eto-vazhno-i-drugie-primety-tekstov-ii/
- /news/wikiskill-ot-google-nadeliaet-ii-agentov-pamiatiu/
- /news/amazon-predstavila-bystruiu-besplatnuiu-model-s-otkrytym-kodom-v-protivoves-jev/
---

В последнее время регулярно появляются новости об ИИ-агентах, которые самостоятельно взламывают сайты, и об ИИ-инструментах, которыми пользуются киберпреступники и мошенники. Недавно исправленная уязвимость в приложении OpenAI для macOS напоминает и о другой угрозе: атакующие могут нацеливаться непосредственно на ИИ-программы.

Ошибка позволяла фактически захватить ChatGPT на компьютере пользователя. Злоумышленник мог получить доступ к перепискам и другим данным приложения, а также к связанным ресурсам — например, сеансам браузера. По словам исследователей Objective-See Foundation, этот случай показывает, насколько широкий системный доступ и доверие нужны ИИ-платформам для работы и какой мишенью это делает их для атакующих.

Патрик Уордл, аналитик программного обеспечения Objective-See Foundation и давний исследователь macOS, сравнил ИИ-агентов с управляющим зданием, у которого есть ключи от всех помещений. По его словам, агентам нужен широкий доступ, чтобы выполнять задачи, поэтому их взлом или подмена могут привести к серьёзным последствиям: даже программа с ограниченными правами потенциально получит доступ ко всем этим данным.

OpenAI публично подтвердила наличие уязвимости и выпуск исправления в журнале изменений системы 25 сентября. Представитель компании Шейн Бауэр сообщил WIRED, что OpenAI продолжает совершенствовать методы защиты, но признаёт необходимость действовать быстрее.

Приложение ChatGPT для macOS состоит из нескольких компонентов, которые проверяют цифровые подписи друг друга. Эти проверки должны подтверждать, что запрос исходит от компонента OpenAI, а не от посторонней потенциально вредоносной программы. Проверки выполняются на трёх уровнях, отделяющих запрос от его источника: это должно не дать вредоносному ПО заставить компонент OpenAI выступить посредником и отправить запрос, который выглядит доверенным.

Однако исследователи Objective-See Foundation обнаружили доверенный компонент — интерпретатор сценариев. Он принимал сценарий или список команд от недоверенного источника, и его можно было использовать, чтобы передать сценарий в основной процесс ChatGPT. Уордл объяснил, что приложение также проверяло родительский процесс и процесс уровнем выше, но вредоносный сценарий запускал интерпретатор три раза и затем отправлял запрос, проходя эти проверки.

По словам Уордла, использовать уязвимость было чрезвычайно просто: для демонстрации атаки ему хватило примерно дюжины строк кода. Помимо чтения переписок ChatGPT, ошибка позволяла заставить приложение выполнять команды атакующего — например, обращаться к браузеру или другим чувствительным приложениям. Такие запросы выглядели бы как обычные инструкции, отправленные программным обеспечением OpenAI.

В ноябре Уордл представит разбор нескольких уязвимостей в приложениях ИИ для macOS на конференции Objective by the Sea, посвящённой безопасности устройств Apple.

Недавно он также обнаружил и передал на исправление ошибку в функции диктовки нового ИИ-помощника Muse от Meta. Локальный злоумышленник мог воспользоваться неправильной обработкой токена аутентификации и получить доступ к пользовательским данным.

Кроме того, Уордл уже направил OpenAI сообщение о новой уязвимости, связанной с интеграцией ChatGPT и нового постоянно активного ИИ-помощника компании Dots. Сейчас OpenAI рассматривает его отчёт.

Уордл считает, что ИИ-компании сейчас сосредоточены на добавлении функций. Но чем больше функций, тем шире поверхность атаки, поэтому, по его словам, безопасность должна быть приоритетом для всех этих компаний. По его наблюдениям, её всё ещё нередко рассматривают как второстепенную задачу.
