---
lang: ru
title: Хакеры атакуют компьютеры с Windows через опаснейшую уязвимость
teaser: 'В серверном веб-приложении ASP.NET обнаружили уязвимость NemesIIS, которую хакеры используют для проникновения в облачную инфраструктуру организаций, кражи данных и установки вредоносных программ. Microsoft выпустила исправление во вторник и оценила опасность уязвимости в 9,8 балла из 10. Однако, по данным Huntress, затронуты уже как минимум 3247 серверов примерно в 2945 организациях. Установка обновления сама по себе не гарантирует безопасность: вредоносные файлы могут остаться в системе.'
published_at: '2026-12-11T19:07:32.931876+00:00'
listed_at: '2026-12-11T19:07:47.026872+00:00'
category: ai
score: 0.9
source: https://futurism.com/artificial-intelligence/staggering-exploit-microsoft-windows
recent_note: Кстати, [ФБР сообщало об атаках с помощью Artex](https://dataist.ai/news/fbr-s-pomoshchiu-artex-ai-khakery-vzlamyvali-seti-menee-chem-za-tri-chasa/) — теперь ИИ-инструмент применяют и против уязвимых серверов. Похоже, одних исправлений уже мало.
has_cover: true
cover_ref: 5522657145811847455
translation: /news/hackers-target-windows-systems-through-a-critical-vulnerability/
related:
- /news/komanda-qwen-predstavila-qwen-svg-ii-model-kotoraia-sozdaet-izobrazheniia-animat/
- /news/startap-v-dukhe-spacex-privlek-320-mln-na-okhlazhdenie-data-tsentrov/
- /news/data-tsentr-ilona-maska-v-tennessi-vybrasyvaet-shleif-zagriazneniia-vozdukha-zam/
- /news/10-let-ot-znakovoi-nauchnoi-raboty-do-milliona-obsledovanii-glaz-s-pomoshchiu-ii/
- /news/seks-narkotiki-i-dopusk-k-gostaine-chem-opasna-natsionalizatsiia-ii/
- /news/dolzhny-li-rukovoditeli-ii-kompanii-popadat-v-tiurmu-esli-ikh-tekhnologii-ispolz/
- /news/ii-vse-aktivnee-vnedriaiut-v-eko-no-pomogaet-li-on-neizvestno/
- /news/ii-vot-vot-porodit-nevidannoe-prezhde-neravenstvo-v-dokhodakh/
- /news/ii-agent-instinct-zapustil-sobstvennoe-prilozhenie-pered-udaleniem-iz-whatsapp/
- /news/issledovanie-swiss-re-pokazalo-khoroshie-rezultaty-waymo-no-kakikh-issledovanii/
- /news/aktsii-nvidia-polnostiu-rasteriali-rost-vyzvannyi-vozvrashcheniem-khuanga/
- /news/za-shumikhoi-vokrug-nvidia-teriaiutsia-glavnye-voprosy-o-chipovoi-voine-ssha-s-k/
- /news/anthropic-obnovila-otsenki-riskov-nesoglasovannosti-ii-i-avtomatizatsii-ii-razra/
- /news/inzhener-google-uvolilsia-nazvav-tempy-razvitiia-ii-bezrassudnymi/
- /news/anthropic-zapustila-claude-duet-bolee-chem-v-150-stranakh-bez-lista-ozhidaniia/
- /news/google-vypustila-gemini-transcribe-1-i-gemini-transcribe-live-1-nizhe-tseny-mens/
- /news/instinct-dobavila-svoego-ii-agenta-v-google-messages-s-podderzhkoi-rcs/
- /news/black-forest-labs-vypustila-flung-8b-svoiu-pervuiu-iazykovuiu-model-na-baze-tekh/
- /news/gemini-v-chrome-teper-avtomaticheski-primeniaet-sokhranennye-ii-navyki/
- /news/neirolekt-ponimaet-tolko-ii-i-eto-problema-dlia-liudei/
---

## Как работает атака

NemesIIS затрагивает ASP.NET — серверное веб-приложение Microsoft для создания сайтов и веб-приложений. Уязвимость обнаружила компания Searchlight Security.

После выхода исправления хакеры начали атаковать организации, которые ещё не установили обновление. По данным Ars Technica, для этого использовали ARTEX — инструмент для кибератак на основе ИИ-агентов. Ещё одна волна атак началась через восемь часов, после публикации дополнительных сведений об уязвимости.

Уязвимые серверы могут быть взломаны с помощью общедоступного эксплойта, который, по словам Уилла Дорманна, старшего главного аналитика уязвимостей в компании Tharros, срабатывает со стопроцентной надёжностью. Дорманн предупредил: если систему не обновили 8-го числа, её, вероятно, следует считать уже скомпрометированной.

Атакующие уже применяли уязвимость, чтобы запускать программы-вымогатели, похищать криптографические ключи и устанавливать бэкдоры для удалённого выполнения кода. Также они размещали программы для майнинга криптовалюты и крали конфиденциальные данные.

## Почему обновления недостаточно

Huntress сообщила как минимум о 3247 затронутых серверах примерно в 2945 организациях. Компания предупреждает, что реальный масштаб может быть больше: часть пострадавших организаций может пока не знать о взломе.

Даже после установки исправления Microsoft вредоносные компоненты могут сохраниться. Перезапуск IIS перезапускает рабочий процесс, но веб-оболочка остаётся файлом на диске. Она может запуститься снова, когда IIS обработает соответствующий запрос.

## ИИ в поиске уязвимостей

Searchlight Security сообщила, что использовала модели OpenAI Daybreak для проверки безопасности Microsoft Internet Information Services (IIS), в состав которого входит ASP.NET. Microsoft заявила, что не обнаруживала признаков эксплуатации уязвимости до её публичного раскрытия.

Этот случай добавился к другим примерам применения ИИ для поиска серьёзных ошибок. В октябре исследователи безопасности с помощью модели OpenAI обнаружили две уязвимости в PHP — другой важной интернет-технологии.

Специалисты спорят о том, как оценивать роль ИИ: он может находить уязвимости, которые иначе остались бы незамеченными или не стали бы пригодными для атак. Но мощные инструменты доступны и злоумышленникам, поэтому подобные уязвимости они могли бы обнаружить самостоятельно.

По оценке Dataist, случай с NemesIIS показывает, что обнаружение уязвимости и устранение последствий взлома — разные задачи: даже установленное исправление не удаляет вредоносные файлы, уже попавшие на сервер. А широкая доступность инструментов на основе ИИ ускоряет поиск уязвимостей как исследователями, так и злоумышленниками.
