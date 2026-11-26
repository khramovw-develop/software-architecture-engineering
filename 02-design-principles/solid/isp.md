---
id: design.solid.isp
title: Interface Segregation Principle
category: design-principle
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["martin-principles"]
related: ["design.information-hiding"]
last_verified: 2026-11-25
---
# Interface Segregation Principle

**Определение и источник.** Инженерный принцип в изложении Robert C. Martin. [раздел The Interface Segregation Principle](https://wnmurphy.com/assets/pdf/Robert_C._Martin_-_2000_-_Principles_and_Patterns.pdf).

**Рекомендация автора.** Martin группирует интерфейсы по типам клиентов. Одна операция может входить в несколько интерфейсов, если эти клиенты её используют. Добавление нового интерфейса позволяет сохранить прежний контракт, пока реализация продолжает выполнять его обязательства. [What does Client Specific Mean? и Changing Interfaces, с. 15–16](https://wnmurphy.com/assets/pdf/Robert_C._Martin_-_2000_-_Principles_and_Patterns.pdf).

**Framework Synthesis.** Определяйте контракты по потребностям клиентов, чтобы они зависели от используемых операций.

**Авторский пример.** Публичная выдача зависит от чтения метаданных. Операции переиндексации нужны административной роли и оформлены отдельным контрактом.

**Граница применимости и компромисс.** Чрезмерное дробление усложняет согласованные операции. Разделение интерфейсов само по себе не обеспечивает авторизацию.

**Проверка.** Скомпилируйте заглушку чтения без административных методов. Измените формат операции переиндексации и проверьте контракты клиентов чтения.
