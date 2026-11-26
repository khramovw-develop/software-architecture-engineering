---
id: patterns.behavioral.template-method
title: Template Method
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.creational.factory-method", "patterns.behavioral.strategy"]
last_verified: 2026-11-26
---
# Template Method

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 325. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Закрепляет порядок алгоритма в базовой операции, отдавая отдельные шаги подклассам.

**Сверка главы GoF (Consequences).** Базовая операция вызывает подклассовые шаги и определяет порядок, передавая подклассу отдельные решения.

**Дополнительная сверка GoF.** Подкласс обязан реализовать абстрактный шаг. Hook позволяет переопределить шаг с поведением по умолчанию, если это требуется варианту. [Оригинальная глава, Consequences, Hooks](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** Шаблон импорта всегда читает, нормализует и проверяет данные, а подклассы реализуют чтение формата.

**Компромисс в примере Framework.** Переопределяемые шаги усиливают связанность через наследование. Композиция удобна при независимой перестановке шагов.

**Проверка.** Запишите последовательность вызовов и проверьте, что исключение чтения запрещает дальнейшую запись.
