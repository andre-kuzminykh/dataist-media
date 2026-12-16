---
lang: ru
title: Google за год выпустила четыре варианта TPU, усиливая конкуренцию с Nvidia
teaser: 'Google добавила в линейку ускорителей восьмого поколения две системы: TPU 8tx для конфиденциальных вычислений и TPU 8i Max для задач, которым требуется много памяти. Вместе с ними компания впервые выпустила четыре системы TPU за год. Новые варианты построены на существующих процессорах, но используют другие конфигурации упаковки, сетей и памяти. Google также развивает программные инструменты, чтобы упростить переход на TPU и привлечь внешних заказчиков: сейчас их почти 100.'
published_at: '2026-11-09T13:10:48.283741+00:00'
listed_at: '2026-11-09T13:11:02.871899+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/google-ships-four-tpu-variants-in-one-year-as-it-ramps-up-competition-with-nvidia/
has_cover: true
cover_ref: 579650802039510497
translation: /news/google-released-four-tpu-variants-in-a-year-intensifying-competition-with-nvidia/
related:
- /news/u-ekspertov-est-partnery-hope-pomozhet-sokhranit-ikh-vmeste/
- /news/mogut-li-avtory-zashchititsia-ot-obvinenii-v-ispolzovanii-ii-s-pomoshchiu-servis/
- /news/klimaticheskie-preimushchestva-ii-poka-ne-dokazany/
- /news/baikery-i-zashchitniki-nasekomykh-obedinilis-protiv-novogo-data-tsentra-google/
- /news/poteriaet-li-dzhensen-khuang-post-dzheffri-zonnenfeld-iz-ielia-otsenivaet-shansy/
- /news/glava-microsoft-ai-gotov-priznat-za-ii-agentami-prava-esli-uvidit-ubeditelnye-do/
- /news/lovushka-effektivnosti-pochemu-optimizatsiia-vsego-podriad-mozhet-obernutsia-ser/
- /news/andrei-karpati-za-vykhodnye-sozdal-platformu-otobrannykh-video-s-pomoshchiu-clau/
- /news/uzhasno-chto-google-ne-daet-polzovateliam-prosto-otkliuchit-ii-obzory-google/
- /news/mozg-kak-kompiuter-metafora-sformirovala-sovremennyi-ii-no-mozhet-sbivat-s-tolku/
- /news/ifpi-predupredila-albanize-oslablenie-avtorskikh-prav-radi-ii-obernetsia-katastr/
- /news/mamdani-obvinil-google-v-tom-chto-kompaniia-ispolzuet-monopoliiu-chtoby-davit-na/
- /news/avtor-gorkogo-uroka-prigotovil-gorkii-urok-dlia-storonnikov-masshtabirovaniia-bo/
- /news/1-0-v-polzu-chelovechestva-na-vyborakh-v-ssha-ii-data-tsentry-i-bro-oligarkhiia/
- /news/ii-agentam-dlia-programmirovaniia-vse-eshche-nuzhna-ruchnaia-dorabotka-pochti-v/
- /news/modeli-mira-skoro-budut-povsiudu-chto-o-nikh-nuzhno-znat/
- /news/zasorenie-ii-britanskie-gosuchrezhdeniia-otbivaiutsia-ot-potoka-zhalob-napisanny/
- /news/goriachie-kholodilniki-lozhnaia-iadernaia-trevoga-i-krazha-6-mlrd-my-na-poroge-e/
- /news/po-memorandumu-razvedki-ssha-rukovoditelia-megaspeed-zaverbovali-sledit-za-glavo/
- /news/modeli-reshenii-vrode-jev-ne-obiasniaiut-svoi-otvety-kontekst-prikhoditsia-zadav/
---

## Новые конфигурации на прежних процессорах

TPU 8tx и TPU 8i Max предназначены для разных задач. Первая система рассчитана на работу с конфиденциальными данными, вторая — на приложения с высокими требованиями к памяти.

Google не меняет поколение чипов: обе системы построены на уже существующем кремнии. Компания меняет конфигурации — упаковку процессоров, сетевые подключения и объём памяти. Такой модульный подход, по замыслу Google, позволяет выпускать новые варианты оборудования за месяцы, а не годы.

## TPU 8tx защищает данные во время вычислений

TPU 8tx предназначена для компаний и государственных организаций, работающих с конфиденциальными данными. Обычно данные шифруют при хранении и передаче, но процессору необходимо расшифровать их в памяти, чтобы выполнять вычисления.

Google заявляет, что в TPU 8tx данные и веса моделей остаются защищёнными и изолированными даже во время обработки. Сопоставимую функцию для графических процессоров предлагает Nvidia в своей архитектуре конфиденциальных вычислений.

Система использует низколатентную сеть Boardfly, которую Google разработала для инференса в реальном времени. По данным компании, TPU 8tx должна снижать задержку до двух раз сильнее, чем TPU 8t. На одной системе предприятия смогут настраивать модели, сжимать большие модели в меньшие и обучать ИИ-агентов с помощью обучения с подкреплением, не перемещая конфиденциальные данные между кластерами.

## TPU 8i Max увеличивает память и вычислительную мощность

TPU 8i Max решает проблему ограниченной пропускной способности памяти. Она может становиться узким местом, когда ИИ-агенты одновременно обрабатывают большие кодовые базы или несколько часов видео.

Google разместила два чипа TPU 8i в одном корпусе. В том же формате стойки это даёт вдвое больше вычислительной мощности, памяти и пропускной способности памяти. За счёт этого система обеспечивает более высокую производительность на квадратный метр площади дата-центра.

```figure
src: fig_0.jpg
caption: С новыми дополнениями Google теперь предлагает четыре варианта TPUv8
source: "Источник: [the-decoder.com](https://the-decoder.com/google-ships-four-tpu-variants-in-one-year-as-it-ramps-up-competition-with-nvidia/)"
```

## Google упрощает переход на TPU

Google выпустила TorchTPU с открытым исходным кодом. Благодаря ему код для PyTorch должен запускаться на TPU с минимальными изменениями. Также поддерживаются популярные фреймворки для инференса vLLM и SGLang.

## Рынок инференса усиливает конкуренцию за чипы

Google всё активнее предлагает TPU внешним заказчикам, а не только использует их внутри компании. Сейчас у неё почти 100 внешних клиентов TPU.

Расширение линейки связано с ростом спроса на инференс — повседневную работу моделей. По мере распространения ИИ-приложений внимание смещается от дорогих запусков обучения к выполнению моделей. Специализированные чипы вроде TPU могут использовать преимущества своей архитектуры в таких задачах.

Свои ускорители также разрабатывают Amazon, Microsoft и OpenAI. Nvidia усилила предложение для инференса благодаря сделке с Groq, включающей найм сотрудников и лицензионное соглашение.

По оценке Dataist, Google расширяет TPU сразу в двух направлениях: предлагает решения для конфиденциальных вычислений и повышает производительность задач, ограниченных объёмом памяти. Однако для внешних заказчиков значение имеет и программная совместимость — TorchTPU и поддержка популярных фреймворков должны упростить переход на оборудование Google.
