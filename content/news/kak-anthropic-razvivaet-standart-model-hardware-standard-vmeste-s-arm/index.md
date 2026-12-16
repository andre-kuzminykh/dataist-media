---
lang: ru
title: Как Anthropic развивает стандарт Model Hardware Standard вместе с Arm
teaser: Anthropic и исследовательский кампус HHMI Janelia вместе с Arm в течение года расширяют поддержку Model Hardware Standard (MHS) — стандарта, который позволяет ИИ-агентам безопасно управлять физическими устройствами. MHS даёт агентам единый интерфейс для работы с разным оборудованием, а для каждого устройства можно задать собственные ограничения безопасности. Arm помогает подключать к стандарту не только отдельные приборы, но и целые сети устройств — от датчиков и роботов до фабричного оборудования. Сейчас MHS доступен в исследовательской предварительной версии; партнёры также готовят его к публикации с открытым исходным кодом.
published_at: '2026-12-16T16:07:31.781276+00:00'
listed_at: '2026-12-16T16:07:46.931032+00:00'
category: robotics
score: 0.8
source: https://www.anthropic.com/news/model-hardware-standard-arm
has_cover: true
cover_ref: 8102947562971305357
translation: /news/how-anthropic-is-developing-the-model-hardware-standard-with-arm/
related:
- /news/issledovateli-s-pomoshchiu-ii-vyiavili-priznaki-oshibok-i-vozmozhno-nauchnogo-mo/
- /news/robot-dlia-ping-ponga-proryv-v-razrabotke-gumanoidov/
- /news/adobe-pozvolit-otkliuchat-generativnyi-ii-v-photoshop-i-lightroom/
- /news/chetyre-shtata-trebuiut-nadzora-za-bezopasnostiu-ii-i-podaiut-v-sud-na-amerikans/
- /news/vibe-koding-prevratil-prilozhenie-v-grelku-dlia-ruk-s-vnushitelnym-preduprezhden/
- /news/dipfeik-i-ii-musor-novye-poniatiia-v-britanskom-zhestovom-iazyke/
- /news/masshtabnaia-ekspansiia-meta-v-data-tsentry-nachalas-s-trudnostei/
- /news/issledovanie-data-tsentry-v-ssha-na-novom-gaze-mogut-vybrasyvat-stolko-zhe-skolk/
- /news/ia-nikogo-ne-predavala-mira-murati-o-sozdanii-konkurenta-openai-i-o-tom-kak-ee-i/
- /news/ces-2027-pochemu-glavnoe-ispytanie-ii-povsednevnaia-zhizn/
- /news/eshche-odno-reshenie-ne-chuvstvuiushchee-momenta-the-temper-trap-zaiavila-chto-a/
- /news/piat-prognozov-v-mire-tekhnologii-na-2026-god-kakie-sbylis-a-kakie-net/
- /news/goodfire-odin-iz-auditorov-bezopasnosti-openai-privlek-200-mln-pri-otsenke-v-21/
- /news/allstate-nakonets-priznala-masshtabnyi-sboi-vyzvali-kiberataki-s-primeneniem-ii/
- /news/opros-guardian-essential-avstraliitsy-zakanchivaiut-2026-god-s-pessimizmom-opasa/
- /news/avstraliitsy-zhdut-chto-kto-to-razberetsia-v-khaose-etogo-goda-albanize-eshche-m/
- /news/nvidia-vsled-za-drugimi-brosaet-vyzov-jev-vypuskaia-svoiu-pervuiu-model-priniati/
- /news/tramp-otvergaet-ogranicheniia-na-ii-chtoby-zashchitit-genialnykh-geniev-a-veliko/
- /news/google-otkryla-fonovyi-computer-use-dlia-besplatnykh-polzovatelei-gemini-na-mac/
- /news/vyiasnilos-anb-vliialo-na-openai-i-anthropic-poka-razvorachivalas-vsia-eta-istor/
---

## Как работает MHS

MHS используют компании в биологических науках, передовом производстве, робототехнике и аэрокосмической отрасли. С его помощью ИИ-агенты подключаются к оборудованию и управляют им через единый интерфейс с заданными ограничениями безопасности.

Arm помогает масштабировать стандарт: уполномоченный агент может находить и использовать множество устройств в одной сети. Например, на фабрике он может координировать роботов и камеры разных производителей. MHS также рассчитан на оборудование с ограниченными ресурсами. Стандарт можно запустить прямо на чипе температурного датчика, чтобы агент получал показания без отдельного компьютера-посредника.

## Какие устройства подключают к стандарту

В последние несколько месяцев Anthropic и Arm работают с производителями оборудования и поставщиками облачных услуг, интегрируя MHS в их продукты.

```cards
- **Чипы.** Infineon делает свои чипы совместимыми с MHS. NXP Semiconductors изучает, как встроить стандарт в программное обеспечение на базе ИИ, которое компания предоставляет производителям устройств.
- **Роботы.** Universal Robots, производитель совместных роботизированных манипуляторов для заводов, использовала MHS, чтобы ИИ-агенты могли программировать роботов с учётом ограничений безопасности каждого устройства. Компания работает над тем, чтобы добавить MHS в программное обеспечение, с помощью которого клиенты управляют роботами.
- **Облачные вычисления.** AWS добавляет поддержку MHS в Strands Agents — свой инструментарий с открытым исходным кодом для создания ИИ-агентов. Это позволит компаниям подключать агентов к роботам и фабричным машинам. Oracle изучает, как с помощью MHS агенты в её облачной платформе смогут координировать роботов в центрах обработки данных и автоматизированных лабораториях.
```

Исследователи рассказывают о проектах с Claude в области разработки лекарств, нейронауки и квантовых вычислений в тематических разборах Anthropic. О компаниях, которые внедряют MHS в свои продукты, также сообщается в объявлении Arm.

## Открытая версия стандарта

Пока MHS находится в исследовательской предварительной версии, Anthropic тестирует и дорабатывает его вместе с партнёрами. Anthropic, Arm и HHMI Janelia готовят стандарт к публикации с открытым исходным кодом, чтобы производители оборудования могли подключать свои устройства к ИИ-агентам. О сроках публикации не сообщается.

По оценке Dataist, единый интерфейс может упростить подключение ИИ-агентов к оборудованию разных производителей, а настройки безопасности остаются привязаны к конкретным устройствам. Пока стандарт проходит исследовательскую проверку, а его применение зависит от интеграции со стороны производителей оборудования и облачных платформ.
