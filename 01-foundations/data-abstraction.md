---
id: foundations.data-abstraction
title: Data Abstraction
category: foundation
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["sicp-comparison"]
related: ["design.information-hiding", "foundations.functional-composition"]
last_verified: 2026-11-25
---
# Data Abstraction

**Определение и источник.** [SICP §2.1.2](https://sicp.sourceacademy.org/chapters/2.1.2.html) показывает, как операции над рациональными числами опираются на конструктор и селекторы. Перенос нормализации между ними сохраняет поведение арифметики, пока операции соблюдают общий контракт.

**Механизм.** Определите операции создания и наблюдения над данными. Потребитель работает с их семантикой, что позволяет менять представление.

**Авторский пример.** PageToken создаётся только из валидного курсора. Клиент хранит и передаёт его целиком, даже при смене структуры кодирования.

**Граница применимости и компромисс.** Если потребитель анализирует внутренний формат, он становится частью публичного контракта. Совместимость ранее выданных токенов требует отдельного решения.

**Проверка.** Прогоните одни и те же контрактные случаи для двух представлений и старых токенов.
