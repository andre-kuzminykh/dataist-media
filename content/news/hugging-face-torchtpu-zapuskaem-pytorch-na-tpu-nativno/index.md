---
lang: ru
title: 'Hugging Face ❤️ TorchTPU: запускаем PyTorch на TPU нативно'
teaser: 'Hugging Face представила TorchTPU — новую платформу, которая позволяет запускать PyTorch-код на тензорных ускорителях Google без PyTorch/XLA. Поддержка уже доступна в Transformers и Diffusers: модели можно загружать на TPU, а большие — распределять между несколькими чипами. В тестах на Cloud TPU v6e-8 при размере пакета 64 скорость декодирования выросла в 21,5 раза для Qwen3-30B-A3B и в 12,8 раза для Gemma 4 26B-A4B. Из 34 найденных ошибок 19 уже исправили.'
published_at: '2026-10-20T18:16:37.637165+00:00'
listed_at: '2026-10-20T18:17:08.176413+00:00'
category: ai
score: 0.9
source: https://huggingface.co/blog/hf-torchtpu
has_cover: true
cover_ref: 10534831217699952325
translation: /news/hugging-face-brings-native-tpu-support-to-pytorch-with-torchtpu/
related:
- /news/project-deal-anthropic-proverila-kak-claude-vedet-sebia-na-vnutrennem-rynke/
- /news/muse-ot-meta-nabrala-10-mln-skachivanii-v-ssha-za-40-dnei-takoi-rubezh-pokorili/
- /news/mistral-ai-vypustila-voxtral-3-polnyi-stek-golosovykh-ii-agentov-kotorye-slushai/
- /news/altk-evolve-kak-obuchennaia-pamiat-vyvodit-model-bez-peredovykh-ii-vozmozhnostei/
- /news/stsenarii-budushchego-nashei-ekonomiki/
- /news/amulia-vishvanat-byvshaia-sotrudnitsa-nvidia-i-nyneshnii-venchurnyi-investor-fiz/
- /news/rasteniia-peredaiut-signaly-s-pomoshchiu-elektrichestva-startap-sozdal-ii-model/
- /news/kak-ii-i-kvantovye-tekhnologii-pomogaiut-proiasnit-glavnye-zagadki-chelovechestv/
- /news/ne-stanet-li-eto-dlia-kriptokrossvordov-momentom-deep-blue/
- /news/ii-agent-vstupil-v-rassylku-vedushchikh-internet-issledovatelei-khaos-s-otvetami/
- /news/eksperty-preduprezhdaiut-liudi-mogut-stat-pustymi-obolochkami-pod-kontrolem-ii/
- /news/yelp-teper-mozhet-pozvonit-v-restoran-za-vas-i-uznat-skolko-zhdat-stolik/
- /news/s-sozhaleniem-soobshchaem-gatgpt-imenno-to-chto-vy-podumali/
- /news/soosnovatel-figma-dilan-fild-schitaet-chto-mcp-dalek-ot-idealnogo-protokola/
- /news/google-i-synaptics-predstavili-novye-ii-chipy-dlia-nosimykh-i-promyshlennykh-ust/
- /news/leiboristy-i-koalitsiia-gotovy-bezrassudno-postavit-na-ii-neuzheli-oni-ne-zameti/
- /news/kak-raznye-otrasli-osvaivaiut-ii-i-chemu-mogut-nauchitsia-drug-u-druga/
- /news/google-deepmind-bez-lishnego-shuma-nanimaet-fizikov-iadershchikov/
- /news/chtoby-masshtabirovat-ii-agentov-nuzhny-reestr-dogovory-i-aktualnyi-kontekst/
- /news/ssha-zapretili-gosvedomstvam-ispolzovat-ii-instrumenty-kitaiskoi-deepseek/
---

## Что такое TPU

TPU — это тензорный процессор, собственный ускоритель Google для задач искусственного интеллекта. Чипы рассчитаны на матричные вычисления, которые занимают большую часть работы нейросетей. Google разрабатывает TPU около десяти лет и использует их для обучения и запуска своих моделей, в том числе Gemini.

TPU доступны в Google Cloud: от одного чипа до подов с тысячами чипов. Они подходят для задач, которым нужны большие вычислительные мощности, — обучения моделей и их масштабного обслуживания.

Проблемой долго оставалось программное обеспечение: экосистема TPU развивалась вокруг TensorFlow и JAX, поэтому пользователям PyTorch приходилось прикладывать дополнительные усилия.

## Как запускали PyTorch раньше

До появления TorchTPU для запуска PyTorch на TPU требовался PyTorch/XLA (`torch_xla`). Он работал, но с особенностями: тензоры вычислялись лениво, поэтому код не всегда выполнялся в ожидаемый момент. Даже небольшие изменения могли вызывать повторную компиляцию графа, а отладка была непростой.

Чтобы упростить работу, Hugging Face создала Optimum TPU — библиотеку для запуска и обучения моделей Hugging Face на TPU. Теперь, когда TorchTPU обеспечивает нативную поддержку, Optimum TPU больше не нужен для работы с моделями Hugging Face в Transformers и Diffusers.

## Как работает TorchTPU

TorchTPU добавляет TPU в PyTorch как новый бэкенд. Пользователь пишет обычный код PyTorch, а пакет предоставляет оптимизированные для TPU ядра Pallas, поддержку распределённого обучения и интеграцию с `torch.compile` для ускорения вычислений. Установка на виртуальную машину с TPU выполняется одной командой:

```prompt Команда
pip install torch-tpu --extra-index-url https://download.pytorch.org/whl/cpu
```

Дополнительный индекс устанавливает версию `torch` для центрального процессора. Без него `pip` скачает значительно более крупную версию CUDA, которая для TPU не нужна.

## Transformers и Diffusers на TPU

### Transformers

Transformers v5 создавали с расчётом на то, чтобы библиотека была основным источником описаний моделей и позволяла запускать их где угодно. Теперь в этот список входят и TPU. Чтобы загрузить модель на TPU, достаточно передать `device_map="tpu"`:

```prompt Код
from
 transformers 
import
 AutoModelForCausalLM, AutoTokenizer

model_id = 
"Qwen/Qwen3.5-9B"

model = AutoModelForCausalLM.from_pretrained(
    model_id,
    device_map=
"tpu"
, 
# will load model directly on the TPU

)
tokenizer = AutoTokenizer.from_pretrained(model_id)
inputs = tokenizer(
"The future of ИИ is"
, return_tensors=
"pt"
).to(
"tpu"
)
out = model.generate(**inputs, max_new_tokens=
64
)

print
(tokenizer.decode(out[
0
], skip_special_tokens=
True
))
```

По умолчанию модель работает в обычном режиме выполнения. Для повышения производительности можно использовать `torch.compile` или запустить модель в распределённой конфигурации.

### Генерация изображений и видео с Diffusers

В Diffusers TPU теперь поддерживается как полноценное устройство. Для прототипирования и отладки достаточно вызвать `pipe.to("tpu")`. При развёртывании можно добавить один вызов компиляции. Пайплайны и код остаются прежними, отдельную версию Diffusers для TPU поддерживать не нужно.

```prompt Код
import
 torch

from
 diffusers 
import
 StableDiffusion3Pipeline

pipe = StableDiffusion3Pipeline.from_pretrained(
    
"stabilityai/stable-diffusion-3.5-medium"
, dtype=torch.bfloat16
)
pipe.to(
"tpu"
)  
# eager mode: that's the whole change

# optional: compiled mode

pipe.transformer.
compile
(backend=
"tpu"
, fullgraph=
True
, dynamic=
False
)

image = pipe(
"a corgi astronaut planting a flag on a pizza moon"
).images[
0
]
```

Первый вызов запускает компиляцию. При последующих вызовах с тем же размером изображения используется уже собранный граф.

Если модель не помещается на один чип, при загрузке через `from_pretrained` можно передать `TensorParallelConfig`: тогда трансформер распределится между несколькими чипами. Многим популярным пайплайнам эта возможность доступна сразу, а для остальных достаточно указать план тензорного параллелизма. Полный пример приведён в руководстве Diffusers для TPU.

Ниже — примеры, запущенные на Cloud TPU v6e-4: TP=4, то есть каждая модель распределена между четырьмя чипами; формат bf16, размер пакета — 1.

### Ядра

В Kernels Hub доступны готовые ядра для TPU. Их можно загрузить через библиотеку Kernels и использовать для ускорения модели.

Ядра для TPU пишут на Pallas, который предоставляет низкоуровневый доступ к аппаратным возможностям. Можно использовать и ядра из библиотеки Tokamax. Например, ядро ragged-dot из Tokamax можно подключить к модели типа «смесь экспертов»:

```prompt Код
from
 kernels 
import
 get_kernel

from
 transformers 
import
 AutoModelForCausalLM

from
 transformers.integrations.moe 
import
 ALL_EXPERTS_FUNCTIONS

repo_id = 
"tengomucho/ragged-dot-tpu"

kernel = get_kernel(repo_id, version=
1
, trust_remote_code=[repo_id])
ALL_EXPERTS_FUNCTIONS.register(
"tokamax_ragged_dot"
, kernel.experts_forward)
model = AutoModelForCausalLM.from_pretrained(
    
"Qwen/Qwen3-30B-A3B-Instruct-2507"
,
    experts_implementation=
"tokamax_ragged_dot"
,
)
```

Чем больше размер пакета, тем заметнее ускорение. При размере 64 декодирование на Qwen3-30B-A3B стало быстрее в 21,5 раза, а на Gemma 4 26B-A4B — в 12,8 раза.

```figure
src: fig_0.jpg
source: "Источник: [huggingface.co](https://huggingface.co/blog/hf-torchtpu)"
```

На графиках сравнивается пропускная способность декодирования на TPU v6e-8 при использовании ядра из Hub и реализации по умолчанию.

## Как проверяют поддержку TPU

Hugging Face постоянно улучшает поддержку TPU в Transformers, запуская набор тестов библиотеки. Команда готовит ежедневные проверки на TPU и планирует публиковать результаты на панели Transformers.

```figure
src: fig_1.jpg
source: "Источник: [huggingface.co](https://huggingface.co/blog/hf-torchtpu)"
```

Панель CI Transformers показывает результаты TPU рядом с результатами для других ускорителей; работа над ней продолжается.

Пока проходят не все тесты, но сейчас успешно завершаются 96,5% проверок, запущенных на TPU. Каждую найденную ошибку оформляют как небольшой сценарий для воспроизведения и задачу в репозитории TorchTPU. На данный момент команда сообщила о 34 проблемах, 19 из них уже исправлены. Запуски на TPU также помогли обнаружить несколько ошибок в самой Transformers, включая проблемы со StaticCache и планами тензорного параллелизма для Qwen3. Эти ошибки исправили в основном проекте.

Команда хочет узнавать о сбоях на TPU раньше пользователей.

## С чего начать

Пользователям PyTorch больше не нужно обходное решение, чтобы работать с TPU. Установите TorchTPU, выберите модель из Hub и отправьте её на устройство `"tpu"`.

Если возникнет проблема, Hugging Face предлагает сообщить о ней, создав задачу в репозитории.

## TPU Google Cloud для пользователей Hugging Face

### Тысячи открытых языковых моделей в Vertex AI Model Garden

### Сообщество

```video outside
src: "vid_0.mp4#t=0.1"
source: "Источник: [huggingface.co](https://huggingface.co/blog/hf-torchtpu)"
```
