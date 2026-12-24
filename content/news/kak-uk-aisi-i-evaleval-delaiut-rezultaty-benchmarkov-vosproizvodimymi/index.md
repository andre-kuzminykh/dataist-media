---
lang: ru
title: Как UK AISI и EvalEval делают результаты бенчмарков воспроизводимыми
teaser: UK ИИ Security Institute (AISI) и EvalEval переводят в открытую инфраструктуру совместные наработки, начатые на воркшопе рядом с NeurIPS 2025. Через схему Every Eval Ever и платформу Evaluation Cards AISI публикует проверенные результаты, настройки и контекст оценивания для пяти бенчмарков, шести передовых моделей и двух кибероценок. Это позволит исследователям повторять эксперименты, сравнивать результаты при разных протоколах и лучше понимать, как настройки влияют на заявленную производительность моделей.
published_at: '2026-09-22T17:09:31.252298+00:00'
listed_at: '2026-09-22T17:09:45.023739+00:00'
category: ai
score: 0.85
source: https://huggingface.co/blog/evaleval-aisi
has_cover: true
cover_ref: 6949595404665892864
translation: /news/aisi-and-evaleval-put-benchmark-conditions-on-record/
robots: max-image-preview:large
related:
- /news/astroforge-peredaet-ii-upravlenie-svoim-sleduiushchim-kosmicheskim-apparatom/
- /news/dzhordzh-osborn-iz-openai-protivniki-data-tsentrov-tormoziat-razvitie-britanii/
- /news/rabbit-vozvrashchaetsia-teper-s-prilozheniem-ii-agenta/
- /news/openai-prizyvaet-k-mezhdunarodnym-standartam-dlia-ii-sposobnogo-k-samouluchsheni/
- /news/tramp-v-oon-ssha-teper-nazyvaiut-ii-sverkhintellektom-vo-vsekh-ofitsialnykh-doku/
- /news/ipo-nscale-vnov-proverit-gotovnost-uoll-strit-k-kontsentrirovannym-stavkam-na-ii/
- /news/tekhnogiganty-govoriat-ii-mozhet-naiti-lekarstvo-ot-raka-tak-gde-zhe-ono/
- /news/ii-modeli-na-osnove-mozga-krys-stali-blizhe-k-realnosti/
- /news/est-li-skrytaia-prichina-obshchego-zamedleniia-razvitiia-ii/
- /news/novyi-chat-bot-khochet-raskryt-tainy-vetkhikh-drevnegrecheskikh-tekstov/
- /news/kroshechnyi-sloi-po-na-osnove-laboratornykh-neironov-obeshchaet-uskorit-i-udeshe/
- /news/novyi-ii-agent-meta-muse-mozhet-stat-samym-zhutkim-iz-kogda-libo-vypushchennykh/
- /news/barbara-matstsolai-khochet-sozdat-novoe-napravlenie-v-robototekhnike/
- /news/u-kazhdogo-naidetsia-prichina-ne-liubit-stroitelstvo-data-tsentrov/
- /news/ochki-vonder-ot-viture-prizvany-sostavit-kartu-vashego-soznaniia/
- /news/openai-vnutrenniaia-model-za-mesiats-obucheniia-reshila-bolee-100-davnikh-matema/
- /news/novyi-bezumnyi-sait-pozvoliaet-streliat-v-tire-iz-turelei-menee-smertonosnymi-bo/
- /news/ii-i-razgovory-s-zhivotnymi-nam-umnee-a-im-chto/
- /news/novyi-instrument-nashel-vredonos-kotorym-rukovodit-kollektivnyi-razum-ii-bez-liu/
- /news/ne-daite-sebia-obmanut-etoi-letnei-shumikhoi-vokrug-ii/
---

## Зачем нужна воспроизводимость

По мере распространения ИИ оценки становятся одним из главных источников данных о возможностях моделей и систем. Но результаты публикуют в разных форматах, на разных площадках и часто без сведений, необходимых для повторения эксперимента. Сам повторный запуск может оказаться слишком дорогим.

EvalEval развивает эту экосистему с помощью общей схемы отчётности Every Eval Ever и открытой платформы Evaluation Cards. Она собирает результаты оценивания и сведения, необходимые для их интерпретации, в единую структуру.

Работа продолжает инициативы AISI:

```cards
- OptStop делает оценивание эффективнее;
- HiBayES повышает его статистическую строгость;
- стандартизированные подходы применяются, в частности, к анализу расшифровок и выявлению способностей моделей.
```

AISI и EvalEval вместе выявляют пробелы в описании оценок и создают общую инфраструктуру, которая должна их закрыть.

## Что публикует AISI

Прозрачность на уровне отдельных расшифровок нужна не только для воспроизводимости, но и для анализа и диагностики. На новом этапе сотрудничества AISI размещает в Evaluation Cards публично описанные методы оценивания и полученные результаты — там, где это уместно.

Выпуск содержит проверенные результаты, контекст и сведения о конфигурации для пяти бенчмарков из основного эксперимента статьи:

```cards
- **HealthBench**
- **FrontierMath**
- **Humanity's Last Exam**
- **SWE-Bench Pro**
- **Terminal-Bench 2.0**
```

```facts cols=3
5 | бенчмарков
6 | передовых моделей
2 | кибероценки
```

Результаты относятся к шести передовым моделям:

```cards
- **Claude Opus 4**
- **Claude Opus 4.5**
- **Claude Opus 4.6**
- **GPT-5**
- **GPT-5.2**
- **GPT-5.4**
```

В выпуск также вошли результаты двух связанных кибернетических оценок — **Cyber CTFs** и **The Last Ones**. Для них использовался другой, частично пересекающийся набор моделей.

Данные сопровождают статью AISI `How инференс Compute Shapes Frontier LLM Evaluation`. В ней изучается, как производительность на бенчмарках зависит от вычислительных ресурсов на этапе инференса и от протокола оценивания.

На примере **Humanity's Last Exam** показано, что результат меняется в зависимости от протокола оценивания и объёма вычислений на этапе инференса. Для каждой кривой рассчитывалась совокупная доля решённых попыток в пределах заданного числа токенов, причём для каждой задачи учитывался самый ранний зафиксированный успех. Если после каждой попытки модель получала от оракула информацию о правильности ответа, с ростом числа использованных токенов она продолжала решать дополнительные задачи.

Когда результаты публикуют вместе с открытыми сведениями о настройках эксперимента, исследователи и разработчики могут детальнее изучать отдельные работы и сравнивать их с более широким набором данных. Если в других отчётах таких деталей нет, выпуски AISI дают проверенные ориентиры для интерпретации результатов. Например, они помогают понять, как выбор настроек мог повлиять на заявленную производительность.

По мере распространения EEE такие открытые сравнения могут поддержать более масштабные и надёжные исследования самих методов оценивания.

Результаты AISI для **Terminal-Bench 2.0** также сопоставлены с другими опубликованными оценками тех же моделей, выполненными при разных настройках.

Организации заявляют, что рассчитывают на дальнейшую стандартизацию и совместную публикацию оценок вместе с AISI и другими организациями, изучающими ИИ.

## Как участвовать

```cards
- **Разработчикам моделей** предлагают публиковать проверенные результаты оценивания.
- **Разработчикам оценок** — описывать бенчмарки и данные запусков с использованием схемы Every Eval Ever.
- **Исследователям оценивания, управления и политики** — изучать Evaluation Cards по бенчмаркам или моделям либо анализировать состояние отчётности об оценках в целом.
```

## Коалиция EvalEval

EvalEval Coalition — исследовательское сообщество, которое развивает научно обоснованные методы и инфраструктуру для экосистемы оценивания. Его цель — улучшать науку об оценках, решать проблему отсутствия согласованных подходов к описанию применимости и полезности оценок, а также расширять охват последствий, важных для научных исследований и анализа политики.

Ключевые проекты коалиции:

```cards
- **Every Eval Ever** — общая схема и репозиторий результатов оценивания;
- **Evaluation Cards** — система, объединяющая метаданные бенчмарков, данные запусков оценивания и метаданные моделей в интерпретируемые записи.
```

Вместе эти проекты помогают понять, почему внешне похожие результаты могли быть получены в существенно разных условиях.

## UK ИИ Security Institute

UK ИИ Security Institute — исследовательская организация при британском Department for Science, Innovation and Technology. Её задача — дать правительствам научное понимание рисков, связанных с передовым ИИ.

AISI проводит исследования и создаёт инфраструктуру, чтобы изучать возможности и последствия применения передового ИИ, разрабатывать и проверять меры защиты, а также предоставлять данные для формирования политики.
