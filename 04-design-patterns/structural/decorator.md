---
id: patterns.structural.decorator
title: Decorator
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.structural.proxy", "patterns.structural.composite"]
last_verified: 2026-11-26
---
# Decorator

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 175. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Обёртка того же контракта добавляет поведение до или после делегирования.

**Сверка главы GoF (Consequences).** Обязанности можно комбинировать динамически. Множество мелких похожих объектов усложняет понимание конструкции.

**Дополнительная сверка GoF.** Декоратор сохраняет интерфейс компонента, но обладает собственной объектной идентичностью. Проверка равенства по ссылке может различить обёртку и исходный объект. [Глава Decorator, Consequences](https://vik.wiki/images/4/45/Sznikak_jegyzet_E.Gamma_R.Helm_R.Johnson_J.Vlissides_DesignPatterns.pdf).

**Пример Framework.** ExportWriter оборачивается счётчиком байтов и журналированием результата.

**Компромисс в примере Framework.** Порядок влияет на результат. Если поведение нужно всем вызовам одинаково, проверьте более простой общий механизм.

**Проверка.** Запишите трассу вызовов при разном порядке обёрток и при ошибке базового объекта.
