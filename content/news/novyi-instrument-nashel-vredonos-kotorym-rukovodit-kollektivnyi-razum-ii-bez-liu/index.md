---
lang: ru
title: Новый инструмент нашёл вредонос, которым руководит коллективный разум ИИ — без людей
teaser: Исследователи Cisco Talos представили фреймворк CAIRN с открытым исходным кодом для поиска и классификации вредоносных программ, использующих ИИ. С его помощью они обнаружили CLOSEDQUORUM — вредонос для Windows, который обращается к четырём языковым моделям, включая DeepSeek, Qwen, Mistral и Google Gemini, чтобы определить следующие действия. Программа не предусматривает участия человека и рассчитана на кражу учётных данных и криптовалюты. Авторы CAIRN также нашли около 20 ранее не описанных примеров вредоносных программ с интеграцией ИИ.
published_at: '2026-09-22T12:15:40.189110+00:00'
listed_at: '2026-09-22T12:15:54.976067+00:00'
category: ai
score: 0.9
source: https://www.wired.com/story/a-tool-for-tracking-ai-integrated-malware-uncovered-an-autonomous-command-system/
has_cover: true
cover_ref: 8675275139133000844
translation: /news/cisco-talos-finds-ai-run-malware-with-cairn/
robots: max-image-preview:large
related:
- /news/ne-daite-sebia-obmanut-etoi-letnei-shumikhoi-vokrug-ii/
- /news/nedorogaia-flagmanskaia-ii-model-xiaomi-vozglavila-reiting-otkrytykh-modelei-ant/
- /news/ii-porozhdaet-novuiu-volnu-populizma-v-ssha-eto-mozhet-stat-perelomnym-momentom/
- /news/ia-sozdal-ii-klonov-svoikh-kolleg-vse-stalo-stranno/
- /news/britaniia-ne-skatyvaetsia-bernkhem-vystupit-v-oon-pered-pervoi-vstrechei-s-tramp/
- /news/anthropic-sozdaet-biolaboratoriiu-gde-claude-upravliaet-robotami-v-eksperimentak/
- /news/mishel-bullok-ii-mozhet-okazatsia-puzyrem-i-poka-ne-povyshaet-proizvoditelnost-a/
- /news/kak-polzovatsia-ii-i-sokhranit-privatnost/
- /news/dzhun-kim-sozdatel-i-meinteiner-omlx-prisoedinilsia-k-hugging-face-dlia-podderzh/
- /news/britanskaia-kolumbiia-podala-v-sud-na-openai-i-sema-altmana-iz-za-strelby-v-shko/
- /news/luchshe-deepseek-xiaomi-vyvela-mimo-v2-6-pro-v-lidery-otkrytykh-modelei-i-vypust/
- /news/sozdatel-magazinov-apple-ne-verit-v-stavku-kremnievoi-doliny-na-shoping-s-ii/
- /news/muse-ot-meta-obgoniaet-chatgpt-na-starte-mobilnogo-prilozheniia/
- /news/grok-4-7-koding-luchshe-pri-toi-zhe-dostupnoi-tsene-no-raskhod-tokenov-ugrozhaet/
- /news/googlebook-za-899-stavka-google-na-to-chto-vy-kupite-novyi-noutbuk-radi-gemini/
- /news/meta-teper-zapreshchaet-reklamu-v-podderzhku-feminizma/
- /news/openai-sozdala-matematicheskii-sovet-poka-ee-ii-reshaet-svyshe-100-otkrytykh-zad/
- /news/bristolskie-issledovateli-meditsina-uzhe-umeet-rabotat-s-chernymi-iashchikami-ii/
- /news/sotni-reisov-vstali-na-vostochnom-poberezhe-vlasti-zapuskaiut-ii-dlia-aviadispet/
- /news/ii-poshliny-i-redkie-mineraly-chego-zhdat-ot-sammita-trampa-i-si-tszinpina/
---

## Отпечатки ИИ-вредоносов

Специалисты по кибербезопасности годами отслеживают разные виды вредоносных программ и выявляют возможные заражения по цифровым отпечаткам — признакам, которые позволяют распознавать хакерские инструменты и наблюдать за их использованием со временем.

Поскольку злоумышленники всё чаще добавляют в свои инструменты компоненты ИИ, исследователи Cisco Talos в понедельник представили фреймворк для классификации и анализа таких программ. Они рассчитывают, что его будут широко использовать, и уже показали, что CAIRN работает.

Фреймворк получил название **Cognitive Artifact Intelligence Research Network**, или CAIRN. Оно отсылает к каменным пирамидкам, которые туристы складывают на маршрутах, чтобы обозначить путь или обратить внимание на определённое место.

По словам Райана Феттермана, исследователя безопасности Cisco Talos и руководителя разработки CAIRN, интеграция ИИ оставляет характерные следы, похожие на отпечатки. Их можно использовать, чтобы отслеживать образцы, классифицировать их и изучать действия злоумышленников и возникающие у вредоносов модели поведения. Феттерман считает такие данные полезным ресурсом для специалистов по защите, поскольку ИИ постепенно становится обычной частью вредоносных инструментов.

## От LAMEHUG к CAIRN

В июле 2025 года украинское подразделение реагирования на киберинциденты CERT-UA предупредило о фишинговой кампании с вредоносной программой LAMEHUG. Имплант обращался через API Hugging Face к языковой модели Qwen2.5-Coder-32B-Instruct и получал от неё команды.

Райан Феттерман вспоминал, что тогда ожидал резкого роста числа вредоносных программ с ИИ и масштабных изменений в ландшафте угроз.

Однако год спустя, когда этим летом он решил провести ретроспективный анализ вредоносов с интеграцией ИИ, исследователь обнаружил всего несколько задокументированных примеров. Ему удалось насчитать около девяти названных семейств вредоносных программ, причём часть из них была исследовательскими демонстрациями, созданными как подтверждение концепции. Такой результат оказался для него неожиданным и подтолкнул к дальнейшему изучению темы.

CAIRN создавался, чтобы находить признаки и характеристики интеграции ИИ в метаданных, а затем классифицировать образцы вредоносных программ и присваивать им фактически уникальные идентификаторы.

После этого система анализирует каждый артефакт в контексте всей библиотеки CAIRN и объединяет образцы по разным признакам. Это помогает выявлять возможные связи и тенденции.

За несколько месяцев работы с CAIRN Феттерман обнаружил около 20 дополнительных примеров вредоносных программ с интеграцией ИИ.

```facts cols=2
9 | ранее названных семейств
20 | дополнительных примеров
```

По словам исследователя, использование ИИ злоумышленниками пока в основном остаётся экспериментальным, но реальная картина заметно сложнее и разнообразнее, чем показывали опубликованные данные. Уже сейчас такие наблюдения дают ранний сигнал о дальнейшем развитии угроз.

## CLOSEDQUORUM без участия человека

Обнаруженный с помощью CAIRN CLOSEDQUORUM — вредоносная программа для Windows. Она обращается к DeepSeek, Qwen, Mistral и Google Gemini, чтобы выработать общее решение о следующих шагах внутри заражённой системы.

Если один из сервисов ИИ недоступен, программа продолжает опрашивать остальные. Такая избыточность позволяет ей работать в полностью закрытом режиме, без механизма для ввода команд человеком.

Исследователи Cisco Talos обнаружили некоторые связи между вредоносом и киберпреступными форумами, где с 2025 года обсуждалось мошенничество с банковскими картами. CLOSEDQUORUM предназначен для кражи учётных данных и криптовалюты.

При этом специалисты не смогли подтвердить, кто разработал программу и применялась ли она в реальных атаках.

## ИИ становится частью операций

Старший директор по анализу угроз Cisco Talos Мэтт Олни отметил, что сначала ИИ воспринимали как инструмент повышения продуктивности — и в легитимной работе, и во вредоносной деятельности.

Теперь, по его словам, ИИ превращается в рабочую инфраструктуру для атакующих. Она позволяет проводить больше кампаний, охватывать больше целей, взаимодействовать с большим числом разных компьютеров и получать ответы на возникающие вопросы от интеллектуальной системы, работающей в фоновом режиме.
