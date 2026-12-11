---
title: "SMProxy: документация VPN-клиента"
description: "Документация SMProxy: подключение, подписки, маршрутизация и настройки VPN-клиента для iOS, Android, macOS, Windows, Linux и Apple TV."
---

# Документация SMProxy

**SMProxy** — клиент для VLESS, Reality, VMess, Trojan, Shadowsocks, WireGuard/AmneziaWG, Hysteria 2 (включая Gecko), TUIC v5, AnyTLS, NaiveProxy, Mieru, Sudoku, Snell 6, TrustTunnel, ShadowQUIC и HTTP/HTTPS-прокси.
iOS, iPadOS, macOS, Apple TV, Android, Android TV, Windows и Linux.

Приложение не содержит серверов и не предоставляет VPN-услугу: пользователь добавляет
подписку от провайдера и подключается. **Все возможности бесплатны** — платных тарифов и
ограниченных функций нет.

## Скачать приложение

Основные загрузки и обновления остаются на GitLab. GitHub — дополнительное зеркало тех же файлов.

| Пакет | Основная загрузка | Зеркало |
|---|---|---|
| Android APK | [GitLab](https://gitlab.com/api/v4/projects/85891243/packages/generic/release/v1.2.0/SMProxy.apk) | [GitHub](https://github.com/SMProxy/smproxy-binary/releases/download/v1.2.0/SMProxy.apk) |
| Windows EXE | [GitLab](https://gitlab.com/api/v4/projects/85891243/packages/generic/release/v1.2.0/SMProxy-Setup.exe) | [GitHub](https://github.com/SMProxy/smproxy-binary/releases/download/v1.2.0/SMProxy-Setup.exe) |
| Linux DEB x64 | [GitLab](https://gitlab.com/api/v4/projects/85891243/packages/generic/release/v1.2.0/SMProxy-amd64.deb) | [GitHub](https://github.com/SMProxy/smproxy-binary/releases/download/v1.2.0/SMProxy-amd64.deb) |
| Linux DEB ARM64 | [GitLab](https://gitlab.com/api/v4/projects/85891243/packages/generic/release/v1.2.0/SMProxy-arm64.deb) | [GitHub](https://github.com/SMProxy/smproxy-binary/releases/download/v1.2.0/SMProxy-arm64.deb) |
| Linux RPM x64 | [GitLab](https://gitlab.com/api/v4/projects/85891243/packages/generic/release/v1.2.0/SMProxy-x86_64.rpm) | [GitHub](https://github.com/SMProxy/smproxy-binary/releases/download/v1.2.0/SMProxy-x86_64.rpm) |
| Linux RPM ARM64 | [GitLab](https://gitlab.com/api/v4/projects/85891243/packages/generic/release/v1.2.0/SMProxy-aarch64.rpm) | [GitHub](https://github.com/SMProxy/smproxy-binary/releases/download/v1.2.0/SMProxy-aarch64.rpm) |

[App Store — iPhone, iPad, Mac и Apple TV](https://apps.apple.com/app/id6783880283) · [App Store РФ — SMProxy Lite](https://apps.apple.com/ru/app/smproxy-lite/id6843180678) · [Google Play](https://play.google.com/store/apps/details?id=com.smartvpnru.app)

[Копия документации на GitHub](https://github.com/SMProxy/docs)

## Расширение браузера

[Chrome Web Store](https://chromewebstore.google.com/detail/smproxy/cjoagcphajeoichphainpmheoeadjlkp) · [Microsoft Edge Add-ons](https://microsoftedge.microsoft.com/addons/detail/maobknkefpdflopnmebianppkclfbbbi) · [Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/smproxy/)

[Инструкция и ZIP для ручной установки](browser-extension.md).

## Для разработчиков

Интеграция для провайдеров подписок и панелей.

**Подписки и серверы**

- [Добавление подписки](dev-docs/adding-a-subscription.md) — три способа импорта
- [Метаданные подписки](dev-docs/subscription-metadata.md) — заголовки ответа: брендинг, срок действия, обновления
- [Заголовки запроса](dev-docs/request-headers-client-server.md) — что приложение сообщает о себе
- [Форматы ссылок](dev-docs/link-formats.md) — VLESS, VMess, Trojan, Shadowsocks, WireGuard, Hysteria 2 (включая Gecko), TUIC, AnyTLS, deep-links
- [Скрытие URL подписки](dev-docs/hiding-the-subscription-url-hide-settings.md) — `hide-settings`

**Маршрутизация и обход**

- [Профили маршрутизации](dev-docs/routing-profiles.md) — правила, DNS, автообновление профиля
- [Обход блокировок](dev-docs/censorship-bypass.md) — фрагментация TLS, шумовые пакеты, DoH
- [WireGuard и AmneziaWG](dev-docs/wireguard-amneziawg.md) — параметры обфускации по версиям
- [GeoIP / GeoSite](dev-docs/geoip-geosite.md) — свои базы для правил

**Аккаунт и инструменты**

- [Что требует активного Provider ID](dev-docs/what-needs-an-active-provider-id.md) — что работает без него, а что нет
- [Кабинет провайдера](dev-docs/provider-portal.md) — статистика, сообщения, Provider ID
- [Генераторы ссылок](dev-docs/tools.md) — конвертер WireGuard, конструктор маршрутизации, крипто-ссылки
- [Документация для ИИ](dev-docs/ai-assistants.md) — подключение MCP-сервера одной командой

## Настройки приложения

Что настраивается внутри приложения и на каких платформах.

- [Что где настраивается](settings/index.md) — карта: подписка, настройки, профиль
- [Подключение](settings/connection.md) — режим работы, MTU, автоподключение, аварийное отключение
- [Раздельная маршрутизация](settings/split-routing.md) — какие приложения и сайты идут мимо туннеля
- [DNS](settings/dns.md) · [Локальный прокси](settings/local-proxy.md) · [Мультиплексирование](settings/multiplexing.md)
- [Системные требования](settings/system-requirements.md) — минимальные версии ОС

## Документация для ИИ-ассистентов

У документации есть **свой MCP-сервер**: ассистент подключается одной командой и дальше сам
ищет нужную страницу, вместо того чтобы выдумывать заголовки.

```
claude mcp add --transport http smproxy-docs "https://provider.smproxy.io/provider/mcp?lang=ru"
```

Настройка для Cursor, VS Code, Codex и других — на странице
[Документация для ИИ](dev-docs/ai-assistants.md).

Если ассистент не умеет MCP, дайте ему ссылку на всю документацию одним файлом:
[llms-full.txt](https://docs.smproxy.io/llms-full.txt), индекс страниц —
[llms.txt](https://docs.smproxy.io/llms.txt).

## Приложение

Загрузки и заметки о выпусках: [GitLab](https://gitlab.com/smproxy/smproxy-binary/-/packages) ·
Сайт: [smproxy.io](https://smproxy.io)

- [Настройка панелей](dev-docs/panel-setup.md) — 3x-ui, Remnawave, Marzban, PasarGuard, Hiddify
