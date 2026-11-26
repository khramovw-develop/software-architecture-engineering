---
id: design.grasp.information-expert
title: Information Expert
category: responsibility-assignment
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["larman-uml-patterns", "larman-grasp-summary"]
related: ["design.information-hiding"]
last_verified: 2026-11-25
---
# Information Expert

**Определение и источник.** Правило назначения или оценки ответственности в GRASP Craig Larman. [Авторская таблица, строка Information Expert](https://www.rose-hulman.edu/class/cs/csse374/Resources/larmanCovers.pdf).

**Механизм.** Назначьте вычисление объекту, у которого есть нужные данные, или распределите его между несколькими экспертами.

**Сверка примера Лармана.** Sale собирает итог из подытогов SalesLineItem, а цена берётся у ProductSpecification. Каждый эксперт отвечает за доступную ему часть вычисления. [Ларман, слайды 105–106, Information Expert](https://05040288733998247558.googlegroups.com/attach/889898e974241a9a/uml-patterns.pdf?part=0.2&vt=ANaJVrECtMzhYSxeGR67_2zMbtrKB7hVHPmFekWdtky7GAxcSTrgIcpTm8geKlZpgR15xVAdyah7BPC8ROlI98MGcJVVziqlHh6JczlaasRPdqlOX4uWZNA).

**Пример Framework.** DocumentVersion знает размер содержимого и проверяет лимит, переданный политикой.

**Граница применимости и компромисс.** Данные в базе не означают, что доменный объект должен сам вызывать SQL.

**Проверка.** Проверьте, что правило вычисляется без доступа к инфраструктуре.
