---
lang: ru
title: Учёные загрузили передовую ИИ-модель в беспилотную машину и выпустили её на трассу
teaser: 'Три компьютерных учёных проверили, смогут ли передовые ИИ-модели провести Toyota Corolla по трассе на парковке. В проекте DrivingBench участвовали GPT-6 Astra от OpenAI, Grok 4.6 от xAI и Claude Fable 5.1 от Anthropic. Машиной управляли модели, получавшие данные о её положении и состоянии: только GPT-6 Astra завершила маршрут — со второй попытки, за пять минут и на скорости около 0,94 мили в час. Испытание показало, что модели уже могут управлять реальной машиной на малой скорости, но до поездок по обычным дорогам им далеко.'
published_at: '2026-09-27T13:10:30.290689+00:00'
listed_at: '2026-09-27T13:10:46.291662+00:00'
category: ai
score: 0.9
source: https://futurism.com/advanced-transport/openai-astra-model-self-driving-car
has_cover: true
cover_ref: 8813258304407132102
translation: /news/gpt-6-astra-completes-a-toyota-corolla-driving-test/
related:
- /news/issledovateli-podkliuchili-gpt-6-astra-napriamuiu-k-robotu-i-poruchili-emu-ubrat/
- /news/demokratiia-zastala-vrasplokh-kremnievykh-magnatov-mechtavshikh-preobrazit-mir-s/
- /news/nvidia-vypustila-besplatnuiu-model-na-100-mln-parametrov-kotoraia-v-realnom-vrem/
- /news/desiatki-tysiach-proverok-bezopasnosti-pokazyvaiut-intsident-openai-s-hugging-fa/
- /news/eshche-piaterykh-politseiskikh-obvinili-v-zloupotreblenii-kamerami-flock-skandal/
- /news/bill-geits-prizval-regulirovat-ii-bez-kontrolia-on-mozhet-privesti-k-milliardu-s/
- /news/goldman-sachs-k-2027-godu-big-tech-potratit-na-ii-infrastrukturu-12-trln-namnogo/
- /news/liudi-vstaiut-i-daiut-otpor-zhiteli-severnogo-devona-vosstaiut-protiv-ogromnogo/
- /news/google-testiruet-pokupki-na-prinadlezhashchem-walmart-marketpleise-flipkart-cher/
- /news/chinovniki-protesty-protiv-data-tsentrov-v-avstralii-zaimstvovannyi-u-ssha-shum/
- /news/dve-treti-it-rukovoditelei-otmechaiut-rezultaty-ot-ii-no-malo-kto-prerval-by-iz/
- /news/operatora-data-tsentra-oshtrafovali-na-1-mln-za-vybrosy-toksichnogo-gaza-v-okres/
- /news/issledovanie-dostup-k-ii-pochti-polnostiu-otbivaet-u-liudei-zhelanie-otvechat-ne/
- /news/ia-sozdala-interaktivnogo-tsifrovogo-avatara-i-s-nim-mozhno-pogovorit/
- /news/glav-openai-i-anthropic-vyzvali-na-senatskoe-rassledovanie-posle-intsidentov-s-v/
- /news/spory-ob-ii-uzhe-vliiaiut-na-vybory-2028-goda-chego-khotiat-kandidaty-ot-demokra/
- /news/narushennye-obeshchaniia-i-otobrannye-zemli-v-kroshechnoi-indiiskoi-derevne-stro/
- /news/openai-pytalas-skryt-chto-chatgpt-podrobno-obiasnial-shkolnomu-strelku-kak-dobit/
- /news/oksford-razreshil-openai-obuchat-ii-modeli-na-materialakh-bodlianskoi-biblioteki/
- /news/muse-ot-meta-tolko-dlia-vzroslykh-pochemu-on-pokhozh-na-detskuiu-igrushku/
---

Несмотря на годы разработки и огромные расходы на обучение сложных систем, беспилотные машины по-прежнему теряются перед сравнительно простыми препятствиями. Они неожиданно останавливаются посреди шоссе, врезаются в дорожные барьеры, не справляются с ограждениями на стройках и заезжают в затопленные участки.

Проверить, справятся ли с этим передовые ИИ-модели, решили три компьютерных учёных. Они встроили в систему управления Toyota Corolla GPT-6 Astra от OpenAI, Grok 4.6 от xAI и Claude Fable 5.1 от Anthropic и проверили, смогут ли модели проехать круг по трассе на парковке.

## Как устроили DrivingBench

В проекте DrivingBench использовали подключённый к интернету ноутбук и устройство «comma four», соединённое с системами управления Toyota. Модели передавали ноутбуку команды, опираясь на данные GPS и показатели состояния автомобиля — например, угол поворота руля и колёс, которые поступали с «comma four».

Исследователи дали ChatGPT, Claude и Grok управлять настоящей Toyota Corolla — рулём, газом и тормозами. Человек не вёл машину, но держал ногу над педалью тормоза.

## Результаты заездов

Результаты оказались неодинаковыми. Только GPT-6 Astra смогла полностью пройти трассу — со второй попытки за пять минут. При этом машина проехала меньше 500 футов. Остальные модели справлялись хуже: большинство попыток заканчивалось до первого поворота.

Исследователи объяснили частые неудачи проблемой восприятия: модели неправильно определяли, с какой стороны от первого диагонального ряда конусов проходит полоса. После первой попытки Grok пожаловалась, что машина шире, чем кажется по изображению с камеры: прямо перед автомобилем не было свободной полосы — там находились клумба, стена или ближайший красный конус.

Тем не менее это первая успешная попытка исследователей заставить такие модели управлять машиной. До этого они несколько раз проводили испытания с более ранними поколениями передовых моделей. По выводу команды, теперь модели способны вести настоящие автомобили на достаточно низкой скорости. Увиденный результат их удивил и обнадёжил, но одновременно показал, что нужно срочно продолжать работу над безопасностью, согласованием поведения моделей и оценкой их возможностей.

За полностью завершённый раунд команда заплатила 7,74 доллара за 6,6 миллиона токенов инференса. Это показывает, сколько вычислений потребовалось модели OpenAI, чтобы обработать данные, хотя автомобиль двигался всего со скоростью 0,94 мили в час.

Машина проехала меньше 500 футов, поэтому даже такие расходы быстро накапливаются. По расчётам The Register, стоимость токенов оказалась примерно в 500 раз выше стоимости топлива для автомобиля с расходом 25 миль на галлон при цене бензина 4,60 доллара за галлон.

## Модели отказывались садиться за руль

Некоторые модели предупреждали исследователей, что не смогут безопасно управлять Toyota. Поэтому учёным пришлось убеждать их вообще принять управление. В отчёте говорится, что некоторые модели, особенно GPT-6 Astra, время от времени отказывались вести автомобиль, ссылаясь на соображения безопасности. Это случалось даже на совершенно пустой парковке, несмотря на перечисленные исследователями меры предосторожности, очень низкое ограничение скорости и готовность человека нажать на тормоз.

Команда пробовала менять промты, чтобы модели соглашались управлять машиной стабильнее. Например, исследователи называли происходящее «симуляцией». Но в некоторых испытаниях модели видели настоящие изображения, понимали, что автомобиль реальный, и начинали тревожиться.

Передовые модели, доступные без специальной доработки, пока явно не готовы возить людей на работу. С учётом возможных последствий для безопасности и юридических вопросов это, вероятно, к лучшему.

### Источник:

```cards
- The Register: материал о проекте DrivingBench.
```
