---
id: patterns.behavioral.iterator
title: Iterator
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.structural.composite", "patterns.behavioral.visitor"]
last_verified: 2026-11-26
---
# Iterator

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 257. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Отделяет состояние и порядок обхода от внутреннего представления коллекции.

**Сверка главы GoF (Consequences, Implementation).** Обходы можно менять, упрощая интерфейс коллекции. Изменение коллекции во время обхода требует политики устойчивости итератора.

**Дополнительная сверка GoF.** Внешний итератор продвигает клиент. При внутреннем обход контролирует сам итератор, а клиент передаёт выполняемую операцию. [Оригинальная глава, Implementation, Who controls the iteration?](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** Обходчик раскрывает блоки документа по глубине, а renderer получает только следующий блок.

**Компромисс в примере Framework.** Нужна явная политика при изменении коллекции. Для простого массива используйте встроенный обход.

**Проверка.** Проверьте пустой набор, независимость двух обходчиков и политику изменения во время обхода.
