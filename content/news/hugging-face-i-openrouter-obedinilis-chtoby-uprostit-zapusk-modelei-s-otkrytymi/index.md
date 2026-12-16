---
lang: ru
title: Hugging Face и OpenRouter объединились, чтобы упростить запуск моделей с открытыми весами
teaser: 'Hugging Face и OpenRouter объединяют сервисы, чтобы упростить запуск моделей с открытыми весами. Теперь запросы к языковым моделям через инференс Providers будут направляться через OpenRouter: он выберет поставщика по текущим цене, скорости и надёжности и повторит запрос у другого, если первый не сработает. Код и токен Hugging Face менять не нужно. OpenRouter обслуживает более 800 триллионов токенов в месяц для свыше 10 миллионов пользователей и маршрутизирует запросы между более чем 600 моделями и 80 поставщиками.'
published_at: '2026-11-16T17:19:33.714576+00:00'
listed_at: '2026-11-16T17:20:41.524876+00:00'
category: ai
score: 0.9
source: https://huggingface.co/blog/openrouter
has_cover: true
cover_ref: 17361383613318615280
translation: /news/hugging-face-will-route-language-models-through-openrouter/
related:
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
---

## Как меняется маршрутизация

Раньше инференс Providers выбирал одного поставщика и возвращал его ошибку, если запрос не проходил. Теперь OpenRouter оценивает поставщиков по текущим показателям и подбирает лучший баланс цены, скорости и надёжности. Если поставщик замедляется или начинает давать сбои, трафик перенаправляется, а неудачный запрос повторяется у следующего подходящего поставщика в рамках того же вызова.

По измерениям OpenRouter, новая маршрутизация сократила ошибки, связанные с нехваткой мощности, на 46%. Время до первого токена улучшилось на 16,9%, а пропускная способность — на 16,3%.

Для каждой модели можно оставить политику по умолчанию или указать предпочтение в идентификаторе модели:

```prompt Команды маршрутизации
zai-org/GLM-5.3            # default: best mix of price, speed and reliability
zai-org/GLM-5.3:fastest    # highest throughput
zai-org/GLM-5.3:cheapest   # lowest price
zai-org/GLM-5.3:novita     # only Novita
```

По умолчанию выбирается лучший баланс цены, скорости и надёжности. Суффиксы `:fastest`, `:cheapest` и `:novita` задают соответственно максимальную пропускную способность, минимальную цену или единственного поставщика — Novita.

```figure
src: fig_1.jpg
source: "Источник: [huggingface.co](https://huggingface.co/blog/openrouter)"
```

Маршрутизация учитывает и кэш промта: диалог остаётся у поставщика, где хранится кэш. Чтобы явно закрепить сессию, можно передавать постоянный UUID диалога в заголовке `X-HF-Session-Id`. Подробности приведены в руководстве по кэшированию промтов.

```figure
src: fig_3.jpg
source: "Источник: [huggingface.co](https://huggingface.co/blog/openrouter)"
```

## Рост открытых моделей и разница в цене

На OpenRouter доля токенов моделей с открытыми весами выросла с 26,8% в октябре 2025 года до 71,7% в конце сентября 2026-го. В июле она достигала 77,5%. За тот же период недельный объём таких моделей увеличился более чем в 60 раз, тогда как объём закрытых моделей — почти в 10 раз. По данным рейтинга, на этой неделе самая используемая модель OpenRouter — DeepSeek V4.1 Flash 1017 с открытыми весами: на неё пришлось 59,2 триллиона токенов. Источник данных — OpenRouter, октябрь 2026 года.

```html
<figure class="my-10 md:my-14 fade-in max-w-4xl mx-auto w-full"><div class="arxiv-chart flex flex-col items-center"><img src="https://dataist.ai/news/hugging-face-i-openrouter-obedinilis-chtoby-uprostit-zapusk-modelei-s-otkrytymi/fig_0.jpg" alt="" class="w-full object-contain rounded-lg">
<p class="text-xs md:text-sm text-gray-500 dark:text-gray-400 mt-2 text-center font-mono">Источник: <a href="https://huggingface.co/blog/openrouter" target="_blank" rel="noopener nofollow" class="underline hover:no-underline">huggingface.co</a></p><figure class="my-10 md:my-14 fade-in max-w-4xl mx-auto w-full"><div class="arxiv-chart flex flex-col items-center"><video src="https://dataist.ai/news/hugging-face-i-openrouter-obedinilis-chtoby-uprostit-zapusk-modelei-s-otkrytymi/fig_4.mp4" class="w-full object-contain rounded-lg" autoplay loop muted playsinline preload="metadata"></video><p class="text-xs md:text-sm text-gray-500 dark:text-gray-400 mt-2 text-center font-mono">Источник: <a href="https://huggingface.co/blog/openrouter" target="_blank" rel="noopener nofollow" class="underline hover:no-underline">huggingface.co</a></p></div></figure><figure class="my-10 md:my-14 fade-in max-w-4xl mx-auto w-full"><div class="arxiv-chart flex flex-col items-center"><video src="https://dataist.ai/news/hugging-face-i-openrouter-obedinilis-chtoby-uprostit-zapusk-modelei-s-otkrytymi/fig_5.mp4" class="w-full object-contain rounded-lg" autoplay loop muted playsinline preload="metadata"></video><p class="text-xs md:text-sm text-gray-500 dark:text-gray-400 mt-2 text-center font-mono">Источник: <a href="https://huggingface.co/blog/openrouter" target="_blank" rel="noopener nofollow" class="underline hover:no-underline">huggingface.co</a></p></div></figure>
</div></figure>
```

Модели с открытыми весами в среднем примерно в четыре раза дешевле. Миллион входных токенов стоит $0,28, а выходных — $1,62. Для закрытых моделей соответствующие цены составляют $1,27 и $6,36.

На самых сложных бенчмарках лучшие модели с открытыми весами пока уступают лучшим проприетарным. В Artificial Analysis Intelligence Index модель Kimi K3.1 Pro набрала 46 баллов против 65 у Claude Fable 5.2. При этом стоимость задачи для Kimi — около одной седьмой от цены Claude: $3,68 против $26,54. Для многих видов работы такой компромисс оправдан.

```figure
src: fig_2.jpg
source: "Источник: [huggingface.co](https://huggingface.co/blog/openrouter)"
```

## Совместимость и настройки

Маршрутизатор поддерживает для всех разговорных моделей API Chat Completions и Responses от OpenAI, а также Messages API от Anthropic — независимо от того, какой поставщик обслуживает запрос. Пользователи могут выбрать агента для программирования или программный набор и модель, а затем воспользоваться инструкциями по настройке или передать всю настройку своему агенту.

```figure
src: fig_6.mp4
source: "Источник: [huggingface.co](https://huggingface.co/blog/openrouter)"
```

```figure
src: fig_7.mp4
source: "Источник: [huggingface.co](https://huggingface.co/blog/openrouter)"
```

Доступ к дополнительным сервисам Hugging Face остаётся под тем же токеном: хранилищу Storage Buckets, вычислениям через Jobs и выделенному инференсу через инференс Endpoints. Тарифы PRO, Team и Enterprise включают ежемесячные кредиты на вычисления и инференс.

```figure
src: fig_8.jpg
source: "Источник: [huggingface.co](https://huggingface.co/blog/openrouter)"
```

```figure
src: fig_9.jpg
source: "Источник: [huggingface.co](https://huggingface.co/blog/openrouter)"
```

```figure
src: fig_10.jpg
source: "Источник: [huggingface.co](https://huggingface.co/blog/openrouter)"
```

Цены на модели не меняются: пользователь платит по тарифу поставщика через счёт Hugging Face, без дополнительной наценки со стороны Hugging Face. Пользователи PRO получают кредит $2 в месяц, а организации на Team и Enterprise — по $2 на место. Подробности доступны в разделах Pricing и Billing.

Генерация изображений, видео и аудио продолжит работать по прежней схеме — напрямую через Hugging Face инференс Providers, без OpenRouter. Для неё сохраняются тот же токен и API, а также доступ к десяткам тысяч LoRA.

## Где смотреть сведения о запросах

На страницах моделей можно сразу общаться с моделью через виджет. Вкладка Providers показывает всех поставщиков, к которым OpenRouter может направить запрос, а также их цены на входные и выходные токены, скорость и доступность за последние 24 часа. Во вкладке Metrics собраны лучшие показатели среди поставщиков: цена, пропускная способность, время до первого токена, длина контекста и доступность.

Обзор использования показывает расходы с разбивкой по поставщикам, которым направлялись запросы. В настройках можно отключить любого поставщика: маршрутизатор не будет отправлять ему запросы. У организаций есть такие же настройки; они применяются ко всем запросам, оплачиваемым организацией.

## Ограничение для собственных ключей

Запросы к языковым моделям теперь проходят через OpenRouter и оплачиваются со счёта пользователя или организации в Hugging Face. Поэтому подключить к таким моделям собственный API-ключ поставщика больше нельзя. Вместо этого можно выбрать поставщика суффиксом в идентификаторе модели — `model:provider` — или отключить его в настройках; менять код не требуется. Собственные ключи для поставщиков изображений и видео продолжают работать.

## Следующие шаги

Переход на OpenRouter — первый этап партнёрства. Далее Hugging Face планирует добавить возможность подключить аккаунт OpenRouter и направлять через него больше типов задач. Начать работу можно с выбора модели или документации инференс Providers.

По оценке Dataist, новая схема упрощает выбор поставщика и повышает устойчивость запросов, но меняет порядок оплаты и лишает пользователей языковых моделей возможности подключать собственные ключи поставщиков. При этом генерация изображений, видео и аудио остаётся вне маршрутизации OpenRouter.
