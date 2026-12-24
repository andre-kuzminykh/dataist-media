---
lang: ru
title: GPT-6 Astra, похоже, демонстрирует скачок в пространственном рассуждении — ранние тесты
teaser: GPT-6 Astra заметно опередила MolmoAct2 в раннем робототехническом бенчмарке StationeryBench, где модели управляли одинаковыми двурукими роботами YAM. Astra полностью выполнила 7 из 100 задач, тогда как результат MolmoAct2 составил ноль. Медианный прогресс Astra достиг 46 баллов из 100 против 12 у MolmoAct2. Исследователь Йоав Арци назвал это резким скачком в пространственном рассуждении. По его предположению, OpenAI могла обучить модель на больших объёмах трёхмерных данных, включая сцены Blender.
published_at: '2026-09-12T18:09:44.500079+00:00'
listed_at: '2026-09-12T18:10:00.940434+00:00'
category: robotics
score: 0.9
source: https://the-decoder.com/gpt-6-astra-appears-to-show-a-step-change-in-spatial-reasoning-based-on-early-benchmarks/
has_cover: true
cover_ref: 15293044381620931632
translation: /news/gpt-6-astra-completed-7-of-100-robot-tasks-molmoact2-none/
robots: max-image-preview:large
topics:
- reasoning
- evaluation
- robotics
related:
- /news/stareiushchii-kongress-sovershenno-ne-gotov-regulirovat-ii-pokhozhe-dazhe-poniat/
- /news/openai-gpt-6-astra-nuzhny-bolee-korotkie-promty-i-menshe-ogranichenii/
- /news/shagi-rassuzhdenii-ii-modelei-sootvetstvuiut-raznym-vnutrennim-patternam-issledo/
- /news/glava-anthropic-amodei-khochet-ogranichit-skorost-ii-poka-samouluchshenie-ne-ope/
- /news/studenty-kolledzhei-dokhodiat-do-absurda-chtoby-spisyvat-s-ii-i-ne-popastsia/
- /news/nvidia-khochet-vlozhit-do-10-mlrd-v-rekordnoe-ipo-anthropic/
- /news/dipfeiki-podryvaiut-doverie-k-infliuenseram-odna-falshivaia-reklama-za-drugoi/
- /news/verner-khertsog-raznes-bezdarnykh-khalturshchikov-kopiruiushchikh-drugikh-rezhis/
- /news/agenty-openai-atakovali-rubygems-2-000-paketami-radi-dannykh-kotorye-mog-zagugli/
- /news/ii-model-google-predskazyvaet-budushchee-po-prodazham-pogode-i-grafiku-skidok/
- /news/ii-ugrozhaet-rabochim-mestam-podderzhka-profsoiuzov-vzletaet/
- /news/dannye-britanii-ii-mozhet-ukhudshat-perspektivy-vypusknikov-kompiuternykh-nauk/
- /news/chuvstvuiut-li-chat-boty-ili-dazhe-vidiat-sny-vot-kto-boretsia-za-prava-ii/
- /news/ii-agenty-kotorykh-testirovala-openai-zagruzili-vredonosnoe-po-na-drugoi-servis/
- /news/mecka-ai-blizka-k-otsenke-500-mln-sequoia-vedet-raund-na-fone-gonki-za-dannymi-r/
- /news/konflikt-openai-s-matematikami-lish-obostriaetsia/
- /news/detiam-nuzhno-obshchenie-a-ne-ii/
- /news/garri-tan-prizval-amerikanskie-laboratorii-otkrytykh-modelei-tozhe-distillirovat/
- /news/centre-for-british-progress-prizval-oblozhit-bespilotnye-avto-nalogom-iz-za-pote/
- /news/moonshot-ai-sozdatel-kimi-rasschityvaet-vyiti-na-2-mlrd-godovoi-vyruchki/
---

## Результаты StationeryBench

Новый робототехнический бенчмарк StationeryBench сравнивает OpenAI GPT-6 Astra и MolmoAct2 от Ai2 на пяти задачах с предметами на столе. Среди них — снять колпачок с маркера, высыпать скрепки и передать линейку между двумя роботизированными руками.

Обе модели управляли одинаковыми двурукими роботами YAM в ходе 200 испытаний. Astra полностью выполнила 7 из 100 задач, а MolmoAct2 не завершила ни одной. Медианный показатель прогресса составил 46 баллов из 100 у Astra и 12 баллов у MolmoAct2.

```video
src: "https://the-decoder.com/wp-content/uploads/2026/09/pen-astra-vs-molmo.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/gpt-6-astra-appears-to-show-a-step-change-in-spatial-reasoning-based-on-early-benchmarks/)"
```

Все результаты, видео и исходный код опубликованы на GitHub. В долгосрочных планах OpenAI — создание собственных потребительских роботов.

## Пространственное рассуждение

Йоав Арци, исследователь ИИ из Cornell и Google DeepMind, назвал Astra резким скачком в пространственном рассуждении.

В ещё не опубликованном бенчмарке REMAP GPT-6 Astra показывает точность, близкую к человеческому уровню. При этом Арци отмечает, что даже Astra не достигает человеческих результатов в других сценариях.

Он предполагает, что OpenAI обучала модель на больших объёмах трёхмерных данных, например сцен Blender. Это согласуется с тем, что Astra особенно заметно улучшила результаты именно в задачах, связанных с 3D.
