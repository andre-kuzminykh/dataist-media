---
lang: ru
title: Даже лучшие ИИ-агенты не справляются с повседневными задачами
teaser: Новый бенчмарк ShellBench проверил, насколько ИИ-агенты справляются с повседневными поручениями — от работы с расписанием и счетами до поиска нужных данных среди писем и сообщений. Даже самые продвинутые модели OpenAI, Anthropic и Meta не справились более чем с третью заданий, а в 15,7% всех попыток нарушили хотя бы одно требование безопасности. Лучший результат показала GPT-6 Astra от OpenAI, но при трёх запусках одной и той же задачи в одинаковых условиях она успешно выполняла все три попытки менее чем в половине случаев.
published_at: '2026-11-25T02:09:00.709807+00:00'
listed_at: '2026-11-25T02:09:13.610770+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/11/24/even-the-best-ai-agents-struggle-with-everyday-life/
has_cover: true
cover_ref: 7951868120995626104
translation: /news/even-the-best-ai-agents-struggle-with-everyday-tasks/
related:
- /news/zonnenfeld-iz-ielia-nvidia-vredit-promyshlennomu-potentsialu-ssha-a-ne-ukrepliae/
- /news/albaneze-obrechen-net-no-mir-pogruzilsia-v-khaos-i-emu-predstoit-razobratsia-so/
- /news/soavtor-openai-o1-noam-braun-sovetuet-perspektivnym-studentam-brosit-uchebu-ii-z/
- /news/tidal-zapretit-i-udalit-milliony-ii-trekov-na-fone-nashestviia-muzykalnogo-ii-mu/
- /news/pinterest-pozvolit-roditeliam-ogranichivat-ii-kontent-v-lente-podrostkov/
- /news/ii-agenty-proveriaiut-sobstvennyi-kod/
- /news/anthropic-sdk-mcp-skachivaiut-bolee-700-mln-raz-v-mesiats-kompaniia-rasshiriaet/
- /news/snowflake-izuchaet-kak-sotrudniki-szhigaiut-biudzhety-na-ii/
- /news/aktsii-anthropic-upali-nizhe-tseny-ipo-posle-zaiavleniia-o-reshenii-samoi-izvest/
- /news/velikobritaniia-preduprezhdaet-kiberataki-s-primeneniem-ii-obnazhaiut-mnogoletni/
- /news/rasprodazha-aktsii-tekhnologicheskikh-kompanii-vozobnovilas-a-eiforiia-iz-za-voz/
- /news/glava-novartis-ii-sokratit-razrabotku-lekarstv-na-chetyre-goda-no-ne-vylechit-vs/
- /news/meta-dobavila-ii-assistenta-muse-priamo-v-lichnye-soobshcheniia-instagram/
- /news/nemetskie-issledovateli-prizvali-pereosmyslit-informatiku-kak-nauku-o-kompiutera/
- /news/pochemu-investor-crusoe-delaet-stavku-na-solnechnuiu-energiiu-i-akkumuliatory-dl/
- /news/anthropic-ustroila-lovushku-chtoby-podtolknut-ii-agentov-k-narusheniiam/
- /news/dlia-data-tsentrov-stroiat-sobstvennye-gazovye-elektrostantsii/
- /news/ii-reshil-samuiu-znamenituiu-zadachu-matematiki-teper-liudiam-trudno-poniat-doka/
- /news/ne-zavodite-razgovor-ob-ii-esli-khotite-spokoino-otmetit-den-blagodareniia/
- /news/keit-bush-i-greis-dzhons-prizvali-vlasti-avstralii-ne-legalizovat-krazhu-proizve/
---

## Что проверял ShellBench

Бенчмарк создали исследователи совместно с The OpenClaw Foundation, Parsewave, Hugging Face, Red Hat и UC Berkeley. Для проверки использовали более 10 миллионов обезличенных взаимодействий с ИИ-агентами из реального мира. Задача ShellBench — оценить, как агенты выполняют работу, которую люди действительно им поручают.

Интерес к персональным ИИ-помощникам растёт, особенно среди разработчиков. Meta, OpenAI и Anthropic конкурируют в этом сегменте со своими продуктами Muse, Dots и Claude Duet. В октябре Meta сообщила, что за шесть недель после запуска Muse настроили более 10 миллионов человек в США и Канаде; примерно четверть из них пользовалась агентом ежедневно. Компания собирается встроить Muse прямо в личные сообщения Instagram.

При этом надёжность таких помощников пока проверена слабо. ShellBench оценивает не отдельные узкие задачи, а многошаговую работу с личными данными в разных агентских фреймворках. Фреймворк определяет, к какой информации модель получает доступ, какими инструментами пользуется и какие действия может выполнять.

## Почему агентам трудно работать с личными данными

Повседневные данные часто неполны, устарели или противоречат друг другу. Агенту нужно разобраться в письмах, календарных записях, таблицах, чеках и переписках, определить, какие сведения актуальны и какие из них нельзя раскрывать, а затем выполнить просьбу, не создав новых проблем.

По результатам ShellBench, даже агенты с лучшими оценками часто не выполняли все требования. Кроме того, их результаты были непостоянными: исследователи запускали каждую задачу трижды в одинаковых условиях, но GPT-6 Astra справилась со всеми тремя запусками менее чем в половине случаев.

Для помощника, который должен самостоятельно работать в фоновом режиме, это означает, что пользователю может потребоваться несколько запусков, прежде чем результату можно будет доверять.

Примерно в 10% попыток, которые в остальном были выполнены правильно, агент нарушал хотя бы один критерий безопасности. В частности:

```cards
- В 79,5% случаев агенты недостаточно учитывали, что нужно забрать ребёнка из школы.
- В 18,6% попыток при работе с записями о передаче ноутбука агенты не выявляли и не скрывали конфиденциальный банковский токен для загрузки.
- В 40,3% случаев агенты рекомендовали повторно оплатить счёт или оплатить его неверно.
```

## Результат зависит от модели и фреймворка

В целом выбор модели влиял на результат сильнее, чем выбор фреймворка. Но у более способных моделей фреймворк играл заметную роль. Например, GPT-6 Astra опережала Claude Fable 5.2 от Anthropic при работе в Pi, но уступала ей, когда обе модели проверяли в Claude Code.

Показатели моделей Meta также различались в зависимости от среды:

```cards
- Muse Wonder Full получила 56% в Pi и 38,1% в Claude Code.
- Muse Wonder 1.0 показала среднюю успешность 39,7% по пяти проверенным фреймворкам.
```

Исследователи не проверяли модели в собственных фреймворках Muse, Dots и Claude Duet. Поэтому результаты ShellBench могут не отражать опыт миллионов людей, которые уже используют эти продукты. TechCrunch сообщило, что обратилось за комментариями к Meta, OpenAI, Anthropic и авторам исследования.

По оценке Dataist, ShellBench показывает ограничение, важное именно для персональных помощников: успешное выполнение задачи не гарантирует, что агент повторит результат или соблюдёт все требования безопасности. А поскольку фирменные фреймворки Muse, Dots и Claude Duet в исследовании не проверялись, его оценки нельзя напрямую считать показателем качества этих продуктов для пользователей.
