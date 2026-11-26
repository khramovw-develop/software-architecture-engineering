---
id: patterns.structural.facade
title: Facade
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.structural.adapter", "patterns.behavioral.mediator"]
last_verified: 2026-11-26
---
# Facade

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 185. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Предлагает один упрощённый вход к нескольким операциям подсистемы.

**Сверка главы GoF (Consequences).** Фасад уменьшает число взаимодействий клиента с компонентами подсистемы. Прямой доступ к компонентам возможен при необходимости.

**Дополнительная сверка GoF.** Ослабление связи между клиентом и подсистемой позволяет менять её компоненты без изменения тех клиентов, которые пользуются устойчивым фасадом. [Оригинальная глава, Consequences, Weak coupling](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** ExportFacade выполняет подготовку формата, проверку профиля и запуск экспортного задания.

**Компромисс в примере Framework.** Если фасад обслуживает все несвязанные сценарии, он рискует стать крупной точкой изменения.

**Проверка.** Проверьте типовой сценарий через один вход и сохранение понятных ошибок подсистемы.
