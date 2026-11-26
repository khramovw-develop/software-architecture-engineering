---
id: design.solid.dip
title: Dependency Inversion Principle
category: design-principle
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["martin-principles"]
related: ["design.information-hiding"]
last_verified: 2026-11-25
---
# Dependency Inversion Principle

**Определение и источник.** Инженерный принцип в изложении Robert C. Martin. [раздел The Dependency Inversion Principle](https://wnmurphy.com/assets/pdf/Robert_C._Martin_-_2000_-_Principles_and_Patterns.pdf).

**Рекомендация автора.** Martin указывает, что создание экземпляра неизбежно связывает создающий код с конкретным классом. Фабрика может локализовать эту связь. Автор допускает зависимость от конкретных устойчивых типов, оговаривая, что устойчивость сама по себе не обеспечивает подстановку. [Mitigating Forces и Object Creation, с. 14](https://wnmurphy.com/assets/pdf/Robert_C._Martin_-_2000_-_Principles_and_Patterns.pdf).

**Framework Synthesis.** Направьте зависимости реализации к контракту, выражающему потребность высокоуровневой политики. Адаптер реализует этот контракт, сборка приложения подключает реализацию.

**Авторский пример.** SaveVersion вызывает VersionStore, принадлежащий сценарию сохранения. Адаптер хранилища импортирует контракт и переводит ошибки инфраструктуры.

**Граница применимости и компромисс.** Для стабильной операции без политик дополнительный интерфейс может давать только косвенность. Внедрение зависимости помогает подключить адаптер и само по себе не меняет направление импортов.

**Проверка.** Проверьте, что ядро собирается без инфраструктурного пакета, и прогоните контрактный тест на адаптерах.
