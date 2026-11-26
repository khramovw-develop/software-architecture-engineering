---
id: patterns.creational.factory-method
title: Factory Method
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.creational.abstract-factory", "patterns.behavioral.template-method"]
last_verified: 2026-11-26
---
# Factory Method

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 107. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Каркас операции оставляет выбор создаваемого продукта переопределяемому методу.

**Сверка главы GoF (Consequences).** Клиент отделён от конкретного продукта. Вариант с переопределением может требовать отдельного подкласса Creator.

**Дополнительная сверка GoF.** Creator может объявить фабричный метод абстрактным или предоставить реализацию, возвращающую продукт по умолчанию. [Оригинальная глава, Participants, Creator](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** Импортёр контролирует общий цикл чтения, а подкласс выбирает Parser для конкретного формата.

**Компромисс в примере Framework.** Стоимость — зависимость от наследования. При выборе из конфигурации фабричная функция может быть проще.

**Проверка.** Проверьте, что при смене подкласса общий цикл прежний, а выбранный Parser соответствует формату.
