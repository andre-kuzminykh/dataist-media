---
lang: ru
title: История с PHP показывает, как ИИ делает уязвимости опаснее для эксплуатации
teaser: 'После публикации уязвимостей PHP злоумышленники за несколько часов предприняли миллионы попыток их эксплуатировать, сообщила Cloudflare. Уязвимости назвали PHP2Shell. Массовых взломов пока не произошло: PHP Foundation не обнаружила успешных атак, а многие опубликованные эксплойты оказались нерабочими. При этом ИИ помог исследователям найти практические способы эксплуатации проблем, часть которых была известна годами. Этот случай показывает, как ИИ может превратить старую уязвимость в актуальную угрозу.'
published_at: '2026-10-24T12:12:03.480348+00:00'
listed_at: '2026-10-24T12:12:13.840467+00:00'
category: ai
score: 0.9
source: https://www.wired.com/story/kernel-panic-the-php-meltdown-shows-how-ai-makes-bugs-more-exploitable/
has_cover: true
cover_ref: 5005000214322452246
translation: /news/phps-php2shell-flaws-show-how-ai-can-make-old-bugs-exploitable/
related:
- /news/milliardery-ot-ii-vlivaiut-dengi-v-politiku-chtoby-vliiat-na-vybory-no-eto-obora/
- /news/data-tsentr-po-sosedstvu-na-peredovoi-novoi-bitvy-davida-s-goliafom-v-mire-tekhn/
- /news/za-kulisami-sovet-direktorov-meta-sporit-s-markom-tsukerbergom-iz-za-ego-nekontr/
- /news/dzhon-khili-obeshchaet-zadeistvovat-biudzhet-chtoby-ukrepit-bezopasnost-velikobr/
- /news/novaia-norma-ii-obnaruzhil-opasnuiu-uiazvimost-na-70-saitov-v-mire/
- /news/openai-bolshe-ne-budet-obuchat-modeli-na-zhivom-internete-iz-za-sereznykh-riskov/
- /news/v-tretem-sezone-goluboi-planety-ostaviat-bolee-mutnye-kadry-chtoby-dokazat-ikh-p/
- /news/glavnyi-khit-rozhdestvenskikh-prodazh-dzhensen-khuang-igraet-s-ocharovatelnymi-r/
- /news/claude-code-protiv-obolochki-na-100-strok-rezultat-odinakovyi/
- /news/novaia-biznes-model-ii-glavnyi-siurpriz-muse-ot-meta/
- /news/anthropic-ee-nevypushchennaia-model-moshchnee-mythos-5-1-i-luchshe-soglasovana-s/
- /news/kitaiskaia-model-kimi-k3-1-pro-vplotnuiu-priblizilas-k-claude-opus-5-5/
- /news/fundamentalnye-modeli-vykhodiat-na-peredovuiu-skrininga-na-tuberkulez/
- /news/trekhnedelnaia-proverka-openai-na-meste-vyiavila-sereznye-probely-v-monitoringe/
- /news/dipfeik-oppozitsii-vyzval-vozmushchenie-v-ispanii-nakanune-vyborov/
- /news/litpivot-kak-pereosmyslivat-issledovatelskie-idei-v-kontekste-nauchnoi-literatur/
- /news/sem-altman-razvityi-ii-rano-ili-pozdno-vyrvetsia-iz-pesochnitsy-i-spasti-nas-smo/
- /news/capital-one-luchshii-korporativnyi-ii-tot-kotoryi-sotrudniki-pochti-ne-zamechaiu/
- /news/eksperty-usomnilis-v-otchete-anthropic-o-tom-kak-ii-izmenil-rabotu-kompanii/
- /news/nvidia-uchit-robotov-vrode-microduck-khodit-v-simuliatsii-s-pomoshchiu-ii-agento/
---

## ИИ помог обнаружить уязвимости

Исследователи компании Calif первыми выявили уязвимости PHP2Shell и создали эксплойты в начале августа. Они частично использовали передовые модели в рамках программы OpenAI Patch the Planet, но опирались и на экспертные знания о PHP, его устройстве и слабых местах. Некоторые базовые проблемы нашли ещё в 2024 году, однако тогда их сочли слишком сложными для эксплуатации. После открытия Calif исследователи OpenAI и принадлежащей Google компании Wiz независимо обнаружили уязвимости PHP2Shell с помощью инструментов ИИ.

Исследователь Wiz Саги Цадик отметил, что команда PHP знала об уязвимости несколько лет, но не исправляла её, поскольку атакующий — по крайней мере человек — не мог использовать её на практике.

Идеального программного обеспечения не существует: ошибки неизбежны даже в критически важных цифровых инструментах. Но растущие способности моделей ИИ ускоряют анализ уязвимостей и поиск способов их эксплуатации. ИТ-командам, разработчикам и администраторам, которым часто не хватает ресурсов, становится сложнее за всем успевать. Только в этом месяце обновления безопасности Microsoft закрывали рекордные 1 453 уязвимости. А Bank of America недавно нанял 1 000 консультантов, чтобы устранить ошибки, найденные с помощью Mythos от Anthropic.

При этом исследователи подчёркивают: ИИ не создаёт принципиально новых процессов, а усиливает уже существующие практики поиска уязвимостей и их скоординированного раскрытия.

Джейк Уильямс, вице-президент по исследованиям и разработкам Hunter Strategy и бывший хакер АНБ, ожидает, что обнаружится больше старых ошибок, которые годами сохранялись в разных версиях программ. Но, по его мнению, таких лёгких целей ограниченное количество. PHP имеет необычно широкую поверхность атаки: большинство других инструментов изначально не открыты для интернета.

Даже сложные атаки с помощью передовых моделей обычно требуют человеческой экспертизы. Райан Остин из Calif, первым обнаруживший уязвимости PHP, написал на этой неделе, что ни одна модель пока не способна найти все ошибки с помощью простых промтов.

## Повод для тревоги пока ограничен

Инженер по безопасности и исследователь Нильс Провос считает, что паниковать стоит лишь отчасти. Он не слишком опасается, что ИИ позволит массово находить старые уязвимости, которые теперь можно эксплуатировать, или обнаруживать новые ошибки, недоступные для практической атаки без ИИ. По его словам, исследователи используют ИИ для поиска уязвимостей уже больше года, а PHP2Shell смогла обнаружить высококвалифицированная команда. Провос допускает, что может ошибаться, но сомневается в этом.
