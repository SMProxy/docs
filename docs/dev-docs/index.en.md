---
title: "Provider integration guide"
description: "Integrate your provider with SMProxy: subscription formats, HTTP headers, deep links, routing profiles and provider account management."
---

# Overview

SMProxy App is a **free cross-platform client** for Vless/Reality, VMess, Trojan, Shadowsocks, Socks, WireGuard, AmneziaWG, Hysteria 2 (including Gecko), TUIC v5, AnyTLS, NaiveProxy, Mieru, Sudoku, Snell 6, TrustTunnel, ShadowQUIC and HTTP/HTTPS proxies, built on the Xray core. The app **does not provide servers** and **is not a VPN service** — the user imports a subscription (config) from a provider and connects. Available on iOS, iPadOS, macOS, Apple TV, Android, Android TV, Windows and Linux.

It's a universal client: it imports a config and connects. Everything else — branding, routing, expiry, statistics — is determined by what the **provider** returns in the subscription response and by the provider account settings.

📘

**Reading these docs with an AI assistant**

This documentation is published as a machine-readable source, so Claude Code, Cursor, Codex and other MCP clients can read the real header formats and deep links instead of guessing them.

```
claude mcp add --transport http smproxy-docs "https://provider.smproxy.io/provider/mcp?lang=en"
```

[Setup for other clients →](ai-assistants.md)


[Panel setup: 3x-ui, Remnawave, Marzban, PasarGuard, Hiddify](panel-setup.md)
