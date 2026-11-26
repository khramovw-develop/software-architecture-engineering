---
id: design.grasp.pure-fabrication
title: Pure Fabrication
category: responsibility-assignment
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["larman-uml-patterns", "larman-grasp-summary"]
related: ["design.information-hiding"]
last_verified: 2026-11-25
---
# Pure Fabrication

**Определение и источник.** Правило назначения или оценки ответственности в GRASP Craig Larman. [Авторская таблица, строка Pure Fabrication](https://www.rose-hulman.edu/class/cs/csse374/Resources/larmanCovers.pdf).

**Механизм.** Выделите техническую роль, когда передача ответственности доменному объекту ухудшит связность его обязанностей или добавит лишнюю зависимость.

**Сверка примера Лармана.** Larman выносит сохранение Sale в специально введённый PersistentStorage. Так операции хранения получают сфокусированную роль и не добавляют зависимость Sale от интерфейса базы. [Ларман, 2-е изд., гл. 22, Pure Fabrication, с. 329–331](https://didawiki.cli.di.unipi.it/lib/exe/fetch.php/magistraleinformatica/tdp/applying-uml-and-patternscpt22.pdf).

**Пример Framework.** Компонент VersionArchive сохраняет архив и изолирует доменную модель от протокола хранилища.

**Граница применимости и компромисс.** Бессодержательный сервис-посредник добавляет вызов без изоляции или политики.

**Проверка.** Замените архивный адаптер и проверьте, что доменные классы остались прежними.
