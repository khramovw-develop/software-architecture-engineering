---
id: patterns.behavioral.command
title: Command
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.behavioral.memento", "patterns.behavioral.chain-of-responsibility"]
last_verified: 2026-11-26
---
# Command

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 233. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Представляет запрос объектом с данными и операцией выполнения, позволяя передать вызов другому участнику.

**Сверка главы GoF (Collaborations, Consequences).** Invoker вызывает команду, а Receiver выполняет действие. Поддержка отмены может потребовать сохранить состояние.

**Дополнительная сверка GoF.** Для одной отмены достаточно последней исполненной команды. Для нескольких уровней хранится история. Повторно используемую команду иногда копируют перед добавлением в историю. [Оригинальная глава, Implementation, Supporting undo and redo](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** RenameDocument сериализуется в задание с идентификатором операции и ожидаемой ревизией.

**Компромисс в примере Framework.** Повтор, отмена и версионирование команды требуют отдельных контрактов. Для локального однократного действия достаточно вызова.

**Проверка.** Проверьте повтор после потери подтверждения, конфликт версии и обработку неизвестной версии payload.
