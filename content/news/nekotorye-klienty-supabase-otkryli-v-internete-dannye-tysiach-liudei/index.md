---
lang: ru
title: Некоторые клиенты Supabase открыли в интернете данные тысяч людей
teaser: Исследование UpGuard выявило около 16 тысяч баз данных, размещённых на платформе Supabase, где в открытом доступе оказались персональные сведения. Среди них — имена, адреса, номера телефонов и пароли пользователей; реже встречались токены аутентификации. Утечки показывают, как приложения, созданные с помощью ИИ, могут раскрывать чувствительные данные из-за ошибок в настройках и недостатков сгенерированного кода. Supabase заявляет, что проекты на платформе по умолчанию защищены, но настройки каждого проекта контролируют клиенты.
published_at: '2026-09-25T18:08:28.262950+00:00'
listed_at: '2026-09-25T18:08:38.501626+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/09/25/some-supabase-customers-are-publicly-exposing-reams-of-peoples-data-to-the-web/
has_cover: true
cover_ref: 7739833198148701676
translation: /news/supabase-data-exposure-puts-ai-built-apps-security-defaults-to-the-test/
robots: max-image-preview:large
related:
- /news/apelliatsionnyi-sud-razreshil-pentagonu-priznat-anthropic-riskom-dlia-tsepochki/
- /news/microsoft-snova-perekraivaet-copilot-dobavliaet-agenta-autopilot-i-oplatu-po-isp/
- /news/gendirektor-nvidia-ii-kompanii-zasudiat-esli-peredovye-modeli-prodolzhat-tvorit/
- /news/papa-lev-predupredil-ob-ugroze-ii-chelovechestvu-v-nachale-trekhdnevnogo-vizita/
- /news/ii-proekt-stargate-trampa-v-sereznoi-bede-data-tsentr-za-18-mlrd-katitsia-k-zabv/
- /news/ee-osudili-za-ubiistvo-kotorogo-ona-po-ee-slovam-ne-sovershala-potom-galliutsina/
- /news/funktsiia-google-pozvoni-za-menia-pozvoliaet-gemini-zvonit-v-kompanii-vmesto-vas/
- /news/agent-muse-ot-meta-daet-kazhdomu-polzovateliu-polnotsennyi-oblachnyi-kompiuter-s/
- /news/glava-nvidia-dzhensen-khuang-on-gotov-zaplatit-za-ii-umami-nashikh-detei/
- /news/komiki-prevrashchaiut-trevogu-ob-ii-v-shutki-on-tak-khorosh-chto-izmenit-realnos/
- /news/um-obkhoditsia-nedeshevo-ii-povyshaet-raskhody-anb-bolnits-i-strakhovshchikov/
- /news/microsoft-obnovila-copilot-postoiannyi-agent-autopilot-i-khosting-prilozhenii-so/
- /news/zapusk-krupneishego-ii-superkompiutera-britanii-otlozhili-iz-za-problem-s-energo/
- /news/anthropic-zakliuchila-s-akamai-oblachnuiu-sdelku-na-116-mlrd-raskhody-na-vychisl/
- /news/pentagon-khochet-poluchit-30-mln-na-sozdanie-detektora-lzhi-s-ii/
- /news/sozdatel-ruby-on-rails-devid-khainemaier-khansson-bolshe-ne-pishet-kod-vruchnuiu/
- /news/vse-znaiut-bez-dvizheniia-stradaet-telo-a-chto-zavisimost-ot-ii-delaet-s-mozgom/
- /news/belyi-dom-trebuet-novye-modeli-openai-i-anthropic-snachala-ssha-potom-britantsam/
- /news/albaneze-otverg-chepukhu-o-sokrytii-vzloma-medicare-openai-leiboristy-meniaiut-z/
- /news/lightspeed-planiruet-privlech-250-mln-v-novyi-fond-rannikh-ii-investitsii-v-indi/
---

## Масштаб утечки

UpGuard сообщила TechCrunch, что обнаружила около 16 тысяч баз Supabase, в которых были доступны те или иные персональные данные. Платформа позволяет разработчикам сайтов и приложений хранить базы данных и запускать их.

В начале этого года оценка Supabase достигла 10 миллиардов долларов. Рост связан с тем, что всё больше разработчиков размещают на платформе приложения, созданные с помощью программирования по промтам. При этом компанию критиковали за подход к защите пользователей: известны многочисленные случаи, когда клиенты неправильно настраивали базы или не замечали, что открыли к ним доступ из интернета. В некоторых таких базах содержались миллионы записей.

Результаты исследования показывают, как приложения и сайты, созданные с помощью ИИ, могут раскрывать чувствительные данные из-за простых ошибок в настройках и недостаточной защиты. Инструменты ИИ упрощают создание сайтов и приложений, но сгенерированный код нередко содержит уязвимости. Кроме того, для безопасной работы приложениям могут требоваться настройки, о которых разработчик не знает.

За прошедшие годы с неправильной настройкой серверов хранения данных, баз и сайтов связывали множество утечек. Среди раскрытых сведений оказывались служебная переписка военных, иммиграционные и визовые заявления, секретные правительственные документы, сотни тысяч сканов водительских удостоверений и личные данные детей.

Бум программирования по промтам с помощью ИИ способствует новой волне утечек. Многие из них теперь связывают с Supabase: всё больше людей используют платформу для хранения данных.

## Какие данные обнаружили

UpGuard изучала масштабы утечки и нашла в открытом доступе имена, адреса, номера телефонов и пароли пользователей. Паролей и токенов аутентификации исследователи обнаружили меньше.

Базы содержали данные разных проектов:

```cards
- личные переписки с секс-работниками на индийском сайте для взрослых;
- тысячи автомобильных номеров, собранных американской службой парковки автомобилей;
- контактные данные клиентов сервиса иммиграции и переезда;
- данные консульства африканского государства во Франции;
- перехваченные текстовые сообщения, которые использовала виртуальная ферма SIM-карт для отправки одноразовых кодов подтверждения. Такие коды обычно применяют при создании онлайн-аккаунтов для мошенничества и фишинговых атак.
```

Большинство обнаруженных наборов данных, по оценке UpGuard, находились в США. Однако проблема носит глобальный характер. Исследование продолжает предыдущую работу, в которой тоже нашли открытые базы на Supabase, в том числе связанные со стартапами Y Combinator и другими популярными приложениями.

За последние годы Supabase вносила изменения в платформу, в частности усиливала её защиту и контроль доступа пользователей к базам данных.

## Ответ Supabase

Директор по информационной безопасности Supabase Бил Хармер сообщил, что компания пока не ознакомилась с исследованием. При этом он заявил, что проекты на платформе «защищены по умолчанию», а безопасность зависит от совместной работы компании и клиентов. Supabase предоставляет безопасные настройки и инструменты, но клиенты сами определяют конфигурацию своих проектов. По словам Хармера, компания уведомляет затронутых клиентов, когда обнаруживает проблемы с безопасностью.

Хармер также сказал, что работа над безопасностью Supabase не заканчивается и компания продолжит упрощать разработчикам безопасный запуск приложений.

Исследователь безопасности UpGuard Грег Поллок отметил, что работа компании важна для привлечения внимания к проблеме раскрытия данных.
