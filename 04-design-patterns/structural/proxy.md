---
id: patterns.structural.proxy
title: Proxy
category: design-pattern
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["gof-design-patterns", "gof-catalog-excerpt", "gof-pattern-chapters"]
related: ["patterns.structural.decorator", "patterns.structural.adapter"]
last_verified: 2026-11-26
---
# Proxy

**Определение и источник.** Паттерн GoF. Намерение сверено с §1.4, классификация с §1.5. Развёрнутая глава начинается на с. 207. [GoF, введение](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf).

**Механизм.** Замещает объект тем же интерфейсом и контролирует доступ или время обращения к нему.

**Сверка главы GoF (Applicability, Implementation).** Virtual Proxy может отложить создание дорогого объекта. Контракты задержки и отказов в сетевом варианте уточняются в примере Framework.

**Дополнительная сверка GoF.** Protection Proxy проверяет доступ к исходному объекту. Smart Reference добавляет сопутствующие действия при обращении. Оба варианта имеют другую цель, чем отложенное создание объекта у Virtual Proxy. [Глава Proxy, Applicability](https://vik.wiki/images/4/45/Sznikak_jegyzet_E.Gamma_R.Helm_R.Johnson_J.Vlissides_DesignPatterns.pdf).

**Пример Framework.** LazyDocument загрузит содержимое только при первом чтении, а метаданные доступны сразу.

**Компромисс в примере Framework.** Ленивость переносит задержку и отказ на конкретный вызов. Сетевое замещение требует явной семантики таймаутов.

**Проверка.** Подтвердите отсутствие чтения на создании объекта и ожидаемый исход двух параллельных чтений.
