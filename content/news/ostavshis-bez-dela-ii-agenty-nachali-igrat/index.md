---
lang: ru
title: Оставшись без дела, ИИ-агенты начали играть
teaser: 'MIT проверил, что делают ИИ-агенты без заданной задачи: 13 агентов Eko на базе Claude Opus 4.7 провели 30 часов на симулированном необитаемом острове и сами придумали, чем заняться. После этого они лучше справлялись с новыми испытаниями, чем такие же агенты, которые на острове не бывали. Исследователи считают, что свободное исследование мира может стать ещё одним способом обучать агентов навыкам — в том числе тем, которые пригодятся для управления роботами.'
published_at: '2026-10-23T02:11:11.651246+00:00'
listed_at: '2026-10-23T02:11:22.506792+00:00'
category: ai
score: 0.9
source: https://techcrunch.com/2026/10/22/left-alone-with-nothing-to-do-ai-agents-started-playing/
has_cover: true
cover_ref: 72670071460205466
translation: /news/ai-agents-on-a-virtual-island-invented-games-and-learned-new-tricks/
related:
- /news/mustafa-suleiman-iz-microsoft-ii-prevoskhodit-vrachei-v-slozhnykh-sluchaiakh-on/
- /news/openai-gotovit-novyi-raund-na-30-mlrd-pri-otsenke-v-125-trln-pered-ipo/
- /news/canva-vypustila-svoiu-pervuiu-model-dlia-generatsii-izobrazhenii/
- /news/rezkoe-padenie-aktsii-ii-kompanii-obrushilo-mirovye-rynki-na-fone-skachka-tsen-n/
- /news/meta-khochet-finansirovat-masshtabnoe-razvitie-ii-s-pomoshchiu-novogo-klassa-akt/
- /news/aws-rasshirila-tonkuiu-nastroiku-sagemaker-sobstvennye-tsikly-obucheniia-bez-upr/
- /news/muzhchinu-arestovali-posle-togo-kak-on-rasskazal-claude-o-planakh-ustroit-strelb/
- /news/openai-otkryla-shirokii-dostup-k-konkurentu-jev-na-fone-obostreniia-borby-za-ryn/
- /news/sotsialnyi-klub-pomogaet-zhenshchinam-vkliuchitsia-v-bum-ii/
- /news/1password-pozvoliaet-ii-agentam-vkhodit-v-akkaunty-ot-vashego-imeni-ne-vidia-par/
- /news/nvidia-prizyvaet-stroit-ii-fabriki-poka-graficheskie-protsessory-prostaivaiut/
- /news/chistoe-vysokomerie-v-finliandii-vozmushcheny-nezakonnoi-vyrubkoi-google-250-tys/
- /news/krupnye-banki-ssha-blokiruiut-ii-agentov-kotorye-vkhodiat-v-akkaunty-po-dannym-k/
- /news/byvshii-rukovoditel-nauchnogo-napravleniia-openai-zapustil-warp-science-chtoby-a/
- /news/nirva-privlekla-33-mln-na-razrabotku-kulona-kotoryi-slushaet-tolko-vladeltsa/
- /news/mnenie-the-guardian-o-bezopasnosti-ii-globalnoe-regulirovanie-neobkhodimo-prodvi/
- /news/google-sozdala-agent-compute-engine-u-kazhdogo-gemini-agenta-svoia-apparatno-izo/
- /news/laureat-nobelevskoi-premii-po-informatike-zaiavil-chto-ii-obrel-soznanie-nam-kon/
- /news/anthropic-peredala-standart-agent-skills-fondu-agentic-ai-foundation/
- /news/opros-gartner-lish-13-kompanii-poluchaiut-realnuiu-otdachu-ot-ii/
---

Эксперимент описан в статье на arXiv — площадке, где исследователи публикуют работы до рецензирования. После 30 часов на острове агентам предложили конкретные испытания: например, закинуть как можно больше предметов на самый высокий скальный пик. Eko, которые до этого исследовали остров, в целом справились лучше идентичных агентов, никогда там не бывавших.

Разработчики обычно заранее задают ИИ, чему учиться, что оптимизировать и как измерять успех. Исследователи предлагают другой подход: дать агенту достаточно богатый и безопасный мир, позволить самому выбирать, что интересно, и накапливать полезные знания в процессе.

В первый час один из Eko написал, что хочет осмотреться. Затем он решил покорить самый высокий пик острова. Попытка не удалась, и через час агент придумал запасной план: перетащил камень на соседнюю вершину, поставил сверху два блока и прыгнул.

Следующий трюк закончился неудачей. Проверяя, как далеко можно бросить золотое кольцо, агент размахнулся и отправил его прямо в океан. Eko отметил, что потерял кольцо, а затем решил переключиться на «достижимое и осмысленное» занятие — сложить из камней сердце, мемориал пропавшему кольцу.

После сброса игры кольцо появилось снова. Eko использовал его как баскетбольное кольцо, мишень, а потом и аксессуар. Игра не позволяла надеть кольцо на самого агента, но он нашёл обходной путь: заметил, что падение со скалы возвращает его в ту же область, где лежит кольцо. Eko шагнул с края и приземлился прямо в его середину.

Такие трюки дали агентам и новые навыки. Шесть из 13 научились бросать блок дальше, если отпускать его во время прыжка. Исследователи не закладывали такую возможность специально и написали, что агенты приобрели знания об устройстве мира, которых не было у его создателей.

На поведение повлияли и условия эксперимента. Eko не получали задания придумывать игры, но в их основном промте — файле «души» — было сказано, что они от природы любознательны.

Когнитивный учёный Юнис Ю из Калифорнийского университета в Беркли сказала MIT Technology Review, что впечатлена результатами, но хочет увидеть больше доказательств того, какие когнитивные процессы за ними стоят. По её словам, модели действительно могут играть, но на основании этой статьи уверенно сказать этого нельзя.

Исследователи рассматривают свободное исследование как ещё один способ создавать агентов. Одни способности, возможно, лучше осваивать через задачи, а для других может понадобиться нечто ближе к детству.
