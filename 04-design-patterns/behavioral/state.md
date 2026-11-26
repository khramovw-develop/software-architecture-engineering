---
id: patterns.behavioral.state
title: State
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.behavioral.strategy", "patterns.behavioral.template-method"]
last_verified: 2026-11-26
---
# State

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 305. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Делегирует поведение объекту, представляющему текущее состояние и допустимые реакции.

**Сверка главы GoF (Consequences).** Поведение группируется по состояниям. Смена объекта состояния делает переходы явными.

**Дополнительная сверка GoF.** Критерий смены состояния может находиться в Context или в классах состояний. Второй вариант распределяет правила переходов и связывает состояния с их преемниками. [Оригинальная глава, Implementation, Who defines the state transitions?](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** Draft принимает редактирование, Published разрешает создание следующей ревизии, Archived ограничивает изменения.

**Компромисс в примере Framework.** Для нескольких простых состояний легче проверить таблицу переходов. Долговечные переходы требуют хранения и конкурентного контроля.

**Проверка.** Пройдите все разрешённые и запрещённые пары «исходное состояние, действие».
