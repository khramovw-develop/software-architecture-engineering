---
id: design.grasp.protected-variations
title: Protected Variations
category: responsibility-assignment
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["larman-uml-patterns", "larman-grasp-summary"]
related: ["design.information-hiding"]
last_verified: 2026-11-25
---
# Protected Variations

**Определение и источник.** Правило назначения или оценки ответственности в GRASP Craig Larman. [Авторская таблица, строка Protected Variations](https://www.rose-hulman.edu/class/cs/csse374/Resources/larmanCovers.pdf).

**Механизм.** Определите вероятные точки нестабильности и оградите их стабильным контрактом.

**Сверка примера Лармана.** Larman различает вариативность текущих требований и возможные будущие изменения. Цена заранее спроектированной защиты от гипотетического изменения может превышать цену последующей переработки. [Ларман, 2-е изд., гл. 22, Protected Variations, Speculative PV and Picking Your Battles](https://didawiki.cli.di.unipi.it/lib/exe/fetch.php/magistraleinformatica/tdp/applying-uml-and-patternscpt22.pdf).

**Пример Framework.** SearchAdapter скрывает смену движка, сохраняя семантику фильтров и пагинации.

**Граница применимости и компромисс.** Защита от гипотетической вариативности увеличивает объём кода. Протекающий контракт всё равно связывает потребителя с поставщиком.

**Проверка.** Переключите две реализации и проверьте фильтры, порядок и форму ошибок.
