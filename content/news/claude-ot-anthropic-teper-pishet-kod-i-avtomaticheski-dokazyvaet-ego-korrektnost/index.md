---
lang: ru
title: Claude от Anthropic теперь пишет код и автоматически доказывает его корректность
teaser: 'Anthropic вместе с партнёром Theorem поручила Claude математически проверить существующий код и построить формальные доказательства его корректности. За несколько недель модель сгенерировала около 180 миллионов строк доказательств для 123 библиотек с открытым исходным кодом и обнаружила сотни ошибок, пропущенных обычными тестами. У подхода есть строгие ограничения: доказательства действуют лишь для определённых процессоров, однопоточных программ и входных данных меньше 64 МБ. Anthropic рассчитывает, что формальная проверка с помощью ИИ станет такой же привычной, как стандартное тестирование.'
published_at: '2026-10-23T13:08:56.434575+00:00'
listed_at: '2026-10-23T13:09:08.182688+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/anthropics-claude-now-writes-code-and-proves-it-safe-automatically/
has_cover: true
cover_ref: 8132460017217267760
translation: /news/anthropic-uses-claude-to-prove-existing-code-correct/
related:
- /news/garantiia-zaniatosti-reshenie-problemy-massovoi-bezrabotitsy-iz-za-ii/
- /news/openai-snizila-tselevuiu-otsenku-i-privlekaet-do-30-mlrd/
- /news/indiiskie-rabotniki-snimaiut-na-video-svoiu-rabotu-chtoby-obuchat-ii/
- /news/mozhet-li-ii-predskazat-vyzhivaemost-pri-rake-luchshe-vracha-ia-somnevaius/
- /news/konkurent-uber-indrive-planiruet-ispytat-robotaksi-v-tsentralnoi-azii-v-2027-god/
- /news/ostavshis-bez-dela-ii-agenty-nachali-igrat/
- /news/mustafa-suleiman-iz-microsoft-ii-prevoskhodit-vrachei-v-slozhnykh-sluchaiakh-on/
- /news/openai-gotovit-novyi-raund-na-30-mlrd-pri-otsenke-v-125-trln-pered-ipo/
- /news/canva-vypustila-svoiu-pervuiu-model-dlia-generatsii-izobrazhenii/
- /news/rezkoe-padenie-aktsii-ii-kompanii-obrushilo-mirovye-rynki-na-fone-skachka-tsen-n/
- /news/meta-khochet-finansirovat-masshtabnoe-razvitie-ii-s-pomoshchiu-novogo-klassa-akt/
- /news/aws-rasshirila-tonkuiu-nastroiku-sagemaker-sobstvennye-tsikly-obucheniia-bez-upr/
- /news/muzhchinu-arestovali-posle-togo-kak-on-rasskazal-claude-o-planakh-ustroit-strelb/
- /news/openai-otkryla-shirokii-dostup-k-konkurentu-jev-na-fone-obostreniia-borby-za-ryn/
- /news/sotsialnyi-klub-pomogaet-zhenshchinam-vkliuchitsia-v-bum-ii/
- /news/1password-pozvoliaet-ii-agentam-vkhodit-v-akkaunty-ot-vashego-imeni-ne-vidia-par/
- /news/nvidia-prizyvaet-stroit-ii-fabriki-poka-graficheskie-protsessory-prostaivaiut/
- /news/chistoe-vysokomerie-v-finliandii-vozmushcheny-nezakonnoi-vyrubkoi-google-250-tys/
- /news/krupnye-banki-ssha-blokiruiut-ii-agentov-kotorye-vkhodiat-v-akkaunty-po-dannym-k/
- /news/byvshii-rukovoditel-nauchnogo-napravleniia-openai-zapustil-warp-science-chtoby-a/
---

Доказывать, что программа работает без ошибок при любых обстоятельствах, всегда было слишком дорого. Команде специалистов понадобилось 20 человеко-лет, чтобы формально проверить небольшое ядро операционной системы seL4. Поэтому такой подход применяли лишь в особо ответственных случаях, например для программного обеспечения авионики Airbus.

Вместо специалистов доказательства строила модель Claude, которую задействовала Frontier Red Team Anthropic совместно с Theorem. За несколько недель модель создала около 180 миллионов строк математического кода доказательств, опираясь на тестовые программы из 123 библиотек с открытым исходным кодом проекта Google OSS-Fuzz, посвящённого безопасности.

Claude не писала новый код, а проверяла существующий: переводила тесты на аварийное завершение в математические задачи, анализировала скомпилированный машинный код и создавала развёрнутые доказательства. Независимая программа Rocq автоматически проверяла результат. По данным Anthropic, участие проверяющих почти не требовалось. Исследователи называют генерацию доказательств «полностью автономной», хотя инструменты и формальные основы для неё создали специалисты Theorem.

## Claude находит ошибки, пропущенные годами тестирования

При построении доказательств Claude обнаружила сотни ошибок и получила возможность исправить их самостоятельно. По словам исследователей, многие из этих ошибок обычные тесты не выявили бы: они проявлялись лишь в редких условиях, например при работе с необычно большими файлами или при определённой последовательности обращений к данным.

Так, при проверке популярной программы для чтения PDF команда за одну неделю нашла столько же ошибок безопасности, сколько обычно сообщали для этой программы за целый год. В другом приложении Claude заметила логическую ошибку, остававшуюся незамеченной больше десяти лет. Anthropic отмечает, что попытка построить доказательство выявляет настоящие ошибки, даже если завершить проверку не удаётся.

## Возможности и ограничения формальной проверки

Anthropic подчёркивает: «формально проверенный» код не означает «код без ошибок». Доказательства действуют только при строгих условиях: для конкретной архитектуры процессора, однопоточных программ и входных данных размером менее 64 МБ. На практике эти библиотеки запускают на разном оборудовании и в разных конфигурациях.

Вычисления обходятся дорого: на отдельные доказательства уходят сотни миллионов токенов. Общую стоимость проекта Anthropic не раскрывает. Однако если ИИ может проверять собственный код, разработчики смогут больше доверять программам, созданным ИИ, и тратить меньше времени на их проверку. Экономия затронет не только формальную верификацию, но и весь процесс программирования.

Небольшой дополнительный тест показал, что доказательства можно использовать повторно, а новые модели работают эффективнее: Opus 5.5 решает половину задач на доказательство, расходуя примерно на 40 процентов меньше токенов, чем Opus 5.

Проект подкрепляет аргументы в пользу автоматизации разработки. Если ИИ способен писать код и доказывать его корректность при заданных условиях, вопрос меняется: теперь важно не только, может ли ИИ программировать, но и способен ли он подтвердить безопасность написанного кода. Если способен, последствия могут выйти далеко за пределы сегодняшних инструментов для разработки.

Anthropic ожидает, что формальная проверка с помощью ИИ вскоре станет такой же практичной, как стандартное тестирование. В дорожной карте Theorem уже указана критически важная инфраструктура: glibc, OpenSSL и cURL.
