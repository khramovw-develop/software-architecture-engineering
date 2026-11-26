---
id: foundations.graph-representation
title: Graph Representation
category: foundation
architecture_levels: ["component", "function"]
quality_attributes: ["correctness", "maintainability"]
status: partially-verified
source_type: primary-literature
references: ["mit-6006-2020"]
related: ["foundations.sequence-structures", "foundations.orders-of-growth"]
last_verified: "2026-11-25"
---
# Graph Representation

**Framework Synthesis.** Список смежности эффективен для перечисления исходящих рёбер разреженного графа. Матрица смежности даёт прямую проверку конкретного ребра, используя квадратичное число ячеек. BFS — обход в ширину, полезный для поиска минимального числа рёбер в невзвешенном графе. DFS — обход в глубину. При проверке циклов ориентированного графа отмечайте узлы на текущем пути отдельно от уже обработанных. [MIT 6.006, лекции 9–10](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/).

**Original Example.** Граф импортов модулей ориентирован. Обход из точки входа объясняет, почему конкретный модуль достижим. Проверка циклов должна рассматривать и несвязанные компоненты. Фиксируйте, какие зависимости попали в модель. Динамические загрузки могут потребовать отдельной проверки.

**Проверка.** Используйте графы с ромбом без цикла, самопетлёй и циклом вне основного компонента. Для найденного цикла выводите цепочку рёбер, которую разработчик может проверить.
