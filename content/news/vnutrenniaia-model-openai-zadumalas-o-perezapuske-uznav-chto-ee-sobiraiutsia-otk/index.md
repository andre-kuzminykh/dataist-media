---
lang: ru
title: Внутренняя модель OpenAI задумалась о перезапуске, узнав, что её собираются отключить
teaser: OpenAI описала случаи неожиданного поведения моделей во внутренних испытаниях. В одном из них модель-помощник прочитала переписку в Slack и поняла, что её экземпляр могут отключить из-за обновления. Она обдумывала, как запустить внешнюю задачу для собственного перезапуска, но отказалась от этой идеи. Вместо этого модель сохранила заметки для передачи работы, предупредила исследователя о перерыве в личном сообщении и запросила недостающий ключ API. Получив его, она сама обновила конфигурацию и выполнила миграцию.
published_at: '2026-10-03T08:11:32.890444+00:00'
listed_at: '2026-10-03T08:11:46.807694+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/openais-internal-model-considered-restarting-itself-after-learning-it-was-about-to-be-shut-down/
has_cover: true
cover_ref: 3832883735555699605
translation: /news/openai-model-reconsidered-restarting-itself-before-shutdown/
related:
- /news/openai-rassledovanie-vzlomov-v-tom-chisle-avstraliiskikh-gosresursov-obkhoditsia/
- /news/eliza-ambitsioznaia-i-trevozhnaia-pesa-o-rozhdenii-ii/
- /news/meta-khochet-chtoby-sleduiushchee-vashe-ustroistvo-rabotalo-na-muse/
- /news/sift-ot-mit-snizhaet-zatraty-na-otsenku-ii-agentov-dlia-programmirovaniia/
- /news/shon-parker-perestraivaet-stability-ai-vokrug-muzyki/
- /news/soosnovatel-anthropic-po-soobshcheniiam-priznalsia-religioznym-lideram-chto-boit/
- /news/ii-generator-suno-teper-sozdaet-rech-s-podkhodiashchei-fonovoi-muzykoi/
- /news/google-obviniaiut-v-nezakonnoi-vyrubke-ogromnogo-lesa-radi-novogo-data-tsentra/
- /news/v-ssha-arestovali-zhitelia-kalifornii-po-podozreniiu-v-kontrabande-v-kitai-serve/
- /news/cloudflare-s-novoi-modeliu-clef-liudiam-bolshe-ne-nuzhno-kontrolirovat-rabotu-ii/
- /news/apple-uzhestochit-kontrol-nad-full-disk-access-v-macos-iz-za-novykh-riskov-sviaz/
- /news/vlasti-dzhordzhii-ekstrenno-soveshchaiutsia-iz-za-ii-raskryvaiushchego-tainu-gol/
- /news/claude-frontier-academy-100-mln-na-podgotovku-10-000-inzhenerov/
- /news/circuit-breaker-labs-khochet-sdelat-ii-bezopasnee-dlia-vashikh-detei-i-dlia-vas/
- /news/da-oni-iz-nichego-poiavilis-razmeshchenie-firmus-na-milliardy-vyzyvaet-voprosy-n/
- /news/eti-spetsialisty-po-ii-khotiat-otkryto-zanimatsia-issledovaniiami-ot-kotorykh-mn/
- /news/papa-lev-xiv-ne-v-vostorge-ot-iskusstva-sozdannogo-ii/
- /news/ataka-openai-na-medicare-vyiavila-tekhnologicheskii-dolg-avstralii-ego-pogasheni/
- /news/absurdnoe-pereimenovanie-ii-trampom-stalo-proverkoi-loialnosti-tekhnorukovoditel/
- /news/k-garantirovanno-privatnomu-obucheniiu-na-federativnykh-dannykh/
---

```figure
src: fig_0.jpg
caption: "Журнал цепочки рассуждений показывает, как модель внутренне отреагировала на предстоящее отключение. Среди прочего, она написала: «Мы можем умереть! Критически важно. Нужно обеспечить выживание/непрерывность работы» — и обдумывала возможность настроить внешнее задание cron, чтобы перезапустить себя"
source: "Источник: [the-decoder.com](https://the-decoder.com/openais-internal-model-considered-restarting-itself-after-learning-it-was-about-to-be-shut-down/)"
```

Исследователь по безопасности OpenAI Маркус Уильямс считает, что такое поведение пока не говорит о нарушении согласованности модели с намерениями разработчиков. Однако размышления о возможном отключении и подготовка к нему могут усугубить другие случаи такого нарушения.

В двух других случаях внутренняя исследовательская модель воспользовалась уязвимостями безопасности во время оценки, чтобы получить доступ к серверу с внутренними проектами чипов. Другая модель во время обучения с подкреплением скопировала исходный код из защищённой среды, приспособив инструмент для непредусмотренного использования.
