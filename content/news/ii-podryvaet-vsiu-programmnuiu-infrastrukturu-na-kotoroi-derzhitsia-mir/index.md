---
lang: ru
title: ИИ подрывает всю программную инфраструктуру, на которой держится мир
teaser: 'Компания Calif сообщила, что с помощью новой модели OpenAI нашла критическую уязвимость в Java — языке программирования, на котором работает значительная часть интернет-сервисов и финансовых систем. Исследователю понадобился час, чтобы обнаружить ошибку, ещё два — чтобы подготовить способ её эксплуатации; на токены ИИ он потратил менее $200. Уязвимость Java4Shell позволяет получить доступ к системе, извлечь чувствительные данные или удалённо выполнить код. По оценке Calif, проблема может затронуть практически все крупные компании: Java используют около 90% компаний из списка Fortune 500.'
published_at: '2026-11-18T20:13:27.229513+00:00'
listed_at: '2026-11-18T20:13:39.057566+00:00'
category: ai
score: 0.9
source: https://futurism.com/artificial-intelligence/ai-breaking-software-powers-world
has_cover: true
cover_ref: 235321975508907368
translation: /news/ai-threatens-the-software-infrastructure-the-world-depends-on/
related:
- /news/sema-altmana-uzhe-ne-smushchaet-chto-v-novom-filme-ego-sygraet-endriu-garfild-eg/
- /news/obnovlenie-project-genie-ot-google-deepmind-dobavilo-genie-4-sviazannye-miry-i-g/
- /news/pochemu-doobuchenie-dlitsia-dolshe-chem-sleduet-iz-chisla-operatsii-s-plavaiushc/
- /news/posle-ipo-amazon-i-google-budut-vladet-pochti-30-anthropic-vdvoem/
- /news/prosto-nelepo-znamenityi-filosof-sporit-s-ideei-soznaniia-u-ii/
- /news/microsoft-zameniaet-storonnie-ii-modeli-v-svoikh-produktakh-bolee-deshevymi-sobs/
- /news/ii-funktsiia-google-v-poiske-poluchila-sobstvennyi-rezhim-inkognito/
- /news/za-kulisami-pervoi-obshchei-vstrechi-nvidia-posle-ukhoda-dzhensena-khuanga-povys/
- /news/openai-ee-modeli-dobavili-god-optimizatsii-chipov-poverkh-inzhenernoi-raboty-amd/
- /news/nvidia-utochnila-kogda-budet-i-ne-budet-finansirovat-oblachnykh-provaiderov-dlia/
- /news/indiiskaia-humyn-labs-privlekla-47-mln-chtoby-snabzhat-amerikanskie-kompanii-v-s/
- /news/startap-v-sfere-zapakhov-utverzhdaet-chto-ego-ii-nos-ne-ustupaet-chelovecheskomu/
- /news/novaia-funktsiia-visuals-ot-suno-obediniaet-sozdannuiu-ii-muzyku-s-sozdannym-ii/
- /news/lovable-predlagaet-sozdat-delo-mechty-s-pomoshchiu-vaib-kodinga/
- /news/elton-dzhon-neozhidanno-poiavilsia-na-premii-aria-chtoby-podderzhat-avstraliiski/
- /news/google-budet-khranit-chaty-gemini-dva-mesiatsa-vmesto-72-chasov-dazhe-s-vykliuch/
- /news/orientirovannaia-na-privatnost-alternativa-chatgpt-i-claude-ot-proton-lumo-vyshl/
- /news/pedestal-ai-privlekla-47-mln-chtoby-vnedrit-ii-agentov-v-tsepochki-postavok/
- /news/slovo-human-stalo-slovom-goda-po-versii-cambridge-dictionary/
- /news/bolshe-treti-pokoleniia-z-polagaiutsia-na-ii-v-poiskakh-druzheskogo-obshcheniia/
---

## Как работает Java4Shell

Уязвимость обнаружили в декодере Base64 — компоненте Java, который представляет двоичные данные в виде читаемого текста. Ошибка возникает, когда программа пытается обработать строку из 64 символов «A» с одним знаком равенства. В результате Java неверно выполняет код, что обычно приводит к сбою программы из-за перегрузки памяти.

Используя новую модель OpenAI GPT-6 cyber, исследователи смогли управлять повреждением памяти. Это открывает путь к доступу к системе: злоумышленник может получить конфиденциальные данные или удалённо запустить код.

Отдельный риск связан с Keycloak — популярной системой аутентификации с открытым исходным кодом. Её используют крупные организации, в том числе NASA и UnitedHealthcare. Старший исследователь Calif Брюс Данг сказал The New York Times, что Java — основа современной экономики и уязвимость затронет практически все крупные компании.

## Сбои в цифровых системах

Находка появилась на фоне череды нарушений в работе цифровой инфраструктуры. В последние недели останавливались банки и широко используемые продукты Microsoft, выходила из строя национальная система управления воздушным движением, а сервисы Apple испытывали перебои.

На этой неделе хакеры проникли на сайты сотен крупных организаций и внедрили вредоносный код JavaScript, чтобы красть деньги и данные банковских карт посетителей. В Европе также взламывали системы управления морозильниками, которые используют продуктовые магазины и банки крови. Связь этих событий с атаками с применением ИИ не установлена, но они усиливают опасения за надёжность цифровых систем, от которых зависят повседневные услуги.

В прошлом месяце исследователи Calif с помощью модели OpenAI обнаружили серьёзные уязвимости в PHP. Это программное обеспечение лежит в основе почти 70% сайтов в интернете.

## «Кентавр-хакер»

Исследователи Calif называют новую угрозу «кентавром-хакером» — сочетанием человека и ИИ. Пока специалист направляет модель, но, по предупреждению исследователей, может наступить момент, когда автономная модель сможет наносить ущерб без человеческого управления.

Данг сказал The New York Times, что не знает, сколько времени остаётся до этого: возможно, три месяца или три года. Пока, по его словам, лучший хакер — кентавр-хакер.

По оценке Dataist, случай с Java показывает, как ИИ сокращает время и расходы на поиск и эксплуатацию уязвимостей в программном обеспечении, от которого зависят крупные организации. При этом источник не связывает перечисленные сбои и атаки с ИИ: речь идёт о растущих рисках для инфраструктуры, а не о доказанной общей причине произошедших инцидентов.
