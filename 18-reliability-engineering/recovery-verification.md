---
id: reliability.recovery-verification
title: Recovery and Restore Verification
category: reliability
architecture_levels: ["system", "module"]
quality_attributes: ["reliability", "recoverability"]
status: partially-verified
source_type: author-publication
references: ["sqlite-backup", "google-sre-pipelines"]
related: ["data.transaction-boundaries", "reliability.service-level-objectives"]
last_verified: "2026-11-25"
---
# Проверка восстановления

**Определения.** Recovery Time Objective (RTO) задаёт допустимую длительность восстановления. Recovery Point Objective (RPO) указывает момент до сбоя, на который должны быть восстановлены данные. Разность между моментом сбоя и этой точкой выражает допустимую потерю во времени. [NIST SP 800-34 Rev. 1, §3.2.1 и глоссарий](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-34r1.pdf).

**Framework Synthesis.** Для проекции отдельная проверка нужна даже при восстановленном источнике истины. [SQLite Online Backup](https://www.sqlite.org/backup.html) · [Google SRE, Data Processing Pipelines](https://sre.google/workbook/data-processing/).

1. Задайте начальное состояние и отказ. Различайте задержку обработчика, потерю проекции и потерю источника. Для каждого определите границу отсчёта и критерий завершения.
2. Восстановите копию в отдельное хранилище. Сверьте предметные инварианты и контрольные записи. Проверьте очередь, повтор доставки и доступ к данным, необходимым для восстановления. Сверьте контрольную точку с последней подтверждённой записью. Повторите на репрезентативном объёме.
3. Измерьте время возвращения полного пути, включая проверку целостности. Логируйте восстановленную ревизию, остаточную очередь, потерю подтверждённых записей и время достижения целевой свежести.

**Учебный расчёт.** При притоке 20 записей/с и остановке на 600 с накопится 12 000 записей. Для ликвидации очереди за 300 с нужен чистый отток 40 записей/с, то есть минимум 60 успешных обработок/с при продолжающемся потоке. Любые повторы и простои уменьшают резерв. Расчёт проверяет выполнимость по модели. Фактическую скорость измеряйте отдельно.
