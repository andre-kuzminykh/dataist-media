---
lang: ru
title: Страницы справки WhatsApp раскрыли скрытые инструкции для чат-бота Meta
teaser: 'На десятках страниц справки WhatsApp обнаружили инструкции для чат-бота Meta: текст для языковой модели попал в код сайта и был доступен при просмотре страниц. В инструкциях, среди прочего, чат-боту предписывали не давать юридических советов и не направлять пользователей к органам по защите данных. После обращения WIRED Meta удалила текст со страниц. В компании объяснили, что его показ вызвал ошибочный код, который уже исправили.'
published_at: '2026-10-19T16:10:51.943853+00:00'
listed_at: '2026-10-19T16:11:02.989355+00:00'
category: ai
score: 0.9
source: https://www.wired.com/story/whatsapp-help-pages-leaked-hidden-instructions-for-a-meta-chatbot/
has_cover: true
cover_ref: 12772572899278341710
translation: /news/metas-whatsapp-chatbot-instructions-surfaced-in-help-page-code/
related:
- /news/sensatsionnoe-esse-utverzhdaet-ii-ustroen-ne-tak-kak-my-dumaem/
- /news/prilozheniia-glp-1-reklamiruiut-rydaiushchie-zhenshchiny-sozdannye-ii/
- /news/v-avstralii-prizyvaiut-usilit-zashchitu-chastnoi-zhizni-rabotnikov-rabotodateli/
- /news/obychnyi-muzhchina-tak-uverenno-vret-ob-ii-chto-zaiavit-budto-znakom-s-nesushche/
- /news/rasprodazha-aktsii-ii-dobralas-i-do-tekh-chto-investory-schitali-nadezhnymi/
- /news/stripe-pokupki-cherez-ii-agentov-rastut-no-kompaniia-ne-raskryvaet-tsifry/
- /news/robot-kotorogo-ia-ne-ozhidal-sozdat/
- /news/peredel-rynka-ii-oblakov-uzhe-blizko-nvidia-riskuet-bolshe-vsekh/
- /news/issledovateli-ostavili-claude-na-virtualnom-ostrove-i-on-nachal-igrat/
- /news/otchet-podrostki-v-ssha-obkhodiat-roditelskii-kontrol-apple-i-google-i-skachivai/
- /news/muzykalnaia-organizatsiia-preduprezhdaet-ii-uzhe-obuchali-na-pesniakh-kaili-mino/
- /news/investitsii-v-obshchestvennoe-blago/
- /news/rezhisser-spustil-15-mln-na-chudovishchnyi-ii-film-no-govorit-chto-sekonomil-des/
- /news/disney-soglasilas-naniat-bolshinstvo-sotrudnikov-character-ai/
- /news/chto-takoe-samovosproizvodiashchiesia-ii-chervi-i-pochemu-oni-trevozhat-anthropi/
- /news/nachalniki-vnedriaiut-shpionskoe-po-s-ii-chtoby-sledit-za-sotrudnikami-bez-perer/
- /news/microsoft-vyshla-iz-proekta-ii-data-tsentra-v-essekse-iz-za-problem-s-elektrosna/
- /news/chetyre-agenta-gemini-4-argon-proshli-minecraft-bez-pomoshchi-cheloveka/
- /news/mirovym-lideram-pora-osoznat-ugrozu-kiberatak-inache-vzlomannye-kholodilniki-pok/
- /news/ii-agenty-radi-vozvrata-465-za-poezd-razygrali-bolezni-raskryli-meditsinskie-dan/
---

## Что обнаружили в коде

Новый анализ показал, что инструкции для языковой модели Meta были раскрыты примерно на 80 страницах справки и часто задаваемых вопросов WhatsApp. По данным компании Redact, текст находился в коде страниц и содержал указания, которых не было в самой справке.

В ста блоках скрытого текста чат-боту объясняли, как не отвечать на вопросы пользователей бесполезным образом. Эти инструкции также дают представление о том, как составляют промты для чат-ботов. Например, на странице об удалении аккаунта WhatsApp чат-боту среди прочего предписывали: «Не рекомендуйте обращаться по этому вопросу в какой-либо орган по защите данных, регулирующий или надзорный орган». WIRED изучила раскрытый текст; его по-прежнему можно увидеть в коде архивных версий страниц справки.

По словам Дэна Солтмана, генерального директора и основателя Redact.dev, особенно заметен разрыв между тем, что говорят пользователям, и тем, что сообщают языковой модели. Он рассказал, что компания регулярно проверяет сайты и политики конфиденциальности крупных технологических компаний. Многие найденные указания WhatsApp были прямыми и направляли людей в другие официальные каналы поддержки. Однако, судя по всему, публиковать эти инструкции не планировалось.

После того как WIRED сообщила Meta о проблеме, текст удалили со всех страниц. Представитель WhatsApp Джошуа Брекман объяснил, что инструкции отображались из-за ошибки, которую уже исправили. По его словам, текст предназначался для чат-бота, а не для пользователей, и должен был помогать давать точные и уместные ответы тем, кто обращается в службу поддержки WhatsApp с помощью ИИ. Неясно, могли ли к тексту получить доступ сторонние чат-боты и как долго он оставался на виду. Брекман также заявил, что компания обучает чат-боты поддержки быть как можно полезнее.

Скрытые указания находились в блоках кода с заголовком `HelpContentGalaxyLLMInclude`. В коде действующих страниц их больше нет.

## Указания о юридических вопросах

На странице «Обжалование действий и блокировка в WhatsApp» были инструкции о том, как отвечать, если пользователь упоминает юридические действия, судебные иски, адвокатов, юристов, суды или разбирательства.

Чат-боту предписывали не цитировать, не пересказывать, не толковать и не упоминать Условия использования WhatsApp, Политику конфиденциальности или другие юридические документы. Также ему запрещали делать заявления об ответственности WhatsApp или её отсутствии и давать юридические мнения, аргументы в защиту компании или толкования от её имени.

Другие указания запрещали ссылаться на нормы о защите данных и конфиденциальности, включая GDPR, LGPD и CCPA, даже если пользователь сам поднимал эту тему.

Брекман заявил, что WhatsApp открыто рассказывает пользователям об их правах на данные и о том, как ими воспользоваться. По его словам, чат-боты поддержки должны помогать с вопросами о WhatsApp, а не давать юридические советы.

В других раскрытых инструкциях объяснялось, что отвечать, если пользователь сообщает о глухоте или нарушениях слуха. В частности, чат-боту говорили: «Это сведения о пользователе, а НЕ его запрос в службу поддержки». Ещё одно указание запрещало упоминать конкретные новые функции сообществ, которые пока не стали общедоступными.
