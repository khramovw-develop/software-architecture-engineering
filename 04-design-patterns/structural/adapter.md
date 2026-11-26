---
id: patterns.structural.adapter
title: Adapter
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.structural.facade", "patterns.structural.bridge"]
last_verified: 2026-11-26
---
# Adapter

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 139. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Переводит ожидаемый клиентом контракт в контракт существующего объекта.

**Сверка главы GoF (Consequences).** Адаптер класса связан с конкретным Adaptee. Адаптер объекта может работать с семейством его подтипов.

**Дополнительная сверка GoF.** Наследование позволяет адаптеру класса переопределять поведение Adaptee. При композиции для подобного переопределения в описанном варианте нужен свой подтип Adaptee, который передаётся адаптеру. [Глава Adapter, Consequences](https://vik.wiki/images/4/45/Sznikak_jegyzet_E.Gamma_R.Helm_R.Johnson_J.Vlissides_DesignPatterns.pdf).

**Пример Framework.** LegacySearchAdapter преобразует индексный курсор в публичный токен пагинации и сопоставляет ошибки.

**Компромисс в примере Framework.** Если семантики несовместимы, простого преобразования типов недостаточно. Явно ограничьте контракт.

**Проверка.** Запустите контрактные тесты пагинации, пустых результатов и таймаута.
