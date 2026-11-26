---
id: enterprise.domain-logic-selection
title: Transaction Script and Domain Model
category: enterprise-pattern
architecture_levels: ["module", "component"]
quality_attributes: ["maintainability", "testability"]
status: partially-verified
source_type: author-publication
references: ["fowler-eaa-catalog"]
related: ["ddd.aggregate", "design.grasp.information-expert"]
last_verified: "2026-11-25"
---
# Transaction Script and Domain Model

**Definition.** Transaction Script группирует логику по операциям, Domain Model соединяет поведение и данные предметной области в объектной модели, Table Module группирует операции для набора записей. [Fowler, PoEAA Catalog, Domain Logic Patterns](https://martinfowler.com/eaaCatalog/).

**Детали источников.** Table Module держит операции над строками в одном экземпляре для таблицы или представления. Service Layer задаёт операции приложения для разных входов и координирует их выполнение. Слой операций совместим с разными способами организации доменной логики. [Table Module](https://martinfowler.com/eaaCatalog/tableModule.html) · [Service Layer](https://martinfowler.com/eaaCatalog/serviceLayer.html).

**Original Example.** Изменение личной настройки с одной проверкой удобно реализовать процедурой. Публикация версии со статусами, сроками хранения и несколькими входами выигрывает от явных доменных правил, если они иначе расходятся между обработчиками. Для пакетной нормализации однотипных записей общее правило над набором может быть проще объектной модели каждой записи.

**Проверка.** Выберите два добавления бизнес-правил и оцените число мест изменения, дублирование и развёртывание тестов. Моделируйте домен там, где модель помогает выразить значимые инварианты. Операции разных модулей могут использовать разные подходы.
