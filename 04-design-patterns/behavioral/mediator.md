---
id: patterns.behavioral.mediator
title: Mediator
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.behavioral.observer", "patterns.structural.facade"]
last_verified: 2026-11-26
---
# Mediator

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 273. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Сосредоточивает координацию участников в посреднике, к которому они обращаются вместо прямых связей друг с другом.

**Сверка главы GoF (Consequences).** Посредник уменьшает прямые связи и переносит сложность координации в один объект.

**Дополнительная сверка GoF.** Упрощение связей между участниками переносит правила взаимодействия в посредника, который может стать сложным для сопровождения. [Оригинальная глава, Consequences, It centralizes control](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** В редакторе посредник согласует выделение, панель свойств и статус автосохранения.

**Компромисс в примере Framework.** Посредник концентрирует сложность. Ограничьте его одним взаимодействием или экраном.

**Проверка.** Проверьте изменение выделения, уберите один компонент и убедитесь, что остальные реагируют по контракту.
