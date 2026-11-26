---
id: reliability.service-level-objectives
title: Service-Level Indicators and Objectives
category: reliability
architecture_levels: ["system", "module"]
quality_attributes: ["reliability", "observability"]
status: partially-verified
source_type: author-publication
references: ["google-sre-slos"]
related: ["requirements.quality-attribute-scenario", "architecture.deployment-boundaries"]
last_verified: "2026-11-25"
---
# Service-Level Indicators and Objectives

**Engineering Practice.** Service-Level Indicator (SLI) — измеряемый показатель поведения сервиса. Service-Level Objective (SLO) задаёт целевой уровень на согласованном окне. Error budget — допустимое отклонение от цели, используемое для решений о работе над надёжностью. [Google SRE Workbook, глава 2](https://sre.google/workbook/implementing-slos/).

**Сверка способа измерения.** Google SRE разделяет спецификацию SLI и её реализацию. Например, журнал сервера пропускает запросы, которые не дошли до сервера. Синтетический клиент наблюдает сбои на пути запроса, но может пропустить проблемы отдельной группы пользователей. Для показателя свежести документируйте, какие события наблюдатель способен увидеть. [Google SRE Workbook, What to Measure](https://sre.google/workbook/implementing-slos/#what-to-measure).

**Учебный пример.** Для свежести поиска знаменатель — все подтверждённые подходящие ревизии за окно, у которых истёк срок наблюдения в 60 секунд. Числитель — ревизии, доступные авторизованному наблюдателю за это время. Определите заранее, как измерять версию, заменённую следующей до проверки. Учебная цель 99% за 28 дней при 10 000 подходящих ревизий оставляет бюджет 100 нарушений. Отсутствие телеметрии сохраняйте отдельным состоянием. При пустом знаменателе показатель за окно неопределён.

**Границы.** Цель свежести не ослабляет инвариант доступа. Тест с двумя хранилищами подтверждает логику отдельных переходов. Для SLO нужны измерения на рабочем потоке и отслеживание пропущенных ревизий. При запуске теневой проекции сравнивайте обе реализации на одном потоке, включая длинные хвосты задержки и ошибки при повторной доставке.
