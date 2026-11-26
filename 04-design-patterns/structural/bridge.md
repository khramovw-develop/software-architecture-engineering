---
id: patterns.structural.bridge
title: Bridge
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.structural.adapter", "patterns.behavioral.strategy"]
last_verified: 2026-11-26
---
# Bridge

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 151. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Разводит две независимые оси изменения через композицию абстракции и реализации.

**Сверка главы GoF (Participants, Consequences).** Abstraction держит ссылку на Implementor. Разделение интерфейса и реализации позволяет независимо расширять обе иерархии.

**Дополнительная сверка GoF.** Когда контракт допускает это, реализацию абстракции можно выбрать во время исполнения и даже заменить у уже созданного объекта. [Оригинальная глава, Consequences, Decoupling interface and implementation](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** Экспорт полных документов и превью работает с взаимозаменяемыми локальным и сетевым получателями.

**Компромисс в примере Framework.** При одной оси лишние контракты повышают сложность. Тестирование комбинаций остаётся работой.

**Проверка.** Проверьте два варианта каждой оси и отсутствие изменений второй оси при добавлении реализации.
