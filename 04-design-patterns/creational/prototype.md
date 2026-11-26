---
id: patterns.creational.prototype
title: Prototype
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.creational.abstract-factory", "patterns.behavioral.memento"]
last_verified: 2026-11-26
---
# Prototype

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 117. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Новый объект получается копированием настроенного образца.

**Сверка главы GoF (Implementation).** Клонирование требует решения о глубокой или поверхностной копии и разделяемых ссылках.

**Дополнительная сверка GoF.** Копию можно переинициализировать через операции прототипа, если её состояние после клонирования требует изменений. [Оригинальная глава, Implementation, Initializing clones](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** Шаблон документа содержит набор стилей. Создание документа копирует стили, а идентификаторы назначает заново.

**Компромисс в примере Framework.** Копия должна явно определять владение вложенными данными и допустимость разделяемых ссылок.

**Проверка.** Измените вложенный стиль копии и проверьте исходник. Проверьте уникальность идентификаторов.
