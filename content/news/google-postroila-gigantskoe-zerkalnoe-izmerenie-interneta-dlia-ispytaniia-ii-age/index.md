---
lang: ru
title: Google построила гигантское «Зеркальное измерение» интернета для испытания ИИ-агентов в Chrome
teaser: Команда Chrome построила изолированную копию интернета — Mirror Dimension, или «Зеркальное измерение», — чтобы безопасно испытывать ИИ-агентов для работы в браузере. В ней есть сайты социальных сетей, магазинов и банковские панели, устроенные как настоящие. Агенты выполняют задачи в Chrome и сталкиваются со скрытыми атаками через промты. Google хочет открыть эту среду исследовательским командам внутри компании, а в дальнейшем сделать её реалистичнее.
published_at: '2026-11-19T17:09:10.969370+00:00'
listed_at: '2026-11-19T17:09:18.907891+00:00'
category: ai
score: 0.9
source: https://www.wired.com/story/google-built-a-giant-mirror-dimension-internet-to-test-its-chrome-ai-agents/
has_cover: true
cover_ref: 7161677041711139682
translation: /news/google-builds-a-copy-of-the-internet-to-test-chrome-ai-agents/
related:
- /news/issledovatel-anthropic-posle-vykhoda-kompanii-na-birzhu-pochti-vse-liudi-mogut-n/
- /news/anthropic-bet-v-kolokol-na-nasdaq-torgi-nachinaiutsia-posle-rekordnogo-ipo-delov/
- /news/sobstvennye-issledovateli-openai-teper-tseniat-svoi-ii-instrumenty-vyshe-chem-po/
- /news/superhuman-vnedriaet-svoego-assistenta-go-povsiudu/
- /news/muzykalnaia-industriia-avstralii-otvergla-predlozhenie-osvobodit-muzykantov-ot-s/
- /news/pangram-schel-99-otmechennogo-premiei-romana-peruanskogo-avtora-tekstom-ii-no-iz/
- /news/nvidia-zaintrigovala-ne-podav-obychnyi-otchet-v-sec/
- /news/modeli-anthropic-openai-i-google-bez-truda-naznachali-medikov-zhurnalistov-i-sda/
- /news/snapchat-razreshila-sozdavat-ar-linzy-s-pomoshchiu-ii-assistentov-vrode-claude-c/
- /news/prodavit-nenuzhnye-nikomu-data-tsentry-i-nadeiatsia-chto-puzyr-ii-ne-lopnet-tako/
- /news/ocr-modeli-otsifrovyvaiut-million-stranits-deshevle-130-za-18-mesiatsev-tseny-up/
- /news/esli-tekhnariam-prikhoditsia-uvolniatsia-chtoby-bit-trevogu-pora-bespokoitsia/
- /news/mistral-dogoniaet-konkurentov-s-vibe-desktop-poka-te-uzhe-upravliaiut-tselymi-op/
- /news/bolee-poloviny-elektroenergii-krupneishikh-data-tsentrov-ssha-daiut-gaz-i-ugol/
- /news/satia-nadella-obiasnil-zachem-predlozhil-60-tysiacham-sotrudnikov-microsoft-uiti/
- /news/hugging-face-napravliaet-zaprosy-k-modeliam-cherez-openrouter-vybiraia-luchshie/
- /news/na-fone-opasenii-iz-za-kiberatak-s-ii-satia-nadella-predupredil-mnogie-obekty-kr/
- /news/google-vypustila-gemini-4-neon-kodit-na-urovne-opus-5-5-a-tokeny-api-na-25-deshe/
- /news/chetvero-shkolnikov-iz-merilenda-podali-v-sud-posle-togo-kak-ii-prinial-paket-do/
- /news/voina-za-ii-chipy-v-ssha-nabiraet-oboroty-samym-nelepym-obrazom/
---

## Интернет для обучения агентов

Агентам, которые работают с сайтами, нужно уметь ориентироваться в открытом интернете и противостоять веб-атакам. Испытания в ограниченной среде дают лишь часть нужного опыта. Кроме того, модель может распознать проверку и вести себя иначе, чем при обычной работе. Но и выпускать неподготовленных агентов в открытый интернет рискованно.

Для этого команда Chrome и создала Mirror Dimension — разнообразную, но изолированную веб-среду под полным контролем Google. Впервые компания описала её в публикации в блоге. Внутри есть сайты и платформы, включая социальные сети, магазины и банковские панели. Они воспроизводят устройство и свойства настоящих веб-сервисов: агентам нужно выполнять задания в Chrome так же, как на обычных сайтах. Во время испытаний они также сталкиваются со скрытыми атаками через промты, проверяющими защиту.

Чарльз Цянь, инженер-программист команды безопасности ИИ в Chrome, объяснил, что заранее предсказать всё, с чем встретится агент, невозможно, а веб-среда враждебна. Пользователь может задать любой промт на любом сайте, поэтому проверять нужно широкий спектр ситуаций. По словам Цяня, агенты начинают лучше оценивать, какая информация действительно нужна для задания и когда следует остановиться и запросить подтверждение у пользователя.

## Как собрали среду

Создать Mirror Dimension было отдельной задачей: среда должна была быстро стать достаточно большой и разнообразной, чтобы передавать масштаб настоящего интернета. Команда Chrome задействовала множество ИИ-агентов для разработки сайтов и веб-приложений. Специальный инструмент координировал их работу над реалистичными сервисами и потоками данных — вплоть до ввода промокодов в интернет-магазинах и наполнения страниц социальных сетей.

Чтобы агенты могли работать именно в настоящем Chrome, исследователям пришлось обходить отдельные механизмы браузера. Это было необходимо для точного обучения: Chrome содержит множество проверок и защит, мешающих работе в искусственно созданной среде. Например, команда создавала поддельные веб-сертификаты, чтобы проходить проверки подлинности и обеспечить агентам обычный опыт работы в браузере.

Google подчёркивает, что такие обходы не сработали бы против обычных пользователей Chrome в открытом интернете. Они стали возможны благодаря привилегированному доступу исследователей: компания контролировала всю среду и сеть.

Испытываемые агенты-помощники для работы с сайтами, по словам исследователей, безвредны и не обладают возможностями для кибератак. Google планирует сделать Mirror Dimension доступной другим командам компании, чтобы больше исследователей могли тестировать системы в безопасной контролируемой среде.

Даг Тёрнер, директор по разработке в Google, рассказал, что компания делится подходом, чтобы его могли рассмотреть и внутренние, и внешние команды. Он назвал нынешнюю работу первым шагом и отметил, что Google продолжит вкладываться в этот способ обучения моделей. По мере усложнения моделей среду, по его словам, тоже придётся делать всё реалистичнее.

По оценке Dataist, Mirror Dimension позволяет испытывать браузерных агентов на сложных сценариях, не выпуская их в открытый интернет. Пока Google говорит о доступе для команд внутри компании и продолжении работы над средой; о более широком запуске не сообщается.
