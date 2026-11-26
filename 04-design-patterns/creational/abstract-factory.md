---
id: patterns.creational.abstract-factory
title: Abstract Factory
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.creational.factory-method", "patterns.creational.prototype"]
last_verified: 2026-11-26
---
# Abstract Factory

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 87. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Создаёт семейства совместимых объектов через набор фабричных операций.

**Сверка главы GoF (Consequences).** Семейства обеспечивают согласованность продуктов. Добавление нового вида продукта требует изменения фабричного интерфейса и реализаций.

**Дополнительная сверка GoF.** Клиенты работают через интерфейсы продуктов. Имя конкретного класса продукта изолировано в конкретной фабрике. [Оригинальная глава, Consequences, It isolates concrete classes](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** Для каждого формата отчёта одна фабрика выдаёт согласованные Renderer и MetadataWriter.

**Компромисс в примере Framework.** Добавление нового вида продукта меняет все фабрики. Для одного продукта достаточно простой фабрики.

**Проверка.** Проверьте, что каждый комплект даёт совместимые артефакты.
