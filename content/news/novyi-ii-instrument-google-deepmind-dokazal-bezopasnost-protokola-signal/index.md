---
lang: ru
title: Новый ИИ-инструмент Google DeepMind доказал безопасность протокола Signal
teaser: Исследователи Google DeepMind с помощью нового фреймворка AlphaProof Code формально проверили несколько ключевых криптографических гарантий протокола Signal. Работа заняла четыре недели и не выявила новых уязвимостей в изученных частях протокола. При этом на старых версиях Signal система обнаружила известные уязвимости, давно исправленные разработчиками. Анализ не охватывал всё мобильное приложение Signal, а его спецификацию и доказательство исследователи опубликовали, чтобы помочь другим работам по формальной проверке программ.
published_at: '2026-11-10T05:07:34.195489+00:00'
listed_at: '2026-11-10T05:07:48.484560+00:00'
category: ai
score: 0.9
source: https://www.wired.com/story/a-new-ai-tool-from-google-deepmind-formally-verified-the-signal-protocol/
has_cover: true
cover_ref: 14468988334799986009
translation: /news/google-deepmind-checks-signal-protocols-cryptographic-guarantees/
related:
- /news/qantas-sokratit-850-rabochikh-mest-v-avstralii-i-peredast-chast-raboty-indii-v-r/
- /news/avstraliia-vvedet-obiazatelnuiu-otchetnost-posle-vzloma-openai-chtoby-ne-dat-ii/
- /news/meituan-otkryla-vesa-multimodalnoi-modeli-longcat-2-5-pod-svobodnoi-litsenziei-m/
- /news/google-predstavila-language-explorer-dlia-izucheniia-iazykov-mira/
- /news/generatsiia-montazh-i-analiz-video-s-pomoshchiu-ii-izmeniat-nash-mir-do-neuznava/
- /news/meta-predstavila-muse-ember-nebolshuiu-ii-model-dlia-rutinnoi-raboty-agentov/
- /news/anthropic-vypustila-claude-fable-5-2-i-mythos-5-2-rekordnye-rezultaty-v-testakh/
- /news/shum-vokrug-data-tsentrov-mozhet-byt-na-samom-dele-prosto-iz-za-elektrichestva/
- /news/nvidia-pokazala-kak-sdelat-robotizirovannuiu-ruku-nevesomoi-s-pomoshchiu-holosca/
- /news/novoe-prilozhenie-medium-vstraivaet-ii-pomoshchnika-priamo-v-protsess-napisaniia/
- /news/raskryto-palantir-lobbirovala-ministra-dobivaias-dostupa-ii-instrumentov-k-zapis/
- /news/smenshchik-nensi-pelosi-gotov-vziatsia-za-regulirovanie-ii/
- /news/disney-delaet-stavku-na-firefly-ot-adobe-dlia-sozdaniia-bezopasnykh-dlia-brenda/
- /news/anthropic-vkliuchilas-v-gazovuiu-gonku-ii-kupiv-turbiny-na-34-mlrd/
- /news/glavnyi-spetsialist-tencent-po-ii-ii-biooruzhie-ne-za-gorami-no-zakryvat-modeli/
- /news/kak-ii-pomogaet-sozdavat-innovatsii-v-otrasli-spetsialnoi-khimii/
- /news/reshit-li-agentnaia-robototekhnika-problemu-masshtabirovaniia-dannykh-v-robotote/
- /news/automattic-zapuskaet-platformu-dlia-publikatsii-prilozhenii-sozdannykh-vaib-kodi/
- /news/google-za-god-vypustila-chetyre-varianta-tpu-usilivaia-konkurentsiiu-s-nvidia/
- /news/u-ekspertov-est-partnery-hope-pomozhet-sokhranit-ikh-vmeste/
---

```figure
src: fig_0.mp4
source: "Источник: [wired.com](https://www.wired.com/story/a-new-ai-tool-from-google-deepmind-formally-verified-the-signal-protocol/)"
```

## Что проверили исследователи

Формальная проверка использует математику, чтобы установить, работает ли программа так, как задумано, и нет ли в ней критических уязвимостей. Google DeepMind применила для этого ИИ-агентов и AlphaProof Code — новый фреймворк компании.

Проект стал проверкой концепции и важен в двух отношениях. Независимый анализ дополнительно проверил криптографию, которая защищает огромный объём переписки в Signal, Google Messages и WhatsApp. Одновременно он показал, как Google DeepMind использует AlphaProof Code для формальной проверки.

Нынешний интерес к формальной проверке с помощью ИИ не снимает вопросов о том, насколько практичным окажется этот подход и сможет ли он надёжно проверять большие объёмы кода. Сторонники формальной проверки давно считают её одной из главных целей безопасности программного обеспечения: математика позволяет проверить, соответствует ли работа программы заданным требованиям.

До появления ИИ специалистам приходилось вручную описывать свойства программы, которые нужно доказать, переводить описания в формулы и затем строить доказательство. ИИ-агенты могут заметно ускорить последнюю часть этой работы.

Однако проверка Signal была ограниченной: исследователи не доказывали безопасность всего мобильного приложения. Они подчёркивают, что проект — лишь один этап более масштабной работы. По словам научного сотрудника DeepMind Сварата Чаудхури, до проверки всего программного обеспечения в мире ещё далеко, хотя к этому компания стремится.

## Проверка старых версий

В изученных частях актуального протокола команда не обнаружила новых уязвимостей. Но исследователи также проверили старые версии Signal, в которых были известные и давно устранённые уязвимости. AlphaProof Code правильно указал на них и показал, что протокол в этих версиях нельзя формально подтвердить.

Спецификацию и доказательство, созданные для анализа Signal, команда публикует, чтобы ими могли воспользоваться другие исследователи формальной проверки.

Быстро провести проект помогли и предыдущие работы Signal Foundation: они уже формально проверяли отдельные части кода. Технический директор Signal Эрен Крет отметил, что подход Google DeepMind позволяет существенно расширить эту проверку. По его словам, строгая проверка реализации протокола укрепляет доверие к гарантиям конфиденциальности Signal на фоне роста угроз безопасности, связанных с ИИ.

## Масштаб и цена проверки

Для критически важных сервисов было бы полезно формально проверять каждую кодовую базу и всю цепочку поставки программного обеспечения. Главный научный сотрудник Google Cloud и вице-президент по исследованиям DeepMind Пушмит Коли считает, что такая проверка позволила бы компаниям, включая банки, доказывать корректность свойств своих программ и увереннее полагаться на их работу.

Пока остаётся открытым вопрос, сможет ли автоматизированная ИИ формальная проверка масштабироваться до уровня всей отрасли и сколько это будет стоить. DeepMind провела анализ Signal бесплатно как исследовательский проект, но Google не раскрыла его стоимость. Компания также не стала комментировать, планирует ли выпускать коммерческий продукт или услугу для формальной проверки.

## Роль человека

Исследователи называют одним из ключевых результатов процесса совместную работу человека и ИИ. Агенты могут участвовать почти на каждом этапе и исправлять собственные ошибки, но в важных точках процесса сохраняются человеческая оценка и проверка.

Чаудхури подчеркнул, что DeepMind не стремится к ситуации, в которой ИИ сам задаёт цели, генерирует доказательства и проверяет себя по тестам, которые тоже создал сам. По его словам, возможен промежуточный вариант с участием людей.

По оценке Dataist, работа показывает, что ИИ-агенты могут ускорить формальную проверку конкретных частей протокола и обнаруживать заранее известные ошибки. Но проверка Signal не охватила всё приложение, а её стоимость и возможность коммерческого применения пока неясны. Это оставляет открытым вопрос, насколько далеко такой подход можно масштабировать за пределы исследовательского проекта.
