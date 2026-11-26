---
id: patterns.behavioral.visitor
title: Visitor
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.structural.composite", "patterns.behavioral.iterator"]
last_verified: 2026-11-26
---
# Visitor

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 331. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Выносит операции для нескольких видов элементов в посетителей. Тип элемента выбирает соответствующую операцию.

**Сверка главы GoF (Collaborations, Consequences).** Вызов зависит от типа элемента и посетителя. Новый тип элемента требует расширить интерфейс и реализации посетителей.

**Дополнительная сверка GoF.** Посетитель может накапливать промежуточный результат по мере обхода элементов, сохраняя его между вызовами. [Оригинальная глава, Consequences, Accumulating state](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** Дерево документа поддерживает проверку ссылок и экспорт, каждый посетитель обрабатывает текст, ссылку и группу.

**Компромисс в примере Framework.** Добавление вида элемента требует обновить посетителей. Удобен, когда набор видов устойчив, а операции растут.

**Проверка.** Добавьте посетителя без изменения элементов и проверьте полноту обработки каждого вида.
