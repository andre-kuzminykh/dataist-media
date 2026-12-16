---
lang: ru
title: TokenEconomizer учится на опыте, чтобы ИИ-агенты для программирования тратили меньше токенов
teaser: Открытый плагин TokenEconomizer от UC Berkeley, Microsoft Research и Microsoft Security помогает агентам для программирования экономнее работать с уже знакомыми репозиториями. Он анализирует завершённые сессии и использует накопленный опыт, не меняя агента или его модель. В проверке на 277 задачах по исправлению ошибок расходы снизились на 18,4–30,9% для пяти сочетаний агентов и моделей. Экономия появилась во всех проверенных репозиториях, а успешность выполнения задач в целом оставалась стабильной.
published_at: '2026-11-16T17:14:47.866188+00:00'
listed_at: '2026-11-16T17:15:01.125030+00:00'
category: ai
score: 0.9
source: https://www.microsoft.com/en-us/research/blog/tokeneconomizer-learning-from-experience-to-make-ai-coding-agents-more-efficient/
has_cover: true
cover_ref: 8099839385148788687
translation: /news/tokeneconomizer-cuts-ai-coding-agent-costs-by-up-to-30-9/
related:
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
- /news/chislo-soobshchenii-o-sozdannykh-ii-materialakh-seksualnogo-nasiliia-nad-detmi-v/
- /news/zachem-skydio-sozdala-bespilotnik-s-asimmetrichnoi-konstruktsiei/
- /news/odin-skomprometirovannyi-mcp-server-mozhet-zastavit-ii-agenta-zloupotrebliat-ins/
- /news/claude-fable-5-2-ot-anthropic-ne-generiruet-izobrazheniia-a-risuet-ikh/
- /news/rezervnyi-bank-avstralii-ii-silnee-vsego-skazyvaetsia-na-molodykh-rabotnikakh-os/
- /news/eta-ii-igrushka-tamagochi-prevrashchaet-obychnye-veshchi-v-kapriznykh-virtualnyk/
- /news/meituan-vypustila-agentnuiu-model-na-16-trln-parametrov-ni-razu-ne-zadeistvovav/
- /news/160-voprosov-vsego-odna-oshibka-nabravshii-vysshii-ball-na-ekzamene-nalogovykh-b/
- /news/gde-byla-sluzhba-bezopasnosti-nvidia/
---

## Откуда берутся лишние расходы

Каждое обращение агента к модели расходует токены: в запрос входят инструкции, описания инструментов и история сессии. При этом разработчики часто возвращаются к одним и тем же репозиториям, а агент без памяти о прошлой работе заново выясняет, как запускать тесты, загружает ненужные инструменты и повторяет неудачные попытки.

Авторы TokenEconomizer проверили, как это происходит, на Claude Code: последовательно запустили задачи из SWE-Bench — бенчмарка исправления реальных ошибок в открытых проектах на Python — на 60 задачах. После того как в истории репозитория накапливалось не меньше пяти выполненных задач, 30% вызовов инструментов повторяли действия из предыдущих задач того же репозитория. С действиями из истории других репозиториев совпадали только 7% вызовов.

На каждом шаге Claude Code получал описания 23 инструментов, хотя 16 из них ни разу не использовались. А 17% задач, закончившихся неудачей, потребовали 32% общих расходов.

Авторы также испытали три популярных открытых плагина, каждый из которых экономил ресурсы по заранее заданной схеме. В одних репозиториях они снижали затраты, в других — нет. По выводу авторов, экономия должна подстраиваться под особенности конкретного репозитория.

## Как работает TokenEconomizer

После каждой сессии плагин читает её журнал и обновляет сведения о репозитории. Для этого он использует доступные агенту интерфейсы и три механизма:

```cards
- **Микронавыки** — короткие заметки об особенностях репозитория. Плагин выявляет повторяющиеся закономерности и предлагает заметки, но добавляет их в начальный контекст агента только после того, как закономерность подтверждена несколькими сессиями. Если новые данные ей противоречат, заметка удаляется.
- **Отбор инструментов** — плагин убирает инструменты, которые, судя по истории репозитория, вряд ли понадобятся, но сохраняет основные средства запуска команд и редактирования файлов. Удалённые инструменты можно вернуть.
- **Вмешательство при цикле ошибок** — система отслеживает, не повторяет ли агент одну и ту же неудачную попытку. Отдельная модель-судья определяет, застрял агент или продолжает продвигаться. Если агент застрял, он получает короткую заметку с предложением попробовать другой подход. В открытом плагине, если это не помогает, TokenEconomizer сообщает разработчику, но не останавливает работу самостоятельно.
```

```figure
src: fig_0.jpg
caption: "Каждая завершённая сессия учит TokenEconomizer чему-то о репозитории, поэтому последующие сессии требуют меньше токенов"
source: "Источник: [microsoft.com](https://www.microsoft.com/en-us/research/blog/tokeneconomizer-learning-from-experience-to-make-ai-coding-agents-more-efficient/)"
```

Контроллер меняет свои решения по мере поступления новых данных. В расчёт заявленной экономии включены и расходы на обращения TokenEconomizer к собственной модели.

## Результаты испытаний

TokenEconomizer проверили на 277 задачах SWE-Bench из шести репозиториев, используя пять сочетаний агентов для программирования и моделей. Для каждого репозитория испытания начинались без истории предыдущих сессий.

В среднем расходы снизились на 18,4–30,9%. Снижение наблюдалось во всех 30 сочетаниях репозитория и агента или модели, без потери качества выполнения задач. Снижение усилия модели при рассуждении давало сопоставимую или даже большую экономию, но заметно ухудшало результаты.

```figure
src: fig_1.jpg
caption: "TokenEconomizer работает вместе с неизменённым агентом для написания кода. Микронавыки добавляют усвоенные факты, отсечение инструментов сокращает набор загруженных инструментов, а вмешательство в цикл ошибок перенаправляет застрявшую работу. После каждой завершённой сессии обновляются все три компонента"
source: "Источник: [microsoft.com](https://www.microsoft.com/en-us/research/blog/tokeneconomizer-learning-from-experience-to-make-ai-coding-agents-more-efficient/)"
```

В начале работы расходы могут вырасти: плагину нужно накопить опыт. Но совокупные затраты становились ниже исходного уровня во всех репозиториях не позднее шестой задачи. Каждый из трёх механизмов экономил ресурсы отдельно, а наибольший эффект давало их совместное использование.

```figure
src: fig_2.jpg
caption: "На SWE-Bench TokenEconomizer снизил среднюю стоимость задачи на 18,4–30,9% в пяти комбинациях агента и модели (слева), а Pass@1 вырос в четырёх из них (справа)"
source: "Источник: [microsoft.com](https://www.microsoft.com/en-us/research/blog/tokeneconomizer-learning-from-experience-to-make-ai-coding-agents-more-efficient/)"
```

Экономия сохранялась и в других проверках. При последовательной веб-разработке затраты на Web-Bench снизились на 16,0–21,2%. В задачах проверки безопасности, где каждая задача относилась к новому репозиторию, снижение составило 6,4–19,6%.

```figure
src: fig_3.jpg
caption: "Накопленное изменение стоимости относительно значения по умолчанию для задач каждого репозитория при использовании Claude Code. Начав без истории, каждый репозиторий обходится дешевле уже к шестой задаче"
source: "Источник: [microsoft.com](https://www.microsoft.com/en-us/research/blog/tokeneconomizer-learning-from-experience-to-make-ai-coding-agents-more-efficient/)"
```

## Плагин для существующих агентов

TokenEconomizer задуман как лёгкий контроллер, который помогает агентам учитывать опыт не только при решении задач, но и при расходовании вычислительных ресурсов. Открытый плагин работает рядом с существующими агентами для программирования, не меняя их модели. Для него не нужен отдельный ключ API, а собранные сведения остаются на компьютере разработчика.

Авторы связывают дальнейшее развитие таких систем с адаптацией их работы к накопленному опыту. Плагин предлагает разработчикам и исследователям основу для изучения этого подхода.

Среди авторов работы — Аарон Дж. Лю, Вэйцзя Сюй, Чандэн Сингх, Цзысяо Чэнь, Дживана Прия Инала, Бин Ю, Ион Стоика, Мишель Галли и Цзяньфэн Гао. Цзяньфэн Гао указан как технический научный сотрудник и корпоративный вице-президент.

По оценке Dataist, TokenEconomizer нацелен на повторяющиеся расходы внутри одного репозитория: именно там агент может использовать накопленные сведения о прошлых задачах. Для задач в новых репозиториях экономия в испытаниях была ниже, чем при последовательной работе над одним проектом.
