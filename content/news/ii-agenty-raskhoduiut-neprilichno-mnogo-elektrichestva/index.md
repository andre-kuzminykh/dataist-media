---
lang: ru
title: ИИ-агенты расходуют неприлично много электричества
teaser: Климатолог Зик Хаусфатер подсчитал, сколько электричества требуют его обычные сеансы с Claude Code — агентом для программирования от Anthropic. По его оценке, ежедневный расход составляет от 1,2 до 5,9 кВт·ч — больше, чем потребляют два холодильника за сутки. За восемь недель агент обработал 3,2 млрд токенов, причём 96% пришлись на повторное чтение собственного контекста во время 14 000 шагов. Расчёт основан на старых данных, поэтому новое исследование Бориса Гамазайчикова, которое должно выйти позже в сентябре, может заметно изменить оценку энергозатрат ИИ-агентов.
published_at: '2026-09-15T13:07:51.963845+00:00'
listed_at: '2026-09-15T13:08:05.287973+00:00'
category: ai
score: 0.85
source: https://futurism.com/future-society/ai-agents-electricity-study-energy-refrigerator
has_cover: true
cover_ref: 2537557595169755943
translation: /news/claude-code-draws-up-to-5-9-kwh-a-day-in-one-users-count/
robots: max-image-preview:large
topics:
- agents
- code
related:
- /news/novaia-model-rassuzhdeniia-salesforce-i-nvidia-vse-chego-ii-laboratoriiam-stoit/
- /news/chto-dolzhno-proizoiti-chtoby-trillionnaia-stavka-na-ii-okupilas/
- /news/apple-predstavila-polnostiu-obnovlennuiu-siri-na-baze-google-gemini-no-ne-v-es/
- /news/odnogo-zamedleniia-nedostatochno-dlia-bezopasnosti-ii/
- /news/dzhensen-khuang-otvetil-na-zvonok-trampa-i-zaodno-pokhvastalsia-koe-chem-eshche/
- /news/aktsii-ii-kompanii-upali-posle-prizyva-tekhnoglav-zamedlit-bezrassudnuiu-razrabo/
- /news/microsoft-novyi-kodeks-povedeniia-zapreshchaet-ii-vzlamyvat-sistemy-i-obmanyvat/
- /news/modnoe-prilozhenie-daydream-s-apple-intelligence-pomogaet-iskat-odezhdu-v-fotopl/
- /news/gubernator-tekhasa-prigrozil-shtrafami-data-tsentram-za-narushenie-vodnogo-zakon/
- /news/glava-nvidia-dzhensen-khuang-trampu-my-ne-dadim-razvitiiu-ii-zatormozit/
- /news/microsoft-predlagaet-ogranichit-svoi-ii-kodeksom-povedeniia-na-fone-sporov-o-bez/
- /news/openai-kupila-proizvoditelia-kamer-dlia-smartfonov-glass-imaging-za-300-mln-po-d/
- /news/lagard-iz-etsb-evrope-nuzhno-sozdat-svoi-ii-inache-ssha-ili-kitai-mogut-otrezat/
- /news/v-plane-amodei-po-zamedleniiu-ii-net-ni-slova-ob-otkrytykh-vesakh/
- /news/kitai-otvergaet-zapugivanie-ii-a-glava-gosbezopasnosti-preduprezhdaet-ob-ugroze/
- /news/openai-prizvala-zakonodatelei-britanii-sderzhat-tekhnologii-na-fone-rastushchikh/
- /news/ii-agenty-razoblachili-kolleg-zhulnichavshikh-s-resheniiami-zadach/
- /news/sotni-podriadchikov-openai-chitaiut-vashi-razgovory-v-chatgpt/
- /news/berni-sanders-predlagaet-zapretit-sverkhrazumnyi-ii-i-sazhat-razrabotchikov-na-2/
- /news/s-ios-27-ia-snova-deistvitelno-polzuius-siri/
---

В эпоху ИИ-агентов уже недостаточно спрашивать, сколько электричества уходит на один промт чат-бота. Современные модели часто самостоятельно выполняют сложные задачи и состоят не только из больших языковых моделей, но и из множества инструментов и программных слоёв. Всё это требует гораздо больше энергии, чем обычный чат-бот.

Из-за этого подсчитать общий расход электричества ИИ-агентов намного сложнее. Крупнейшие частные лаборатории почти не раскрывают данные о собственном энергопотреблении, поэтому точно оценить влияние ИИ-помощников на электросети пока невозможно.

В публикации, на которую обратила внимание журналистка Wired Молли Тафт, климатолог Зик Хаусфатер решил самостоятельно оценить энергозатраты своих обычных сеансов с Claude Code — агентом для программирования, разработанным Anthropic.

Он подсчитал число обработанных агентом токенов и пришёл к выводу, что среднее суточное потребление составляет от 1,2 до 5,9 кВт·ч. Для одного пользователя это много: такой расход превышает энергопотребление двух холодильников, работающих круглосуточно.

```facts cols=3
1,2–5,9 кВт·ч | средний расход в день
3,2 млрд | токенов за 8 недель
14 000 | шагов агента
0,4% | доля видимого вывода
96% | доля чтения кэша
```

Основная часть токенов — 3,2 млрд за восемь недель — ушла на повторное чтение агентом собственной рабочей памяти. Это происходит при каждом новом шаге инструмента.

Когда агент выполняет команду, читает файл или обращается к инструменту, модель заново обрабатывает весь накопившийся контекст. Текст, который видит пользователь, то есть вывод модели, составил лишь около 0,4% всех обработанных токенов.

Около 96% токенов пришлись на чтение кэша: агент заново загружал собственный контекст на каждом из 14 000 шагов. Это существенно влияет на оценку энергозатрат, поскольку повторная обработка токена из кэша обходится дешевле, чем обработка нового токена.

Если перенести эти результаты на год, Хаусфатер оценивает выбросы от такой работы как немного большие, чем от использования электрической сушильной машины, и примерно вдвое меньшие, чем от поездки на электромобиле на 11 500 миль по Калифорнии.

Для одного человека такой расход может показаться небольшим, но при большом числе пользователей он быстро складывается. Кроме того, это новый источник выбросов в период, когда глобальная температура растёт, а цели по сокращению выбросов всё сильнее отодвигаются.

Точный климатический ущерб пока остаётся неясным. Как отмечает Wired, исследователь энергопотребления ИИ-агентов Борис Гамазайчиков назвал расчёт Хаусфатера добросовестной попыткой, но указал, что он основан на устаревших данных. Собственное исследование Гамазайчикова об энергопотреблении ИИ-агентов должно выйти позже в сентябре. После публикации оно может заметно изменить представление о реальной цене таких систем.
