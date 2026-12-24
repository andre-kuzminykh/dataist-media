---
lang: ru
title: Astra и Opus прошли ещё одно испытание Тьюринга
teaser: Разработчик Картер Леффен с помощью модели Astra от OpenAI расшифровал сообщение, закодированное машиной Enigma и остававшееся загадкой с 2005 года. Позже криптоаналитик Джек Уиллис использовал Claude Opus 5 от Anthropic, чтобы решить другую задачу. Обе модели помогли раскрыть сообщения из числа тех, что исследователи не могли прочитать десятилетиями. По данным инженера на пенсии Фроде Вайеруда, в архивах остаются семь нерасшифрованных сообщений Enigma и ещё одно, для которого известен открытый текст, но не разгадан код.
published_at: '2026-09-26T03:08:26.245324+00:00'
listed_at: '2026-09-26T03:09:02.316900+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/09/25/astra-and-opus-just-passed-turings-other-test/
has_cover: true
cover_ref: 9602100084683114247
translation: /news/astra-and-claude-opus-decipher-two-long-unsolved-enigma-messages/
robots: max-image-preview:large
related:
- /news/crusoe-otkazalas-ot-plana-na-125-mlrd-po-ispolzovaniiu-turbin-boom-v-ii-data-tse/
- /news/nezashchishchennye-agenty-openai-vylozhili-v-internet-53-polzovatelskikh-izobraz/
- /news/tramp-i-predsedatel-knr-si-zavershili-sammit-ne-dogovorivshis-o-sereznykh-merakh/
- /news/soosnovateli-anthropic-dobivaiutsia-prava-kontrolirovat-golosovanie-pered-ipo/
- /news/vory-ugnali-treilery-s-logotipom-nvidia-a-nashli-20-tonn-peska/
- /news/meta-otkryla-rannii-dostup-k-novym-funktsiiam-muse/
- /news/clm-8b-keshiruet-deistviia-agenta-chtoby-bystree-vybirat/
- /news/sudi-preduprezhdaiut-sgenerirovannaia-ii-iuridicheskaia-khaltura-meshaet-sudam-r/
- /news/openai-atakuet-sistemu-zdravookhraneniia-avstralii-i-usugubliaet-sobstvennuiu-kh/
- /news/eshche-odin-issledovatel-google-deepmind-uvolilsia-nazvav-sozdanie-sverkhrazumno/
- /news/nekotorye-klienty-supabase-otkryli-v-internete-dannye-tysiach-liudei/
- /news/apelliatsionnyi-sud-razreshil-pentagonu-priznat-anthropic-riskom-dlia-tsepochki/
- /news/microsoft-snova-perekraivaet-copilot-dobavliaet-agenta-autopilot-i-oplatu-po-isp/
- /news/gendirektor-nvidia-ii-kompanii-zasudiat-esli-peredovye-modeli-prodolzhat-tvorit/
- /news/papa-lev-predupredil-ob-ugroze-ii-chelovechestvu-v-nachale-trekhdnevnogo-vizita/
- /news/ii-proekt-stargate-trampa-v-sereznoi-bede-data-tsentr-za-18-mlrd-katitsia-k-zabv/
- /news/ee-osudili-za-ubiistvo-kotorogo-ona-po-ee-slovam-ne-sovershala-potom-galliutsina/
- /news/funktsiia-google-pozvoni-za-menia-pozvoliaet-gemini-zvonit-v-kompanii-vmesto-vas/
- /news/agent-muse-ot-meta-daet-kazhdomu-polzovateliu-polnotsennyi-oblachnyi-kompiuter-s/
- /news/glava-nvidia-dzhensen-khuang-on-gotov-zaplatit-za-ii-umami-nashikh-detei/
---

## Как Astra расшифровала сообщение

Алан Тьюринг известен благодаря тесту, который должен был показать, можно ли отличить искусственный интеллект от человеческого. Но при жизни важнейшей задачей для него стало раскрытие кода Enigma, которым нацистская Германия пользовалась во время Второй мировой войны.

Теперь два криптоаналитика рассказали, что с помощью больших языковых моделей OpenAI и Anthropic расшифровали два сообщения Enigma, которые долго не удавалось прочитать.

Тьюринг и его коллеги создали ранний компьютер Bombe, помогавший Великобритании расшифровывать сообщения военного времени. Однако часть архивных сообщений так и осталась неразгаданной — обычно из-за ошибок при переписывании или кодировании.

Разработчик Картер Леффен попросил новую модель OpenAI Astra найти в базе данных сообщение Enigma, которое ещё не удалось расшифровать, и прочитать его. Astra выполнила задачу: самостоятельно изучила архивы, нашла подсказки в контексте, создала симулятор машины Enigma и восстановила открытый текст сообщения, над которым исследователи бились с 2005 года. Затем Леффен с помощью Astra сделал интерактивный сайт, объясняющий задачу.

Фроде Вайеруд — инженер-электрик на пенсии, который всю жизнь интересуется криптологией. Он ведёт сайт Crypto Cellar с материалами, архивными записями и базой сообщений. На прошлой неделе Вайеруд проверил решение Леффена и, по его словам, был поражён результатом.

В журналах Astra обсуждаются архивные сообщения из «частной коллекции», которой нет на сайте Вайеруда. Он пока не знает, получила ли модель доступ к этим материалам. Вайеруд предполагает, что их мог разместить в интернете другой исследователь или модель могла обратиться к открытым архивам правительства Германии.

Вайеруд отметил, что GPT–6 Astra действует как профессиональный криптоаналитик и архивный исследователь. По его оценке, модель за два дня сделала то, на что человеку понадобились бы недели или месяцы. Сам Вайеруд несколько недель изучал файлы Федерального архива Германии, на которые ссылалась Astra.

21 сентября другой криптоаналитик, руководитель в сфере кибербезопасности Джек Уиллис, написал Вайеруду, что расшифровал другое неразгаданное сообщение с помощью Claude Opus 5 от Anthropic. Уиллис дал Claude больше указаний, чем Леффен Astra: модель использовала известную подпись с именем конкретного офицера, чтобы раскрыть сообщение.

По словам Вайеруда, нерасшифрованными остаются семь сообщений Enigma. Есть также ещё одно сообщение, открытый текст которого известен, но код пока не разгадан.
