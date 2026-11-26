---
id: design.grasp.polymorphism
title: Polymorphism
category: responsibility-assignment
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["larman-uml-patterns", "larman-grasp-summary"]
related: ["design.information-hiding"]
last_verified: 2026-11-25
---
# Polymorphism

**Определение и источник.** Правило назначения или оценки ответственности в GRASP Craig Larman. [Авторская таблица, строка Polymorphism](https://www.rose-hulman.edu/class/cs/csse374/Resources/larmanCovers.pdf).

**Механизм.** Когда правило зависит от типа, поместите поведение в соответствующие реализации общего контракта.

**Сверка примера Лармана.** В NextGen POS адаптеры разных налоговых калькуляторов реализуют общий контракт. Вызов выбирает поведение через конкретную реализацию, а клиент работает с единым интерфейсом. [Ларман, 2-е изд., гл. 22, Polymorphism, с. 326–328](https://didawiki.cli.di.unipi.it/lib/exe/fetch.php/magistraleinformatica/tdp/applying-uml-and-patternscpt22.pdf).

**Пример Framework.** Правила применения разных лицензий реализуют один интерфейс проверки публикации.

**Граница применимости и компромисс.** Если варианты закрыты и изменяются вместе, исчерпывающее ветвление может быть прозрачнее.

**Проверка.** Добавьте реализацию и прогоните общий набор контрактных тестов.
