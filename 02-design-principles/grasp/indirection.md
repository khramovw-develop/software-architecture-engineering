---
id: design.grasp.indirection
title: Indirection
category: responsibility-assignment
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["larman-uml-patterns", "larman-grasp-summary"]
related: ["design.information-hiding"]
last_verified: 2026-11-25
---
# Indirection

**Определение и источник.** Правило назначения или оценки ответственности в GRASP Craig Larman. [Авторская таблица, строка Indirection](https://www.rose-hulman.edu/class/cs/csse374/Resources/larmanCovers.pdf).

**Механизм.** Разместите преобразование или маршрутизацию у посредника, чтобы компоненты зависели от его контракта.

**Сверка примера Лармана.** Адаптер калькулятора посредничает между приложением и внешним API. PersistentStorage из примера Pure Fabrication одновременно служит посредником между Sale и БД. [Ларман, 2-е изд., гл. 22, Indirection, с. 332–333](https://didawiki.cli.di.unipi.it/lib/exe/fetch.php/magistraleinformatica/tdp/applying-uml-and-patternscpt22.pdf).

**Пример Framework.** Dispatcher направляет изменение версии нужному обработчику по типу события.

**Граница применимости и компромисс.** Посредник усложняет диагностику и может стать точкой отказа.

**Проверка.** Проверьте маршрутизацию известного типа, отказ отсутствующего обработчика и наблюдаемость.
