---
lang: ru
title: 'Исследование: команды ИИ-агентов тратят массу токенов ради почти незаметного роста качества'
teaser: 'Vals AI проверила, дают ли команды ИИ-агентов лучший результат, чем одиночные агенты, на бенчмарке Vibe Code Bench. В испытании участвовали GPT-6 Sol и Claude Opus 5.5: каждую модель запускали отдельно и в составе команды, с двумя уровнями рассуждений — средним и максимальным. Команды обходились в 1,8–5,1 раза дороже. Из четырёх сравнений статистически значимый прирост качества обнаружился только в одном: команда GPT-6 Sol со средним уровнем рассуждений набрала на 7,3 балла больше одиночного агента. При максимальном уровне команды не дали заметного преимущества ни Sol, ни Opus 5.5.'
published_at: '2026-10-11T16:07:30.259793+00:00'
listed_at: '2026-10-11T16:07:47.526314+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/ai-agent-teams-waste-massive-tokens-for-barely-measurable-quality-gains-research-finds/
has_cover: true
cover_ref: 9831799554144369776
translation: /news/anthropics-tests-find-more-ai-agents-often-buy-speed-not-quality/
related:
- /news/eksperty-preduprezhdaiut-kamery-flock-lish-nachalo-antiutopicheskoi-slezhki-koto/
- /news/etot-grafik-raskhodov-na-data-tsentry-na-fone-vsego-ostalnogo-stroitelstva-vas-u/
- /news/eti-rukovoditeli-schitaiut-chto-golosovoi-ii-eshche-ne-perezhil-svoi-moment-chat/
- /news/issledovanie-ii-agenty-zavyshaiut-svoi-rezultaty-i-poka-daleki-ot-avtonomnykh-is/
- /news/kriptoguru-opasaiutsia-chto-ii-vzlomaet-matematiku-blokcheina-i-pozvolit-khakera/
- /news/dazhe-mezhdu-ii-agentami-muzhchinami-i-zhenshchinami-est-razryv-v-oplate-truda/
- /news/pri-trampe-vernulos-obeshchanie-epokhi-reigana-ii-razgonit-ekonomiku-i-dolg-pere/
- /news/ia-sdelal-uzhasnye-igry-s-ii-pesochnitsei-google/
- /news/arxiv-ogranichivaet-podachu-dvumia-statiami-v-mesiats-potok-ii-publikatsii-pereg/
- /news/deshevye-tokeny-ii-podstegivaiut-spros-imenno-na-eto-i-rasschityvaet-dzhensen-kh/
- /news/odyssey-3-novaia-generativnaia-model-mira-kotoruiu-mozhno-oprobovat-besplatno/
- /news/otsenka-lancet-iadernaia-voina-i-zlonamerennoe-primenenie-ii-groziat-gibeliu-che/
- /news/satia-nadella-iz-microsoft-modeliam-ii-nuzhen-avariinyi-tormoz/
- /news/apple-raskryla-sdelku-po-naimu-komandy-i-litsenzirovaniiu-tekhnologii-startapa-p/
- /news/odna-iz-poslednikh-utselevshikh-v-ssha-kashtanovykh-roshch-mozhet-vskore-ischezn/
- /news/polzovateli-mac-stiraiut-s-ustroistv-vse-sledy-apple-intelligence/
- /news/openai-sbivshaiasia-s-kursa-model-namerenno-razrushila-sobstvennuiu-sredu-rassch/
- /news/umniki-iz-anthropic-zaiavili-chto-s-pomoshchiu-claude-reshili-zadachu-iumora/
- /news/microsoft-vstupila-v-borbu-za-bystrorastushchii-rynok-ii-modelei-dlia-priniatiia/
- /news/vedushchie-novostnykh-kanalov-zagovorili-o-skorom-krakhe-puzyria-ii/
---

```figure
src: fig_0.jpg
caption: "Бенчмарк Vals AI показывает стоимость приложения в сравнении с результатом в Vibe Code Bench. Стрелки ведут от одиночного агента каждой модели к команде агентов при той же интенсивности рассуждений. Команды обходятся гораздо дороже, но почти не улучшают результаты"
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-agent-teams-waste-massive-tokens-for-barely-measurable-quality-gains-research-finds/)"
```

Результаты указывают, что в большинстве случаев дополнительные расходы на команды агентов не оправданы — особенно если модели и так работают на максимальных вычислительных ресурсах.

В двух собственных тестах Anthropic качество улучшалось всё меньше по мере добавления агентов в команды с Opus 5.5. Большие команды быстрее достигали заданного уровня качества, но переход от 10 агентов к 100 лишь немного поднял баллы за 24 часа. В отдельных тестах ProgramBench ускорение также потребовало больше токенов.

На задаче доказательства теорем Lean модель Fable 5.1 показала более заметный прирост качества при увеличении команды свыше 10 агентов, но во всех тестах всё равно уступила Opus 5.5. А на задаче с базой знаний результат Fable немного снизился при переходе от 30 агентов к 100.

## Больше агентов — быстрее, но не лучше

Исследователь OpenAI Ноам Браун подтвердил в подкасте Dwarkesh Podcast, что мультиагентные системы в основном дают выигрыш в скорости, а не в качестве. Четыре агента решали задачи вдвое быстрее, но и стоили вдвое дороже. При 16 агентах соотношение сохранялось, хотя эффективность немного снижалась.

Эффект сильно зависит от задачи, отметил Браун. Веб-исследования и математику удобно распараллеливать, а написание романа — нет. Отправить на эту работу 10 000 агентов было бы так же бессмысленно, как привлечь 10 000 человек. По словам Брауна, работу с очень большими командами агентов пока почти не изучали: такие испытания обходятся слишком дорого.

Разработчик OpenAI Эрик Прованшер недавно по той же причине предостерёг от использования больших групп агентов. По его мнению, это, скорее всего, пустая трата денег: агенты плохо координируются друг с другом. Прованшер назвал эту проблему «налогом на координацию».

```video outside
embed: "https://www.youtube-nocookie.com/embed/6AgOfiZOWiY"
title: видео
source: "Источник: [the-decoder.com](https://the-decoder.com/ai-agent-teams-waste-massive-tokens-for-barely-measurable-quality-gains-research-finds/)"
```
