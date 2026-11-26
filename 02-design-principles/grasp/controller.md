---
id: design.grasp.controller
title: Controller
category: responsibility-assignment
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["larman-uml-patterns", "larman-grasp-summary"]
related: ["design.information-hiding"]
last_verified: 2026-11-25
---
# Controller

**Определение и источник.** Правило назначения или оценки ответственности в GRASP Craig Larman. [Авторская таблица, строка Controller](https://www.rose-hulman.edu/class/cs/csse374/Resources/larmanCovers.pdf).

**Механизм.** Передайте координацию системной операции объекту, представляющему сценарий или подсистему за пределами UI.

**Сверка примера Лармана.** В примере Register принимает системную операцию и делегирует создание Sale. Оконный объект может принять событие интерфейса и передать его контроллеру. [Ларман, слайды 120 и 123, Controller и makeNewSale](https://05040288733998247558.googlegroups.com/attach/889898e974241a9a/uml-patterns.pdf?part=0.2&vt=ANaJVrECtMzhYSxeGR67_2zMbtrKB7hVHPmFekWdtky7GAxcSTrgIcpTm8geKlZpgR15xVAdyah7BPC8ROlI98MGcJVVziqlHh6JczlaasRPdqlOX4uWZNA).

**Пример Framework.** PublishDocument координирует загрузку, проверку доступа и сохранение, а правило перехода статуса принадлежит Document.

**Граница применимости и компромисс.** Общий контроллер для несвязанных сценариев легко накапливает состояние и обязанности.

**Проверка.** Вызовите сценарий из HTTP и фонового задания с одинаковым результатом.
