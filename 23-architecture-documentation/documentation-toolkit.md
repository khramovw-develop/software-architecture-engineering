---
id: documentation.toolkit
title: C4, arc42 and ADR
category: architecture-documentation
architecture_levels: ["system", "module", "component"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: author-publication
references: ["c4-diagrams", "arc42-template", "nygard-adr"]
related: ["documentation.architecture-description", "architecture.styles"]
last_verified: "2026-11-25"
---
# C4, arc42 и ADR

| Приём | Когда использовать | Что проверить |
|---|---|---|
| C4 | Нужна карта структуры на уровне контекста, контейнеров, компонентов или кода | У каждого элемента есть роль. На связях указаны смысл и направление. Runtime и deployment используют те же имена |
| arc42 | Нужен комплект описания целей, ограничений, структур, выполнения, решений и рисков | Разделы выбраны по вопросам читателей. В сценариях есть измеримый критерий |
| ADR | Нужно сохранить контекст, принятое решение, последствия и его статус | Запись объясняет один архитектурно значимый выбор. При изменении сохраняется история и ссылка на замену |

**Framework Synthesis.** C4 описывает структуру на выбранных уровнях детализации и поддерживает отдельные диаграммы динамики и развёртывания. arc42 помогает проверить состав архитектурной документации. ADR сохраняет объяснение конкретного решения и его последствия. Можно ссылаться на одни и те же схемы из нескольких документов. [C4 Diagrams](https://c4model.com/diagrams) · [arc42 Overview](https://arc42.org/overview/) · [Nygard, Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions).

[Пример стенда](../31-examples/document-management-platform/runtime-verification.md) · [Шаблон ADR](../30-templates/architecture-decision-record.md).

**Вторичная сверка.** Рекомендация C4 разрешает выбирать полезные уровни детализации. В arc42 раздел 9 допускает ссылки на решения, описанные в другом месте. Nygard сохраняет заменённый ADR с отметкой superseded и ссылкой на замену. Эти рекомендации сверены отдельно. [arc42, §9](https://arc42.org/overview/) · [Nygard, Status](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions). [C4, Diagrams](https://c4model.com/diagrams).
