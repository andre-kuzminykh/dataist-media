---
lang: ru
title: 'OCR-модели оцифровывают миллион страниц дешевле $130: за 18 месяцев цены упали в пять раз'
teaser: 'Дэниел ван Стриен из Hugging Face сравнил восемь доступных ИИ-моделей для распознавания текста на изображениях. За 18 месяцев стоимость обработки 1 000 страниц снизилась примерно с 51 до менее чем 10 центов, а миллион страниц обходится в $65–130 аренды графического процессора — в зависимости от материалов. При этом на стоимость влияет не только выбор модели: оптимизация запуска может сэкономить столько же или больше.'
published_at: '2026-11-19T10:09:13.010688+00:00'
listed_at: '2026-11-19T10:09:27.058725+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/ocr-models-now-digitize-a-million-pages-for-under-130-as-costs-drop-fivefold-in-18-months/
has_cover: true
cover_ref: 14146184983406274062
translation: /news/ocr-models-can-digitize-a-million-pages-for-under-130/
related:
- /news/esli-tekhnariam-prikhoditsia-uvolniatsia-chtoby-bit-trevogu-pora-bespokoitsia/
- /news/mistral-dogoniaet-konkurentov-s-vibe-desktop-poka-te-uzhe-upravliaiut-tselymi-op/
- /news/bolee-poloviny-elektroenergii-krupneishikh-data-tsentrov-ssha-daiut-gaz-i-ugol/
- /news/satia-nadella-obiasnil-zachem-predlozhil-60-tysiacham-sotrudnikov-microsoft-uiti/
- /news/hugging-face-napravliaet-zaprosy-k-modeliam-cherez-openrouter-vybiraia-luchshie/
- /news/na-fone-opasenii-iz-za-kiberatak-s-ii-satia-nadella-predupredil-mnogie-obekty-kr/
- /news/google-vypustila-gemini-4-neon-kodit-na-urovne-opus-5-5-a-tokeny-api-na-25-deshe/
- /news/chetvero-shkolnikov-iz-merilenda-podali-v-sud-posle-togo-kak-ii-prinial-paket-do/
- /news/voina-za-ii-chipy-v-ssha-nabiraet-oboroty-samym-nelepym-obrazom/
- /news/openai-vpervye-dopustila-chetyrekh-nezavisimykh-auditorov-k-svoim-ii-sistemam-na/
- /news/satia-nadella-ii-agenty-izmeniat-ekonomiku-interneta/
- /news/v-ramkakh-project-exponential-kpmg-postavila-ii-agentov-riadom-s-auditorskoi-kom/
- /news/anthropic-po-soobshcheniiam-smi-otsenit-aktsii-pri-ipo-v-83-vyshe-prognoziruemog/
- /news/pochemu-potriaseniia-v-nvidia-vriad-li-povliiaiut-na-ipo-anthropic/
- /news/avstraliiu-i-tak-schitaiut-samoi-zakrytoi-demokratiei-v-mire-novye-zakony-mogut/
- /news/dazhe-chinovniki-trampa-ne-zhdut-chto-ego-poezdka-v-kitai-prodvinet-dialog-ob-ii/
- /news/sec-rassleduet-neraskrytye-prodazhi-nvidia-sviazannye-s-kitaem/
- /news/banki-i-anb-priznali-masshtabnye-sboi-deistvitelno-vyzval-ii/
- /news/ii-podryvaet-vsiu-programmnuiu-infrastrukturu-na-kotoroi-derzhitsia-mir/
- /news/sema-altmana-uzhe-ne-smushchaet-chto-v-novom-filme-ego-sygraet-endriu-garfild-eg/
---

## Что проверяли

Ван Стриен испытал модели на 850 страницах: в выборку вошли старые книги по естественной истории, «Британская энциклопедия» 1771 года и архивные документы с печатным текстом. Все восемь моделей запускались на одном графическом процессоре Nvidia RTX PRO 6000, который исследователь арендовал через Hugging Face за $2,75 в час.

Сравнение проводили при одинаковом размере изображений. Самая старая модель, RolmOCR, вышедшая в апреле 2025 года, обходилась примерно в 51 цент за 1 000 страниц. Самая новая, LightOnOCR-3-0.8B, выпущенная в октябре 2026 года, — чуть меньше чем в 10 центов.

```figure
src: fig_0.jpg
source: "Источник: [the-decoder.com](https://the-decoder.com/ocr-models-now-digitize-a-million-pages-for-under-130-as-costs-drop-fivefold-in-18-months/)"
```

## На цену влияет и настройка запуска

По словам ван Стриена, оптимизация работы моделей позволила сэкономить примерно столько же, сколько переход на более новые модели, а возможно, и больше. Для этого страницы равномернее распределяли по обработке, использовали сканы меньшего размера, обновляли программное обеспечение и запускали модели на более быстром графическом процессоре.

Новая модель распознавала страницы книг как минимум не хуже старой. Однако некоторые модели галлюцинировали текст на пустых страницах или многократно повторяли один и тот же фрагмент.

Стоимость обработки 1 000 страниц снизилась примерно с 51 цента у RolmOCR до менее чем 10 центов у LightOnOCR-3-0.8B. Пять моделей между ними по цене почти не отличались друг от друга.

По оценке Dataist, падение стоимости связано и с развитием моделей, и с тем, как организован их запуск: при выборе решения стоит учитывать оба фактора. Низкая цена сама по себе не гарантирует точного результата — некоторые модели добавляли текст на пустых страницах или повторяли распознанное.
