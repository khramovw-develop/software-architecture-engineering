---
id: distributed.cap
title: CAP and Partition Behavior
category: architecture
architecture_levels: ["system", "module"]
quality_attributes: ["reliability", "maintainability"]
status: partially-verified
source_type: author-publication
references: ["gilbert-lynch-cap-perspectives"]
related: ["integration.idempotent-receiver"]
last_verified: "2026-11-25"
---
# CAP and Partition Behavior

**Источник.** CAP описывает предел совместных гарантий согласованности и доступности при сетевом разделении в определённой модели. Атомарное представление чтения и записи и доступность запроса к неотказавшему узлу имеют формальный смысл. [Introduction and theorem framing](https://groups.csail.mit.edu/tds/papers/Gilbert/Brewer2.pdf).

**Framework Synthesis и учебный пример.** Во время разделения не выдавайте защищённый документ по устаревшей копии разрешений, если контракт требует учитывать уже зафиксированный отзыв. Некритичный счётчик результатов может показывать последнее известное значение, если это допускает пользовательский сценарий.

**Проверка.** Для каждой операции задайте наблюдаемую гарантию и реакцию при разделении. На контролируемой среде проверьте обе стороны, наблюдаемое время отказа и состояние после восстановления.

**Вторичная сверка.** В формальной модели доступность требует завершения запроса к неотказавшему узлу. Теорема не задаёт предельную задержку в миллисекундах. Атомарность в этой работе имеет смысл линейризуемости операций чтения и записи. [Gilbert и Lynch, §2.1–2.2 и теорема 1](https://groups.csail.mit.edu/tds/papers/Gilbert/Brewer2.pdf).
