---
lang: ru
title: 'Anthropic: меры защиты сократили кражу токенов рассуждений Claude до 99% в борьбе с промышленной дистилляцией'
teaser: 'Anthropic заявила, что новые меры защиты сократили на 90–99% объём внутренних рассуждений, извлекаемых из Claude. Такие данные используют в крупномасштабной дистилляции: компании систематически копируют возможности модели, чтобы обучать собственные, более компактные системы. По словам Anthropic, для этого злоумышленники задействуют сети из сотен тысяч поддельных аккаунтов.'
published_at: '2026-10-13T11:07:28.485078+00:00'
listed_at: '2026-10-13T11:07:39.351389+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/anthropic-says-it-cut-claude-reasoning-token-theft-by-up-to-99-in-fight-against-industrial-scale-distillation/
has_cover: true
cover_ref: 951159412338406157
translation: /news/anthropic-says-new-safeguards-cut-claude-reasoning-theft-by-90-99/
related:
- /news/nezavershennoe-delo-liudi-khotiat-chtoby-ikh-ii-chat-boty-zhili-posle-ikh-smerti/
- /news/krupneishaia-set-superkomitetov-v-podderzhku-ii-vlila-milliony-v-kompanii-odnodn/
- /news/ii-laboratorii-pokupaiut-dannye-zakryvshikhsia-startapov-chtoby-obuchat-modeli/
- /news/krestnyi-otets-ii-dzheffri-khinton-my-sozdaem-inoplanetnykh-sushchestv-ia-gotov/
- /news/aktsii-proizvoditelei-chipov-padaiut-posle-sravneniia-investitsii-v-ii-s-igroi-v/
- /news/mvf-obval-aktsii-ii-kompanii-ugrozhaet-mirovoi-finansovoi-stabilnosti/
- /news/startap-blueprints-ai-utverzhdaet-chto-za-minuty-sozdaet-chertezhi-gotovye-k-pod/
- /news/honeyjar-predlagaet-kazhdoi-kompanii-ii-instrumenty-dlia-pr-i-kommunikatsii/
- /news/ilon-mask-pokhvastalsia-naborami-lego-po-zvezdnym-voinam-ot-grok-polzovateli-x-e/
- /news/samosovershenstvuiushchaiasia-model-sakana-ai-luchshe-reshaet-zadachi-i-otseniva/
- /news/windborne-poluchila-krupnyi-kontrakt-vvs-ssha-na-postavku-dannykh-s-meteozondov/
- /news/ii-agenty-mogut-vesti-sebia-nepredskazuemo-sloi-upravleniia-net/
- /news/muse-wonder-vozvrashchaet-meta-v-chislo-liderov-ii-razrabotok/
- /news/ochistka-istorii-chata-pomogaet-ii-agentam-nakhodit-luchshie-resheniia/
- /news/simuliruia-obuchenie-uchenikov-mozhno-uluchshit-ii-tiutorov/
- /news/bred-smit-schitaet-chto-velikobritaniia-luchshe-drugikh-podkhodit-dlia-regulirov/
- /news/microsoft-planiruet-k-2027-godu-narastit-moshchnosti-sobstvennykh-ii-chipov-maia/
- /news/antiutopiia-i-unizhenie-vot-kakovo-bylo-prokhodit-sobesedovanie-s-ii-assistentom/
- /news/belyi-dom-peredumal-i-vernul-britanskomu-institutu-bezopasnosti-ii-dostup-k-pere/
- /news/byvshii-rukovoditel-plaud-privlek-26-mln-na-ii-prilozhenie-kotoroe-slushaet-vas/
---

```figure
src: fig_0.jpg
caption: "По данным Anthropic, число успешных попыток извлечения резко сократилось"
source: "Источник: [the-decoder.com](https://the-decoder.com/anthropic-says-it-cut-claude-reasoning-token-theft-by-up-to-99-in-fight-against-industrial-scale-distillation/)"
```

Anthropic назвала среди участников атак китайские компании Zhipu и Moonshot. По утверждению компании, Zhipu извлекала возможности ведущих американских моделей в области кибербезопасности для своей модели GLM-5.3, а Moonshot тайно перенаправляла запросы через Claude. Украденные возможности могут оказаться в зарубежных военных системах и системах наблюдения.

Теперь Anthropic ограничивает доступ к внутренним шагам рассуждения Claude, использует классификатор для выявления попыток извлечения данных и автоматически блокирует отмеченные аккаунты. Компания уже заблокировала десятки тысяч аккаунтов. Anthropic призывает других разработчиков ИИ внедрить похожие меры, хотя признаёт, что под блокировки попадают и добросовестные пользователи.
