---
id: patterns.structural.composite
title: Composite
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.behavioral.iterator", "patterns.behavioral.visitor", "patterns.structural.decorator"]
last_verified: 2026-11-26
---
# Composite

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 163. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Выражает лист и группу через общий контракт рекурсивной операции над структурой «часть–целое».

**Сверка главы GoF (Consequences).** Единый контракт упрощает клиента и расширение набора компонентов. Ограничения на допустимых детей могут требовать проверки во время исполнения.

**Дополнительная сверка GoF.** Управление детьми в общем интерфейсе позволяет обращаться к листьям и композициям одинаково. Если операции добавления объявлены только у композиции, статическая проверка типов может отклонить вызов на листе. [Глава Composite, Implementation, Declaring the child management operations](https://vik.wiki/images/4/45/Sznikak_jegyzet_E.Gamma_R.Helm_R.Johnson_J.Vlissides_DesignPatterns.pdf).

**Пример Framework.** Блок документа и группа блоков поддерживают вычисление объёма текста, группа суммирует результаты детей.

**Компромисс в примере Framework.** Операции только для групп удобнее выделить отдельно. Циклы и глубина требуют ограничений, если вход им подвержен.

**Проверка.** Проверьте пустую группу, вложенность и запрет цикла, если дерево изменяемое.
