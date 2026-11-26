# Проверка активации Agent Skills

**Experimental Evidence, 2026-11-25.** Команды выполнялись из корня Framework. Проверка использовала проектный `quality-engineer`, который ссылается на шаблон архитектурной проверки.

| Клиент | Обнаружение | Явная активация |
|---|---|---|
| Codex CLI 0.171.0 | Протокол `skills/list` локального app-server вернул все 11 ожидаемых имён с путями внутри `.agents/skills/` | Эфемерный JSON-прогон с явным `$quality-engineer` прочитал `SKILL.md` и связанный шаблон, вернул `# Architecture Verification` и завершился успешно |
| Claude Code 2.1.309 | Событие `system/init` при `--setting-sources project` перечислило все 11 ожидаемых имён. Проектные пути в `.claude/skills/` являются ссылками на канонические каталоги | Первый вызов `/quality-engineer` завершился сообщением `Not logged in · Please run /login`. Выполнение инструкции требует авторизованной сессии |

Проверка Codex охватывает явное применение одного представителя и обнаружение всего набора. Автоматическая активация по свободному запросу и выполнение каждого из 11 навыков отдельно остаются за пределами прогона. Claude Code официально поддерживает ссылку на каталог навыка в проектной области. [Agent Skills Specification](https://agentskills.io/specification) · [Claude Code Skills](https://code.claude.com/docs/en/skills) · [Codex App Server](https://learn.chatgpt.com/docs/app-server#skills).

## Повтор в авторизованной сессии Claude Code

`claude auth status` подтвердил вход. Явный вызов `/quality-engineer` из корня проекта завершился успешно. Журнал показал чтение первого заголовка связанного файла `30-templates/architecture-verification.md`. Ответ вернул `# Architecture Verification`. Проверка подтверждает явный вызов одного представителя в обоих клиентах.
