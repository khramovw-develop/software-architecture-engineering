---
id: enterprise.persistence-patterns
title: Repository and Unit of Work
category: architecture
architecture_levels: ["system", "module"]
quality_attributes: ["maintainability", "reliability"]
status: partially-verified
source_type: primary-literature
references: ["fowler-persistence-patterns"]
related: ["ddd.aggregate"]
last_verified: "2026-11-26"
---
# Repository and Unit of Work

**Источник.** Repository предоставляет предметный доступ к коллекции объектов поверх маппинга. Unit of Work отслеживает изменения и координирует запись и обработку конкуренции. [Unit of Work](https://martinfowler.com/eaaCatalog/unitOfWork.html). [Edward Hieatt и Rob Mee, Repository](https://martinfowler.com/eaaCatalog/repository.html).

**Детали источников.** Repository принимает декларативную спецификацию запроса и выполняет её через слой маппинга. В Unit of Work Fowler различает длительность бизнес-операции и длительность транзакции базы. Это важно, если операция охватывает несколько запросов. Repository концентрирует построение запросов, когда прямой доступ через маппинг приводит к их повторению. Unit of Work определяет, какие записи нужны по завершении операции, и позволяет избежать отдельного обращения к БД для каждого изменения. [Repository, обсуждение](https://martinfowler.com/eaaCatalog/repository.html) · [Unit of Work, обсуждение](https://martinfowler.com/eaaCatalog/unitOfWork.html).

**Framework Synthesis.** Для агрегата бюджета репозиторий загружает состояние и ожидаемую версию. Сценарий завершает запись резерва и outbox одной транзакцией. В простом CRUD прямой запрос может обеспечить то же поведение с меньшим числом слоёв. Проверьте откат между записями, конфликт версии и повтор команды. Один объект Unit of Work сам по себе не задаёт изоляцию базы.
