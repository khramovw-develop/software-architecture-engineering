---
id: patterns.behavioral.strategy
title: Strategy
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.behavioral.state", "patterns.structural.bridge"]
last_verified: 2026-11-26
---
# Strategy

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 315. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Предоставляет несколько взаимозаменяемых алгоритмов одному потребителю.

**Сверка главы GoF (Consequences).** Варианты алгоритма отделены от потребителя. Сторона, выбирающая стратегию, должна понимать различия вариантов.

**Дополнительная сверка GoF.** Общий интерфейс стратегии может требовать передать значения, которые конкретный алгоритм не использует. Объём обмена следует оценить для выбранных вариантов. [Оригинальная глава, Consequences, Communication overhead between Strategy and Context](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** SearchRanker передаёт документы в настроенную функцию ранжирования по времени или релевантности.

**Компромисс в примере Framework.** Если правила меняются вместе и коротки, одна функция с параметром может быть понятнее. Общий контракт определяет единицы и сортировку.

**Проверка.** Проверьте порядок при равенстве баллов и замену алгоритма без изменения клиента.
