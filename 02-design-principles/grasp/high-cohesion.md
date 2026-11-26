---
id: design.grasp.high-cohesion
title: High Cohesion
category: responsibility-assignment
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["larman-uml-patterns", "larman-grasp-summary"]
related: ["design.information-hiding"]
last_verified: 2026-11-25
---
# High Cohesion

**Определение и источник.** Правило назначения или оценки ответственности в GRASP Craig Larman. [Авторская таблица, строка High Cohesion](https://www.rose-hulman.edu/class/cs/csse374/Resources/larmanCovers.pdf).

**Механизм.** Собирайте в одном объекте поведение, объединённое общей предметной задачей.

**Сверка примера Лармана.** Делегирование создания Payment объекту Sale оставляет Register сосредоточенным на его роли. Связность оценивается по родству обязанностей и объёму работы. [Ларман, слайды 115–119, High Cohesion](https://05040288733998247558.googlegroups.com/attach/889898e974241a9a/uml-patterns.pdf?part=0.2&vt=ANaJVrECtMzhYSxeGR67_2zMbtrKB7hVHPmFekWdtky7GAxcSTrgIcpTm8geKlZpgR15xVAdyah7BPC8ROlI98MGcJVVziqlHh6JczlaasRPdqlOX4uWZNA).

**Пример Framework.** RetentionPolicy отвечает за расчёт срока хранения документов, а экспорт имеет свой модуль.

**Граница применимости и компромисс.** Избыточное дробление повышает число связей. Одно правило допускает несколько тесно связанных операций.

**Проверка.** Для каждого публичного метода объясните его вклад в ответственность объекта.
