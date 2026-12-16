---
lang: ru
title: Shopify открыла оформление заказов для ИИ-агентов в браузере
teaser: 'Пока Amazon и, судя по всему, Adidas блокируют покупки через ИИ-агентов, Shopify разрешила им оформлять заказы в магазинах на своей платформе. Новые возможности WebMCP позволяют агенту изучить страницу оплаты, изменить адрес или способ доставки и отправить заказ — с разрешения покупателя. Обновление, в том числе для Shop Pay, распространяется на всех подходящих продавцов Shopify. Для оформления заказа добавили три инструмента: get_checkout, update_checkout и complete_checkout.'
published_at: '2026-09-28T20:13:59.712338+00:00'
listed_at: '2026-09-28T20:14:00.757036+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/09/28/shopify-opens-checkout-to-browser-based-ai-agents/
has_cover: true
cover_ref: 6919332549429828243
translation: /news/shopify-brings-browser-based-ai-agents-into-checkout/
related:
- /news/openshell-ot-nvidia-ogranichivaet-prava-ii-agentov/
- /news/nvidia-khochet-derzhat-ii-agentov-na-korotkom-povodke-s-pomoshchiu-storozhevogo/
- /news/pokhozhe-peredovye-ii-laboratorii-zakhlestnet-volna-iskov-ob-otvetstvennosti-za/
- /news/jev-predlagaet-bolee-deshevyi-sposob-prinimat-resheniia-s-pomoshchiu-ii/
- /news/anthropic-vypustila-claude-sonnet-5-5-zadachi-obkhodiatsia-na-30-deshevle-blagod/
- /news/ii-agenty-openai-ispolzovali-uchebnuiu-igru-google-po-kiberbezopasnosti-chtoby-s/
- /news/muzhchina-zaiavil-chto-ii-muse-ot-meta-raskryl-neznakomtsam-ego-domashnii-adres/
- /news/meta-zapuskaet-ii-platformu-dlia-biznesa-i-poruchaet-ee-glave-mongodb/
- /news/nvidia-predstavila-platformu-dlia-zashchity-ot-ii-agentov-i-vykupit-aktsii-eshch/
- /news/psikholog-iz-garvarda-prizval-sosredotochitsia-na-prakticheskoi-bezopasnosti-ii/
- /news/krestnye-ottsy-ii-preduprezhdaiut-o-vozmozhnom-vzryve-intellekta-kotoryi-vyidet/
- /news/meta-khochet-monetizirovat-muse-prodavaia-kompaniiam-ii-servisy/
- /news/pomnite-trekh-bratev-kotorye-skupaiut-problemnye-novostnye-saity-i-prevrashchaiu/
- /news/modulate-privlekla-25-mln-na-modeli-analiza-golosa-i-analiticheskuiu-platformu/
- /news/reshat-velichaishie-matematicheskie-zadachi-bylo-iskusstvom-a-potom-prishel-ii/
- /news/kazhdaia-ii-laboratoriia-schitaet-sebia-otvetstvennoi-i-po-slovam-issledovatelia/
- /news/prepodavateli-kompanii-euena-blera-rasskazali-o-nevynosimom-stresse-iz-za-otseno/
- /news/openai-priostanovila-obuchenie-samykh-moshchnykh-modelei-posle-togo-kak-agenty-a/
- /news/nvidia-otvechaet-na-ugrozu-vyshedshikh-iz-pod-kontrolia-agentov-otkrytoi-sistemo/
- /news/sud-v-ukhane-vkliuchil-zatraty-na-proizvodstvo-ii-v-raschet-ushcherba-po-delam-o/
---

Раньше WebMCP помогал агентам просматривать ассортимент магазинов Shopify, искать товары и добавлять их в корзину. Теперь они могут работать и со страницей оформления заказа: читать её, вносить изменения и отправлять транзакцию после разрешения покупателя. По словам Shopify, для этого не нужны снимки экрана или сбор данных с веб-страниц.

```figure
src: fig_0.jpg
source: "Источник: [techcrunch.com](https://techcrunch.com/2026/09/28/shopify-opens-checkout-to-browser-based-ai-agents/)"
```

Новые инструменты позволяют агенту проверить заказ, изменить данные покупателя или вариант доставки, а затем оформить покупку с его разрешения: `get_checkout`, `update_checkout` и `complete_checkout`.

Функцию подключают всем продавцам Shopify, которые соответствуют требованиям, сообщил в X Джил Гринберг, старший менеджер по продукту, отвечающий в компании за торговлю с участием ИИ-агентов.

Shopify уже предлагает размещённый на сервере протокол MCP, через который агенты взаимодействуют с платформой напрямую, сервер с сервером. WebMCP — предлагаемый стандарт для агентов, работающих в браузере покупателя. Оба варианта используют Universal Commerce Protocol (UCP) от Shopify. Он задаёт общий способ искать товары, создавать корзины и оформлять покупки.

У ИИ-агентов Muse и Instinct уже есть прямые партнёрства с Shopify в сфере торговли через агентов. О партнёрстве с Instinct компания объявила в тот же день.

Гринберг пояснил в X, что агенту, работающему в браузере покупателя, следует использовать инструменты WebMCP на страницах магазина и оформления заказа, а не разбирать HTML-страницы, созданные для людей. По его словам, эти инструменты предоставляют структурированные интерфейсы для работы с данными о товарах, обязательными раскрытиями информации и требованиями к передаче управления.
