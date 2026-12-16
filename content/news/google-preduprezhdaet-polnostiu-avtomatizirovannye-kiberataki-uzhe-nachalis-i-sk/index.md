---
lang: ru
title: 'Google предупреждает: полностью автоматизированные кибератаки уже начались и скоро резко участятся'
teaser: Группа анализа угроз Google (GTIG) впервые зафиксировала атаки, в которых поиск уязвимостей и их эксплуатация полностью автоматизированы — без участия человека. На открытом сервере работал ИИ-фреймворк exploit_agent, связанный с несколькими языковыми моделями. Система сравнивала код программ до и после установки исправлений, находила уязвимости, создавала эксплойты и запускала их. По данным сервера, оператор нацеливался на французские сайты в сферах СМИ, развлечений и образования; комментарии в конфигурационных файлах были написаны по-русски.
published_at: '2026-11-16T20:07:23.213141+00:00'
listed_at: '2026-11-16T20:07:38.085168+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/google-warns-that-fully-automated-cyberattacks-have-arrived-and-will-get-worse-fast/
has_cover: true
cover_ref: 9260586687075452928
translation: /news/google-warns-fully-automated-cyberattacks-have-begun/
related:
- /news/dzhensen-khuang-pytaetsia-vernut-sebe-kontrol-nad-nvidia/
- /news/openai-napravit-issledovatelei-po-bezopasnosti-izuchat-kak-ii-obkhodit-zashchitn/
- /news/anthropic-priznaet-ugrozy-chelovechestvu-no-spravitsia-li-ee-sistema-upravleniia/
- /news/moonshot-ai-perevodit-kimi-s-programmirovaniia-na-nauku-progress-v-testakh-zamed/
- /news/dzhensen-khuang-kak-utverzhdaetsia-namerenno-sozdaval-defitsit-videokart-radi-ro/
- /news/qwen4-max-ot-alibaba-konkuriruet-s-opus-5-5-gpt-6-i-kimi-k3-1-pro-predlagaia-gor/
- /news/doklad-nexus-project-algoritm-instagram-prodvigaet-antisemitskii-kontent/
- /news/hugging-face-i-openrouter-obedinilis-chtoby-uprostit-zapusk-modelei-s-otkrytymi/
- /news/tokeneconomizer-uchitsia-na-opyte-chtoby-ii-agenty-dlia-programmirovaniia-tratil/
- /news/novyi-ii-startap-dzhordana-belforta-tone-khochet-prodavat-kak-volk-s-uoll-strit/
- /news/nadezhnyi-ii-stroiat-ne-na-prognozakh-a-na-ogranicheniiakh/
- /news/claude-sozdaet-interaktivnye-saity-priamo-v-grafike-na-canvas-vozvrashchaia-epok/
- /news/audible-ispolzuet-ii-chtoby-pomoch-slushateliam-nakhodit-audioknigi/
- /news/ii-dlia-kompanii-srednego-biznesa-ne-umenshennaia-kopiia-korporativnogo-ii/
- /news/issledovanie-pod-egidoi-oon-modeli-ii-slaby-i-nenadezhny-v-voprosakh-klimatologi/
- /news/smogut-li-roboty-perenesti-operatsii-pri-insulte-v-udalennye-bolnitsy/
- /news/ssha-uzhestochaiut-eksportnyi-kontrol-nad-ii-chipami-chtoby-ne-dat-kitaiskim-kom/
- /news/byvshie-rukovoditeli-freshworks-privlekli-53-mln-chtoby-brosit-vyzov-salesforce/
- /news/apple-zapustila-prilozhenie-chtoby-izuchit-kak-liudi-ispolzuiut-ii-dlia-zdorovia/
- /news/indiiskii-startap-bharat-semi-privlek-24-mln-na-posevnom-raunde-i-metit-na-mirov/
---

## Как устроена система

О находке сообщает GTIG AI Threat Tracker. Обнаруженный сервер был доступен извне, а установленный на нём фреймворк `exploit_agent` обращался к нескольким языковым моделям. Он автоматизировал всю цепочку: анализировал изменения в программном коде после выхода исправлений, выявлял уязвимости, разрабатывал способы их эксплуатации и запускал атаки.

Комментарии на русском языке в файлах конфигурации позволяют предположить, что оператор говорит по-русски. Данные сервера также указывают на французские сайты в сферах СМИ, развлечений и образования как на цели атак.

## Скорость против скрытности

GTIG называет появление таких атак важным рубежом: впервые компания наблюдала полностью автоматизированный поиск уязвимостей и их эксплуатацию без участия человека. При этом автоматизация пока работает на скорость в ущерб скрытности. Атаки оставляют следы, которые могут помочь специалистам обнаружить их при расследовании.

По оценке Dataist, автоматизация уже охватила не только поиск уязвимости, но и запуск эксплойта. Однако обнаруженные следы дают специалистам возможность выявлять такие атаки; Google предупреждает, что подобные системы будут быстро развиваться.
