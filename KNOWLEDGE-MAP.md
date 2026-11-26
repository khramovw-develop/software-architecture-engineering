# Карта знаний

1. **Система.** [Требования к качеству](06-requirements-engineering/quality-attribute-scenario.md) → [модель качества](15-quality-attributes/product-quality-model.md) → [ADD](22-architecture-evaluation/attribute-driven-design.md) → [описание архитектуры](23-architecture-documentation/architecture-description.md).
2. **Модуль и компонент.** [Information hiding](09-modular-architecture/information-hiding.md) → [Module and Component Design](29-methodologies/module-and-component-design.md).
3. **Ревью и проверка.** [ATAM](22-architecture-evaluation/atam.md) → [сценарное ревью](30-templates/architecture-review.md) → [пример с командами запуска](31-examples/document-management-platform/README.md).
4. **Обновление.** [Классификация](00-research/evidence-classification.md) → [реестр](SOURCE-REGISTRY.md) → [матрица](COVERAGE-MATRIX.md).

Покрытие, открытые задачи и глубина исследования указаны в [матрице](COVERAGE-MATRIX.md). Для карточек точный объём подтверждения указан в [реестре сверки](00-research/card-source-audit.md#как-читать-статус-карточки).

Для выбора между QAW, ADD, ATAM, SAAM и CBAM используйте [сравнение методов SEI](22-architecture-evaluation/method-selection.md). Применимость стандартов и доступ к текстам указаны в [сверке редакций](00-research/standards-baseline.md).

**Фундамент и проектирование.** [Functional Composition](01-foundations/functional-composition.md) · [Behavioral Subtyping](02-design-principles/behavioral-subtyping.md) · [Design by Contract](02-design-principles/design-by-contract.md) · [Refactoring](05-refactoring/behavior-preservation.md) · [Карта каталога GoF](04-design-patterns/catalog-coverage.md).

**SOLID.** [SRP](02-design-principles/solid/srp.md) · [OCP](02-design-principles/solid/ocp.md) · [LSP / Behavioral Subtyping](02-design-principles/behavioral-subtyping.md) · [ISP](02-design-principles/solid/isp.md) · [DIP](02-design-principles/solid/dip.md).

**GRASP.** [Девять правил назначения ответственности](02-design-principles/grasp/README.md).

**Основы CS.** [Orders of Growth](01-foundations/orders-of-growth.md) · [Data Abstraction](01-foundations/data-abstraction.md) · [Mutable State](01-foundations/mutable-state.md).

[Системы типов](01-foundations/type-systems/type-safety.md).

[Структуры данных](01-foundations/data-structures/sequence-structures.md).

[Выбор парадигмы](01-foundations/programming-paradigms/paradigm-selection.md).

[Читаемость и локальные изменения](03-clean-code/readability.md) · [Bounded Context](07-domain-driven-design/bounded-context.md) · [Aggregate](07-domain-driven-design/aggregate.md) · [Выбор организации доменной логики](11-enterprise-patterns/domain-logic-selection.md).

**Интеграция и развёртывание.**

- [Idempotent Receiver](12-integration-architecture/idempotent-receiver.md)
- [CAP and Partition Behavior](14-distributed-systems/cap.md)
- [Modular Monolith and Service Boundaries](08-system-architecture/deployment-boundaries.md)

[Границы транзакций](13-data-architecture/transaction-boundaries.md) · [Изоляция](13-data-architecture/isolation.md) · [Сравнение архитектурных стилей](08-system-architecture/architectural-styles.md).

[Эволюция индексатора](31-examples/document-management-platform/evolution.md) · [Измерение надёжности через SLI и SLO](18-reliability-engineering/service-level-objectives.md).

**Quality Engineering.** [Методика измерений](16-performance-engineering/measurement-protocol.md) · [Восстановление](18-reliability-engineering/recovery-verification.md) · [Авторизация поисковой выдачи](19-security-architecture/search-authorization.md) · [Свидетельства QA-01–03](31-examples/document-management-platform/quality-verification.md).

[Архитектурное ревью](29-methodologies/architecture-review.md) · [Поддержка решений](29-methodologies/decision-support.md) · [Сверка Definition of Done](00-research/definition-of-done.md).

**Agent Skills.** [System Architect](.agents/skills/system-architect/SKILL.md) · [Module Architect](.agents/skills/module-architect/SKILL.md) · [Component Architect](.agents/skills/component-architect/SKILL.md) · [Software Design](.agents/skills/software-design-expert/SKILL.md) · [Domain Modeling](.agents/skills/domain-modeling-expert/SKILL.md) · [Architecture Review](.agents/skills/architecture-reviewer/SKILL.md) · [Performance](.agents/skills/performance-engineer/SKILL.md) · [Security](.agents/skills/security-architect/SKILL.md) · [Reliability](.agents/skills/reliability-engineer/SKILL.md) · [Refactoring](.agents/skills/refactoring-expert/SKILL.md) · [Quality](.agents/skills/quality-engineer/SKILL.md).

[Исполняемые правила зависимостей](32-architecture-verification/dependency-rules.md).

[Стратегия тестирования](20-testing-and-verification/test-strategy.md) · [Наблюдение за конвейером](26-observability-and-operations/pipeline-signals.md).

[Каталог инженерных метрик](21-software-metrics/metric-catalog.md) · [Затраты и ценность](27-engineering-economics/architecture-cost.md).

[Каталог архитектурных развилок](29-methodologies/decision-catalog.md).

[Пример Simple CRUD](31-examples/simple-crud/README.md).

[C4, arc42 и ADR](23-architecture-documentation/documentation-toolkit.md).

[Модульная запись на занятия](31-examples/modular-monolith/README.md) · [Доменная модель бюджета](31-examples/complex-domain/README.md).

[Интеграция с провайдером](31-examples/integration-heavy/README.md) · [Распределённая выдача заказа](31-examples/distributed-system/README.md) · [Saga](14-distributed-systems/saga.md).

[Ёмкость и очереди](17-scalability/capacity-and-queues.md).

[События TypeScript](28-technology-guides/typescript/exhaustive-events.md) · [Изоляция PostgreSQL 18](28-technology-guides/postgresql/isolation-retry.md).

[Angular](28-technology-guides/angular/feature-boundaries.md) · [NestJS](28-technology-guides/nestjs/module-boundaries.md) · [Node.js](28-technology-guides/nodejs/streaming.md) · [Full-stack поток документа](28-technology-guides/full-stack/document-flow.md).

[Методика рефакторинга](29-methodologies/refactoring.md) · [Методика ревью кода](29-methodologies/code-review.md).

[Трассировка требований](06-requirements-engineering/requirements-traceability.md).

[Прикладное покрытие SWEBOK](00-research/swebok-practice-coverage.md) · [Сквозная приёмка примеров](31-examples/acceptance/README.md) · [Проверка активации Skills](00-research/skill-activation.md).

[Перевод между контекстами](07-domain-driven-design/context-translation.md) · [Сверка свидетельств](00-research/evidence-audit.md).

**Дополнительные архитектурные паттерны.**

- [Ports and Adapters](08-system-architecture/ports-and-adapters.md)
- [Repository and Unit of Work](11-enterprise-patterns/persistence-patterns.md)
- [Correlation and Dead Letter Handling](12-integration-architecture/message-correlation.md)
- [Replicated Log and Raft](14-distributed-systems/replicated-log.md)

[Корпоративный каталог §13](11-enterprise-patterns/fowler-catalog.md) и [выбор паттернов §15](08-system-architecture/architectural-styles.md#выбор-паттернов-чтения-доступа-и-миграции).
