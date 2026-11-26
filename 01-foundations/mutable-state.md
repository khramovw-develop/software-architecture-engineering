---
id: foundations.mutable-state
title: Mutable State and Aliasing
category: foundation
architecture_levels: ["component", "object"]
quality_attributes: ["maintainability"]
status: partially-verified
source_type: primary-literature
references: ["sicp-comparison"]
related: ["design.information-hiding", "foundations.functional-composition"]
last_verified: 2026-11-25
---
# Mutable State and Aliasing

**Определение и источник.** В [SICP §3.1.3, Sameness and change](https://sicp.sourceacademy.org/chapters/3.1.3.html) сравниваются два счёта с одинаковым балансом и две ссылки на общий счёт. Во втором случае изменение по одной ссылке видно по другой.

**Framework Synthesis.** Назначьте владельца изменяемого объекта и определите, кому доступны ссылки на него. При совместном владении опишите порядок публикации изменений.

**Авторский пример.** Редактор держит изменяемый рабочий документ. Сохранённая версия получает отдельный снимок, пригодный для повторной выдачи.

**Граница применимости и компромисс.** Полная копия занимает дополнительную память. Поверхностная копия сохраняет ссылки на вложенные объекты. Для независимого снимка защитите или скопируйте изменяемую часть графа, которую читает сохранённая версия.

**Проверка.** После сохранения измените вложенный узел и проверьте, что сохранённая версия сохранила прежнее значение.
