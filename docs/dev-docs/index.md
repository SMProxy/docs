---
title: "Интеграция для провайдеров"
description: "Интеграция провайдеров с SMProxy: форматы подписок, HTTP-заголовки, deep-links, маршрутизация и управление аккаунтом провайдера."
---

# Обзор

SMProxy App — это **бесплатный кроссплатформенный клиент** для Vless/Reality, VMess, Trojan, Shadowsocks, Socks, WireGuard, AmneziaWG, Hysteria 2 (включая Gecko), TUIC v5, AnyTLS, NaiveProxy, Mieru, Sudoku, Snell 6, TrustTunnel, ShadowQUIC и HTTP/HTTPS-прокси на ядре Xray. Приложение **не поставляет серверы** и **не предоставляет VPN-сервис** — пользователь импортирует подписку (конфигурацию) от провайдера и подключается. Доступно на iOS, iPadOS, macOS, Apple TV, Android, Android TV, Windows и Linux.

Это универсальный клиент: он импортирует конфигурацию и подключается. Всё остальное — брендинг, маршрутизация, срок действия, статистика — определяется тем, что **провайдер** присылает в ответе на запрос подписки и настройками аккаунта провайдера.

📘

**Читать эти доки через ИИ-ассистента**

Документация опубликована в машинно-читаемом виде: Claude Code, Cursor, Codex и другие MCP-клиенты читают настоящие форматы заголовков и ссылок, а не выдумывают их.

```
claude mcp add --transport http smproxy-docs "https://provider.smproxy.io/provider/mcp?lang=ru"
```

[Настройка для других клиентов →](ai-assistants.md)


[Настройка панелей: 3x-ui, Remnawave, Marzban, PasarGuard, Hiddify](panel-setup.md)
