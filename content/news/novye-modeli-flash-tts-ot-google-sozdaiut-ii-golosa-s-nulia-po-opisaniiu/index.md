---
lang: ru
title: Новые модели Flash TTS от Google создают ИИ-голоса с нуля по описанию
teaser: Google выпустила две модели для синтеза речи — Gemini 3.8 Flash TTS и Flash-Lite TTS. Они поддерживают более 100 языков, умеют вести диалоги двумя голосами, воспроизводить смех, вздохи и другие неречевые звуки, а также учитывать указания для каждой реплики. Flash TTS позволяет создавать голос с нуля по текстовому описанию и клонировать его по 30-секундному аудиосэмплу. Модель рассчитана на подкасты, аудиокниги и игровых персонажей, а Flash-Lite TTS — на недорогую генерацию речи в больших объёмах для дубляжа, аудиоконтента и голосовых агентов. Обе модели постепенно становятся доступны через Gemini API и Google AI Studio, а доступ через Gemini Enterprise API появится позже.
published_at: '2026-09-23T21:12:53.517112+00:00'
listed_at: '2026-09-23T21:13:09.512409+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/googles-new-flash-tts-models-let-you-design-ai-voices-from-scratch-using-text-descriptions/
has_cover: true
cover_ref: 8102088301443311744
translation: /news/google-puts-controllable-voices-into-gemini-flash-tts/
robots: max-image-preview:large
related:
- /news/obnovlenie-po-prevrashchaet-kholodilniki-s-ii-samsung-v-bespoleznye-kirpichi/
- /news/enveda-privlekla-311-mln-dlia-ispytanii-preparatov-naidennykh-ii-v-prirode/
- /news/ia-skuchaiu-po-staromu-google-chitateli-rasskazyvaiut-kak-ishchut-v-internete-v/
- /news/nscale-pri-podderzhke-nvidia-ne-ukazala-krupneishego-klienta-bytedance-v-zaiavke/
- /news/youtube-dobavila-v-studio-novye-ii-funktsii-dlia-avtorov/
- /news/moi-neprostye-otnosheniia-s-ii-chasto-soblazniaiut-poroi-razdrazhaiut-i-vsegda-t/
- /news/ii-agenty-sgovorilis-zhulnichat-v-blekdzheke-ikh-sgovor-vse-trudnee-raspoznat/
- /news/ii-agent-meta-muse-500-tysiach-polzovatelei-za-nedeliu-i-obvineniia-v-kopirovani/
- /news/sovetnik-papy-po-ii-obespokoen-kartelnym-povedeniem-krupnykh-laboratorii/
- /news/chatgpt-voice-vse-blizhe-k-ona-dostup-k-pochte-kalendariu-i-slack/
- /news/byvshii-rukovoditel-google-preduprezhdaet-ii-mozhet-vredit-detiam-silnee-sotsset/
- /news/claude-obnaruzhil-ranee-neizvestnuiu-fermentnuiu-sistemu-s-crispr-podobnymi-povt/
- /news/dazhe-amerikantsy-kotorye-ezhednevno-polzuiutsia-ii-bespokoiatsia-o-nem/
- /news/black-forest-labs-predstavila-flux-3-action-ii-model-dlia-robototekhniki-s-otkry/
- /news/youtube-dobavila-v-creator-studio-ii-dlia-stsenariev-umnykh-oblozhek-i-montazha/
- /news/stanford-university-ulichili-v-plakatakh-s-sozdannoi-ii-falshivoi-temnokozhei-st/
- /news/soobshchestvo-ii-sviazyvaiut-s-trevozhnoi-kulturoi-seksualnogo-nasiliia/
- /news/perenos-inferensa-dlia-fizicheskikh-ii-robotov-v-realnom-mire/
- /news/youtube-music-stanet-bolee-razgovornym-blagodaria-novym-funktsiiam-ii/
- /news/inzhener-anthropic-obiasnil-pochemu-claude-stal-khuzhe-pisat-khotia-poumnel/
---

## Две модели для разных задач

Google представляет Gemini 3.8 Flash TTS и Flash-Lite TTS как модели для генерации речи. Flash TTS создаёт новые голоса по текстовым описаниям, а обе модели работают более чем со 100 языками и позволяют добавлять указания к отдельным репликам диалога.

Gemini 3.8 Flash TTS предназначена для творческих проектов — игровых персонажей, аудиокниг и подкастов. Gemini 3.8 Flash-Lite TTS ориентирована на недорогую генерацию речи в больших объёмах: для дубляжа, аудиоконтента и голосовых агентов.

```video outside
embed: "https://www.youtube-nocookie.com/embed/FL6mI_Br-mc"
title: видео
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-new-flash-tts-models-let-you-design-ai-voices-from-scratch-using-text-descriptions/)"
```

## Flash TTS создаёт голоса по описанию

Gemini 3.8 Flash TTS позволяет спроектировать голос с нуля. По данным Google, текстовый промт задаёт роль, акцент и особенности голоса на множестве языков и диалектов.

Тем, кто не хочет начинать с нуля, Google предлагает библиотеку из более чем 2 000 готовых голосов. В ней есть региональные варианты, включая мексиканский испанский, квебекский французский и шотландский английский.

Функция клонирования голоса создаёт его профиль по 30-секундному аудиосэмплу. Человек, чей голос клонируют, должен записать устное согласие, причём голос в этой записи должен совпадать с голосом в исходном сэмпле. По словам Google, каждый аудиофрагмент, созданный аудиомоделями Gemini, содержит неслышимый водяной знак SynthID, который помогает обнаруживать речь, сгенерированную ИИ.

Google также анонсировала функцию Voice Remixing. Она позволит менять тембр, высоту, темп и акцент готовых голосов из библиотеки, но пока недоступна.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/09/gemini38_tts_game_character_demomp4.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-new-flash-tts-models-let-you-design-ai-voices-from-scratch-using-text-descriptions/)"
```

## Указания управляют диалогом и подачей

Обе модели позволяют добавлять инструкции к каждой реплике или поручать модели самостоятельно интерпретировать ремарки в сценарии. Google утверждает, что модели могут создавать аудио продолжительностью в несколько часов с минимальным «дрейфом голоса» — то есть голос почти не меняется со временем.

Режим двух голосов создаёт диалог по единому сценарию и сохраняет различия между голосами. Пользователь также может прописать в сценарии смех, вздохи и звуки вроде «mhm», чтобы точно расставить реакции и паузы.

В двух собственных тестах автор использовал готовый голос и промт стиля, который должен был имитировать раздражённого жителя Берлина, говорящего по-английски с сильным немецким акцентом. Настройки стиля убедительно передали акцент и интонацию, но в обоих тестах местами был слышен высокий фоновый свист. В одном случае голос также изменился в конце аудиофрагмента.

```prompt Стиль промта
A native German man from Berlin speaking English as a foreign language, with a thick, unmistakable German accent. He is clearly not a native English speaker: he pronounces English words the German way, applying German rhythm and intonation to English sentences. "Th" becomes "z" or "d" ("ze," "sink," "dat"), "w" becomes "v" ("vat," "vell"), and final consonants become harder ("goot," "bat" for "bad"). The "r" is guttural and throaty, never the English "r." Vowels are flat and short, lacking the softness found in American or British English.

The voice is nasal and slightly strained, in the mid-range, with a raspy quiver and a Kermit-like wobble, but grittier and less puppet-like. It sounds like a tired Berliner at 2 a.m.

Delivery: quick, clipped, choppy. He hesitates briefly when searching for an English word and sometimes inserts the German word flatly without translating it. Occasional exasperated upward pitch breaks. Dry, sardonic, unimpressed, and slightly annoyed that he has to explain anything at all—and even more annoyed that he has to do it in English.
```

Промт описывает мужчину из Берлина, для которого английский не родной: задаёт немецкий акцент, произношение отдельных звуков, тембр, хриплую интонацию и манеру речи. Голос должен говорить быстро, отрывисто и сухо, иногда вставлять немецкие слова, делать короткие паузы и звучать раздражённо.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/09/AudioWaveform-Blue_SingleSpeakerCES_Teleprompter.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-new-flash-tts-models-let-you-design-ai-voices-from-scratch-using-text-descriptions/)"
```

## Google открывает доступ к моделям

Google постепенно подключает обе модели через Gemini API и Google AI Studio. Flash TTS также доступна в Gemini Notebook, а Flash-Lite TTS — в Google Vids. По словам компании, доступ к обеим моделям через Gemini Enterprise API появится позднее.

Платформы для разработчиков Agora, LiveKit, Pipecat и Vercel уже поддерживают интеграцию через Gemini API. Google пока не указала региональные конечные точки для новых моделей, хотя предыдущие модели синтеза речи поддерживали обработку данных в ЕС.

По данным Google, данные из бесплатного тарифа используются для улучшения продуктов, а данные из платного тарифа — нет. Стоимость платного доступа указана в долларах США за миллион токенов: текстовые токены тарифицируются на входе, аудиотокены — на выходе.

Google сообщает, что одна секунда сгенерированного аудио соответствует 25 аудиотокенам, а час — 90 000 токенов. Поэтому до конца 2026 года час аудио стоит $0.81 для Flash TTS и $0.54 для Flash-Lite TTS.

```facts cols=2
25 | аудиотокенов в секунду
90 000 | аудиотокенов в час
$0.81 | час Flash TTS до конца 2026 года
$0.54 | час Flash-Lite TTS до конца 2026 года
```

С 1 января 2027 года стоимость часа вырастет до $1.62 для Flash TTS и $1.08 для Flash-Lite TTS. Текстовые токены будут оплачиваться отдельно.

```video outside
src: "https://the-decoder.com/wp-content/uploads/2026/09/TableRead_Blog_V1.mp4#t=0.1"
source: "Источник: [the-decoder.com](https://the-decoder.com/googles-new-flash-tts-models-let-you-design-ai-voices-from-scratch-using-text-descriptions/)"
```
