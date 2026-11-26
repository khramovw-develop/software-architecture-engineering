# Реестр источников

Машиночитаемые записи находятся в [sources.json](00-research/sources.json). В поле `reviewed` фиксируются фактически проверенные фрагменты. Дата и глубина проверки указаны для каждой записи в JSON. Markdown содержит краткий указатель.

| ID | Источник | Доступ и проверка |
|---|---|---|
| ieee-swebok | [SWEBOK Guide v4.0a](https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf), ред. Hironori Washizaki, IEEE CS | Открытый PDF. Титул проверенной копии указывает август 2026 года. Проверены оглавление, табл. I.1 и отдельные фрагменты глав. [IEEE CS](https://www.computer.org/education/bodies-of-knowledge/software-engineering) подтверждает обновление в сентябре 2025 года. |
| iso-25010 | [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html), изд. 2 | Официальная карточка, PDF-превью, редакция GSO и выборочные фрагменты §§4–5 и приложения C. |
| iso-25019 | [ISO/IEC 25019:2023](https://www.iso.org/standard/78177.html), изд. 1 | Официальная аннотация модели качества при использовании. |
| iso-42010 | [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html), изд. 2 | Официальная карточка и PDF-превью, отдельные требования §§6–8 по индексированному тексту. |
| sei-add | [ADD 2.0](https://www.sei.cmu.edu/library/attribute-driven-design-add-version-20/), SEI, 2006 | Проверены карточка, выбранные шаги отчёта ADD 2.0 и [обзор метода](https://www.sei.cmu.edu/library/attribute-driven-design-method-collection/). |
| sei-atam | [ATAM: Method for Architecture Evaluation](https://www.sei.cmu.edu/library/atam-method-for-architecture-evaluation/), Kazman, Klein, Clements, 2000 | [Открытый отчёт](https://www.sei.cmu.edu/library/file_redirect/2000_005_001_13706.pdf/), оглавление, фрагменты §§5.3, 8.5. |
| sei-qas | [Deriving Architectural Tactics](https://insights.sei.cmu.edu/documents/704/2003_005_001_14213.pdf), SEI, 2003 | Проверен фрагмент с шестью полями сценария. |
| sei-qaw | [Quality Attribute Workshops, Third Edition](https://www.sei.cmu.edu/library/quality-attribute-workshops-qaws-third-edition/), SEI, 2003 | Официальная карточка и фрагмент отчёта о подготовке сценариев. |
| parnas-modules | [On the Criteria to Be Used in Decomposing Systems into Modules](https://doi.org/10.1145/361598.361623), D. L. Parnas, 1972 | Аннотация ACM и фрагменты [университетской транскрипции](https://www.cs.lafayette.edu/~gexia/cs301/resources/parnas.html). |

| iso-12207 | [Software life cycle processes](https://www.iso.org/standard/90219.html) | Карточка и аннотация ISO |
| iso-25023 | [Measurement of system and software product quality](https://www.iso.org/standard/35747.html) | Карточка и аннотация ISO |
| iso-25040 | [Quality evaluation framework](https://www.iso.org/standard/83467.html) | Карточка и аннотация ISO |
| iso-27001 | [Information security management systems — Requirements](https://www.iso.org/standard/27001) | Карточка и аннотация ISO |
| iso-29148 | [Requirements engineering](https://www.iso.org/standard/72089.html) | Карточка и аннотация ISO |

Дополнительные стандарты, доступ к предпросмотру и применимость — [редакции и применимость](00-research/standards-baseline.md). После повторного прохода фактически проверенные локаторы ADD, ATAM и QAW уточнены в JSON и в соответствующих концепциях.

| ID | Источник | Проверка |
|---|---|---|
| sei-saam | [SAAM](https://www.sei.cmu.edu/library/saam-a-method-for-analyzing-the-properties-of-software-architectures/) | Карточка и аннотация |
| sei-cbam | [Making Architecture Design Decisions](https://www.sei.cmu.edu/library/making-architecture-design-decisions-an-economic-approach/), 2002 | Карточка и фрагменты отчёта |

### Principles and patterns

| ID | Источник | Проверка |
|---|---|---|
| gof-design-patterns | [Design Patterns](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) | Карточка издателя и состав каталога |
| larman-uml-patterns | [Applying UML and Patterns, 3rd ed.](https://www.informit.com/store/applying-uml-and-patterns-an-introduction-to-object-9780131489066) | Карточка издателя и оглавление, GRASP в главах 17 и 25 |
| liskov-wing-subtyping | [A Behavioral Notion of Subtyping](https://www.cs.cmu.edu/~wing/publications/LiskovWing94.pdf) | Введение и итог |
| meyer-contract | [Design by Contract Introduction](https://www.eiffel.com/values/design-by-contract/introduction/) | Контракты операций и инварианты |
| hughes-fp | [Why Functional Programming Matters](https://www.cse.chalmers.se/~rjmh/Papers/whyfp.pdf) | Авторская версия, §6 |
| fowler-refactoring | [Refactoring](https://refactoring.com/) | Определение и описание каталога |

| martin-srp | [Single Responsibility Principle](https://blog.cleancoder.com/uncle-bob/2014/05/08/SingleReponsibilityPrinciple.html) | Авторское эссе |
| martin-principles | [Design Principles and Design Patterns](https://wnmurphy.com/assets/pdf/Robert_C._Martin_-_2000_-_Principles_and_Patterns.pdf) | Авторский текст на зеркале, фрагменты OCP, ISP и DIP |
| larman-grasp-summary | [Сводка GRASP](https://www.rose-hulman.edu/class/cs/csse374/Resources/larmanCovers.pdf) | Все девять строк авторской таблицы |
| gof-catalog-excerpt | [Введение GoF](https://cs.gonzaga.edu/faculty/crandall/misc/GoF.pdf) | §§1.4–1.5, намерения и классификация всех 23 паттернов |
| gof-pattern-chapters | [Оригинальные главы GoF](https://studylib.net/doc/25783768) | Выборочные разделы механизма и компромиссов всех 23 паттернов. Пагинация транскрипции отличается от печатной |

| sicp-comparison | [Structure and Interpretation of Computer Programs](https://sicp.sourceacademy.org/chapters/1.html) | §§1.2.3, 2.1, 3.1.3 сравнительного издания |
| cardelli-types | [Type Systems](https://lucacardelli.name/Papers/TypeSystemsSummary.html) | Авторская аннотация главы 103 |
| mit-6006-2020 | [Introduction to Algorithms 6.006, Spring 2020](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/) | Лекция 2, интерфейсы и массивы. Индекс лекций 4, 7–10 |
| van-roy-paradigms | [Programming Paradigms for Dummies](https://webperso.info.ucl.ac.be/~pvr/VanRoyChapter.pdf) | Авторская глава: таксономия, модели вычисления и явное состояние |
| evans-ddd-reference | [Domain-Driven Design Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf) | Фрагменты о языке, карте и отношениях контекстов, агрегатах, фабриках, сервисах и событиях |
| fowler-eaa-catalog | [Patterns of Enterprise Application Architecture](https://martinfowler.com/eaaCatalog/) | 51 определение в десяти группах авторского каталога |
| eip-idempotent-receiver | [Idempotent Receiver](https://www.enterpriseintegrationpatterns.com/patterns/messaging/IdempotentReceiver.html) | Problem and solution |
| gilbert-lynch-cap-perspectives | [CAP and Partition Behavior](https://groups.csail.mit.edu/tds/papers/Gilbert/Brewer2.pdf) | Introduction and theorem framing |
| fowler-microservice-tradeoffs | [Modular Monolith and Service Boundaries](https://martinfowler.com/articles/microservice-trade-offs.html) | Benefits, distribution, operations, strong boundaries |
| gray-queues | [Queues Are Databases](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-95-56.pdf) | Abstract and introduction |
| berenson-isolation | [A Critique of ANSI SQL Isolation Levels](https://arxiv.org/abs/cs/0701157) | Abstract; Microsoft report excerpts §§2–4 |
| sqlite-isolation | [Isolation In SQLite](https://www.sqlite.org/isolation.html) | Isolation between connections and WAL snapshot behavior |
| garlan-shaw-styles | [An Introduction to Software Architecture](https://www.sei.cmu.edu/library/an-introduction-to-software-architecture/) | Official record; CMU tutorial index of styles |
| fielding-styles | [Architectural Styles and the Design of Network-based Software Architectures](https://ics.uci.edu/~fielding/pubs/dissertation/top.htm) | Contents, §3.1 scope and REST chapter |
| google-sre-slos | [Implementing SLOs](https://sre.google/workbook/implementing-slos/) | Фрагменты главы о целях, показателях и бюджете ошибок |
| google-sre-pipelines | [Data Processing Pipelines](https://sre.google/workbook/data-processing/) | Chapter 13, introduction and pipeline health |
| google-sre-overload | [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/) | Chapter 22 overview |
| sqlite-backup | [SQLite Backup API](https://www.sqlite.org/backup.html) | Section 1, snapshots and lock scope |
| owasp-authorization | [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Recommendations on default deny, every request, safe failure and tests |
| dora-delivery-metrics | [DORA’s software delivery performance metrics](https://dora.dev/guides/dora-metrics/) | Модель из пяти показателей и ограничения применения |
| sqlite-wal | [Write-Ahead Logging](https://www.sqlite.org/wal.html) | Обзор, параллельное чтение и запись и ограничения одного хоста |
| c4-diagrams | [C4 Diagrams](https://c4model.com/diagrams) | Static and supporting diagrams |
| arc42-template | [arc42 Template Overview](https://arc42.org/overview/) | Overview and template section purposes |
| nygard-adr | [Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) | Context and Decision sections |
| fowler-cqrs | [CQRS](https://martinfowler.com/bliki/CQRS.html) | Definition and adoption context |
| fowler-event-sourcing | [Event Sourcing](https://martinfowler.com/eaaDev/EventSourcing.html) | Definition and How it Works; author marks as draft |
| martin-clean-architecture | [The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) | Dependency Rule and boundary discussion |
| garcia-molina-sagas | [Sagas](https://www.cs.princeton.edu/techreports/1987/070.pdf) | Title page and abstract |
| richardson-outbox | [Transactional Outbox](https://microservices.io/patterns/data/transactional-outbox) | Context, Solution и Result context, включая повтор после публикации |
| little-queue-formula | [A Proof for the Queuing Formula](https://doi.org/10.1287/opre.9.3.383) | Формула и условия по издательской аннотации |
| typescript-narrowing | [Narrowing and exhaustiveness checking](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) | Discriminated unions and never, retrieved through Context7 |
| postgresql-18-isolation | [Transaction Isolation and Serialization Failure Handling](https://www.postgresql.org/docs/18/transaction-iso.html) | Sections 13.2 and 13.5, retrieved through Context7 |

### Дополнительные архитектурные источники

| ID | Источник | Проверенный фрагмент |
|---|---|---|
| cockburn-hexagonal | [Ports and Adapters](https://alistair.cockburn.us/hexagonal-architecture) | Intent and Motivation |
| fowler-persistence-patterns | [Repository and Unit of Work](https://martinfowler.com/eaaCatalog/repository.html) | Repository definition and description; Unit of Work in separate catalog entry |
| eip-message-handling | [Correlation and Dead Letter Handling](https://www.enterpriseintegrationpatterns.com/patterns/messaging/CorrelationIdentifier.html) | Correlation Identifier and linked Dead Letter Channel catalog descriptions |
| ongaro-raft | [Replicated Log and Raft](https://raft.github.io/raft.pdf) | Abstract и выборочные фрагменты §5 о выборах, репликации и безопасности |
| ietf-http-idempotency | [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) | §9.2.2, смысл повтора и условия повтора POST |

При повторном аудите Sagas прочитана с. 250 [публикации ACM SIGMOD Record](https://sigmodrecord.org/publications/sigmodRecord/8712/pdfs/38714.38742.pdf). Результат прямой проверки ссылки Princeton и границы вывода записаны в [аудите](00-research/evidence-audit.md).
| redis-streams-recovery | [Redis Streams recovery](https://redis.io/docs/latest/commands/xautoclaim/) | XREADGROUP, XPENDING, XAUTOCLAIM и XACK проверены по документации и в Redis 7.4.9 |

По §46 [сводка документации инструментов](32-architecture-verification/dependency-rules.md#инструменты-из-46) содержит первичные ссылки и границы использования. Инструменты, применённые в прогонах, указаны отдельно от изученных вариантов.

- `haskell-2010-report` — [Haskell 2010 Language Report](https://www.haskell.org/onlinereport/haskell2010/), Simon Marlow (ed.). Сверено: §§3.3, 3.12–3.17, 4.2, 6.1, 6.3.5–6.3.6.

- `fowler-tell-dont-ask` — [Tell Don't Ask](https://martinfowler.com/bliki/TellDontAsk.html), Martin Fowler. Сверено: Author discussion and design caveats.
