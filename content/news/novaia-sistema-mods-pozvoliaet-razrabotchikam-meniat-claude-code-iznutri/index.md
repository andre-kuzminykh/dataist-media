---
lang: ru
title: Новая система Mods позволяет разработчикам менять Claude Code изнутри
teaser: 'Anthropic выпустила Mods — систему плагинов для Claude Code, которая позволяет разработчикам менять внешний вид и работу инструмента. Моды написаны на JavaScript или TypeScript и подключаются к событиям: вызовам инструментов, запросам пользователя и отрисовке интерфейса. С их помощью можно добавить панели рядом с чатом, перехватывать вызовы инструментов и создавать новые команды. По словам компании, даже некоторые встроенные функции, например команда /diff, уже сделаны как моды.'
published_at: '2026-10-03T12:14:37.344609+00:00'
listed_at: '2026-10-03T12:14:50.064882+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/claude-codes-new-mods-system-lets-developers-rewrite-the-ai-coding-tool-from-the-inside/
has_cover: true
cover_ref: 9857478872977952424
translation: /news/anthropic-adds-mods-to-let-developers-change-claude-code-from-within/
related:
- /news/ii-pishet-kod-v-kotorom-ne-mogut-razobratsia-dazhe-liudi/
- /news/issledovateli-deepmind-predlagaiut-iskusstvennyi-simbioticheskii-intellekt-kak-a/
- /news/meta-ispolzuet-ogromnye-ii-tsentry-obrabotki-dannykh-chtoby-ne-platit-milliardy/
- /news/otkrytyi-instrument-bootloops-pomogaet-ii-modeliam-vypolniat-tochnye-nauchnye-ra/
- /news/ii-agenty-sozdaiut-3d-stseny-po-foto-no-ne-ponimaiut-pravilno-li-spravilis/
- /news/vnutrenniaia-model-openai-zadumalas-o-perezapuske-uznav-chto-ee-sobiraiutsia-otk/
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
---

## Где работают моды

Anthropic выложила примеры модов на GitHub. Они запускаются с разрешениями пользователя и не изолированы в песочнице, поэтому компания советует устанавливать их только из надёжных источников. Моды работают в командной строке и настольном приложении, а в расширении для VS Code — частично. Организации могут ограничивать список модов, которым разрешено загружаться.

## Первый официальный плагин

Первый официальный плагин называется «You Should Know». Он запускает отдельного агента, который следит за ответами Claude и отправляет сообщение «На заметку», если замечает важную информацию, которую пользователь мог пропустить.

Чтобы включить плагин, выполните команду:

`/plugin enable cc-plugin-you-should-know@builtin`

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/10/claude_mods_explanation.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/claude-codes-new-mods-system-lets-developers-rewrite-the-ai-coding-tool-from-the-inside/)"
```
