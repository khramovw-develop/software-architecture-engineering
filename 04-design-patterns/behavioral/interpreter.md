---
id: patterns.behavioral.interpreter
title: Interpreter
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.structural.composite", "patterns.behavioral.visitor"]
last_verified: 2026-11-26
---
# Interpreter

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 243. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Представляет конструкции небольшой грамматики объектами, которые совместно вычисляют смысл выражения.

**Сверка главы GoF (Consequences).** Правила простой грамматики легко расширять отдельными классами. Сложная грамматика увеличивает число классов.

**Дополнительная сверка GoF.** При большой грамматике отдельные классы правил усложняют сопровождение. Авторы предлагают рассмотреть генератор синтаксического анализатора. [Оригинальная глава, Consequences, Complex grammars are hard to maintain](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** Структура фильтра из And, Or и HasTag интерпретируется относительно метаданных документа.

**Компромисс в примере Framework.** При росте грамматики классы, парсинг и сообщения об ошибках усложняются. Используйте подходящий парсер и ограничивайте стоимость выражений.

**Проверка.** Проверьте приоритет операций, ошибочный ввод и ограничение глубины дерева.
