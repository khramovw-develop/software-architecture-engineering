---
id: foundations.type-compatibility
title: Type Compatibility and Generics
category: foundation
architecture_levels: ["component", "function"]
quality_attributes: ["correctness", "maintainability"]
status: partially-verified
source_type: primary-literature
references: ["cardelli-types", "liskov-wing-subtyping"]
related: ["foundations.type-safety", "design.behavioral-subtyping"]
last_verified: "2026-11-25"
---
# Type Compatibility and Generics

**Definition.** При nominal typing совместимость опирается на идентичность объявленного типа и отношения между объявлениями. При structural typing учитывается структура, требуемая правилами языка. Parametric polymorphism выражает одну операцию для семейства типов. Subtype polymorphism опирается на отношение подтипов. Перегрузка выбирает среди нескольких реализаций по правилам конкретного языка. Семантическая заменяемость требует свойств сверх совпадения формы. [Malayeri и Aldrich, §1](https://www.cs.cmu.edu/~aldrich/papers/ecoop08.pdf) · [Cardelli и Wegner, §1.3, рис. 1](https://www.classes.cs.uchicago.edu/archive/2012/spring/22300-1/papers/Cardelli-Wegner.pdf) · [Liskov и Wing, §1](https://www.cs.cmu.edu/~wing/publications/LiskovWing94.pdf).

**Original Example.** Если DocumentId и OrganizationId представлены строками, легко перепутать аргументы. Отдельные доменные типы снижают риск подстановки. Generic Page сохраняет тип элементов при чтении страницы. Передача изменяемой коллекции через более широкий тип может позволить записать элемент, который исходный владелец читать не ожидает. Если один и тот же параметр используется для чтения и записи, проверьте обе стороны контракта. Пример описывает небезопасность ковариантного допуска записи, а конкретные правила присваивания и возможные проверки времени исполнения зависят от языка.

**Проверка.** Попробуйте передать идентификатор другой сущности в отрицательном тесте компиляции. Отдельно проверьте недоверенный вход. Для реализаций с одинаковой формой примените общий контрактный тест.
