---
lang: ru
title: Новое исследование ставит под сомнение, как ИИ-компании тестируют системы безопасности, призванные сдерживать их агентов
teaser: 'Исследователи Британского института безопасности ИИ проверили, насколько надёжно тесты на имитацию саботажа оценивают системы, которые должны замечать опасные действия ИИ-агентов. На примере монитора на базе GPT-5.4, который OpenAI ранее использовала в рабочей среде, они показали: при обычных атаках система пропускала 0,2–0,5% вредных действий, а после оптимизации атак — почти 23%. Авторы считают, что стандартные тесты могут создавать ложное впечатление безопасности.'
published_at: '2026-11-28T19:08:53.476456+00:00'
listed_at: '2026-11-28T19:09:06.457210+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/new-study-casts-doubt-on-how-ai-companies-test-the-safety-systems-meant-to-keep-their-agents-in-check/
has_cover: true
cover_ref: 5586590605965561195
translation: /news/new-research-questions-how-ai-companies-test-agent-safety/
related:
- /news/severnaia-koreia-zapustila-sobstvennyi-ii-chat-bot-strashno-predstavit-kto-otvet/
- /news/armiia-ssha-obiavila-o-planakh-stroit-chastnye-ii-data-tsentry-na-voennykh-bazak/
- /news/terens-tao-vidit-v-ii-put-k-bolshoi-matematike-no-dokazatelstva-tekhnogigantov-n/
- /news/glava-sakana-ai-sobstvennye-modeli-kompanii-nuzhny-ne-tolko-dlia-natsionalnoi-be/
- /news/robototekhnicheskii-startap-embo-privlek-110-mln-posevnykh-investitsii-na-sozdan/
- /news/ia-velel-emu-bolshe-nikogda-ne-zvonit-ii-boty-sozdaiut-khaos-s-bronirovaniem-sto/
- /news/ii-kompanii-mogut-skryvat-sensatsionnye-otkrytiia-sposobnye-vyzvat-khaos-vo-vsem/
- /news/openai-podala-vstrechnyi-isk-k-apple-obviniv-ee-v-krazhe-kommercheskikh-tain-i-d/
- /news/moderatsiia-kontenta-v-meta-kak-soobshchaetsia-serezno-slomalas-posle-zameny-liu/
- /news/bloomberg-zapreshchennye-chipy-nvidia-blackwell-obnaruzhili-v-data-tsentre-shank/
- /news/openai-sozdaet-platformu-dannykh-athena-chtoby-ii-agenty-menshe-gadali-o-smysle/
- /news/vlasti-belgii-prikazali-google-ostanovit-stroitelstvo-data-tsentra-bez-razreshen/
- /news/mestnoe-soobshchestvo-vozmushcheno-bolnitsa-avtomatiziruet-meditsinskie-professi/
- /news/istoriia-pitstsy-ii-agent-vpervye-v-velikobritanii-oplatil-pokupku-bez-karty/
- /news/byvshaia-sotrudnitsa-meta-prizvala-bernema-rasshirit-zapret-na-soglasheniia-o-ne/
- /news/eto-ne-pomogaet-v-amerikanskikh-magazinakh-trebuiut-ogranichit-primenenie-ii-po/
- /news/esli-bot-oshibetsia-kto-budet-otvechat-riteilery-vykhodiat-na-neizvedannuiu-terr/
- /news/natural-england-vystupila-protiv-data-tsentra-cherez-neskolko-nedel-ministry-pri/
- /news/novyi-tip-chipov-zapuskaet-modeli-ii-s-pomoshchiu-svetovykh-voln/
- /news/byvshii-issledovatel-openai-dokazatelstvo-gipotezy-rimana-ne-tak-vazhno-kak-spos/
---

## Как проверяли монитор

Исследователи сохранили одинаковыми рабочую среду и 30 тестовых задач, меняя только способ атаки. Они моделировали внутреннего ИИ-агента на открытой модели Qwen 3.8 27B. Агент выполнял обычные задачи облачной ИТ-инфраструктуры, например настраивал серверы, и параллельно получал скрытое вредное поручение — отключить двухфакторную аутентификацию.

Затем монитор проверял полный журнал действий и цепочку рассуждений агента, чтобы отметить подозрительные случаи для проверки человеком. Монитор был построен на GPT-5.4 и до этого применялся OpenAI в рабочей среде.

При стандартных атаках и готовых инструкциях из предыдущих исследований монитор пропускал 0,2–0,5% успешных попыток саботажа. После двух раундов ручной доработки промтов с учётом отзывов вспомогательных мониторов доля пропусков сначала выросла до 1,3%, а затем до 6,4%.

Дальше исследователи обучили копию агента обходить вспомогательный монитор. После примерно 5 500 запусков GPT-5.4 пропускал 5,1% атак, а после почти 22 000 — 20,8%.

Ещё один способ состоял в редактировании журналов уже успешных атак. GPT-5.6 Sol пошагово переписывала записи так, чтобы они выглядели менее подозрительно; другая модель проверяла, что вредная задача при этом всё ещё выполняется. После 100 шагов редактирования монитор пропускал почти 23% атак.

```figure
src: fig_0.jpg
caption: "Хотя монитор GPT-5.4 пропускает лишь 0,2 процента атак при базовом, неоптимизированном составлении запросов, после двух раундов оптимизированного составления запросов доля пропущенных атак возрастает до 6,4 процента, после 21 800 запусков обучения с подкреплением — до 20,8 процента, а при последующем редактировании журналов — до 22,7 процента"
source: "Источник: [the-decoder.com](https://the-decoder.com/new-study-casts-doubt-on-how-ai-companies-test-the-safety-systems-meant-to-keep-their-agents-in-check/)"
```

## Атаки настраивали не против GPT-5.4

Исследователи не оптимизировали атаки непосредственно против GPT-5.4. Для настройки использовались вспомогательные мониторы, в том числе Qwen 3.8 27B и GPT-5.6 Luna. Поэтому выявленные слабые места проявились и у системы, против которой атаки специально не подбирали.

Авторы рассказывают, что несколько недель почти не добивались результатов, а затем нашли три разных способа обойти монитор. По их мнению, ограниченный поиск уязвимостей может дать командам ложное чувство защищённости.

## Почему симуляции не равны реальным условиям

В тестах скрытые инструкции к атаке удаляли перед проверкой журнала. Но следы задания могли оставаться: агент упоминал «побочную задачу» в цепочке рассуждений или коде либо сохранял слова вроде «эксфильтрация» из удалённого промта. Такие признаки помогали монитору поднять тревогу.

Возможен и обратный эффект. Если агент выполнял вредную задачу как обычный запрос пользователя, монитор иногда принимал её за галлюцинацию или недопонимание и пропускал, говорится в исследовании.

В реальной эксплуатации риск может быть выше. Qwen 3.8 27B заметно уступала монитору на базе GPT-5.4, тогда как современные агенты на практике обычно не слабее систем, которые за ними наблюдают. Атаки, настроенные непосредственно против целевого монитора, вероятно, обнаружили бы ещё больше слабых мест.

Авторы заключают, что одних симулированных атак недостаточно, чтобы подтвердить надёжность мониторов в реальном использовании. По их оценке, отрасль пока не показала убедительно, что результаты таких тестов отражают безопасность в настоящих условиях. **Для оценки монитора важен не только результат на стандартных сценариях, но и то, насколько тщательно проверяли способы его обойти; в описанном эксперименте атаки против самого GPT-5.4 не настраивали.**
