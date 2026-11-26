---
id: design.solid.srp
title: Single Responsibility Principle
category: design-principle
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["martin-srp"]
related: ["design.information-hiding"]
last_verified: 2026-11-25
---
# Single Responsibility Principle

**Определение и источник.** Инженерный принцип в изложении Robert C. Martin. [эссе Martin, 2014](https://blog.cleancoder.com/uncle-bob/2014/05/08/SingleReponsibilityPrinciple.html).

**Рекомендация автора.** В примере Martin расчёт оплаты, отчёт о рабочих часах и сохранение записи сотрудника обслуживают разные группы. Общая сущность Employee сама по себе не означает общую причину изменения её операций. [The Single Responsibility Principle, пример Employee](https://blog.cleancoder.com/uncle-bob/2014/05/08/SingleReponsibilityPrinciple.html).

**Framework Synthesis.** Группируйте поведение по общей причине изменения и заинтересованной стороне.

**Авторский пример.** Правила хранения и отображения правок развиваются по запросам разных команд. Поместите их в разные модули с общим предметным контрактом.

**Граница применимости и компромисс.** При одном сценарии и одной причине изменения мелкая нарезка увеличивает число переходов.

**Проверка.** Сопоставьте последние изменения требований с файлами, которые пришлось менять.
