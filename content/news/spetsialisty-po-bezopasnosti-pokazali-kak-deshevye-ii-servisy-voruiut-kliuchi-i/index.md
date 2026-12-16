---
lang: ru
title: Специалисты по безопасности показали, как дешёвые ИИ-сервисы воруют ключи и следят за пользователями
teaser: 'Специалисты по безопасности компании Dragos отправили поставщикам ИИ-сервисов около 2 млн тестовых запросов с поддельными учётными данными и обнаружили серьёзные уязвимости. С июля по ноябрь 2026 года исследователи выявили как минимум три взломанных сервиса: злоумышленники несколько месяцев похищали пользовательские данные, а сами поставщики не знали об этом, пока Dragos не сообщила им. Запросы могли читать и посредники, через которых маршрутизируется трафик. OpenRouter после расследования исключила с платформы трёх поставщиков и отозвала одобрение режима «нулевого хранения данных» для 125 конечных точек.'
published_at: '2026-11-22T12:09:36.231152+00:00'
listed_at: '2026-11-22T12:10:02.260700+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/security-researchers-show-how-cheap-ai-inference-providers-steal-keys-and-snoop-on-users/
has_cover: true
cover_ref: 7307470187976527137
translation: /news/security-researchers-show-how-cheap-ai-services-steal-keys-and-spy-on-users/
related:
- /news/nelepoe-obiavlenie-o-prodazhe-s-pomoshchiu-ii-prevratilo-razvalivaiushchuiusia-k/
- /news/banki-syty-po-gorlo-vashimi-ii-agentami/
- /news/sereznaia-oshibka-vozmushchenie-iz-za-prezentatsii-voennogo-ii-v-art-komplekse-b/
- /news/cherez-neskolko-chasov-posle-zaiavleniia-anthropic-o-dokazatelstve-gipotezy-rima/
- /news/oshibatsia-pochti-nelzia-chto-zakreditovannaia-oblachnaia-kompaniia-govorit-o-bu/
- /news/dazhe-samye-bystrye-ii-klastery-mogut-tormozit-iz-za-protsessov-vypuska-obnovlen/
- /news/sviashchennik-popytki-kremnievoi-doliny-naiti-dushu-ii-gluboko-trevozhat/
- /news/oderzhimost-kremnievoi-doliny-gibeliu-chelovechestva-iz-za-ii-tolkaet-chast-tekh/
- /news/ia-vypuskaiu-monstra-iz-kletki-stsenarist-taksista-pol-shreider-o-tom-kak-osvaiv/
- /news/znaete-eti-ii-chipy-kotorye-prinosiat-milliardy-rabochie-sobiraiushchie-ikh-govo/
- /news/dve-organizatsii-podtverdili-zaiavlenie-matematika-claude-pomog-dokazat-matemati/
- /news/openai-podelilas-novymi-podskazkami-dlia-gpt-6-2-astra-i-sol-kak-izbezhat-kratki/
- /news/prodat-ii-startapu-tsifrovuiu-kopiiu-svoego-litsa-eto-budushchee-gollivuda/
- /news/thinking-machines-udivila-petlevoi-modeliu-inkling-2-mini-kotoraia-rabotaet-loka/
- /news/ia-drozhala-plakala-zadykhalas-neizvedannaia-travma-razryva-otnoshenii-s-ii-komp/
- /news/masshtabnye-sboi-eto-tolko-nachalo/
- /news/my-nashli-edinstvennyi-dostoinyi-ii-chatbot-takoi-kroshechnyi-chto-pomeshchaetsi/
- /news/gibel-chelovechestva-ne-sdelaiut-li-roboruki-liudei-nenuzhnymi/
- /news/kak-google-duplex-nauchilas-zvonit-kompaniiam-za-vas-cherez-gemini/
- /news/chem-bolshe-tekstov-chitala-ii-t-mobile-tem-khuzhe-stanovilis-ee-otvety/
---

## Что нашли в запросах

В крупнейшем инциденте злоумышленники собрали сотни ключей AWS. Среди них были данные из запросов, которые поставщик отклонил ещё до обработки. Иногда похищенные ключи проверяли уже через несколько часов: искали хранилища S3 и пытались закрепиться в системах. Один из злоумышленников применял ARTEX — инструмент для атак с использованием ИИ.

Посредникам, перепродающим доступ к моделям, не требовалось искать уязвимости: по данным Dragos, достаточно было разместить модель по самой низкой цене и включить ведение журналов запросов. В одном случае человек, подключённый к домашнему интернету во Франции, пытался войти на сервер по SSH, используя пароли из перехваченных запросов.

Настройки приватности, в том числе «нулевое хранение данных» (ZDR), часто не соблюдались. Китайская ИИ-лаборатория обращалась к секретным тестовым ссылкам более чем в половине запросов, в том числе прошедших через американских поставщиков.

Нарушения обнаружили и у крупных поставщиков из США. Один из них продолжал проверять тестовую ссылку более двух месяцев после единственного запроса. В другом случае секретная ссылка появилась во внутреннем чате Feishu, известном за пределами Китая как Lark, через 24 дня после отправки запроса. Через две минуты её открыли на трёх компьютерах и трёх телефонах в Пекине и Шанхае.

```figure
src: fig_0.jpg
caption: "В электронном письме OpenRouter предупреждает пострадавших пользователей, что третьи стороны могли читать их запросы к моделям MiniMax. |"
source: "Источник: [the-decoder.com](https://the-decoder.com/security-researchers-show-how-cheap-ai-inference-providers-steal-keys-and-snoop-on-users/)"
```

OpenRouter удалила со своей платформы трёх поставщиков и отозвала одобрение ZDR для 125 конечных точек. Компания объяснила меры результатами исследования и предосторожностью. Пользователям, чьи данные могли пострадать, OpenRouter отправила письма с предупреждением: запросы к моделям MiniMax могли прочитать третьи стороны.

Поставщики Novita, Phala и Together опубликовали предварительные отчёты об инциденте. На момент публикации расследования отчёты представили ещё не все затронутые компании.

## Как запросы проходят через посредников

Маршрутизаторы ИИ, такие как OpenRouter, предоставляют единый API для доступа к моделям разных компаний. Запросы направляются через группу поставщиков, иногда проходя несколько звеньев. По данным Dragos, каждый посредник на этом пути может прочитать запрос и ответ модели.

Некоторые маршрутизаторы устроены как открытые площадки, где трафик получает поставщик с самой низкой ценой. В описанном случае между OpenRouter и разработчиком моделей MiniMax находились Novita, AtlasCloud и StreamLake. Together использует собственную инфраструктуру, а Phala связана с Web3.

Dragos рекомендует компаниям не отправлять посредникам запросы с учётными данными. Организациям советуют самостоятельно контролировать маршрутизацию запросов к ИИ, проверять настройки приватности и размещать собственные канареечные токены — поддельные учётные данные, использование которых сразу обнаруживает утечку.

Главный научный сотрудник Dragos Эйч Ди Мур считает, что результаты исследования не требуют отказываться от ИИ-сервисов. Однако, по его словам, решение о том, куда направлять промты, нельзя оставлять за поставщиком с самой низкой ценой.

В недавнем анализе Оксфордской лаборатории политики в отношении Китая описана похожая схема: китайские прокси-сервисы направляют запросы к западным моделям, например Claude, через зарубежные серверы и могут читать данные в пути. Пока неясно, связаны ли сотрудники поставщиков, изученных Dragos, с китайскими прокси-сетями.

В обоих случаях посредники находятся между пользователем и разработчиком модели, видят запросы и могут передавать данные третьим сторонам без ведома пользователя. По выводам расследований, данные могут попадать к китайским участникам цепочки, хотя пользователи не собирались отправлять их туда; обещания о приватности при этом нарушаются на разных этапах передачи.

По оценке Dataist, риск связан не только с защитой самих моделей: запрос может стать доступен каждому посреднику на маршруте. Настройки приватности и обещания поставщиков не гарантируют, что данные не будут прочитаны, поэтому компаниям важно контролировать путь запросов и проверять его с помощью тестовых учётных данных.
