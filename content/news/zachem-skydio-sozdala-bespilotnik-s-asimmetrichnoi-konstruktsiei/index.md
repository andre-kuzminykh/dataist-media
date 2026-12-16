---
lang: ru
title: Зачем Skydio создала беспилотник с асимметричной конструкцией
teaser: 'Skydio представила F10 Lightrunner — беспилотник с неподвижным крылом, камерой на законцовке и конструкцией, в которой крылья и моторы расположены несимметрично. Аппарат рассчитан на автономный запуск, посадку и скоростной полёт: он разгоняется до 100 миль в час и может оставаться в воздухе до двух часов. Асимметрия помогает камере не заслоняться крылом во время наблюдения за целью, а система MegaDock способна запускать, принимать и заряжать до пяти таких беспилотников.'
published_at: '2026-11-15T21:08:34.536080+00:00'
listed_at: '2026-11-15T21:08:46.273965+00:00'
category: robotics
score: 0.9
source: https://spectrum.ieee.org/skydio-f10-lightrunner-asymmetrical-drone
has_cover: true
cover_ref: 3673931865902925
translation: /news/why-skydio-made-the-f10s-design-asymmetrical/
related:
- /news/odin-skomprometirovannyi-mcp-server-mozhet-zastavit-ii-agenta-zloupotrebliat-ins/
- /news/claude-fable-5-2-ot-anthropic-ne-generiruet-izobrazheniia-a-risuet-ikh/
- /news/rezervnyi-bank-avstralii-ii-silnee-vsego-skazyvaetsia-na-molodykh-rabotnikakh-os/
- /news/eta-ii-igrushka-tamagochi-prevrashchaet-obychnye-veshchi-v-kapriznykh-virtualnyk/
- /news/meituan-vypustila-agentnuiu-model-na-16-trln-parametrov-ni-razu-ne-zadeistvovav/
- /news/160-voprosov-vsego-odna-oshibka-nabravshii-vysshii-ball-na-ekzamene-nalogovykh-b/
- /news/gde-byla-sluzhba-bezopasnosti-nvidia/
- /news/ilon-mask-i-drugie-rukovoditeli-it-kompanii-podpisali-petitsiiu-s-prizyvom-vernu/
- /news/glava-anthropic-dario-amodei-priznal-sovershenno-neiasno-chto-budet-dalshe-v-sle/
- /news/ii-agent-ne-obiasnil-zachem-zakazal-svoemu-cheloveku-zamestiteliu-nelepoe-kolich/
- /news/senator-liberal-iskusstvom-nelzia-zhertvovat-radi-korporativnoi-pribyli-na-fone/
- /news/anthropic-ustarevshie-privychki-pri-sostavlenii-promtov-zamedliaiut-claude-opus/
- /news/ii-chatboty-prodolzhaiut-rekomendovat-moshennicheskie-saity-pokupateliam/
- /news/kladbishche-ii-spisok-zakryvshikhsia-proektov-i-startapov-kotoryi-postoianno-pop/
- /news/kokson-anthropic-uzhe-mozhet-pereobuchit-mythos-potrativ-lish-maluiu-doliu-iznac/
- /news/dazhe-san-frantsisko-otvorachivaetsia-ot-ii/
- /news/ostorozhno-ii-podpityvaet-novyi-vsplesk-atak-vymogatelei/
- /news/openai-perevodit-spetsialistov-po-robototekhnike-v-drugie-komandy-universalnye-m/
- /news/net-pilotov-dispetcherov-pochti-ne-ostalos-chto-mozhet-poiti-ne-tak/
- /news/runway-prevratila-video-ii-v-kontroller-robota-s-otkrytym-kodom-praxis-1/
---

## Камера на законцовке крыла

Асимметричные самолёты — не новая идея. В 1990-х авиаконструктор Бёрт Рутан и его компания Scaled Composites создали несколько необычных машин, в том числе Model 202 Boomerang. Один из самых известных примеров — разведывательный самолёт Blohm & Voss BV 141 времён Второй мировой войны: двигатель находился в центре, а кабина экипажа была вынесена вправо, к крылу. Такая схема улучшала обзор во время разведывательных полётов: в обычном одномоторном самолёте двигатель перед кабиной мешает смотреть вперёд.

F10 применяет похожий подход к беспилотной разведке. Такие аппараты часто следят за целью, облетая её по кругу, но на малой высоте камера может оказаться закрыта крылом или хвостом. По словам Эндрю Гёсслинга, директора по инженерным разработкам Skydio, идея поставить камеру на законцовку крыла возникла во время обсуждения подобных сценариев. Если беспилотник поворачивает только влево, многие проблемы с перекрытием обзора исчезают.

Установка камеры на крыло, однако, нарушает баланс аппарата. Камера составляет значительную долю его массы и создаёт дополнительное аэродинамическое сопротивление. Если добавить груз — например, аккумулятор — на противоположное крыло, чтобы уравновесить беспилотник, время полёта, по оценке Гёсслинга, сократится почти вдвое.

```figure
src: fig_0.jpg
source: "Источник: [spectrum.ieee.org](https://spectrum.ieee.org/skydio-f10-lightrunner-asymmetrical-drone)"
```

Поэтому Skydio изменила и другие части конструкции. Инженеры учитывали распределение массы, тягу моторов и то, как форма и положение крыльев влияют на аэродинамику. Для F10 требовались камера на законцовке, два мотора для управляемого зависания при взлёте и посадке, высокая максимальная скорость и длительный полёт. Моделирование и оптимизация привели к решению удлинить крыло с камерой, чтобы оно создавало больше подъёмной силы, и несимметрично разместить моторы, компенсируя дополнительное сопротивление камеры.

Как пояснил Гёсслинг, сама по себе асимметричная схема не делает самолёт хуже: она лишь усложняет работу инженеров или делает её интереснее. Им нужно было найти подходящую конструкцию и научить её управляться.

## Переход от зависания к полёту

F10 должен взаимодействовать с MegaDock — системой хранения, зарядки и запуска. Роботизированная рука захватывает беспилотник прямо в воздухе, поэтому аппарат должен переходить из зависания в горизонтальный полёт, а затем возвращаться обратно. Это особенно сложно для летающего крыла без хвостовых рулевых поверхностей — подвижных элементов, которые помогают управлять самолётом.

Для автономного управления Skydio использует метод предиктивного управления на основе модели — алгоритм, который опирается на подробное физическое описание аппарата. Одна политика управления работает во всём диапазоне полёта: от неподвижного зависания до максимальной скорости в 100 миль в час. Отдельных режимов «зависание» и «полёт» нет: планировщик задаёт точку, куда нужно попасть, а беспилотник сам выбирает, как туда добраться.

```figure
src: fig_1.jpg
source: "Источник: [spectrum.ieee.org](https://spectrum.ieee.org/skydio-f10-lightrunner-asymmetrical-drone)"
```

Один MegaDock обслуживает до пяти F10. Это позволяет поддерживать непрерывные полёты трёх аппаратов, пока два остальных заряжаются. Система работает автономно; человеку требуется только удалённо контролировать её. Связь с F10 обеспечивают два сотовых модема 5G.

Максимальное время полёта составляет два часа. Для обнаружения и обхода препятствий F10 оснащён такой же системой камер, как квадрокоптеры Skydio. Если возникает серьёзная неисправность, раскрывается встроенный парашют в хвостовой части: он должен опустить аппарат достаточно мягко, чтобы тот мог безопасно летать над людьми.

Гёсслинг признаёт, что F10 выглядит необычно и что некоторые сотрудники Skydio, не занимающиеся техническими вопросами, возражали против такой конструкции. По его словам, команда выбрала бы более простое решение, если бы оно существовало, но у неё есть данные и обоснование для каждого решения.

По оценке Dataist, асимметричная конструкция F10 решает конкретную задачу наблюдения: уменьшает риск того, что крыло закроет камеру во время облёта цели. При этом аппарат рассчитан на работу в связке с MegaDock и требует сложного управления, которое объединяет зависание и скоростной полёт в одном режиме.
