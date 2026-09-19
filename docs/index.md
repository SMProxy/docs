---
title: Главная
---

# Документация SMProxy

**SMProxy** — клиент для VLESS, Reality, VMess, Trojan, Shadowsocks и WireGuard/AmneziaWG.
iOS, iPadOS, macOS, Apple TV, Android, Android TV, Windows и Linux.

Приложение не содержит серверов и не предоставляет VPN-услугу: пользователь добавляет
подписку от провайдера и подключается. **Все возможности бесплатны** — платных тарифов и
ограниченных функций нет.

<div class="grid cards" markdown>

-   :material-code-braces: **[Для разработчиков](dev-docs/index.md)**

    Интеграция для провайдеров подписок и панелей: форматы подписок, HTTP-заголовки,
    deep-links, профили маршрутизации, параметры WireGuard/AmneziaWG, шифрование значений.

-   :material-cog: **[Настройки приложения](settings/index.md)**

    Каждая настройка приложения: что делает, значение по умолчанию, на каких платформах
    есть. Плюс требования к операционным системам.

</div>

## Документация для ИИ-ассистентов

У документации есть **свой MCP-сервер**: ассистент подключается одной командой и дальше сам
ищет нужную страницу, вместо того чтобы выдумывать заголовки.

```
claude mcp add --transport http smproxy-docs https://provider.smproxy.io/mcp
```

Настройка для Cursor, VS Code, Codex и других — на странице
[Документация для ИИ](dev-docs/ai-assistants.md).

Если ассистент не умеет MCP, дайте ему ссылку на всю документацию одним файлом:
[llms-full.txt](https://docs.smproxy.io/llms-full.txt), индекс страниц —
[llms.txt](https://docs.smproxy.io/llms.txt).

## Приложение

Загрузки и заметки о выпусках: [GitLab](https://gitlab.com/smproxy/smproxy-binary/-/packages) ·
Сайт: [smproxy.io](https://smproxy.io)
