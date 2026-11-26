---
id: design.grasp.low-coupling
title: Low Coupling
category: responsibility-assignment
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["larman-uml-patterns", "larman-grasp-summary"]
related: ["design.information-hiding"]
last_verified: 2026-11-25
---
# Low Coupling

**Определение и источник.** Правило назначения или оценки ответственности в GRASP Craig Larman. [Авторская таблица, строка Low Coupling](https://www.rose-hulman.edu/class/cs/csse374/Resources/larmanCovers.pdf).

**Механизм.** Сравните варианты по зависимостям и тому, насколько изменения одной стороны распространяются на другую.

**Сверка примера Лармана.** При передаче создания Payment объекту Sale у Register исчезает прямая зависимость от Payment. Сравнивается конкретная связь между классами, а сотрудничество объектов сохраняется. [Ларман, слайды 110–114, Low Coupling](https://05040288733998247558.googlegroups.com/attach/889898e974241a9a/uml-patterns.pdf?part=0.2&vt=ANaJVrECtMzhYSxeGR67_2zMbtrKB7hVHPmFekWdtky7GAxcSTrgIcpTm8geKlZpgR15xVAdyah7BPC8ROlI98MGcJVVziqlHh6JczlaasRPdqlOX4uWZNA).

**Пример Framework.** Индексатор принимает событие версии и обходится без внутренних таблиц Documents.

**Граница применимости и компромисс.** Развязка форматом событий создаёт стоимость согласования схемы и доставки.

**Проверка.** Измените внутреннюю схему Documents и проверьте, сохраняется ли контракт события.
