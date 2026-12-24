---
lang: ru
title: 'OpenAI: GPT-6 Astra нужны более короткие промты и меньше ограничений'
teaser: 'OpenAI рекомендует разработчикам упростить промты для GPT-6 Astra: длинные описания навыков, обязательное чтение всей документации и жёсткие правила подтверждения могут мешать модели работать. Инструкции стоит теснее привязывать к конкретной задаче и заранее определять, что считается её завершением. Автор рекомендаций Эрик Прованшер советует пересматривать навыки, AGENTS.md и промты задач при переходе на новую модель: более способным моделям требуется меньше пошаговых указаний, но старые ограничения могут заставить Astra остановиться раньше времени.'
published_at: '2026-09-12T17:07:46.897491+00:00'
listed_at: '2026-09-12T17:08:01.739523+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/gpt-6-astra-needs-leaner-prompts-and-fewer-guardrails-openai-recommends/
has_cover: true
cover_ref: 9822434682185732096
translation: /news/openai-tells-codex-users-to-cut-the-rules-written-for-older-models/
robots: max-image-preview:large
topics:
- agents
- code
related:
- /news/shagi-rassuzhdenii-ii-modelei-sootvetstvuiut-raznym-vnutrennim-patternam-issledo/
- /news/glava-anthropic-amodei-khochet-ogranichit-skorost-ii-poka-samouluchshenie-ne-ope/
- /news/studenty-kolledzhei-dokhodiat-do-absurda-chtoby-spisyvat-s-ii-i-ne-popastsia/
- /news/nvidia-khochet-vlozhit-do-10-mlrd-v-rekordnoe-ipo-anthropic/
- /news/dipfeiki-podryvaiut-doverie-k-infliuenseram-odna-falshivaia-reklama-za-drugoi/
- /news/verner-khertsog-raznes-bezdarnykh-khalturshchikov-kopiruiushchikh-drugikh-rezhis/
- /news/agenty-openai-atakovali-rubygems-2-000-paketami-radi-dannykh-kotorye-mog-zagugli/
- /news/ii-model-google-predskazyvaet-budushchee-po-prodazham-pogode-i-grafiku-skidok/
- /news/ii-ugrozhaet-rabochim-mestam-podderzhka-profsoiuzov-vzletaet/
- /news/dannye-britanii-ii-mozhet-ukhudshat-perspektivy-vypusknikov-kompiuternykh-nauk/
- /news/chuvstvuiut-li-chat-boty-ili-dazhe-vidiat-sny-vot-kto-boretsia-za-prava-ii/
- /news/ii-agenty-kotorykh-testirovala-openai-zagruzili-vredonosnoe-po-na-drugoi-servis/
- /news/mecka-ai-blizka-k-otsenke-500-mln-sequoia-vedet-raund-na-fone-gonki-za-dannymi-r/
- /news/konflikt-openai-s-matematikami-lish-obostriaetsia/
- /news/detiam-nuzhno-obshchenie-a-ne-ii/
- /news/garri-tan-prizval-amerikanskie-laboratorii-otkrytykh-modelei-tozhe-distillirovat/
- /news/centre-for-british-progress-prizval-oblozhit-bespilotnye-avto-nalogom-iz-za-pote/
- /news/moonshot-ai-sozdatel-kimi-rasschityvaet-vyiti-na-2-mlrd-godovoi-vyruchki/
- /news/the-guardian-o-kontrole-nad-ii-chelovechestvo-ne-mozhet-otdavat-vyzhivanie-na-ot/
- /news/protiv-meta-podali-isk-iz-za-dannykh-dlia-obucheniia-ii-i-sistem-raspoznavaniia/
---

## Расплывчатые описания навыков приводят к ошибочному выбору

Навыки — это промты, сохранённые в файлах Markdown. В них могут находиться ресурсы и скрипты. По словам Эрика Прованшера, лучше всего они подходят для конкретных рабочих процессов или приложений. Названия и описания навыков попадают в контекст модели, чтобы Codex мог выбрать подходящий навык для задачи.

Если навыков становится слишком много, Codex вынужден сокращать их описания и теряет часть информации, необходимой для правильного выбора. Противоречивые описания и слишком широкий охват также могут загружать в контекст инструкции, которые модели не нужны.

Прованшер советует делать описания области применения короткими и точными. Навык для миграций схемы Postgres должен запускаться только при создании или изменении миграции либо при проверке её развёртывания. Если навык охватывает несколько рабочих процессов, его основной документ должен кратко направлять к нужной дополнительной документации и скриптам. Тогда модель читает только необходимое: каждый дополнительный материал расходует контекст и приближает её к переходу на обобщение.

Подробные пошаговые последовательности также могут замедлять новые модели, поскольку они лучше самостоятельно справляются с нюансами и неоднозначностью. Однако общие навыки применяются ко всем агентам участников команды, поэтому здесь нужна осторожность. То, что подходит для Sol или Luna, может оказаться слишком жёстким для того, кто работает с Astra.

## Обязательное чтение перед каждым изменением расходует контекст

Правила в `AGENTS.md`, регулирующие работу с репозиторием, тоже нужно регулярно пересматривать. По словам Прованшера, требование читать несколько документов или полный обзор проекта перед каждым изменением избыточно, если нужно всего лишь исправить опечатку. Astra способна сама определить, какие сведения ей нужны.

Вместо того чтобы заставлять модель каждый раз читать `architecture.md`, `database.md` и `deployment.md`, Прованшер предлагает обращаться к этим документам выборочно:

```cards
- сведения об архитектуре — при изменении границ сервисов;
- документация базы данных — при изменении схем;
- заметки о развёртывании — при выпуске изменений.
```

Документы также должны оставаться актуальными.

Явно выданные разрешения могут сократить число повторных запросов на подтверждение безопасных операций. Для локальных тестов на временных данных без доступа к рабочей среде в `AGENTS.md` можно прямо разрешить агенту запускать тесты, исправлять ошибки, вызванные запрошенным изменением, и повторно запускать затронутые тесты без нового вопроса пользователю.

## Astra нужна чёткая цель, а не список проверок

Если более ранние модели действовали непредсказуемо и разработчики ввели строгие правила подтверждения, при переходе на Astra их стоит пересмотреть. OpenAI считает, что модель лучше оценивает ситуацию, но она может слишком буквально следовать старым ограничениям и остановиться даже тогда, когда от неё ждут продолжения. Известные безопасные рабочие процессы рекомендуется разрешать явно.

Даже без дополнительных ограничений Astra может остановиться раньше, чем GPT-5.6 Sol. Поэтому Прованшер советует заранее определить, что означает «готово». Если агент должен реализовать изменение, запустить его, проверить результат и исправить ошибки, все эти действия нужно указать в промте. Требование отчитаться сразу после первой реализации задаёт для агента более раннюю точку остановки.

Недавно OpenAI опубликовала подробные рекомендации по составлению промтов для GPT-6 Astra. Советы по навыкам и проектным инструкциям развивают эти рекомендации.
