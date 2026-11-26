---
id: patterns.structural.flyweight
title: Flyweight
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.creational.prototype", "patterns.structural.composite"]
last_verified: 2026-11-26
---
# Flyweight

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 195. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Разделяет объекты на общее перекладываемое в пул состояние и контекст, передаваемый извне.

**Сверка главы GoF (Collaborations, Consequences).** Фабрика обеспечивает совместное использование. Вынос внешнего состояния экономит память ценой получения или вычисления этого состояния.

**Дополнительная сверка GoF.** Разделение внутреннего и внешнего состояния даёт экономию при повторном использовании внутреннего состояния. Поиск, вычисление и передача внешнего состояния могут увеличить время обработки. [Глава Flyweight, Consequences](https://vik.wiki/images/4/45/Sznikak_jegyzet_E.Gamma_R.Helm_R.Johnson_J.Vlissides_DesignPatterns.pdf).

**Пример Framework.** Миллион фрагментов текста ссылается на ограниченное множество неизменяемых наборов стиля, сохраняя свои координаты.

**Компромисс в примере Framework.** Пул требует ключей и управления памятью. Мутация разделяемого состояния меняет сразу несколько потребителей.

**Проверка.** Сравните пиковую память и число уникальных стилей на одном наборе, проверьте независимость координат.
