---
id: technology.postgresql-isolation-retry
title: PostgreSQL Transaction Isolation and Retry
category: technology-guide
architecture_levels: ["module", "component"]
quality_attributes: ["correctness", "reliability"]
status: partially-verified
source_type: official-documentation
references: ["postgresql-18-isolation"]
related: ["data.isolation", "data.transaction-boundaries"]
last_verified: "2026-11-26"
---
# Изоляция и повтор транзакций в PostgreSQL 18

Read Committed использует снимок для отдельного запроса. Repeatable Read даёт снимок одной транзакции и исключает phantom reads в PostgreSQL, но не все аномалии сериализации. Serializable выявляет несовместимые истории. При `40001` заново прочитайте данные, оцените условия и повторите целую транзакцию. [PostgreSQL 18, Transaction Isolation](https://www.postgresql.org/docs/18/transaction-iso.html) · [Serialization Failure Handling](https://www.postgresql.org/docs/18/mvcc-serialization-failure-handling.html).

Для записи версии в одной транзакции проверьте ожидаемую ревизию, сохраните версию, ключ операции и outbox. Внешние эффекты выполняйте после commit через доставку с отдельной обработкой повторов. Повтор известного ключа возвращает исходную семантику. Для проверки сериализации запустите отдельные соединения с синхронизированными чтениями, проверьте ошибку `40001` и инвариант после повтора.

Рекомендация относится к PostgreSQL 18. Стенд документов использует SQLite, а показанная ниже история исполнялась отдельно на PostgreSQL.

## Проверка двух конкурентных транзакций

**Experimental Evidence, 2026-11-26.** PostgreSQL 18.6, образ `postgres@sha256:979bccfde35445db618c65107d27d08c6c21339d8dc3ad4c830c6633947be0e4`. Контейнер запущен без сети, два независимых процесса `psql` подключены через локальный сокет внутри контейнера. Данные синтетические. Инвариант — хотя бы один из двух слотов остаётся включённым. Отключение и запись outbox выполняются атомарно.

1. Соединения A и B начали `SERIALIZABLE`, каждое прочитало два включённых слота.
2. A отключило слот `a`, записало его в outbox и завершило commit. B попыталось отключить другой слот по исходному снимку и получило `40001`.
3. Полный повтор B перечитал данные, увидел только один слот и завершился без изменений. Финальная сверка показала только слот `b` во включённом состоянии и только запись `a` в outbox.

Условная запись для одного слота выполнялась вместе с проверкой внутри транзакции:

```sql
WITH changed AS (
    UPDATE capacity SET enabled = false
    WHERE name = 'b' AND enabled
      AND (SELECT count(*) FROM capacity WHERE enabled) > 1
    RETURNING name
)
INSERT INTO outbox (slot) SELECT name FROM changed RETURNING slot;
```

Первый прогон выявил неверный столбец в `RETURNING` проверочного SQL. Успешный повтор после исправления начат на чистом контейнере. Этот опыт проверяет решение на изменившемся снимке и откат outbox в одной истории. Производственный алгоритм повторов, политика задержек и накладные расходы при конкуренции остаются отдельными проверками.

**Вторичная сверка.** SQLSTATE 40001 возможен как в Serializable, так и в Repeatable Read. Повтор охватывает логику выбора запросов и вычисления значений. Сохранённые решения из отменённой попытки могут опираться на прежний снимок. [PostgreSQL 18, §13.5](https://www.postgresql.org/docs/18/mvcc-serialization-failure-handling.html).
