---
id: integration.idempotent-receiver
title: Idempotent Receiver
category: architecture
architecture_levels: ["system", "module"]
quality_attributes: ["reliability", "maintainability"]
status: partially-verified
source_type: author-publication
references: ["eip-idempotent-receiver"]
related: ["ddd.aggregate"]
last_verified: "2026-11-25"
---
# Idempotent Receiver

**Источник.** Повтор той же доставки сохраняет оговорённый эффект. Hohpe и Woolf различают дедупликацию и идемпотентную семантику сообщения. [Problem and solution](https://www.enterpriseintegrationpatterns.com/patterns/messaging/IdempotentReceiver.html).

**Framework Synthesis и учебный пример.** Для обновления индекса используйте пару document ID и revision. Монотонная ревизия защищает и от старых доставок. Для команды со списанием или уведомлением отдельно сохраните ключ операции вместе с эффектом, если хранилище позволяет выполнить их атомарно.

**Проверка.** Проверьте дубль после сбоя между записью и подтверждением, старую ревизию после удаления и конкурентные повторы. Согласуйте срок хранения ключа и поведение при повторе за пределами срока.

**Вторичная сверка.** Дедупликация требует распознать уже полученное сообщение. Идемпотентная семантика, при которой повтор не меняет оговорённый эффект, работает на уровне операции. В учётном примере Framework ключ команды и её локальный эффект фиксируются вместе. [Hohpe и Woolf, Idempotent Receiver, Solution](https://www.enterpriseintegrationpatterns.com/patterns/messaging/IdempotentReceiver.html).
