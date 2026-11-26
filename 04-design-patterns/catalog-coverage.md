# GoF — карта исследования

Издатель подтверждает каталог из 23 паттернов. Эта карта фиксирует состав для проверки полноты. Намерения всех 23 паттернов сверены по §1.4, классификация по §1.5. Для каждой из 23 глав выборочно сверены механизм или компромисс и дополнительный фрагмент. Свидетельства находятся в карточках и в [реестре сверки](../00-research/card-source-audit.md#главы-gof). Прикладные примеры и их проверки разработаны в Framework. [Издание Addison-Wesley](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462).

| Категория | Паттерны |
|---|---|
| Creational | Abstract Factory, Builder, Factory Method, Prototype, Singleton |
| Structural | Adapter, Bridge, Composite, Decorator, Facade, Flyweight, Proxy |
| Behavioral | Chain of Responsibility, Command, Interpreter, Iterator, Mediator, Memento, Observer, State, Strategy, Template Method, Visitor |

Практический маршрут исследования для каждого паттерна — подтвердить намерение и контекст, определить минимальный вариант без паттерна, показать один подходящий и один неподходящий случай, задать проверяемое следствие. Для Strategy и State сравнить заменяемое семейство алгоритмов и реакцию на состояние, затем проверить, кто управляет выбором и переходами в конкретном контракте. Для Adapter и Facade проверить, меняет ли край системы контракт или упрощает доступ к подсистеме.

[Матрица покрытия](../COVERAGE-MATRIX.md).

## Creational

- [Abstract Factory](creational/abstract-factory.md)
- [Builder](creational/builder.md)
- [Factory Method](creational/factory-method.md)
- [Prototype](creational/prototype.md)
- [Singleton](creational/singleton.md)

## Structural

- [Adapter](structural/adapter.md)
- [Bridge](structural/bridge.md)
- [Composite](structural/composite.md)
- [Decorator](structural/decorator.md)
- [Facade](structural/facade.md)
- [Flyweight](structural/flyweight.md)
- [Proxy](structural/proxy.md)

## Behavioral

- [Chain of Responsibility](behavioral/chain-of-responsibility.md)
- [Command](behavioral/command.md)
- [Interpreter](behavioral/interpreter.md)
- [Iterator](behavioral/iterator.md)
- [Mediator](behavioral/mediator.md)
- [Memento](behavioral/memento.md)
- [Observer](behavioral/observer.md)
- [State](behavioral/state.md)
- [Strategy](behavioral/strategy.md)
- [Template Method](behavioral/template-method.md)
- [Visitor](behavioral/visitor.md)
