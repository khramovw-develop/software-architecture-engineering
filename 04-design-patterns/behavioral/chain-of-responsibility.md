---
id: patterns.behavioral.chain-of-responsibility
title: Chain of Responsibility
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.behavioral.command", "patterns.behavioral.mediator"]
last_verified: 2026-11-26
---
# Chain of Responsibility

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 223. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Передаёт запрос по кандидатам, пока подходящий обработчик его не примет.

**Сверка главы GoF (Consequences).** Отправитель освобождён от выбора конкретного получателя. Запрос может пройти всю цепочку без обработки.

**Дополнительная сверка GoF.** Цепочка может хранить отдельные ссылки на преемников или использовать существующую связь, например родителя в иерархии. [Оригинальная глава, Implementation, Implementing the successor chain](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** Заявку на экспорт последовательно проверяют зарегистрированные обработчики форматов, первый совместимый выполняет её.

**Компромисс в примере Framework.** Порядок влияет на поведение. Для прямой однозначной таблицы типов достаточно диспетчеризации.

**Проверка.** Проверьте приоритет двух подходящих обработчиков и поведение, когда не подошёл ни один.
