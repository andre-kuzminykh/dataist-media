---
lang: ru
title: Codex управляет браузером и рабочим столом, самостоятельно создавая и тестируя веб-приложения
teaser: OpenAI добавила ИИ-агенту для программирования Codex возможность управлять браузером и рабочим столом в Codex Cloud. Теперь он может самостоятельно собирать и проверять веб-приложения, испытывать новые функции и воспроизводить ошибки. Задачи продолжают выполняться на виртуальной машине OpenAI, даже если пользователь закроет ноутбук. За работой можно следить в реальном времени, готовое приложение — открыть по приватной ссылке, а к виртуальной машине — подключиться по SSH.
published_at: '2026-12-01T15:07:45.425719+00:00'
listed_at: '2026-12-01T15:08:01.550830+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/codex-gains-browser-and-desktop-control-letting-it-build-and-test-web-apps-autonomously/
recent_note: Недавно OpenAI [создала Performance Factory на базе Codex](https://dataist.ai/news/ekskliuziv-openai-predstavila-performance-factory-sistemu-na-baze-codex-kotoraia/) — систему, которая расследует регрессии производительности и помогает их устранять.
has_cover: true
cover_ref: 3732591651995307059
translation: /news/codex-can-control-a-browser-and-desktop-in-the-cloud/
related:
- /news/foodmarble-privlekla-89-mln-chtoby-izuchat-mikrobiom-kishechnika-s-pomoshchiu-dy/
- /news/ii-agenty-netomi-adx-studio-podstraivaiut-sait-brenda-pod-kazhdogo-klienta/
- /news/youtube-ispolzoval-ii-chtoby-sdelat-vash-godovoi-recap-po-nastoiashchemu-lichnym/
- /news/openai-s-trudom-zakryvaet-raund-na-20-mlrd-investorov-smushchaiut-otsenka-kompan/
- /news/pochemu-vsekh-tak-korezhit-devid-fincher-zashchishchaet-ispolzovanie-ii-v-the-fu/
- /news/nvidia-predstavila-kyber-galaxy-72-gpu-rubin-otpraviatsia-na-solnechnykh-sputnik/
- /news/kaliforniiskii-zashchitnik-prav-potrebitelei-rokhit-chopra-vzialsia-za-chat-boty/
- /news/indiia-vozglavila-raund-soket-na-27-mln-posle-togo-kak-venchurnye-fondy-otvernul/
- /news/britanskii-ii-startap-aries-global-privlek-500-mln-ot-general-catalyst-bez-razmy/
- /news/v-anglii-razmestiat-ekspertov-po-ii-chtoby-obedinit-rabotu-gossluzhb/
- /news/kanada-preduprezhdaet-nekotorye-gosudarstvennye-saity-mogut-otkliuchit-posle-vyi/
- /news/ii-agenty-privodiat-samyi-ubeditelnyi-dovod-v-polzu-gibridnogo-oblaka/
- /news/gigabyte-servery-nvidia-obnaruzhennye-po-soobshcheniiam-smi-v-kitae-otpravili-v/
- /news/nvidia-uzhestochaet-kontrol-za-chipami-novye-rukovoditeli-i-obiazatelnyi-monitor/
- /news/tramp-negoduet-nikto-ne-nazyvaet-ii-ego-nelepym-novym-imenem/
- /news/anthropic-predpolozhitelno-ispolzovala-claude-chtoby-naiti-vozmozhnuiu-uiazvimos/
- /news/google-otstupila-ot-spornogo-pravila-obucheniia-ii-na-polzovatelskikh-dannykh/
- /news/openai-predpochla-by-vovse-ne-sozdavat-sverkhintellekt-chem-dopustit-chtoby-on-o/
- /news/rabotaet-li-reklama-v-chatgpt-chto-pokazyvaiut-pervye-dannye/
- /news/deliia-smit-prisoedinilas-k-kampanii-protiv-data-tsentra-v-norfolke-za-ps12-mlrd/
---

## Как Codex проверяет приложения

В демонстрационном ролике Codex создал двумерную игру-файтинг и проверил её в браузере, открытом в формате смартфона. Другой сценарий связан с обращениями в поддержку: Codex получает сборку продукта и шаги для воспроизведения проблемы, затем исследует её с помощью браузера и рабочего стола.

Подписчики Plus, Pro и Business могут запускать стандартную среду из веб-приложения или настольной программы даже без репозитория. Однако, согласно документации, доступ к браузеру и рабочему столу есть не во всех облачных задачах.

## Другие обновления Codex Cloud

После DevDay OpenAI также расширила поддержку Codex Cloud:

```cards
- Репозитории GitLab и GitHub Enterprise Cloud.
- Доступ через Tailscale к внутренним базам данных.
- Краткосрочные учётные данные через OIDC.
```

OpenAI впервые показала повторно используемые облачные среды на DevDay в конце сентября. На локальных компьютерах Codex поддерживает управление компьютером с апреля.

По оценке Dataist, управление браузером и рабочим столом позволяет Codex проверять результат работы в среде, где запускается приложение, и воспроизводить ошибки по заданным шагам. При этом функция доступна не для всех облачных задач, а сроки её распространения на остальные задачи OpenAI не указала.
