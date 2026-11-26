# Глоссарий

Короткие подсказки для навигации. Ссылки ведут к карточкам и методикам с определениями, границами применимости и источниками.

| Термин | Вопрос, на который отвечает |
|---|---|
| ADR | [Почему принято архитектурное решение и когда его пересмотреть?](23-architecture-documentation/documentation-toolkit.md) |
| Aggregate | [Кто владеет инвариантами группы объектов?](07-domain-driven-design/aggregate.md) |
| Bounded Context | [Где применима конкретная модель и её язык?](07-domain-driven-design/bounded-context.md) |
| Commit | [Как завершается транзакция с фиксацией её изменений?](13-data-architecture/transaction-boundaries.md) |
| Fitness function | [Как объективно оценить архитектурное свойство, например проверить правило импортов?](32-architecture-verification/dependency-rules.md) |
| Idempotency | [Какой запрашиваемый эффект остаётся тем же при повторе операции?](12-integration-architecture/idempotent-receiver.md) |
| Outbox | [Как вместе с изменением сохранить задачу доставки?](13-data-architecture/transaction-boundaries.md) |
| p99 | [Какой порог соответствует 99-му процентилю по указанному методу расчёта?](16-performance-engineering/measurement-protocol.md) |
| Quality Attribute Scenario | [Кто воздействует на какую часть системы, в каких условиях и как измеряется реакция?](06-requirements-engineering/quality-attribute-scenario.md) |
| RPO / RTO | [Какую потерю данных, выраженную временем, и какой срок восстановления допускает сценарий?](18-reliability-engineering/recovery-verification.md) |
| SLI / SLO | [Что измеряется и какой уровень согласован на заданном окне?](18-reliability-engineering/service-level-objectives.md) |
| Snapshot Isolation | [Что даёт общий снимок и какие инварианты требуют отдельной защиты?](13-data-architecture/isolation.md) |
| Trust Boundary | [Где меняются предпосылки доверия и кто проверяет доступ?](30-templates/threat-model.md) |
