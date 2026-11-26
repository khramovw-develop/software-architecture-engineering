---
id: distributed.saga
title: Saga and Compensation
category: distributed-pattern
architecture_levels: ["system", "module"]
quality_attributes: ["reliability", "correctness"]
status: partially-verified
source_type: research-paper
references: ["garcia-molina-sagas", "richardson-outbox"]
related: ["data.transaction-boundaries", "integration.idempotent-receiver"]
last_verified: "2026-11-25"
---
# Saga и компенсации

**Definition.** Garcia-Molina и Salem разлагают длительную транзакцию в последовательность транзакций, допускающих чередование с другими операциями. При незавершении последовательности применяются компенсирующие транзакции. В распределённой адаптации каждый участник владеет своим состоянием, поэтому состояние процесса, повтор сообщений и порядок компенсаций нужно задать отдельно. [Sagas, опубликованный текст, с. 249–250](https://sigmodrecord.org/publications/sigmodRecord/8712/pdfs/38714.38742.pdf) · [Transactional Outbox, Richardson](https://microservices.io/patterns/data/transactional-outbox).

**Компромисс.** Компенсация имеет бизнес-смысл. Она не стирает историю и не отменяет уже наблюдавшийся внешний эффект. Если участники должны одновременно наблюдать строгий инвариант, сначала проверьте, можно ли оставить его в одной транзакционной границе. Для необратимого шага определите входные условия, ответственность и разрешение неопределённого исхода.

**Проверка.** Проверяйте отказ после каждого подтверждения, повтор каждого действия, недоступность участника при компенсации и возобновление процесса из сохранённого состояния. [Учебный пример](../31-examples/distributed-system/README.md).

**Вторичная сверка.** В схеме Transactional Outbox relay может завершиться после публикации, но до сохранения отметки об отправке. При перезапуске получается повтор. Гарантия локального коммита относится к сохранению обязательства публикации, а потребитель обрабатывает повтор отдельно. [Richardson, Transactional Outbox, Solution и Resulting Context](https://microservices.io/patterns/data/transactional-outbox.html).
