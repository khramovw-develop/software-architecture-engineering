---
id: patterns.creational.builder
title: Builder
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.creational.abstract-factory", "patterns.behavioral.template-method"]
last_verified: 2026-11-26
---
# Builder

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 97. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Переносит сборку сложного продукта в объект, принимающий шаги по частям. Этапы можно переиспользовать для разных представлений.

**Сверка главы GoF (Collaborations, Consequences).** Director задаёт последовательность построения. Builder скрывает представление и выдаёт продукт после сборки.

**Дополнительная сверка GoF.** Пошаговая сборка даёт Director контроль над последовательностью. Готовый продукт извлекается после завершения сборки. [Оригинальная глава, Consequences, Finer control over the construction process](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** Один сценарий добавляет разделы отчёта, а реализации сборщика создают HTML и текст.

**Компромисс в примере Framework.** У сборщика появляются промежуточные состояния. Если все поля известны при создании, достаточно функции.

**Проверка.** Проверьте одинаковый порядок разделов и отказ при пропуске обязательного шага.
