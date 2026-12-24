---
lang: ru
title: Google выпустила Gemini Helium — быструю ИИ-модель для повседневной работы и ИИ-агентов
teaser: Google выпустила Gemini Helium по всему миру. Модель рассчитана на типовые рабочие процессы и разработку программного обеспечения, а также может выполнять задачи параллельно с другими ИИ-агентами — например, искать файлы, проводить исследования и писать код. Helium стала основной моделью нового агента Gemini, получила контекстное окно на 1 млн токенов и стоит $1,50 за миллион входных токенов и $7,50 за миллион выходных. В тесте Artificial Analysis Intelligence Index v5.1 она набрала 55 баллов — столько же, сколько Claude Opus 5.5, но стоимость задачи составила $3,80 против $11,99.
published_at: '2026-12-18T19:11:47.001620+00:00'
listed_at: '2026-12-18T19:12:09.041215+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/google-launches-gemini-helium-a-fast-new-ai-model-for-everyday-work-and-ai-agents/
recent_note: Совсем недавно [Google выпустила Gemini 4 Neon](https://dataist.ai/news/google-vypustila-gemini-4-neon-kodit-na-urovne-opus-5-5-a-tokeny-api-na-25-deshe/) для сложных задач, включая программирование, а теперь у неё появился более дешёвый вариант для типовой работы и агентов. Похоже, Google строит линейку моделей под разные задачи.
has_cover: true
cover_ref: 9349967617418616880
translation: /news/google-releases-gemini-helium-for-everyday-work-and-ai-agents/
related:
- /news/banki-v-sostoianii-defcon-1-volna-razrushitelnykh-kiberatak-s-pomoshchiu-ii-nara/
- /news/za-predelami-uzkogo-mesta-bystraia-sborka-prototipov-ii-s-model-specializer/
- /news/openai-dobavila-v-chatgpt-videochat-v-realnom-vremeni/
- /news/ii-nuzhno-edinoe-upravlenie-a-ne-edinyi-interfeis/
- /news/parlament-velikobritanii-ne-spuskaet-anthropic-s-kriuchka-iz-za-zasekrechennogo/
- /news/anthropic-razvernula-vnutri-kompanii-tysiachi-ii-agentov-oni-sozdali-beznadezhny/
- /news/v-proshlom-godu-anthropic-vyplatila-sotrudnikam-v-velikobritanii-v-srednem-ps12/
- /news/issledovanie-podrostki-kotorye-polzuiutsia-uchebnymi-chat-botami-zametno-khuzhe/
- /news/lichnye-ii-agenty-ne-spravliaiutsia-s-sotsialnymi-situatsiiami-i-chestnostiu-v-t/
- /news/na-dario-amodei-tochat-nozhi/
- /news/vrachi-opasaiutsia-chto-ii-navredit-patsientam-no-vse-ravno-obuchaiut-ego/
- /news/eksperty-poliamornym-issledovatelem-ii-mozhno-stat-i-s-dopuskom-k-sovershenno-se/
- /news/novaia-golosovaia-model-meta-prodolzhaet-razgovor-poka-iazykovaia-model-vypolnia/
- /news/duolingo-sdelala-stavku-na-ii-i-nekotorye-predannye-polzovateli-v-iarosti-udalia/
- /news/neuteshitelnaia-arifmetika-metana-na-fone-buma-data-tsentrov/
- /news/perplexity-vstupila-v-borbu-za-rynok-ii-kodinga-s-agentami-ne-priviazannymi-k-od/
- /news/nous-research-vypustila-hermes-mobile-dlia-iphone-i-android-no-podpiska-cherez-m/
- /news/britanskoe-mvd-proverialo-ii-dlia-opredeleniia-vozrasta-na-foto-detei-bezhentsev/
- /news/google-s-ianvaria-2027-goda-zapretit-ii-agentam-dostup-k-svoim-reklamnym-platfor/
- /news/sovet-direktorov-nvidia-potrebovali-publichno-dat-pokazaniia-o-kontrabande-chipo/
---

## Модель для типовых задач и разработки

Google позиционирует Helium как более быстрый и дешёвый вариант Gemini 4 Hydrogen, представленной незадолго до неё. Параметр рассуждений задаёт, сколько времени модель тратит на подготовку ответа. В настройке по умолчанию Helium достигает того же результата, что Hydrogen на максимальной настройке, используя чуть более чем на 40% меньше выходных токенов.

```figure
src: fig_0.jpg
source: "Источник: [the-decoder.com](https://the-decoder.com/google-launches-gemini-helium-a-fast-new-ai-model-for-everyday-work-and-ai-agents/)"
```

Цена за токены у обеих моделей одинаковая: $1,50 за миллион входных и $7,50 за миллион выходных. Контекстное окно обеих моделей — 1 млн токенов. Появление Helium почти вытеснило Hydrogen всего через несколько недель после запуска. Похожая ситуация произошла с Argon и Carbon после выхода Neon.

Google предлагает использовать Helium для разработки и вызовов инструментов, которые слишком медленно или дорого выполнять более крупными моделями. В одном из предполагаемых сценариев несколько субагентов на Helium параллельно ищут информацию и файлы, а также пишут код. Более крупная модель, например Gemini 4 Neon, тем временем решает сложные задачи с открытым набором возможных ответов.

В Code Arena: WebDev на платформе Arena Helium набрала 1 755 баллов — на 56 больше, чем Hydrogen с её 1 699 баллами. По данным Google, среди десяти лучших моделей в этом тесте Helium работает быстрее всех.

Тест SWE-sweep оценивает, насколько хорошо модели находят и исправляют ошибки во всём программном проекте. В среде mini-SWE и на уровне «xhigh» Helium набрала 9,1%, Hydrogen — 5,3%; задача обходилась дешевле при использовании Helium. В командной строке Google Antigravity, где субагенты работали параллельно, результаты составили 18,9% и 13,5% соответственно.

В тесте рассуждений HLE-Diamond, охватывающем несколько дисциплин, Helium получила 64,7%, а Hydrogen — 58,8%. В многоэтапном бенчмарке для ИИ-агентов Agents’ Last Exam результаты составили 74,3% и 67,3%.

Особенно заметна разница на длинных входных данных. В GraphWalks, где длина входа составляла от 256 000 до 1 млн токенов, Helium набрала 86,8%, а Hydrogen — 58,5%. По словам Google, партнёры из корпоративного сектора, получившие ранний доступ, отметили способность Helium обрабатывать большие сложные документы и сверять детали. В одном из примеров модель распределила 10 000 изображений из библиотечных коллекций, находящихся в общественном достоянии, по цвету, содержанию, источнику и типу для создания архива с поиском.

## Результаты и стоимость

На Artificial Analysis Intelligence Index v5.1 Helium набрала 55 баллов на максимальной настройке рассуждений «xhigh». Такой же результат показала Claude Opus 5.5 на настройке «max». При этом стоимость одной задачи для Helium составила $3,80, для Claude Opus 5.5 — $11,99. GPT-6.2 Sol получила 54 балла и обошлась в $1,14 за задачу. На настройке «high» Helium набрала 50 баллов — столько же, сколько Gemini 4 Hydrogen на «xhigh», — при стоимости $2,28 против $3,61 за задачу.

В AA-Briefcase, где проверяют задачи вроде подготовки презентаций и проведения анализа, Helium заняла на «xhigh» четвёртое место с рейтингом Эло 1 753. Это на 190 баллов выше результата Hydrogen, но ниже, чем у Claude Opus 5.5 с 1 789 баллами. По визуальному качеству PDF-отчётов и презентаций PowerPoint Helium набрала 1 884 балла Эло — больше, чем любая модель из выпущенных к тому моменту. На задачах с презентациями её результат вырос на 262 балла. По данным Google, модель также лидирует в задачах анализа, где прибавила 239 баллов.

В заданиях по программированию через терминал Helium опередила Claude Opus 5.5 в Terminal-Bench 4.1: 62% против 59%. В Terminal-Bench Science модели сравнялись на 59%. Однако в Terminal-Bench 4.1 Helium уступила Kimi K3.1 Pro, набравшей 68%, а в Terminal-Bench Science — GPT-6.3 Astra с результатом 83%.

В тесте AA-Omniscience Helium чаще выдавала вымышленные ответы, чем Hydrogen. На настройке «xhigh» доля таких ответов выросла с 8% до 18%, зато точность увеличилась с 50% до 56%. На более низких настройках доля вымышленных ответов росла дальше: до 30% на «low» и до 59% на «minimal».

На максимальной настройке Helium чаще выдавала вымышленные ответы, чем любая другая модель Gemini 4, но реже, чем Claude Opus 5.5 с показателем 50% и GPT-6.2 Sol с 55%. Эти значения зависят от устройства бенчмарка и не показывают, как часто модели ошибаются в повседневном использовании.

```video outside
embed: "https://www.youtube-nocookie.com/embed/D_KMlyXzBtQ"
title: видео
source: "Источник: [the-decoder.com](https://the-decoder.com/google-launches-gemini-helium-a-fast-new-ai-model-for-everyday-work-and-ai-agents/)"
```

## Настройка рассуждений и скорость

Google вернула настройку рассуждений «minimal» для разработчиков, работающих через API. Компания рассчитывает, что она позволит переносить на Helium задачи, чувствительные к задержке, и процессы с большим числом запросов, ранее выполнявшиеся моделями Flash.

По внутренним результатам Google, на средней настройке рассуждений расчётная стоимость снизилась на 20–30%. На «xhigh» отдельные этапы программирования выполнялись до двух раз быстрее.

В независимом Agent Arena Index от Arena Helium набрала 1 284 балла на «xhigh», Hydrogen — 1 265. По медианному результату Helium выполняла задачи на 43% быстрее и стоила на 17% меньше. В рейтинге скорости она заняла второе место, а её результаты оказались сопоставимы с более крупными моделями при средней стоимости $1,25 за задачу против $2,42.

```facts cols=3
43% | быстрее Hydrogen по медианному времени
17% | дешевле Hydrogen
$1,25 | средняя стоимость задачи
```

## Где доступна Helium

Google начинает глобальное развёртывание модели. Разработчикам она доступна через Gemini API, Google AI Studio и Google Antigravity. Компании могут использовать её через API в Gemini for Business и в Antigravity. Клиенты подходящих бизнес-тарифов также получат доступ к Helium в отдельных функциях Google Workspace.

В приложении Gemini модель появится для всех пользователей. Подписчикам Google AI Pro и Ultra она также будет доступна в режиме ИИ в Google Search и в некоторых функциях Workspace.

По оценке Dataist, Helium сочетает низкую стоимость и высокую скорость с результатами, которые в отдельных тестах сопоставимы с более крупными моделями. Но её доля вымышленных ответов заметно зависит от настройки рассуждений, поэтому тестовые показатели сами по себе не гарантируют надёжности в конкретной рабочей задаче.

```video outside
embed: "https://www.youtube-nocookie.com/embed/ZDYE_WrlS0M"
title: видео
source: "Источник: [the-decoder.com](https://the-decoder.com/google-launches-gemini-helium-a-fast-new-ai-model-for-everyday-work-and-ai-agents/)"
```
