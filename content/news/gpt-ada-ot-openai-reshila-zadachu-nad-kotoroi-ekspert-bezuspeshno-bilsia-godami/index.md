---
lang: ru
title: GPT-Ada от OpenAI решила задачу, над которой эксперт безуспешно бился годами
teaser: GPT-Ada, модель OpenAI из программы Voyager, за 48 часов самостоятельно создала бота для безлимитного техасского холдема один на один. По словам исследователя OpenAI Ноама Брауна, модель не получала указаний о том, как решать задачу. Во время работы она также нашла способ автоматически выбирать размеры ставок — над этой проблемой Браун безуспешно работал шесть лет в рамках докторского исследования. Даже упрощённая версия бота, работавшая на CPU, обыграла покерную обучающую программу GTO Wizard v3.
published_at: '2026-12-21T19:07:44.049599+00:00'
listed_at: '2026-12-21T19:07:59.831411+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/openais-gpt-ada-solves-a-research-problem-that-stumped-an-expert-for-years/
has_cover: true
cover_ref: 590760832371832354
translation: /news/gpt-ada-built-a-poker-bot-and-solved-a-years-long-research-problem-over-a-weeken/
related:
- /news/eshche-odin-sotrudnik-google-ushel-iz-za-slishkom-bystrogo-razvitiia-peredovykh/
- /news/issledovanie-ii-chatboty-blokiruiut-nezavisimuiu-proverku-riskov-dlia-psikhiches/
- /news/anthropic-obnovila-konstitutsiiu-claude/
- /news/earendil-vypustila-pi-roam-otkrytuiu-operatsionnuiu-sistemu-dlia-ii-agentov/
- /news/kak-raspoznat-moshennichestvo-s-ii-poka-ego-vse-trudnee-vyiavliat/
- /news/openai-schitaet-chto-perpleksiia-pomozhet-ogranichit-skorost-razvitiia-ii-no-iss/
- /news/ii-agent-instinct-teper-ishchet-tovary-na-amazon-no-dlia-oformleniia-zakaza-prid/
- /news/openai-otkliuchila-testovuiu-model-ta-sozdala-doch-ustroila-kollektivnuiu-svadbu/
- /news/2026-i-stal-godom-rukovoditelei-kotorykh-slishkom-vazhny-chtoby-uvolniat/
- /news/pochemu-na-etot-raz-amerikantsy-nevzliubili-data-tsentry/
- /news/google-priznala-v-udalennom-poste-otvety-ii-rushat-25-letnii-dogovor-poiska-s-ve/
- /news/teper-kazhdoe-deistvie-agenta-obkhoditsia-v-dengi-arkhitektura-opredeliaet-skolk/
- /news/rezhisser-diuny-zaiavil-chto-v-filme-net-ii/
- /news/dobro-pozhalovat-v-vulnapokalipsis-vse-chto-podkliucheno-k-internetu-mozhno-udal/
- /news/senat-ssha-odobril-novye-ogranicheniia-na-eksport-chipov/
- /news/timoti-shalame-zavershil-vypusk-snl-prizyvom-ustanovit-zashchitu-ot-riskov-ii/
- /news/zhutkaia-reklamnaia-kampaniia-pokazala-kak-zvuchali-by-razgovory-roditelei-s-det/
- /news/martin-kasado-iz-a16z-tak-preuspel-v-ii-chto-stroit-sobstvennyi-mir-dikogo-zapad/
- /news/glava-microsoft-satia-nadella-ii-pomogaet-kiberatakuiushchim-i-trebuet-ot-labora/
- /news/obespokoennye-kreditory-po-soobshcheniiam-zakryvaiut-dlia-openai-dostup-k-piatil/
---

## Как GPT-Ada выбирала ставки

Покерные боты обычно рассматривают лишь несколько заранее заданных размеров ставок, чтобы экономить вычислительные ресурсы. GPT-Ada автоматизировала этот выбор: она использовала градиенты ценностной сети бота, которая оценивает ожидаемый выигрыш, и оптимизировала набор размеров ставок для анализа.

```figure
src: fig_0.jpg
caption: "На дистанции более 50 000 раздач покерный бот OpenAI Tidal7c постепенно увеличивал свой выигрыш в игре против GTO Wizard v2 и обыграл его с перевесом 2,1 bb/100, согласно Ноаму Брауну"
source: "Источник: [the-decoder.com](https://the-decoder.com/openais-gpt-ada-solves-a-research-problem-that-stumped-an-expert-for-years/)"
```

В тестах упрощённая версия нового бота на CPU обыграла GTO Wizard v3 — покерную обучающую программу. Сам бот создавался для безлимитного техасского холдема один на один.

## Опыт Ноама Брауна

Браун — один из ведущих исследователей рассуждений в OpenAI; он участвовал в работе над прорывом, связанным с моделями серии o. Ранее он разработал Libratus и Pluribus — первые покерные ИИ, которые обыграли профессиональных игроков. Он также работал над ИИ Meta для игры Diplomacy под названием CICERO.

По оценке Брауна, новый бот — сильнейший на данный момент для этого формата покера. Ещё в январе GPT-5.2 и Opus 4.5 не справлялись даже с более простыми частями задачи.

Исследователь сравнивает нынешние способности GPT-Ada к научной работе с математическими способностями языковых моделей в начале года. Он считает возможным, а может быть, и вероятным, что развитие ИИ в исследованиях пойдёт по схожей с математикой траектории.

По оценке Dataist, в этой работе примечательна способность GPT-Ada не только создать бота, но и самостоятельно найти решение исследовательской задачи, над которой Браун работал шесть лет. Однако выводы о развитии ИИ в исследованиях пока основаны на одном описанном примере.
