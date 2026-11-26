---
id: technology.typescript-exhaustive-events
title: Exhaustive Event Handling in TypeScript
category: technology-guide
architecture_levels: ["module", "component"]
quality_attributes: ["correctness", "testability"]
status: partially-verified
source_type: official-documentation
references: ["typescript-narrowing"]
related: ["foundations.type-compatibility", "integration.idempotent-receiver"]
last_verified: "2026-11-26"
---
# Исчерпывающая обработка событий в TypeScript

События с общим полем `kind` образуют discriminated union. После проверки литерального значения компилятор знает форму соответствующего варианта. Конструкция `never` выявляет необработанное расширение союза при сборке. Контракты входных JSON необходимо разобрать и проверить во время исполнения. [TypeScript Handbook, Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html).

В учебном [index-event.ts](index-event.ts) сохранение обновляет заголовок, удаление создаёт метку ревизии с пустым заголовком. Добавление третьего вида события требует решения от обработчика. Согласуйте версионирование схемы и реакцию на незнакомое событие между производителями и потребителями отдельно от локальной проверки типов.

**Experimental Evidence.** TypeScript 6.0.2, `tsc --strict --noEmit`: исходный файл компилируется. При добавлении варианта `moved` без ветки обработки компилятор возвращает TS2322 на присваивании `never`.

## Проверка JSON на входе

`parseIndexEvent` принимает `unknown`. Он проверяет вид события, положительную целую ревизию в безопасном диапазоне JavaScript и строковый заголовок для `saved`. После проверки `projection` работает с типизированным событием. Пример принимает дополнительные поля и возвращает только известные поля. Совместимость схем между сервисами оценивается отдельно.

**Experimental Evidence, 2026-11-26.** TypeScript 6.0.2 собрал исходник с `--strict --target es2022 --module node16`. В Node.js 24.22.1 JSON `saved` и `removed` дали ожидаемые проекции. Восемь входов отклонены, включая неизвестный вид, отсутствующий или числовой заголовок и недопустимый номер ревизии. В контрольной копии расширение союза вариантом `moved` без новой ветки дало TS2322 на `never`. Команда сборки из корня:

```sh
npm exec --yes --package typescript@6.0.2 -- tsc \
  --strict --target es2022 --module node16 --outDir .tmp/ts-events \
  28-technology-guides/typescript/index-event.ts
```

### Совместимость формы события

**Experimental Evidence, 2026-11-26.** Тот же потребитель после строгой сборки TypeScript 6.0.2 в Node.js сохранил результат проекции при добавлении необязательного `traceId` в JSON. Переименование обязательного `title` в `heading` и новый вид `moved` были отклонены. Проверка относится к старому потребителю и этой операции. Она не устанавливает совместимость всех версий или семантики данных.

**Вторичная сверка.** Проверка через never срабатывает, когда в ветке default исходное значение сохраняет тип необработанного варианта союза. Проверка схемы входного JSON относится к исполняемому декодеру, а доказательство исчерпываемости охватывает уже объявленный союз. [TypeScript Handbook, Exhaustiveness checking](https://www.typescriptlang.org/docs/handbook/2/narrowing.html#exhaustiveness-checking).
