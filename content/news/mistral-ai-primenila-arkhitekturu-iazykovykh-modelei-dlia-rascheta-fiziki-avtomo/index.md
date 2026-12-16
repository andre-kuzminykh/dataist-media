---
lang: ru
title: Mistral AI применила архитектуру языковых моделей для расчёта физики автомобильных столкновений
teaser: Mistral AI представила Crashtral — физическую модель, которая рассчитывает деформации автомобиля при лобовом столкновении за несколько секунд. Она использует архитектуру трансформера, знакомую по языковым моделям, и должна дополнять традиционные расчёты при разработке машин, а не заменять их. Среди первых партнёров, испытывающих систему, — Stellantis. С января 2027 года Mistral планирует открыто публиковать веса модели на Hugging Face.
published_at: '2026-12-03T14:07:46.677181+00:00'
listed_at: '2026-12-03T14:08:00.718487+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/mistral-ai-applies-language-model-architecture-to-vehicle-crash-physics/
has_cover: true
cover_ref: 6064988822086298580
translation: /news/mistral-ai-applies-language-model-architecture-to-car-crash-physics/
related:
- /news/v-niu-iorke-vveli-moratorii-na-data-tsentry-no-ogromnyi-proekt-mogut-vse-zhe-pos/
- /news/glava-arm-soglasoval-kompensatsionnyi-paket-na-sotni-millionov-posle-otkaza-ot-p/
- /news/art-basel-miami-2026-khudozhniki-osmysliaiut-nastuplenie-ii-i-peredovykh-tekhnol/
- /news/ne-ignoriruite-eto-openai-anthropic-i-microsoft-srochno-prizvali-pereiti-na-pere/
- /news/bum-ii-v-evrope-mozhet-privesti-k-vybrosam-na-urovne-belgii-za-god/
- /news/openai-peredumala-otkliuchat-cursor-posle-novoi-sdelki-so-spacex/
- /news/kitai-uzhestochaet-kontrol-nad-potokom-vulgarnykh-i-odnotipnykh-ii-mikrodram/
- /news/novaia-zhaloba-o-narushenii-prav-cheloveka-kasaetsia-vybrosov-openai/
- /news/instagram-uzhestochaet-pravila-dlia-realistichnogo-kontenta-sozdannogo-ii-bez-po/
- /news/amazon-ubiraet-igrushki-s-ii-posle-serii-intsidentov-v-dukhe-chaki/
- /news/kak-sudam-otsenivat-dipfeikovye-dokazatelstva-federalnyi-sudia-predlagaet-plan-d/
- /news/perplexity-poimala-avtonomnogo-ii-khakera-pytavshegosia-ukrast-tokeny/
- /news/ne-panikuite-ii-poka-slishkom-leniv-chtoby-uluchshat-samogo-sebia/
- /news/aws-vpervye-pozvolit-zapuskat-claude-lokalno-v-infrastrukture-kompanii/
- /news/google-predstavila-gemini-4-live-i-live-translate-golosovye-modeli-v-tri-raza-de/
- /news/gendirektor-sonar-tarik-shaukat-ii-fabrikam-po-prezhnemu-nuzhna-pomoshch-liudei/
- /news/iz-za-pravil-premii-pridumannykh-do-epokhi-ii-clay-mathematics-institute-ne-znae/
- /news/politiki-speshno-dobivaiutsia-zapreta-kompaniiam-obuchat-ii-na-vashei-rabochei-p/
- /news/mnogie-populiarnye-prilozheniia-dlia-sozdaniia-dipfeikov-s-obnazhenkoi-po-prezhn/
- /news/amazon-razrabatyvaet-sobstvennye-bolee-bystrye-ii-chipy-no-vse-ravno-planiruet-d/
---

## Зачем нужна Crashtral

Crashtral, также называемая Mistral Crash Dynamics, — первая физическая базовая модель Mistral AI. Исследовательскую работу о ней компания опубликовала на arXiv.

Испытания на краш-тестах остаются одним из узких мест разработки автомобилей. Для физических тестов нужны дорогие прототипы, поэтому инженеры сначала проверяют конструкции с помощью анализа методом конечных элементов. Один подробный расчёт может занимать несколько часов на крупных вычислительных кластерах, а в отдельных случаях — до 24 часов.

Crashtral не предназначена для замены таких расчётов или официальной сертификации. Её задача — помочь инженерам раньше проверять больше вариантов конструкции.

Проект связан с инициативой, о которой 2 декабря объявили на саммите Tech Creators в Париже. Mistral, BMW, Siemens и ещё пять европейских компаний призвали шире применять ИИ при разработке продуктов. BMW и Mistral уже сотрудничают в разработке автомобилей: в мае они объявили о планах обучать специализированные модели ИИ на данных BMW, чтобы ускорить виртуальный анализ краш-тестов.

## Как модель рассчитывает деформации

Crashtral построена на архитектуре трансформера, которая лежит и в основе больших языковых моделей. Вместо текста она обрабатывает цифровые сетки автомобиля, содержащие миллионы узлов. Иерархический алгоритм преобразует их в несколько тысяч токенов.

Отдельные токены обозначают сварные швы, соединения и крепления — например, кронштейны двигателя. Их разрушение влияет на поведение автомобиля при столкновении. Затем модель рассчитывает деформацию каждого узла с точностью до миллиметра и отслеживает напряжение в материалах с интервалом в пять миллисекунд.

Для обучения Mistral создала более 40 000 полных симуляций автомобилей с восемью разными конструкциями. Компания проверила модели размером от 29 миллионов до 1,5 миллиарда параметров. Как и в языковых моделях, увеличение объёма данных и размера модели сопровождалось снижением ошибок.

Версия с 1,5 миллиарда параметров показала лучшие результаты, чем специализированные модели для отдельных автомобилей, обученные на том же объёме вычислений. Crashtral также справилась с новыми задачами, используя меньше симуляций:

```cards
- Для незнакомой конструкции грузовика модели хватило 44 симуляций — базовой модели для одного автомобиля потребовалось 108.
- При работе с сеткой, которая в пять раз детальнее обучающих данных, Crashtral использовала в 18 раз меньше симуляций, чем модель, обученная с нуля.
```

## Испытания и планы выпуска

По данным Mistral, в практических условиях требования Crashtral к вычислениям растут линейно вместе с размером сетки. Одной видеокарты Nvidia H200 достаточно для обработки сеток с 30 миллионами узлов — этого хватает для большинства серийных автомобилей.

Сейчас модель доступна в предварительной версии отдельным партнёрам. Stellantis проверяет её на своих эталонных данных, а Tata Consultancy Services оценивает её для промышленных процессов. Вместе с Nvidia Mistral также планирует разработать открытые инженерные бенчмарки.

С января 2027 года Mistral намерена публиковать веса модели на Hugging Face. В будущих версиях компания планирует добавить расчёты боковых и задних столкновений.

По оценке Dataist, Crashtral ускоряет раннюю проверку автомобильных конструкций, но её роль пока ограничена: модель дополняет традиционные расчёты, а не заменяет их и не отменяет официальную сертификацию. Насколько широко её можно будет применять, предстоит оценить партнёрам на собственных данных.
