---
id: refactoring.behavior-preservation
title: Behavior-Preserving Refactoring
category: refactoring
architecture_levels: ["module", "component", "function"]
quality_attributes: ["maintainability", "correctness"]
status: partially-verified
source_type: author-publication
references: ["fowler-refactoring"]
related: ["design.by-contract", "design.behavioral-subtyping"]
last_verified: "2026-11-25"
---
# Behavior-Preserving Refactoring

**Definition.** Fowler называет refactoring изменением внутренней структуры, удешевляющим понимание и модификацию при сохранении наблюдаемого поведения. [Fowler, Definition of Refactoring](https://martinfowler.com/bliki/DefinitionOfRefactoring.html). Фаулер различает отдельное преобразование и серию таких преобразований. Критерий сохранения наблюдаемого поведения применяется к обоим.

**Framework Synthesis.** Перед изменением очертите наблюдаемое поведение: результат, ошибки, изменения состояния, внешние вызовы и гарантии порядка. Добавьте тест для обнаруженного пробела, выполните небольшое преобразование, повторите проверки. Для известного дефекта зафиксируйте ожидаемое изменение отдельной задачей или шагом. При изменении критического пути включите проверку бюджета задержки.

**Original Example.** Если обработку сравнения ревизий вынести из обработчика сообщения в чистую функцию, сохраняются правила обработки нового, повторного и устаревшего задания. Для проверки эквивалентности одной функции недостаточно, если перенос меняет порядок сохранения и подтверждения сообщения. Прогоните восстановление после прерывания между этими действиями.
