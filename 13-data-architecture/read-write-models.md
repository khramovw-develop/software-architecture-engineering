---
id: data.read-write-models
title: CQRS and Event Sourcing
category: data-architecture
architecture_levels: ["system", "module"]
quality_attributes: ["maintainability", "correctness", "performance"]
status: partially-verified
source_type: author-publication
references: ["fowler-cqrs", "fowler-event-sourcing"]
related: ["data.transaction-boundaries", "ddd.aggregate"]
last_verified: "2026-11-25"
---
# CQRS и Event Sourcing

**Definition.** CQRS разделяет модели записи и чтения. Event Sourcing представляет изменения состояния последовательностью сохранённых событий, по которой можно восстановить состояние. Эти решения комбинируются, когда это требуется. Для CQRS возможна одна база. При Event Sourcing история событий сохраняется как основа восстановления. [Fowler, CQRS](https://martinfowler.com/bliki/CQRS.html) · [Fowler, Event Sourcing, авторский черновик](https://martinfowler.com/eaaDev/EventSourcing.html).

**Учебный пример.** Операция сохранения версии защищает инвариант записи, а поиск читает индекс с другим представлением. Источником остаётся таблица версий. Outbox очищается после подтверждения, поэтому он не годится в качестве журнала для восстановления всей истории. При требовании восстановить произвольное историческое состояние рассмотрите длительное хранение бизнес-событий, их семантические версии и поведение при повторном воспроизведении.

**Проверка.** Для асинхронного разделения измерьте свежесть и проверьте перестроение проекции. Для событийного источника воспроизведите историю на чистой базе и сравните полученное состояние с контрольной выборкой. Во время воспроизведения внешние побочные эффекты управляются отдельно.

**Вторичная сверка.** Фаулер допускает общую БД для обеих моделей CQRS. Отдельное масштабирование возникает при соответствующем размещении и профиле нагрузки. Для Event Sourcing воспроизведение истории следует отличать от обработки нового события: внешний шлюз должен подавлять повторные уведомления при восстановлении. Последнее относится к разделу External Updates статьи Event Sourcing, указанной выше. [Fowler, CQRS, variations и When to use it](https://martinfowler.com/bliki/CQRS.html).
