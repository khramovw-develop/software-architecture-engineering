---
id: patterns.behavioral.observer
title: Observer
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.behavioral.mediator", "patterns.behavioral.chain-of-responsibility"]
last_verified: 2026-11-26
---
# Observer

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 293. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Отделяет источник изменения от подписчиков, уведомляя зарегистрированных получателей.

**Сверка главы GoF (Consequences, Implementation).** Рассылка отделяет источник от наблюдателей. Неявные каскады обновлений усложняют анализ стоимости и согласованности.

**Дополнительная сверка GoF.** В push-варианте источник передаёт сведения об изменении. В pull-варианте наблюдатель получает сигнал и запрашивает нужные данные. [Оригинальная глава, Implementation, Push and pull models](https://studylib.net/doc/26338914/goffull).

**Пример Framework.** Модель редактора уведомляет открытые панели об изменении выделения.

**Компромисс в примере Framework.** Время, порядок и ошибки обработчиков требуют договорённости. Локальное уведомление само по себе не даёт устойчивой доставки.

**Проверка.** Проверьте подписку, отписку и исход исключения одного обработчика.
