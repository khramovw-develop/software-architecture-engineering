---
id: architecture.clean-dependencies
title: Clean Architecture Dependency Rule
category: architecture
architecture_levels: ["system", "module", "component"]
quality_attributes: ["maintainability", "testability"]
status: partially-verified
source_type: author-publication
references: ["martin-clean-architecture"]
related: ["design.solid.dip", "architecture.styles"]
last_verified: "2026-11-25"
---
# Правило зависимостей Clean Architecture

**Author Recommendation.** Robert C. Martin предлагает направлять зависимости исходного кода в сторону политики, от внешних деталей к внутренним правилам. Для обратного направления вызова вводятся абстракции на стороне политики. Внутренние слои не зависят от формы данных, принадлежащей внешнему механизму. [Martin, The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html).

**Учебный пример.** Use case обработки ревизии использует доменный ID и контракт персистенции. Адаптер переводит SQL-строку в доменные значения. Для простого CRUD сохранённых фильтров те же требования можно выразить малым числом операций и стабильной составной границей.

**Проверка.** Запустите предметные тесты без HTTP или базы. Проверьте направление импортов. Добавляйте адаптеры, когда они локализуют реальные изменения формы данных или технологического механизма.

**Вторичная сверка источника.** Направление вызова и направление зависимости исходного кода проверяются отдельно. В примере Martin выходной порт принадлежит сценарию, а Presenter реализует его. Через границу передаются данные в форме, подходящей внутреннему слою. [Martin, Crossing Boundaries и What Data Crosses the Boundaries?](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html).
