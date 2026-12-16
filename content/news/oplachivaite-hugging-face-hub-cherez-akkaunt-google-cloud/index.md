---
lang: ru
title: Оплачивайте Hugging Face Hub через аккаунт Google Cloud
teaser: 'Hugging Face добавила оплату через Google Cloud Marketplace: теперь компании могут связать организацию Hugging Face с аккаунтом Google Cloud, а расходы на сервисы будут попадать в общий счёт за облако вместо списания с банковской карты. Это упрощает закупку для команд, которые уже работают в Google Cloud: не нужно подключать нового поставщика и проходить отдельное оформление корпоративной карты. Через Marketplace можно оплачивать подписки Team и Enterprise, вычисления по факту использования и дополнительное хранилище.'
published_at: '2026-11-10T17:19:00.424112+00:00'
listed_at: '2026-11-10T17:19:12.874306+00:00'
category: ai
score: 0.8
source: https://huggingface.co/blog/hub-gcp-marketplace
has_cover: true
cover_ref: 5203316650732735720
translation: /news/pay-for-hugging-face-hub-through-a-google-cloud-account/
related:
- /news/bolshe-gpu-i-tokenov-ne-garantiruiut-luchshikh-rezultatov-ii-agentov/
- /news/anthropic-natselilas-na-otsenku-do-14-trln-pri-vykhode-na-birzhu/
- /news/modeli-dlia-priniatiia-reshenii-poiavilis-v-hugging-face/
- /news/google-gemini-4-carbon-stala-obshchedostupnoi-i-oboshla-claude-fable-5-2-i-opus/
- /news/vosem-stran-i-vedushchie-ii-laboratorii-dogovorilis-o-mekhanizmakh-otkliucheniia/
- /news/desiatki-tysiach-shkolnykh-avtobusov-s-ii-teper-avtomaticheski-shtrafuiut-vodite/
- /news/ring-izvestnaia-svoimi-dvernymi-videozvonkami-vypustila-domashnii-dron-i-robota/
- /news/adobe-dobavila-ii-funktsii-v-svoi-produkty-i-zapustila-mcp-protokol/
- /news/ii-proekty-tormoziat-iz-za-zatrat-a-ne-nekhvatki-vychislitelnykh-moshchnostei/
- /news/novaia-nastolnaia-os-na-linux-sozdana-dlia-tekh-kto-vserez-uvlechen-ii/
- /news/lish-odin-gorod-v-ssha-podderzhal-stroitelstvo-novogo-data-tsentra-i-prichina-mr/
- /news/rukovoditel-hugging-face-preduprezhdaet-kiberataki-mogut-sdelat-otkrytyi-ii-chut/
- /news/bez-raskadrovki-ia-kak-budto-stoiu-v-nizhnem-bele-na-tsentralnom-vokzale-kino-da/
- /news/anthropic-nachala-roud-shou-pered-planiruemym-ipo/
- /news/diskussiia-o-bezopasnosti-ii-zashla-ne-tuda-my-sprosili-10-ekspertov-chego-deist/
- /news/rezhim-chatgpt-dlia-podrostkov-mozhet-lishit-ikh-bazovoi-potrebnosti/
- /news/doloi-zashchitnye-ogranicheniia-znakomtes-s-buntariami-osvobozhdaiushchimi-chat/
- /news/podrostok-gotovivshii-terakt-v-sidnee-rasskazal-sudu-chto-radikalizirovalsia-onl/
- /news/novyi-ii-instrument-google-deepmind-dokazal-bezopasnost-protokola-signal/
- /news/qantas-sokratit-850-rabochikh-mest-v-avstralii-i-peredast-chast-raboty-indii-v-r/
---

## Какие расходы можно перенести в Google Cloud

Hugging Face используют, чтобы находить, создавать и запускать открытые модели. Платформа позволяет размещать закрытые модели и наборы данных, запускать вычислительные задачи на GPU через Jobs, развёртывать модели с инференс Endpoints, обращаться к тысячам моделей через инференс Providers и размещать демки на GPU Spaces.

Связав организацию Hugging Face с Google Cloud Marketplace, компания получает три возможности:

```cards
- Счёт за Hugging Face добавляется к существующему счёту Google Cloud.
- Покупки проходят через уже настроенные платёжный аккаунт и процесс закупок Google Cloud.
- Через Marketplace оплачиваются подписки Team и Enterprise, вычисления по факту использования в Jobs, инференс Endpoints, инференс Providers и GPU Spaces, расширение квоты ZeroGPU и дополнительное хранилище по публичным ценам Hugging Face.
```

Настроить оплату может администратор организации Hugging Face.

## Как подключить организацию

Сначала нужно найти Hugging Face Hub в Google Cloud Marketplace, выбрать проект Google Cloud и нажать Subscribe. На странице подписки следует указать платёжный аккаунт, принять условия и подтвердить заказ. Затем Google Cloud предложит завершить настройку аккаунта Hugging Face: нужно нажать Sign up with Hugging Face.

```figure
src: fig_0.jpg
source: "Источник: [huggingface.co](https://huggingface.co/blog/hub-gcp-marketplace)"
```

После перехода на Hugging Face администратор выбирает организацию для связи с Google Cloud и подтверждает выбор. В списке отображаются только организации, где у пользователя есть права администратора.

```figure
src: fig_1.jpg
source: "Источник: [huggingface.co](https://huggingface.co/blog/hub-gcp-marketplace)"
```

```figure
src: fig_2.jpg
source: "Источник: [huggingface.co](https://huggingface.co/blog/hub-gcp-marketplace)"
```

Затем пользователь попадает в платёжные настройки организации. В разделе способов оплаты появляется привязанный аккаунт Google Cloud со статусом ожидания.

```figure
src: fig_3.jpg
source: "Источник: [huggingface.co](https://huggingface.co/blog/hub-gcp-marketplace)"
```

До одобрения подписки командой Hugging Face платные услуги продолжают списываться с прежнего способа оплаты организации, если он настроен. Каждый запрос на подписку через облачный маркетплейс проверяется до того, как оплата начнёт проходить через Google Cloud.

```figure
src: fig_4.jpg
source: "Источник: [huggingface.co](https://huggingface.co/blog/hub-gcp-marketplace)"
```

После одобрения Hugging Face присылает письмо о привязке аккаунта Google Cloud к организации. Если у организации уже сохранена банковская карта, переход на оплату через Marketplace происходит в начале следующего расчётного периода. Организации на бесплатном тарифе без карты обычно переключаются сразу — платное использование начинает учитываться через облачный маркетплейс немедленно.

Проверить подключение можно в платёжных настройках: аккаунт Google Cloud будет указан как активный способ оплаты организации.

```figure
src: fig_5.jpg
source: "Источник: [huggingface.co](https://huggingface.co/blog/hub-gcp-marketplace)"
```

## Что меняется после подключения

Все участники организации могут пользоваться вычислительными сервисами Hugging Face, а расходы отображаются в счёте Google Cloud. При этом действуют несколько условий:

```cards
- Google Cloud заменяет банковскую карту как способ оплаты организации. Расходы учитываются и передаются в Google Cloud, поэтому пополнять баланс организации, подключённой через Marketplace, нельзя.
- Включённые в подписки Team и Enterprise кредиты сохраняются: сначала расходуются они, а затем в Google Cloud передаются начисления за использование сервисов сверх лимита.
- Использование можно отслеживать в платёжном разделе настроек организации, а списания — в отчётах Billing консоли Google Cloud.
- Подключение и отключение оплаты через Marketplace фиксируются в журнале аудита организации.
```

По оценке Dataist, эта схема в первую очередь упрощает корпоративные закупки для компаний, уже оплачивающих Google Cloud: услуги Hugging Face проходят через привычный платёжный аккаунт. Однако до одобрения подписки действует прежний способ оплаты, а пополнять баланс после перехода на Marketplace нельзя.
