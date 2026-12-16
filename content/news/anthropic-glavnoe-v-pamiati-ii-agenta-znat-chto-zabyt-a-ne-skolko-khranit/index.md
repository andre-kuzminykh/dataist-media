---
lang: ru
title: 'Anthropic: главное в памяти ИИ-агента — знать, что забыть, а не сколько хранить'
teaser: 'Anthropic проверила, как Claude может сохранять заметки между сессиями и использовать их для новых задач. Испытания показали: записи с проверенными правилами и стратегиями полезнее полного журнала действий, который быстро устаревает и мешает модели. Чтобы находить ошибки в заметках и собирать знания в более упорядоченном виде, компания разработала процесс Dreaming: во время простоя Claude анализирует стенограммы прошлых сессий и сверяет с ними сохранённую информацию.'
published_at: '2026-11-16T21:07:58.551031+00:00'
listed_at: '2026-11-16T21:08:10.460303+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/anthropic-says-the-key-to-agent-memory-is-knowing-what-to-forget-not-how-much-to-store/
has_cover: true
cover_ref: 8132460017217267760
translation: /news/anthropic-ai-agent-memory-is-about-selection-not-volume/
related:
- /news/genprokuror-kalifornii-podal-v-sud-na-openai-iz-za-intsidentov-s-vyshedshim-iz-p/
- /news/google-preduprezhdaet-polnostiu-avtomatizirovannye-kiberataki-uzhe-nachalis-i-sk/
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
---

## От архива к полезным заметкам

При работе с ИИ-агентом над проектом в течение нескольких дней возникает проблема: новая сессия начинается без контекста предыдущих. В исследовательской публикации Anthropic описывает способ сохранять знания между сессиями, не меняя саму модель: Claude записывает заметки в папку, а затем может прочитать их перед новой задачей.

Главная трудность — решить, что именно сохранить. Агенту приходится оценивать возможную пользу каждой записи заранее, не зная, что понадобится дальше.

В тесте с Pokémon Red старая модель Claude Sonnet 3.7 считала важным почти всё. За примерно 10 000 игровых шагов она создала 413 файлов в 225 папках — часто отдельный файл для каждой битвы и найденного предмета. Игровая ситуация постоянно менялась, поэтому заметки быстро устаревали. Иногда модель тратила время только на перестановку записей и завершила прохождение с одним значком.

Новая Claude Fable 5 ограничилась несколькими файлами и получила четыре значка. Она не записывала сведения, которые и так были видны на экране, а сохраняла планы, стратегии и проверенные правила. Однако сравнение Anthropic основано лишь на одном прохождении каждой моделью.

Компания советует объяснять Claude, для чего нужна память, и позволять модели самой решать, как ей пользоваться. По данным Anthropic, в одном бенчмарке жёсткие указания вроде «записывай только ошибки» лишали более сильные модели большей части преимущества. Старым моделям, напротив, помогали ясные инструкции — например, прочитать заметки перед каждым ответом.

## Как Dreaming исправляет ошибки

Ненадёжные записи опасны тем, что агент может без проверки доверять им в следующих сессиях. Dreaming — подход, основанный на исследованиях Letta и Калифорнийского университета в Беркли, — должен помочь с этой проблемой. Во время паузы Claude просматривает стенограммы предыдущих сессий и сверяет с ними заметки.

В тесте с Pokémon модель ошиблась, указав, с какой стороны горы находится ориентир. Полагаясь на неверную запись, Claude трижды попадала в одну и ту же ловушку, в итоге хотела сдаться и не достигла цели. После обработки Dreaming модель сопоставила заметку со стенограммой, обнаружила ошибку и нашла верный путь.

```figure
src: fig_0.jpg
caption: Неверная заметка о местоположении Pokémon Center заставляла Claude снова и снова падать с обрыва
source: "Источник: [the-decoder.com](https://the-decoder.com/anthropic-says-the-key-to-agent-memory-is-knowing-what-to-forget-not-how-much-to-store/)"
```

Dreaming может также упорядочивать большие базы знаний. Claude создала связанную вики на основе примерно 350 000 внутренних документов Stainless — компании-разработчика программного обеспечения, приобретённой Anthropic. Система должна создавать новые страницы, одновременно устраняя пробелы, дубликаты и неработающие ссылки. Наибольшая польза была, когда Claude могла сочетать вики с поиском: база знаний дополняла поиск, а не заменяла его.

В отдельном юридическом тесте Anthropic вики особенно помогала отвечать на вопросы, для которых сведения приходилось собирать из нескольких документов. С ней Claude набрала 87%, тогда как с одним поиском — 73%. Для простых поисковых запросов вики показывала примерно такие же результаты, как поиск, а в одном случае разрослась сильнее исходных документов.

```figure
src: fig_1.jpg
caption: "Играя в Pokémon, Sonnet 3.7 сохраняла почти всё, тогда как Fable 5 сохраняла только стратегии и проверенные правила и продвинулась гораздо дальше"
source: "Источник: [the-decoder.com](https://the-decoder.com/anthropic-says-the-key-to-agent-memory-is-knowing-what-to-forget-not-how-much-to-store/)"
```

```figure
src: fig_2.jpg
caption: "Конкретные правила памяти помогают старым моделям, тогда как более мощные модели хуже справляются с жёсткими инструкциями"
source: "Источник: [the-decoder.com](https://the-decoder.com/anthropic-says-the-key-to-agent-memory-is-knowing-what-to-forget-not-how-much-to-store/)"
```

## Ограничения памяти

Anthropic признаёт, что у подхода остаются открытые вопросы. Запись заметок во время задачи отвлекает агента, Dreaming требует дополнительных вычислительных ресурсов, а результат появляется с задержкой. Вики и заметки нужно регулярно обновлять, иначе в них накапливаются ошибки и галлюцинации. Компания также предостерегает от автоматической загрузки слишком большого числа воспоминаний в каждую сессию: они занимают контекст, а ошибочная запись может перейти во все последующие сессии.

Все приведённые испытания провела Anthropic. Компания представила Dreaming в мае как исследовательскую версию для Claude Managed Agents — облачной платформы ИИ-агентов. Сервис читает существующее хранилище памяти и до 100 прошлых сессий, удаляет дубликаты и устаревшие записи и создаёт упорядоченное хранилище, не меняя оригинал. На момент запуска Dreaming поддерживала только Claude Opus 4.7 и Sonnet 4.6.

```figure
src: fig_3.jpg
caption: Во время «Dreaming» Claude обрабатывает старые стенограммы в периоды простоя и на их основе формирует верхние слои своей памяти
source: "Источник: [the-decoder.com](https://the-decoder.com/anthropic-says-the-key-to-agent-memory-is-knowing-what-to-forget-not-how-much-to-store/)"
```

Другие компании используют слово Dreaming для иных функций. OpenAI так называет память ChatGPT, переработанную в июне: система поддерживает профиль пользователя в фоновом режиме и автоматически исправляет устаревшие сведения. По данным OpenAI, временная точность после этого выросла с 52,2 до 75,1%.

Исследователи Google и Google DeepMind тоже дают ИИ-агентам «мечтать», но используют этот процесс для улучшения стратегии поиска. Агент рассматривает альтернативные решения на основе уже сохранённых результатов, не обращаясь к модели повторно. Google также создала WikiSkill — вики для агентов. Как и в системе Anthropic, в ней отдельно хранятся исходные стенограммы, обобщённые знания и конкретные инструкции.

```figure
src: fig_4.jpg
caption: "Claude смогла добраться от Mt. Moon до Cerulean City только благодаря заметке, которую исправила Dreaming"
source: "Источник: [the-decoder.com](https://the-decoder.com/anthropic-says-the-key-to-agent-memory-is-knowing-what-to-forget-not-how-much-to-store/)"
```

```figure
src: fig_5.jpg
caption: "Чем дольше Claude работала над вики документов Stainless, тем лучше отвечала на вопросы; лучшие результаты давало сочетание вики с поиском"
source: "Источник: [the-decoder.com](https://the-decoder.com/anthropic-says-the-key-to-agent-memory-is-knowing-what-to-forget-not-how-much-to-store/)"
```

По оценке Dataist, результаты Anthropic указывают на практический компромисс: память помогает, когда агент сохраняет отобранные сведения и позднее проверяет их, но сама по себе не гарантирует точности. Пока испытания проведены самой компанией, а дополнительные вычисления и задержка обработки остаются ограничениями Dreaming.
