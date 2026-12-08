---
description: "Подключите документацию SMProxy к Claude, Cursor и другим ИИ-ассистентам через публичный MCP-сервер или файлы llms.txt и llms-full.txt."
---

# Документация для ИИ

Документацию SMProxy можно подключить к ИИ-ассистенту, и он будет отвечать про заголовки,
deep-links и параметры по реальным страницам, а не выдумывать их. Регистрация не нужна,
сервер публичный.

## Подключение одной командой

Адрес сервера — `https://provider.smproxy.io/provider/mcp?lang=ru`.

=== "Claude Code"

    ```bash
    claude mcp add --transport http smproxy-docs "https://provider.smproxy.io/provider/mcp?lang=ru"
    ```

=== "Claude Desktop"

    В **Настройки → Разработчик → Изменить конфигурацию**, файл
    `claude_desktop_config.json`:

    ```json
    {
      "mcpServers": {
        "smproxy-docs": {
          "command": "npx",
          "args": ["-y", "mcp-remote", "https://provider.smproxy.io/provider/mcp?lang=ru"]
        }
      }
    }
    ```

=== "Cursor"

    В `~/.cursor/mcp.json` или в `.cursor/mcp.json` внутри проекта:

    ```json
    {
      "mcpServers": {
        "smproxy-docs": { "url": "https://provider.smproxy.io/provider/mcp?lang=ru" }
      }
    }
    ```

=== "VS Code"

    В `.vscode/mcp.json` внутри проекта:

    ```json
    {
      "servers": {
        "smproxy-docs": { "type": "http", "url": "https://provider.smproxy.io/provider/mcp?lang=ru" }
      }
    }
    ```

=== "Codex CLI"

    В `~/.codex/config.toml`:

    ```toml
    [mcp_servers.smproxy-docs]
    command = "npx"
    args = ["-y", "mcp-remote", "https://provider.smproxy.io/provider/mcp?lang=ru"]
    ```

=== "Windsurf"

    В `~/.codeium/windsurf/mcp_config.json`:

    ```json
    {
      "mcpServers": {
        "smproxy-docs": { "serverUrl": "https://provider.smproxy.io/provider/mcp?lang=ru" }
      }
    }
    ```

После подключения перезапустите редактор.

## Что умеет сервер

| Инструмент | Что делает |
|---|---|
| `search_docs` | Поиск по документации, с кусками текста вокруг совпадений |
| `get_page` | Страница целиком в Markdown |
| `list_pages` | Оглавление: все страницы с разделами и описаниями |

## Выбор языка документации

Язык можно выбрать прямо в адресе MCP-сервера:

- Русский: `https://provider.smproxy.io/provider/mcp?lang=ru`
- Английский: `https://provider.smproxy.io/provider/mcp?lang=en`

Пример подключения с английской документацией:

```sh
claude mcp add --transport http smproxy-docs "https://provider.smproxy.io/provider/mcp?lang=en"
```

Для русской документации замените `lang=en` на `lang=ru`.
В других MCP-клиентах укажите выбранный URL в существующем поле адреса HTTP-сервера.
Если сервер уже добавлен, обновите его URL в настройках клиента и переподключитесь.

Язык из URL используется, когда инструмент `search_docs`, `get_page` или
`list_pages` вызван без `lang` либо с пустым/null значением. Его можно переопределить
в отдельном вызове: например, передать `"lang":"ru"` при подключении через `?lang=en`.
Без параметров URL и без аргумента `lang` используется русский язык.

Приоритет: аргумент инструмента `lang` → параметр URL `lang` → короткий параметр URL
`l` → русский по умолчанию. Если `lang` в URL пустой, проверяется `l`.
Поддерживаются `ru` и `en`; неизвестное непустое значение URL даёт русский язык.
Короткая запись `?l=en` тоже работает; в документации используйте `?lang=en`.

Язык задаётся отдельно для каждого HTTP-запроса, без общей настройки сервера.
Клиент должен сохранять query string URL при последующих запросах MCP.
Язык запросов поиска может быть русским или английским независимо от языка выдачи.
Если у страницы нет выбранного перевода, возвращается доступная версия на другом
языке; `get_page` явно указывает это в служебном комментарии ответа.
Настройка выбирает язык документации, а не принудительный язык ответа ИИ-ассистента.

Открытие URL в обычном браузере возвращает HTTP405 и подсказку подключения:
это HTTP MCP endpoint, а не HTML-страница. Для работы используйте MCP-клиент,
отправляющий JSON-RPC через POST.

Пример аргументов инструмента для разового переопределения языка:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "get_page",
    "arguments": {
      "path": "settings/provider-support",
      "lang": "ru"
    }
  }
}
```

## Что спросить

- «какие заголовки ответа подписки поддерживает SMProxy»
- «что перестаёт работать без активного Provider ID»
- «покажи формат deep-link для импорта подписки»
- «в какой версии AmneziaWG появились параметры i1–i5»

Последний вопрос удобен для проверки: правильный ответ — **0.2.16**. Его нет в общих знаниях
моделей, так что верный ответ означает, что ассистент действительно читает документацию.

## Без MCP

Если ассистент не поддерживает MCP, дайте ему ссылку на файл со всей документацией:

```
https://docs.smproxy.io/llms-full.txt
```

Индекс страниц — [llms.txt](https://docs.smproxy.io/llms.txt). Любую страницу можно получить
в виде Markdown, добавив `.md` к её адресу.
