---
id: design.solid.ocp
title: Open–Closed Principle
category: design-principle
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["martin-principles"]
related: ["design.information-hiding"]
last_verified: 2026-11-25
---
# Open–Closed Principle

**Определение и источник.** Инженерный принцип в изложении Robert C. Martin. [раздел The Open Closed Principle](https://wnmurphy.com/assets/pdf/Robert_C._Martin_-_2000_-_Principles_and_Patterns.pdf).

**Рекомендация автора.** Закрытие относится к выбранному классу изменений. В примерах Martin новая реализация расширяет поведение, пока контракт потребителя остаётся устойчивым. Изменение самого контракта требует отдельного решения. [The Open Closed Principle, с. 4–7](https://wnmurphy.com/assets/pdf/Robert_C._Martin_-_2000_-_Principles_and_Patterns.pdf).

**Framework Synthesis.** Выберите ожидаемое направление вариативности. Дайте добавлять варианты через стабильный контракт, сохраняя рабочий код потребителя.

**Авторский пример.** Экспорт в новый формат добавляется реализацией ExportFormat и регистрацией на границе приложения.

**Граница применимости и компромисс.** Регистрация и согласование контракта остаются работой. При двух фиксированных форматах явное ветвление может быть дешевле.

**Проверка.** Добавьте фиктивный формат и проверьте, где пришлось изменить код и какие контракты изменились.
