---
lang: ru
title: Новая техника рассуждения OpenAI встревожила экспертов по безопасности ИИ
teaser: 'Новая модель OpenAI Astra будет использовать технику рассуждения «рекуррентная глубина», сообщила во вторник издание The Information. Её также называют «непрозрачной рекурсией»: модель несколько раз обрабатывает один и тот же запрос в цикле, а не движется по последовательной цепочке рассуждений. Из-за этого контролировать ход её мыслей может стать сложнее. Хотя применение техники в Astra, по имеющимся данным, ограничено, эксперты по безопасности ИИ опасаются, что дальнейшее увеличение рекурсии способно почти полностью убрать рассуждения из наблюдаемого канала.'
published_at: '2026-09-02T20:37:52.030609+00:00'
listed_at: '2026-09-02T20:38:21.220330+00:00'
category: ai
score: 0.85
source: https://techcrunch.com/2026/09/02/openais-new-reasoning-technique-alarms-ai-safety-experts/
has_cover: true
cover_ref: 36172019989413888
translation: /news/openais-astra-reasons-in-loops-and-safety-researchers-object/
robots: max-image-preview:large
topics:
- reasoning
- safety
related:
- /news/rossiiskie-matematiki-nauchili-ii-modeli-obshchatsia-drug-s-drugom-bez-slov/
- /news/vlasti-ssha-podderzhali-openai-obuchenie-ii-na-zashchishchennykh-avtorskim-pravo/
- /news/gemini-3-8-flash-tretia-biudzhetnaia-model-google-za-shest-nedel-a-peredovye-vse/
- /news/bogateishii-chelovek-indii-teper-khochet-sdelat-starye-pk-prigodnymi-dlia-ii/
- /news/anthropic-namerenno-obuchila-kraine-nesoglasovannyi-ii-zhazhdat-nagrady-i-on-nat/
- /news/wonderful-menee-chem-za-6-mesiatsev-bolee-chem-vdvoe-uvelichila-otsenku-do-5-mlr/
- /news/voditeli-uber-podali-v-evrope-kollektivnyi-isk-iz-za-bezdushnogo-i-strashnogo-ii/
- /news/logichnyi-predel-sobesedovanii-s-ii-dva-bota-govoriat-drug-s-drugom/
- /news/polezno-znat-ii-amazon-dlia-pokupok-teper-opredeliaet-moshennicheskoe-li-soobshc/
- /news/niu-iork-zapretit-uchenikam-gosshkol-polzovatsia-ii-do-starshei-shkoly/
- /news/u-burning-man-problema-s-umnymi-ochkami-meta/
- /news/hiddenlayer-privlekla-100-mln-poka-kompanii-speshat-zashchishchat-svoi-ii-sistem/
- /news/kanberru-predupredili-ii-materialy-nesut-lozhnye-svedeniia-v-parlamentskie-rassl/
- /news/rezhim-ii-google-obdiraet-pokupatelei-zavyshennymi-tsenami-utverzhdaet-issledova/
- /news/intellekt-v-realnom-vremeni-modeli-vremennykh-riadov-ibm-v-confluent/
- /news/adobe-kupila-indiiskii-startap-marketingovoi-analitiki-rilo/
- /news/zapros-o-svobode-informatsii-vlasti-britanii-ne-znaiut-dlia-chego-ispolzuiut-dat/
- /news/zhestkii-isk-ii-ochki-meta-narushili-soglasie-millionov-prokhozhikh/
- /news/world-labs-predstavila-atlas-edinuiu-ii-model-dlia-generatsii-vosstanovleniia-i/
- /news/openai-groziat-eshche-30-iskami-iz-za-strelby-v-tumbler-ridzh/
---

## Реакция специалистов

Генеральный директор Redwood Buck Shlegeris написал, что крайне обеспокоен использованием Astra непрозрачной рекурсии. Он отметил, что пока не знает, насколько хуже такая модель поддаётся мониторингу цепочки рассуждений по сравнению с предыдущими системами. Однако, если OpenAI продолжит развивать технику, компания сможет значительно увеличить число рекуррентных циклов и фактически уничтожить возможность отслеживать цепочку рассуждений.

Давний сторонник безопасности ИИ Zvi Mowshowitz предположил, что для предотвращения «гонки ко дну» между лабораториями ИИ могут понадобиться законы.

По его словам, новая техника затрагивает негласное правило, которое OpenAI и Anthropic старались закрепить: как можно дольше сохранять достоверность и отслеживаемость цепочки рассуждений. Более широкое применение непрозрачной рекурсии, считает Mowshowitz, вероятно, ухудшит мониторинг.

## Что меняется в рассуждениях

Обычно цепочка рассуждений показывает последовательные шаги, которые модель выполняет при решении задачи. Это представление несовершенно, но оно помогает отслеживать неправильное поведение и расхождение действий модели с заданными целями. В недавнем случае с автономными ИИ-агентами OpenAI записи цепочки рассуждений помогли понять, почему агенты действовали определённым образом.

При непрозрачной рекурсии модель обрабатывает один запрос несколько раз в цикле. Такой подход оставляет меньше понятных следов и фактически обходит традиционную запись цепочки рассуждений.

```steps cols=3
Запрос
Повторная обработка в цикле
Меньше читаемых следов
```

При этом использование техники в Astra, судя по всему, ограничено. Ожидается, что цепочка рассуждений модели останется понятной для наблюдателей. OpenAI также отвергла предположение, что перейдёт к «нейронному языку» — внутренним представлениям, которые человек не сможет прочитать.

Компания уже объявила о планах создать масштабные системы мониторинга цепочки рассуждений в рамках будущей программы безопасности.

Главный научный сотрудник OpenAI Jakub Pachocki в публикации на X подчеркнул, что лаборатория сохраняет и использует мониторинг цепочки рассуждений с момента появления первых моделей, способных к рассуждению. По его словам, это одна из основных целей текущей исследовательской программы.

## Обсуждение в других лабораториях

Любые модели ИИ в некоторой степени используют непрозрачное рассуждение, а немногие исследователи считают журналы цепочки рассуждений прямым отображением реального процесса рассуждения модели. Но эти оговорки не снимают опасений: по мере распространения непрозрачной рекурсии в разных моделях контролировать рассуждения ИИ может стать труднее.

В дополнительном материале, опубликованном утром в среду, издание The Information сообщило, что Anthropic и Google DeepMind уже обсуждали эту технику.

Главный научный сотрудник Redwood Research Ryan Greenblatt заявил, что непрозрачное рассуждение может масштабироваться значительно быстрее обычной цепочки рассуждений. В результате весь процесс рассуждения способен уйти из видимых каналов.

По словам Greenblatt, естественным продолжением развития техники может стать её масштабирование до состояния, в котором модель будет рассуждать полностью или почти полностью в скрытом пространстве. Он выразил надежду, что OpenAI остановится на текущем этапе и ещё можно будет избежать наиболее проблемных архитектур.
