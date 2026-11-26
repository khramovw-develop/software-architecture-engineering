---
id: patterns.behavioral.memento
title: Memento
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.behavioral.command", "patterns.creational.prototype"]
last_verified: 2026-11-26
---
# Memento

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 283. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Сохраняет непрозрачный снимок состояния, который владелец может восстановить.

**Сверка главы GoF (Consequences).** Снимок сохраняет инкапсуляцию. Крупные снимки или частые сохранения могут быть дорогими.

**Дополнительная сверка GoF.** При предсказуемом порядке сохранения и восстановления снимок может хранить только изменение состояния вместо полной копии. [Оригинальная глава, Implementation, Storing incremental changes](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** Редактор возвращает снимок для локального undo, а стек хранит снимки без знания формата.

**Компромисс в примере Framework.** Большие снимки расходуют память. Для длительного хранения нужны срок жизни и совместимость формата.

**Проверка.** Восстановите состояние после двух правок и проверьте, что изменения после снимка его не мутировали.
