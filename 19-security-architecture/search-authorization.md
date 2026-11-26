---
id: security.search-authorization
title: Authorization of Derived Search Results
category: security
architecture_levels: ["system", "module"]
quality_attributes: ["security", "reliability"]
status: partially-verified
source_type: author-publication
references: ["owasp-authorization"]
related: ["distributed.cap", "requirements.quality-attribute-scenario"]
last_verified: "2026-11-25"
---
# Авторизация результатов поиска

**Engineering Practice.** OWASP рекомендует минимальные полномочия, запрет по умолчанию, проверку каждого запроса и контролируемую реакцию при сбое авторизации. [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html).

**Сверка рекомендаций.** OWASP предлагает включать статические ресурсы в политику доступа и по возможности применять к ним те же механизмы, что и к другим ресурсам. Отказы проверок и исключения следует обрабатывать явно, а обработку отказа можно сосредоточить в одном месте. Правило об ошибке без частичной выдачи при недоступности хранилища прав относится к контракту учебного поиска. [Статические ресурсы](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#enforce-authorization-checks-on-static-resources) · [Обработка отказов](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#exit-safely-when-authorization-checks-fail).

**Framework Synthesis.** Поисковый индекс возвращает кандидатов, а актуальная политика определяет выдачу. Перед ответом проверяйте право чтения конкретного документа. То же правило распространяется на сниппеты, заголовки, подсказки, счётчики и кэш. При недоступности хранилища прав возвращайте согласованную ошибку без частичной выдачи. Фильтрация по организации сокращает набор кандидатов, а проверка прав на объект учитывает исключения внутри организации.

**Проверка.** Проверьте разрешённую выдачу, результат после фиксации отзыва, изоляцию организаций и ошибку политики. Согласуйте границу для запросов, начатых до отзыва. Включите в модель доверия поисковый API, индекс, источник прав и потребителей телеметрии. Проверяйте поля ответа и логи на наличие защищённых метаданных.
