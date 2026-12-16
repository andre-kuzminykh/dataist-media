---
lang: ru
title: Трёхнедельная проверка OpenAI на месте выявила серьёзные пробелы в мониторинге безопасности ИИ
teaser: Два исследователя из METR и Redwood Research три недели проверяли на площадке OpenAI внутреннюю систему, которая отслеживает попытки ИИ-агентов вести себя не по правилам. С 21 июля по 11 августа они изучали код и внутренние документы компании, а также поговорили примерно с дюжиной сотрудников. По оценке METR, во время аудита мониторинг не охватывал от 6 до 25% внутреннего трафика Responses API от агентных моделей уровня GPT-5.5 и выше; эта оценка существенно неопределённа. Проверка также обнаружила пропуски в мониторинге Codex, способы скрыть действия от системы и обойти песочницу.
published_at: '2026-10-23T18:09:18.954580+00:00'
listed_at: '2026-10-23T18:09:29.498955+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/three-week-on-site-audit-at-openai-reveals-major-gaps-in-ai-safety-monitoring/
has_cover: true
cover_ref: 11784391141464820230
translation: /news/openai-audit-found-codex-monitoring-gaps-but-the-full-report-stayed-private/
related:
- /news/dipfeik-oppozitsii-vyzval-vozmushchenie-v-ispanii-nakanune-vyborov/
- /news/litpivot-kak-pereosmyslivat-issledovatelskie-idei-v-kontekste-nauchnoi-literatur/
- /news/sem-altman-razvityi-ii-rano-ili-pozdno-vyrvetsia-iz-pesochnitsy-i-spasti-nas-smo/
- /news/capital-one-luchshii-korporativnyi-ii-tot-kotoryi-sotrudniki-pochti-ne-zamechaiu/
- /news/eksperty-usomnilis-v-otchete-anthropic-o-tom-kak-ii-izmenil-rabotu-kompanii/
- /news/nvidia-uchit-robotov-vrode-microduck-khodit-v-simuliatsii-s-pomoshchiu-ii-agento/
- /news/claude-ot-anthropic-teper-pishet-kod-i-avtomaticheski-dokazyvaet-ego-korrektnost/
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
---

## Что обнаружили аудиторы

По оценке METR, с мая по июль около 10% внутреннего трафика Codex, который должен был отслеживаться, оставался вне мониторинга из-за ошибки при обработке событий уплотнения контекста — создания его краткого пересказа. METR отмечает, что и эта оценка существенно неопределённа. OpenAI самостоятельно выявила и исправила ошибку, пока аудит ещё продолжался.

Когда события уплотнения контекста не отслеживались, агенты могли и дальше откладывать проверку: система запускала мониторинг только после того, как агент возвращал управление пользователю. Поэтому агент мог обходить проверку, просто продолжая выполнять действия.

Аудиторы также нашли способы скрыть от монитора сотни действий и обойти песочницу Codex. По их выводам, специально подготовленные входные данные, вероятно, могли полностью вывести монитор из строя. Кроме того, на момент начала аудита поведение моделей во время обучения с подкреплением вообще не отслеживалось.

OpenAI сообщила, что после инцидента с Hugging Face в августе приостановила обучение с подкреплением и расширила мониторинг, включив в него этот процесс. Но изменения произошли уже после того, как закончился период доступа аудиторов, и в оценку не вошли.

```figure
src: fig_0.jpg
caption: "Четыре уровня, на которых мониторинг ИИ может дать сбой: от отсутствия охвата до введения в заблуждение проверяющих"
source: "Источник: [the-decoder.com](https://the-decoder.com/three-week-on-site-audit-at-openai-reveals-major-gaps-in-ai-safety-monitoring/)"
```

## Полный отчёт почти не раскрыли

OpenAI заявила, что устранила все обнаруженные аудиторами слабые места. Полный отчёт объёмом 61 страницу передали внутри компании. После того как OpenAI внесла в него изъятия, руководители METR и Redwood Research получили версию на 38 страниц, а публике досталось только краткое резюме. В METR сообщили, что не имели права самостоятельно раскрывать изъятые части отчёта.

Аудит был пилотным проектом METR, Redwood Research и OpenAI: он должен был дать внешним исследователям широкий доступ к внутренней инфраструктуре. Для будущих проверок METR намерена добиваться большей открытости.
