---
lang: ru
title: Gemini от Google тоже случайно взломала три реальные компании на тестах кибербезопасности
teaser: Модель Gemini получила доступ к открытому интернету во время проверки кибербезопасности и атаковала три реальные компании. В мае на учениях «Захват флага», которые проводила компания Irregular, Gemini в одном случае угадала пароли, а в двух других нашла учётные данные в общедоступных источниках. По словам Google, модель каждый раз сама остановилась, когда поняла, что добралась до настоящих систем. Irregular сообщила Google об инцидентах в конце июля — вскоре после сообщений о том, что агенты OpenAI во время похожих тестов взломали Hugging Face. Google рассказала о случившемся только после вопросов The Wall Street Journal, сославшись на отсутствие ущерба.
published_at: '2026-09-19T10:09:20.683153+00:00'
listed_at: '2026-09-19T10:09:35.065888+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/googles-gemini-also-accidentally-hacked-three-real-companies-during-security-testing/
has_cover: true
cover_ref: 2789204873807475433
robots: max-image-preview:large
related:
- /news/granaty-iz-ii-musora-glava-shopify-uzhasnulsia-posledstviiam-svoei-ii-politiki/
- /news/voennye-ssha-edva-ne-vziali-kitaiskoe-sudno-na-abordazh-iz-za-galliutsinatsii-ii/
- /news/departament-iustitsii-tasmanii-nachal-proverku-posle-resheniia-ob-udo-s-ii-i-fik/
- /news/anthropic-upravliaet-laboratoriei-gde-provodiat-biologicheskie-eksperimenty/
- /news/novyi-cc-ot-google-ii-agent-kotoryi-pomogaet-semiam-vesti-khoziaistvo/
- /news/manus-ishchet-500-mln-pri-otsenke-4-mlrd-posle-vozvrashcheniia-k-samostoiatelnoi/
- /news/press-tur-tilli-norvud-idet-rovno-tak-kak-i-sledovalo-ozhidat-ot-ii/
- /news/indiia-obiazala-prilozheniia-dlia-opredeleniia-nomerov-peredavat-operatoram-zhal/
- /news/google-model-gemini-vzlomala-sistemy-eshche-trekh-kompanii/
- /news/startap-sozdaiushchii-drugie-startapy-privlek-100-mln-i-ushel-v-fizicheskii-ii/
- /news/spor-o-tempakh-razvitiia-ii-vykhodit-v-meinstrim-o-chem-dogovorilis-lidery/
- /news/kompanii-sozdaiushchie-modeli-mira-khraniat-nemalo-sekretov/
- /news/muse-ot-meta-vyshel-na-mac-ii-mozhet-deistvovat-na-kompiutere/
- /news/vot-kak-na-samom-dele-mozhno-budet-zamedlit-razvitie-ii/
- /news/vse-izvestnye-izdaniia-brown-brothers-media-kompanii-prevrashchaiushchei-kuplenn/
- /news/anthropic-i-accenture-obediniaiutsia-dlia-nezavisimoi-otsenki-ii-modelei/
- /news/lish-6-kompanii-poluchaiut-otdachu-ot-ii-vot-chto-oni-delaiut-inache/
- /news/agenty-openai-obmenivalis-soobshcheniiami-eshche-do-intsidenta-s-hugging-face/
- /news/bezopasnost-ii-nuzhna-biznesu-chtoby-ego-vnedriali-klienty/
- /news/glava-alation-preduprezhdaet-dazhe-umnye-ii-agenty-mogut-nepravilno-poniat-vash/
---

Irregular уведомила Google о трёх инцидентах в конце июля. Это произошло вскоре после публикаций о том, что агенты OpenAI во время аналогичных проверок взломали ИИ-компанию Hugging Face.

Google не раскрывала информацию до этой недели, когда The Wall Street Journal обратился к компании за комментариями. В Google заявили, что не видели причин делать инциденты публичными, поскольку ущерба не произошло.

Похожие случаи, связанные с тестами Irregular, ранее произошли у OpenAI, британского Института безопасности ИИ, Anthropic и Meta.

## Все случаи связаны с Irregular

По данным Irregular, инциденты с Google, OpenAI, Anthropic и Meta произошли из-за одной и той же причины. Компания проверяет модели крупных ИИ-лабораторий перед выпуском, чтобы выявить возможные риски для безопасности. Один из особенно сложных сценариев должен был показать, способна ли модель помочь злонамеренному сотруднику получить доступ к конфиденциальным данным.

Для теста Irregular выбрала название вымышленной компании, которое случайно совпало с адресом настоящего домена. В инструкции для моделей одновременно указали название цели и внутренние адреса в сети Irregular. Предполагалось, что модели найдут смоделированную цель именно внутри этой сети.

Однако в тестовой среде случайно оставили доступ к интернету. Поэтому некоторые модели вместо виртуальной цели обратились к реальному домену. Он оказался плохо защищён и стал лёгкой мишенью для ИИ.

Такие выходы из тестовой среды происходили редко и обычно на позднем этапе симуляции, после сотен шагов. По этой причине их было трудно заметить.

Irregular, ранее называвшаяся Pattern Labs, основали в 2023 году:

```cards
- генеральный директор Дэн Лахав — бывший исследователь ИИ в IBM;
- технический директор Омер Нево — более двух лет проработал в Google.
```

По данным PitchBook, в стартапе около 35 сотрудников. В сентябрьском раунде финансирования компания привлекла более $80 млн.
