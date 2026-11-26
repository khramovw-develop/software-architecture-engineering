---
id: design.grasp.creator
title: Creator
category: responsibility-assignment
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["larman-uml-patterns", "larman-grasp-summary"]
related: ["design.information-hiding"]
last_verified: 2026-11-25
---
# Creator

**Определение и источник.** Правило назначения или оценки ответственности в GRASP Craig Larman. [Авторская таблица, строка Creator](https://www.rose-hulman.edu/class/cs/csse374/Resources/larmanCovers.pdf).

**Механизм.** Рассмотрите кандидата, который содержит или агрегирует создаваемый объект, регистрирует его, тесно с ним работает либо располагает данными инициализации. В таблице Larman фабрика указана как альтернативное решение.

**Сверка примера Лармана.** Sale создаёт SalesLineItem, поскольку содержит позиции продажи. Наличие данных инициализации связывает Creator с Information Expert. [Ларман, слайды 107–109, Creator](https://05040288733998247558.googlegroups.com/attach/889898e974241a9a/uml-patterns.pdf?part=0.2&vt=ANaJVrECtMzhYSxeGR67_2zMbtrKB7hVHPmFekWdtky7GAxcSTrgIcpTm8geKlZpgR15xVAdyah7BPC8ROlI98MGcJVVziqlHh6JczlaasRPdqlOX4uWZNA).

**Пример Framework.** Document создаёт Version вместе со следующим номером при добавлении ревизии.

**Граница применимости и компромисс.** Сборку внешних зависимостей вынесите в точку композиции, если создание начинает тянуть инфраструктуру в модель.

**Проверка.** Попробуйте создать ревизию в обход владельца и проверьте защиту инварианта.
