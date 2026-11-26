---
id: patterns.creational.singleton
title: Singleton
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.creational.abstract-factory"]
last_verified: 2026-11-26
---
# Singleton

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 127. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Управляет единственным экземпляром класса в оговорённой среде и предоставляет общую точку доступа.

**Сверка главы GoF (Collaborations, Consequences).** Операция доступа контролирует выдачу экземпляра. Область процесса и конкурентная инициализация требуют отдельной проверки в выбранной среде.

**Дополнительная сверка GoF.** Вариант с реестром связывает имя с экземпляром и позволяет выбрать зарегистрированную реализацию без перечня всех подклассов в операции доступа. [Оригинальная глава, Implementation, Subclassing the Singleton class](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** В одном процессе реестр плагинов использует одно состояние после старта.

**Компромисс в примере Framework.** Глобальный доступ скрывает зависимость. Один экземпляр процесса не означает единственность в кластере. Для управляемого времени жизни рассмотрите явную передачу.

**Проверка.** Проверьте одновременную инициализацию и очистку между сценариями. Задайте область уникальности.
