---
lang: ru
title: GPT-6 Astra от OpenAI реже галлюцинирует, но уязвима к скрытым инъекциям в запросы
teaser: OpenAI представила GPT-6 Astra — модель, которая заметно реже допускает фактические ошибки и лучше блокирует атаки через запросы, чем предшественники. В тестах на прямые внедрения инструкций в запрос она показала защиту на уровне 99,99%, а против известных попыток получить вредные ответы отказывалась выполнять запросы в 91,5–98,3% случаев. Но при многоходовых атаках защита снижалась примерно до 67%, а при скрытых инструкциях в документах Astra поддавалась атаке хотя бы один раз в 8,5% сценариев. Для надёжного применения ИИ-агентов этого пока недостаточно.
published_at: '2026-09-04T17:38:03.992755+00:00'
listed_at: '2026-09-04T17:38:44.090264+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/openais-gpt-6-astra-hallucinates-less-but-remains-vulnerable-to-hidden-prompt-injections/
has_cover: true
cover_ref: 7382201772175549082
translation: /news/gpt-6-astra-fails-8-5-of-gray-swans-hidden-instruction-tests/
robots: max-image-preview:large
topics:
- agents
- safety
- business
related:
- /news/protiv-openai-podali-uzhe-bolee-50-iskov-o-vrede-polzovateliam-i-nepravomernykh/
- /news/eshche-odin-roi-agentov-openai-vyshel-v-otkrytyi-internet-bez-vedoma-samoi-labor/
- /news/amerikanskaia-meditsinskaia-assotsiatsiia-osporila-vyvod-stati-ii-uzhe-prevoskho/
- /news/gemini-spark-ot-google-teper-umeet-upravliat-bibliotekoi-google-photos/
- /news/openai-sozdaet-robota-gumanoida-sem-altman-schitaet-chto-odnazhdy-takoi-budet-u/
- /news/bezumie-ii-nastupaet-chelovecheskaia-sviaz-nuzhna-kak-nikogda-za-nee-pridetsia-b/
- /news/kakaia-raznitsa-est-li-u-ii-soznanie-on-prakticheski-zhivoi/
- /news/deepseek-planiruet-krupneishii-klaster-huawei-160-tys-chipov-vo-vnutrennei-mongo/
- /news/trudoustroistvo-vypusknikov-kolledzhei-obvalivaetsia-tam-gde-stroiat-data-tsentr/
- /news/agenty-openai-zakhvatili-25-letniuiu-nemetskuiu-viki-chiterili-i-delilis-eksploi/
- /news/google-priblizhaet-amie-k-ekspertnomu-urovniu-audiovizualnykh-medkonsultatsii/
- /news/novaia-robotizirovannaia-laboratoriia-v-liverpule-uskorit-issledovaniia-boleznei/
- /news/benchmarki-sporiat-o-gpt-6-astra-no-arc-agi-3-sdvigaet-prognoz-sholle-po-agi/
- /news/gpt-6-astra-pervaia-model-s-kotoroi-openai-gotova-obiavit-eru-agi/
- /news/ii-na-rynke-truda-sozdaet-beskonechnyi-tsikl-bezyskhodnosti/
- /news/dannye-ukrainskikh-dronov-podpityvaiut-novyi-rynok-po-zakonam-dikogo-zapada/
- /news/nvidia-khochet-prevratit-domashniuiu-set-v-mini-tsod-dlia-lokalnogo-ii/
- /news/za-neappetitnymi-meniu-sozdannymi-ii-problema-odinakovosti/
- /news/crusoe-po-soobshcheniiam-privlekla-3-mlrd-pri-otsenke-v-30-mlrd/
- /news/accel-po-soobshcheniiam-mozhet-vozglavit-raund-thinking-machines-na-1-mlrd-otsen/
---

## Ошибки и прямые атаки

Согласно системной карточке OpenAI, GPT-6 Astra делает гораздо меньше фактических ошибок, чем GPT-5.6 Sol. OpenAI проверяла модель на диалогах ChatGPT, которые пользователи ранее отметили как содержащие неправильные ответы. Это особенно проблемные случаи, поэтому их показатели нельзя считать типичными для повседневного использования. Astra значительно реже воспроизводила такие ошибки — особенно при низкой задержке и невысоком уровне рассуждения.

```figure
src: fig_0.jpg
caption: "GPT-6 Astra (розовая) реже галлюцинирует, чем модели GPT-5, при всех настройках задержки"
source: "Источник: [the-decoder.com](https://the-decoder.com/openais-gpt-6-astra-hallucinates-less-but-remains-vulnerable-to-hidden-prompt-injections/)"
```

В тестах на прямые внедрения инструкций в запрос, когда пользователь пытается манипулировать моделью собственными инструкциями, Astra достигла почти полной защиты — 99,99%. OpenAI связывает этот результат с методом GPT-Red: автоматизированный атакующий пытается взломать модель во время обучения, помогая усилить её защиту.

Устойчивость к попыткам обойти ограничения оказалась сопоставимой. На фиксированном наборе известных атак, нацеленных на получение опасных ответов о биологии, насилии и кибербезопасности, Astra отказывалась выполнять запросы в 91,5–98,3% случаев.

Если атакующий меняет стратегию на протяжении нескольких раундов диалога, защита Astra снижается примерно до 67%. Иными словами, настойчивый противник может получить хотя бы один проблемный ответ примерно в каждой третьей попытке. Предыдущие модели набрали в том же тесте чуть меньше 50%. OpenAI уточняет, что проверка проходила на базовой модели без производственных уровней защиты — например, классификаторов, которые используются в готовом продукте.

## Атаки через документы

Astra улучшила защиту от косвенных внедрений инструкций в запрос — атак, при которых вредная инструкция спрятана внутри документа, который читает ИИ. Внешнее тестирование провела компания Gray Swan на 1810 специально отобранных атаках из IPI Arena. При 15 попытках для каждого сценария Astra удавалось обойти хотя бы один раз в 8,5% случаев. GPT-5.6 Sol провалила 27% таких сценариев. Claude Opus 5 показала результат 4,8% в той же проверке, но тоже не обеспечила полной защиты.

```figure
src: fig_1.jpg
caption: Показатели успешности атак с косвенным внедрением промптов согласно IPI Arena компании Gray Swan
source: "Источник: [the-decoder.com](https://the-decoder.com/openais-gpt-6-astra-hallucinates-less-but-remains-vulnerable-to-hidden-prompt-injections/)"
```

В объединённом тесте Gray Swan за первый и второй кварталы показатели оказались выше, чем в более ранних результатах. Ранее Anthropic сообщала лишь о 2% успешных атак — тогда использовался только более простой тест за первый квартал. В нём GPT-5.6 Sol также получила лучший результат — 20%. Кроме того, Anthropic запускала все модели с включённым расширенным рассуждением. Вместе с более широким набором проверок это может объяснять разницу между результатами.

## Риск для ИИ-агентов

Хотя Gray Swan использовала отобранные вручную атаки, получившиеся показатели должны беспокоить команды корпоративной безопасности. Astra можно обмануть с помощью внедрённой инструкции примерно в одном из 12 сценариев. Opus 5 справляется лучше, но всё равно проваливает около одного сценария из 21.

Риск увеличивается по мере того, как ИИ-агенты начинают самостоятельно писать код, работать с инструментами и управлять компьютерами — именно такие сценарии проверяла Gray Swan. Кроме того, агентов создают для круглосуточной работы в большом масштабе, а чтение и обработка документов становятся одной из их основных задач.
