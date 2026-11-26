---
id: design.by-contract
title: Design by Contract
category: design-principle
architecture_levels: ["module", "component", "object"]
quality_attributes: ["correctness", "testability"]
status: partially-verified
source_type: author-publication
references: ["meyer-contract"]
related: ["design.behavioral-subtyping", "design.information-hiding"]
last_verified: "2026-11-25"
---
# Design by Contract

**Definition.** Предусловие описывает обязательство вызывающей стороны, постусловие — обещанный результат при выполнении предусловия, инвариант — условие согласованности объекта, устанавливаемое при создании и восстанавливаемое на границе экспортируемой операции. Внутренние промежуточные состояния могут нарушать это условие. [Meyer, Design by Contract Introduction, §5 и предшествующие примеры](https://www.eiffel.com/values/design-by-contract/introduction/).

**Framework Synthesis.** На публичном API договоритесь, считается ли некорректный ввод нормальной ветвью ответа. Для внешнего запроса проверяйте вход и возвращайте документированную ошибку. Для внутреннего перехода, в котором недопустимое значение означает дефект реализации, полезна проверка инварианта рядом с границей состояния.

**Original Example.** Операция применения ревизии получает состояния одного и того же документа. Постусловие при успешном завершении — номер ревизии результата составляет максимум из текущего и входящего номера. При повторной доставке той же ревизии содержимое должно совпадать. Вызов с разными идентификаторами нарушает предпосылку модели. Если хранилище обновляют несколько воркеров, атомарность сравнения и записи проверяется отдельно.

[Модель перехода](../31-examples/document-management-platform/index_revision.py) · [Behavioral Subtyping](behavioral-subtyping.md).
