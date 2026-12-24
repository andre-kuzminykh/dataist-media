---
lang: ru
title: Muse может покупать, писать письма и торговаться за пользователей — всё через WhatsApp
teaser: 'Meta представила Muse — ИИ-агента, которым управляют через WhatsApp. Он самостоятельно бронирует поездки, открывает сайты, заполняет формы, отправляет письма и может торговаться от имени пользователя. Покупки агент завершает только после одобрения, используя сервис Link от Stripe и одноразовые карты. Muse работает в изолированной виртуальной машине под наблюдением другого агента: Meta утверждает, что пароли и платёжные данные ему недоступны, а действия из этой среды не попадают в рекламную систему компании. Сначала Muse выйдет в США на iOS и Android.'
published_at: '2026-09-10T15:11:50.615948+00:00'
listed_at: '2026-09-10T15:12:13.169398+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/muse-can-shop-write-emails-and-negotiate-prices-for-users-all-through-whatsapp/
has_cover: true
cover_ref: 4374902782986340411
translation: /news/metas-muse-agent-runs-on-whatsapp-and-pays-through-link/
robots: max-image-preview:large
topics:
- agents
- society
related:
- /news/anthropic-stroit-ogromnuiu-sistemu-slezhki-za-aktivistami-protiv-ii-i-ikh-aktsii/
- /news/maven-robotics-khochet-otobrat-u-vas-kontrakt-na-vnedrenie-robotov/
- /news/sleduiushchee-ispytanie-ii-v-zdravookhranenii-integratsiia/
- /news/openai-gpt-6-astra-daet-matematikam-peredyshku-tak-zadumano/
- /news/mat-v-uzhase-ii-instagram-vyiskivaet-v-sotssetiakh-lichnye-dannye-o-ee-malenkikh/
- /news/openai-ne-dvizhetsia-k-snizheniiu-riska-katastroficheskoi-poteri-kontrolia-chlen/
- /news/novaia-model-deepseek-v4-1-flash-snizhaet-potrebnost-ii-agentov-v-pamiati/
- /news/my-nachali-teriat-kontrol-nad-ii-pora-ego-ostanovit/
- /news/vse-novoe-chto-teper-mozhno-delat-s-siri-ii/
- /news/panika-vokrug-bezopasnosti-ii-vyshla-v-meinstrim-preduprezhdeniia-anthropic-proz/
- /news/clearview-ai-testiruet-ii-instrument-kotoryi-pozvolit-politsii-raskopat-vashu-zh/
- /news/lidery-po-raskhodam-na-ii-v-avguste-sokratili-zatraty-na-sotrudnika-pochti-na-10/
- /news/sharnir-novogo-skladnogo-telefona-apple-izgotovili-s-pomoshchiu-ii/
- /news/openai-reshila-davniuiu-zadachu-roem-iz-10-000-agentov-no-ne-iskliuchaet-pomoshc/
- /news/gendirektor-apple-dzhon-ternus-luchshim-ustroistvom-dlia-ii-po-prezhnemu-ostaets/
- /news/populiarnyi-ii-assistent-instinct-poluchil-sobstvennyi-adres-elektronnoi-pochty/
- /news/weatherwatch-ii-model-prevzoshla-standartnye-metody-prognozirovaniia-tsiklonov/
- /news/raskhody-na-ii-na-sotrudnika-v-avguste-upali-letnee-zatishe-ili-trevozhnyi-signa/
- /news/shipt-stala-ocherednym-servisom-dostavki-s-ii-pomoshchnikom-dlia-pokupok/
- /news/instacart-zapustila-ii-pomoshchnika-dlia-pokupok-produktov-clementine/
---

## Что умеет Muse

Новый агент Meta рассчитан на самостоятельное выполнение задач — от бронирования поездок до покупок. Он работает в собственной виртуальной машине, а управлять им можно через WhatsApp.

Пользователь может поручить Muse простую задачу: отправить письмо или забронировать поездку. Meta утверждает, что агент справляется и с более крупными целями: сам планирует шаги, распределяет время и ресурсы, открывает браузер, заполняет формы и ведёт переговоры от имени пользователя. По словам компании, Muse способен выгоднее продать автомобиль, добиться снижения счёта или скорректировать план тренировок.

Долгие задачи агент должен продолжать выполнять даже после закрытия приложения. Meta говорит, что Muse сообщает о происходящем, когда что-то меняется или требуется подтверждение — например, перед отправкой письма или оплатой покупки.

Muse также запоминает важные для пользователя сведения и сам предлагает варианты. Здесь агент использует экосистему Meta: например, превращает сохранённый в Instagram ролик с рецептом в список покупок или предлагает меню для ужина с учётом пищевых аллергий друзей.

## Meta добавляет оплату через Link

Muse умеет платить через Link — сервис, созданный Stripe. Meta называет его первым ИИ-агентом, на которого распространяется защита покупок Link. Она рассчитана на случаи повреждения или потери товара, снижения цены и возврата.

При каждой оплате Link выпускает одноразовую карту, поэтому настоящие реквизиты карты остаются скрытыми. В будущем к системе должны подключиться Shop Pay и 1Password — тогда Muse сможет использовать уже сохранённые учётные данные.

```figure
src: fig_0.jpg
caption: "Перед покупкой Muse запрашивает подтверждение, а оплата проходит через сервис Link компании Stripe"
source: "Источник: [the-decoder.com](https://the-decoder.com/muse-can-shop-write-emails-and-negotiate-prices-for-users-all-through-whatsapp/)"
```

Так Meta обошла OpenAI: компания отказалась от собственной функции оплаты в ChatGPT и вернула оформление заказа продавцам. Пользователи по-прежнему могли искать товары в чате, но покупали их уже за его пределами, а подключение продавцов оставалось ручной задачей.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/09/meta-muse-sizzle-video.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/muse-can-shop-write-emails-and-negotiate-prices-for-users-all-through-whatsapp/)"
```

## Изоляция защищает данные

Большую часть анонса Meta посвятила безопасности, а более подробное описание вынесла в отдельную публикацию. Muse Secure VM должна работать на отдельной облачной машине, изолированной от внешних агентов. Там же, по словам Meta, хранятся данные для входа в подключённые сервисы.

На той же машине, отдельно от Muse, работает второй агент — Sentinel. Ничто из действий Muse не должно попадать в интернет без разрешения Sentinel. Сам Muse, утверждает Meta, не видит ни пароли, ни платёжные методы. Учётные данные должны поступать в защищённое хранилище, которым агент может пользоваться, но не может просматривать его содержимое.

Перед чувствительными действиями Muse должен запросить подтверждение и показать полную историю своих шагов. Пользователь сам решает, к каким приложениям подключать агента и какие права ему выдавать: например, разрешить только чтение писем или также их отправку. Доступ можно в любой момент изменить или полностью отключить.

Meta не раскрывает показатели надёжности системы. Исследователи по безопасности уже показывали, как манипуляции с содержимым могут перехватывать управление агентами. В браузере Comet от Perplexity для захвата учётной записи менеджера паролей оказалось достаточно поддельного приглашения в календаре.

## Рекламная система Meta уже использует чаты с ИИ

Пользователь может запретить Meta использовать его взаимодействия для обучения ИИ-моделей. По словам компании, Muse не передаёт разговоры и данные из виртуальной машины рекламным системам Meta. Агент также должен забыть полученную информацию, если пользователь его об этом попросит.

Позже в этом году Meta планирует выпустить Muse Confidential VM. Эта версия должна шифровать всю виртуальную машину ключом, который хранится только у пользователя.

Для Meta ИИ это правило не действует. С декабря компания использует взаимодействия с ассистентом для персонализации рекламы и контента в Facebook и Instagram в большинстве регионов. Исключение составляют чувствительные темы, включая религию, здоровье и политические взгляды.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/09/Muse_FieldTrip.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/muse-can-shop-write-emails-and-negotiate-prices-for-users-all-through-whatsapp/)"
```

## Meta говорит о «персональном сверхинтеллекте»

Meta называет «персональный сверхинтеллект» одной из самых преобразующих технологий. Эту же тему Марк Цукерберг сделал центральной в недавнем эссе компании, а Muse представил как первый шаг к такой системе.

Модель, лежащая в основе агента, за пять месяцев заметно сократила отставание от передовых моделей. Выпущенная в апреле Muse Spark набрала бы только 31 балл в текущей версии Artificial Analysis Intelligence Index v4.3. С начала сентября версия 1.3 получает 44 балла на доступном уровне xhigh и 48 баллов на уровне max, который пока открыт только для партнёров.

```facts cols=3
31 | Muse Spark
44 | версия 1.3, уровень xhigh
48 | версия 1.3, уровень max
47 | GPT-5.6 Sol, уровень max
53 | GPT-6 Astra и Claude Fable 5.1
```

GPT-5.6 Sol (Max) набирает 47 баллов, а GPT-6 Astra (Max) и Claude Fable 5.1 — по 53.

В мае стало известно, что Meta обучает агента Hatch. Он учится в изолированных веб-средах на симуляциях настоящих сайтов, включая DoorDash, Etsy и Reddit. Вероятно, Muse создан на его основе. Позже появились сообщения о платном продукте стоимостью до $200 в месяц.

Сначала Muse выйдет в США для iOS и Android. Позже его должны связать с очками Meta на базе ИИ. Пользователям дадут бесплатный лимит, который будет регулярно пополняться. Для расширенного доступа Meta предлагает подписки.
