---
lang: ru
title: Агент Muse от Meta даёт каждому пользователю полноценный облачный компьютер с Ubuntu Linux
teaser: 'Каждый пользователь Muse получает бесплатный полноценный компьютер в облаке с собственной системой Ubuntu Linux. На нём можно устанавливать программы, писать и компилировать код, пользоваться интернетом и выполнять почти любые задачи, которые обычно делают на домашнем компьютере. По словам Дэвида Синглтона, вице-президента по разработке Meta Superintelligence Labs и бывшего технического директора Stripe, среда специально создана как полноценная рабочая машина. Похожие возможности, вероятно, есть и у ChatGPT: недавно пользователи обнаружили, что его режим Work запускает виртуальную машину с 15 ГБ оперативной памяти и более чем девятью ядрами процессора.'
published_at: '2026-09-25T13:14:44.678221+00:00'
listed_at: '2026-09-25T13:14:55.803901+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/metas-muse-agent-gives-every-user-a-full-cloud-computer-running-ubuntu-linux/
has_cover: true
cover_ref: 14316521002380164
translation: /news/meta-gives-every-muse-user-a-cloud-computer/
robots: max-image-preview:large
related:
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
- /news/glava-elevenlabs-o-marzhe-srokakh-ipo-i-priznanii-klientam-oni-govoriat-s-botom/
- /news/prismml-perenosit-svoi-kompaktnye-iazykovye-modeli-na-umnye-ochki-s-chipami-qual/
- /news/muse-charm-ot-meta-pokhozh-na-tamagochi-no-vpisyvaetsia-v-kuda-bolee-novyi-trend/
- /news/google-testiruet-kak-gemini-budet-zvonit-v-kompanii-vmesto-vas/
- /news/muzyka-na-venchurnom-rynke-vse-eshche-igraet-vot-gde-ostalis-stulia/
- /news/proekt-google-suncatcher-natselen-na-orbitalnye-data-tsentry-dlia-ii-na-solnechn/
- /news/novosti-avstralii-paterson-o-vzlome-ii-obiavili-nesluchaino-zumery-kopiat-na-dom/
- /news/stoimost-dostizheniia-rezultata-v-ii-padaet-bystree-chem-u-liuboi-prezhnei-tekhn/
---

## Sentinel следит за угрозами внутри ячейки

По словам Синглтона, «Muse Secure VM» отделяет рабочее пространство от чувствительных компонентов системы. Пользователь и его ИИ-агент работают внутри «Runtime Cell» — ячейки, где действия не ограничены. За чувствительными операциями из-за её пределов следит процесс «Sentinel». Там же, вне ячейки, хранятся пароли и учётные данные.

«Runtime Cell» получает собственную корневую файловую систему, отделённую от системы-хоста. Синглтон утверждает, что даже при попытке исследовать окружение пользователь не получит привилегированный доступ к инфраструктуре Meta или данным других пользователей. Архитектура также защищает от атак с внедрением промтов.

Meta специально сделала содержимое «Runtime Cell» полностью прозрачным. Пользователь может увидеть любой файл — от системных файлов Debian до бинарных файлов, на которых работает Muse внутри ячейки. Вкладка Library включает встроенный файловый менеджер, а созданные Muse файлы Markdown, которые агент использует во время рассуждений над ответами, тоже доступны для просмотра.

Meta добавила и классический интерфейс файлового менеджера — по нынешним меркам он выглядит неожиданно техническим. Пользователи без специальных знаний могут открыть «Settings > Data controls > Download your agent data» и выгрузить свои данные.

## Muse неожиданно набирает популярность

За первую неделю приложение привлекло более 500 000 пользователей и поднялось на первое место в Apple App Store. На Meta Connect 2026 компания добавила видеочаты в реальном времени, отдельные адреса электронной почты и возможность управлять приложениями для Mac.

Meta одной из первых включилась в гонку ИИ со своими моделями Llama, но не смогла угнаться за передовыми моделями OpenAI и Anthropic. С Muse компания делает ставку на продукт с широким охватом, а не на модель, которая лучше остальных.

```video outside
embed: "https://www.youtube-nocookie.com/embed/_E9c5P4EyhU"
title: видео
source: "Источник: [the-decoder.com](https://the-decoder.com/metas-muse-agent-gives-every-user-a-full-cloud-computer-running-ubuntu-linux/)"
```
