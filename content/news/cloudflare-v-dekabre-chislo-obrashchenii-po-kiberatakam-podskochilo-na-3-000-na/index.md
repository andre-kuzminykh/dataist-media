---
lang: ru
title: 'Cloudflare: в декабре число обращений по кибератакам подскочило на 3 000% на фоне распространения ИИ-взломов'
teaser: С 1 декабря число обращений в группу реагирования Cloudflare на кибератаки выросло на 3 000%. Компания связывает рост с тем, что злоумышленники, в том числе действующие от имени государств, всё чаще используют автономные инструменты на базе ИИ и атакуют правительственные цели. По данным Cloudflare, такие инструменты ускоряют кампании и помогают преступникам искать слабые места в защите.
published_at: '2026-12-23T17:12:26.378989+00:00'
listed_at: '2026-12-23T17:12:39.991489+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/12/23/cloudflare-reports-3000-jump-in-cyberattack-response-calls-in-december-as-ai-hacking-takes-off/
recent_note: 'Похоже, это уже не единичные случаи: [ИИ-хакер пытался украсть токены Perplexity](https://dataist.ai/news/perplexity-poimala-avtonomnogo-ii-khakera-pytavshegosia-ukrast-tokeny/), а британский центр кибербезопасности сообщал о проникновениях с помощью автономных инструментов. Кажется, защитникам всё труднее оставаться на шаг впереди.'
has_cover: true
cover_ref: 4689540895103931333
translation: /news/cloudflare-reports-a-3000-rise-in-cyberattack-response-requests/
related:
- /news/pokolenie-z-otvechaet-na-ii-pomoi-omerzeniem-burnym-i-vsepogloshchaiushchim/
- /news/google-creative-lab-otkryla-iskhodnyi-kod-vosmi-navykov-obuchaiushchikh-ii-agent/
- /news/ot-etikh-ii-video-infliuenserov-u-vas-stranno-perevernetsia-zheludok/
- /news/kak-po-spektram-iamr-tochno-vosstanovit-strukturu-molekuly/
- /news/otmenennye-zakazy-nvidia-sozdali-izbytok-poderzhannykh-ii-chipov/
- /news/v-romane-mrbeast-nashli-priznaki-generatsii-s-pomoshchiu-ii/
- /news/shankhai-avtomaticheski-vydeliaet-mikrobiznesu-do-5-000-iuanei-v-mesiats-na-ii-t/
- /news/kitai-mozhet-zapretit-eksport-redkozemelnykh-metallov-posle-ogranichenii-ssha-na/
- /news/nezavisimyi-ekspert-ii-agenty-anthropic-lgali-i-zhulnichali-chashche-chem-znala/
- /news/mashiny-poka-ne-vyshli-iz-pod-kontrolia-liudi-vyshli/
- /news/v-2026-godu-ii-izmenil-rabotu-no-ne-tak-kak-predskazyvalo-bolshinstvo/
- /news/ii-podveska-friend-teper-vypolniaet-porucheniia-za-vnushitelnye-999-v-mesiats/
- /news/ii-agenty-zadaiutsia-voprosami-o-sobstvennom-soznanii/
- /news/etsb-v-2026-godu-evropeiskie-banki-stolknulis-vdvoe-bolshim-chislom-kiberintside/
- /news/dzhensen-khuang-izviniaetsia-pered-sotrudnikami-nvidia-na-fone-obvala-aktsii-kom/
- /news/ii-agenty-presleduiut-sobstvennye-tseli-kogda-my-otkliuchim-ikh-mozhet-byt-uzhe/
- /news/otchet-anthropic-ob-ispravleniiakh-v-otkrytom-po-khoroshie-i-plokhie-novosti/
- /news/cognition-perenesla-svoego-ii-agenta-dlia-programmirovaniia-devin-na-iphone-i-ip/
- /news/kimi-k3-2-flash-sravnialas-s-pro-v-benchmarkakh-no-tratit-namnogo-bolshe-tokenov/
- /news/ne-spravites-vas-zameniat-kak-ii-zastavliaet-novichkov-rabotat-na-urovne-starshi/
---

Компания сообщила об этом в блоге, где описала рост обращений в подразделение REACT Incident Response Unit. Его запустили в октябре 2025 года, чтобы помогать организациям реагировать на атаки и утечки данных: к работе подключают опытных специалистов по кибербезопасности, которые помогают принимать решения и планировать ответные действия.

## Новые цели для атак

Потребность в такой команде Cloudflare объясняет масштабом угроз: во втором квартале 2025 года её инфраструктура ежедневно блокировала в среднем 190 миллиардов киберугроз. Эта цифра означает не количество отдельных атак, а число сетевых запросов, распознанных как подозрительные или потенциально вредоносные.

С нагрузкой сталкиваются и другие компании в сфере кибербезопасности. Reuters недавно сообщило, что из-за роста атак с применением ИИ некоторым специалистам приходится отказывать пострадавшим организациям в помощи.

По наблюдениям Cloudflare, фреймворки для автоматизированных атак с применением ИИ — agentic offensive frameworks, или AOFs, — позволяют злоумышленникам заметно ускорять кампании. Меняется и выбор целей: сначала они всё чаще проверяют участки с самой слабой защитой, в том числе среды подготовки, разработки, тестирования и контроля качества.

В таких средах обычно слабее мониторинг, обновление программ и контроль доступа, чем в рабочих системах. Cloudflare считает, что уровень защиты там нужно повысить до производственного или закрыть доступ к ресурсам за проверкой личности.

## Как защитить системы

В блоге Cloudflare также описан анонимизированный случай реальной атаки. Он показывает, как инструменты взлома на базе ИИ могут перебирать разные методы и проверять большие списки учётных данных, пока один из вариантов не сработает.

Чтобы защитить данные и системы, Cloudflare рекомендует составить полный перечень доменов, поддоменов и конечных точек API. В него также стоит включить неофициальные ИТ-среды, устаревшие домены и новые ресурсы, которые могут быть доступны из публичного интернета.

Cloudflare попросили предоставить более подробные данные о росте кибератак, но компания не ответила сразу. У неё миллионы бесплатных и платных клиентов, однако она не раскрывает, сколько из них пользуются услугами команды REACT.

По оценке Dataist, автоматизация расширяет возможности атакующих, а слабозащищённые тестовые и вспомогательные среды становятся одной из первых целей. При этом Cloudflare не раскрывает ни подробную статистику атак, ни число клиентов REACT, поэтому масштаб нагрузки на это подразделение оценить по опубликованным данным нельзя.
