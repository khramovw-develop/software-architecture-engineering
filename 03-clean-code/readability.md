---
id: code.readability
title: Readability and Local Change
category: engineering-practice
architecture_levels: ["component", "function"]
quality_attributes: ["maintainability", "testability"]
status: partially-verified
source_type: author-publication
references: ["fowler-refactoring"]
related: ["refactoring.behavior-preservation", "design.solid.srp"]
last_verified: "2026-11-25"
---
# Readability and Local Change

**Framework Synthesis.** Выбирайте имя по поведению, единицам и предметной роли. Например, `maxDocumentBytes` лучше выражает контракт, чем `limit`, когда рядом действуют ограничения размера и количества. Extract Function уместен, если имя объясняет цель блока и интерфейс передаёт компактный набор входов. Rename Variable помогает, если прежнее имя скрывает те же данные за общим словом. [Fowler, Extract Function](https://refactoring.com/catalog/extractFunction.html) · [Fowler, Rename Variable](https://refactoring.com/catalog/renameVariable.html).

**Контрпример.** Вынесение каждой строки в отдельный метод заставляет читать вызовы в разных файлах. Длинная, но линейная таблица переходов может быть проще для анализа, чем множество обработчиков с общим изменяемым состоянием.

**Проверка.** Дайте коллеге задачу изменить одно правило и попросите проследить вход, ошибки и запись. Проверьте список затронутых мест, контракт и тесты поведения. При переименовании внешнего поля оценивайте совместимость отдельно.

**Вторичная сверка.** В Extract Function Фаулер предлагает извлекать блок, когда имя функции раскрывает намерение блока. Число строк не является критерием само по себе. Проверка локальности изменения и пример maxDocumentBytes относятся к Framework. [Fowler, Refactoring, 2-е изд., Extract Function, Motivation](https://studylib.net/doc/27736234/refactoring-2nd-edition).
