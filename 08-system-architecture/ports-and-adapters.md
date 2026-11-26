---
id: architecture.ports-and-adapters
title: Ports and Adapters
category: architecture
architecture_levels: ["system", "module"]
quality_attributes: ["maintainability", "reliability"]
status: partially-verified
source_type: primary-literature
references: ["cockburn-hexagonal"]
related: ["design.solid.dip"]
last_verified: "2026-11-25"
---
# Ports and Adapters

**Источник.** Приложение взаимодействует с окружением через порты. Технологические адаптеры переводят вход и выход. Цель — запускать прикладную логику через разные входы и проверять её изолированно. [Alistair Cockburn](https://alistair.cockburn.us/hexagonal-architecture).

**Framework Synthesis.** Сценарий сохранения можно вызвать из HTTP или теста. Порт определяет операцию и исходы, адаптер преобразует транспорт. Выделение порта оправдано, когда граница локализует изменение или нужна независимая проверка. Проверьте одинаковый конфликт версии через оба входа. Контрактный тест реального адаптера покрывает гарантии, которые заглушка не воспроизводит.

**Вторичная сверка источника.** Ведущий адаптер запускает сценарий. Ведомый вызывается приложением. В примере тестовый вход используется и с подменой БД, и с реальной БД, поэтому проверки сценария и интеграции отвечают на разные вопросы. [Cockburn, Primary and secondary ports, рис. 2–3](https://alistair.cockburn.us/hexagonal-architecture).
