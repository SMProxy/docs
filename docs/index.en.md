---
title: "SMProxy: VPN client documentation"
description: "SMProxy documentation: connections, subscriptions, routing and VPN client settings for iOS, Android, macOS, Windows, Linux and Apple TV."
---

# SMProxy documentation

**SMProxy** is a client for VLESS, Reality, VMess, Trojan, Shadowsocks, WireGuard/AmneziaWG, Hysteria 2 (including Gecko), TUIC v5, AnyTLS, NaiveProxy, Mieru, Sudoku, Snell 6, TrustTunnel, ShadowQUIC and HTTP/HTTPS proxies. iOS, iPadOS, macOS, Apple TV, Android, Android TV, Windows and Linux.

The app ships no servers and provides no VPN service: the user imports a subscription from
a provider and connects. **Everything is free** — there are no paid tiers and no gated
features.

## Download the app

Primary downloads and updates remain on GitLab. GitHub is an additional mirror of the same files.

| Package | Primary download | Mirror |
|---|---|---|
| Android APK | [GitLab](https://gitlab.com/api/v4/projects/85891243/packages/generic/release/v1.2.0/SMProxy.apk) | [GitHub](https://github.com/SMProxy/smproxy-binary/releases/download/v1.2.0/SMProxy.apk) |
| Windows EXE | [GitLab](https://gitlab.com/api/v4/projects/85891243/packages/generic/release/v1.2.0/SMProxy-Setup.exe) | [GitHub](https://github.com/SMProxy/smproxy-binary/releases/download/v1.2.0/SMProxy-Setup.exe) |
| Linux DEB x64 | [GitLab](https://gitlab.com/api/v4/projects/85891243/packages/generic/release/v1.2.0/SMProxy-amd64.deb) | [GitHub](https://github.com/SMProxy/smproxy-binary/releases/download/v1.2.0/SMProxy-amd64.deb) |
| Linux DEB ARM64 | [GitLab](https://gitlab.com/api/v4/projects/85891243/packages/generic/release/v1.2.0/SMProxy-arm64.deb) | [GitHub](https://github.com/SMProxy/smproxy-binary/releases/download/v1.2.0/SMProxy-arm64.deb) |
| Linux RPM x64 | [GitLab](https://gitlab.com/api/v4/projects/85891243/packages/generic/release/v1.2.0/SMProxy-x86_64.rpm) | [GitHub](https://github.com/SMProxy/smproxy-binary/releases/download/v1.2.0/SMProxy-x86_64.rpm) |
| Linux RPM ARM64 | [GitLab](https://gitlab.com/api/v4/projects/85891243/packages/generic/release/v1.2.0/SMProxy-aarch64.rpm) | [GitHub](https://github.com/SMProxy/smproxy-binary/releases/download/v1.2.0/SMProxy-aarch64.rpm) |

[App Store — iPhone, iPad, Mac and Apple TV](https://apps.apple.com/app/id6783880283) · [App Store Russia — SMProxy Lite](https://apps.apple.com/ru/app/smproxy-lite/id6843180678) · [Google Play](https://play.google.com/store/apps/details?id=com.smartvpnru.app)

[Documentation mirror on GitHub](https://github.com/SMProxy/docs)

## Browser extension

[Chrome Web Store](https://chromewebstore.google.com/detail/smproxy/cjoagcphajeoichphainpmheoeadjlkp) · [Microsoft Edge Add-ons](https://microsoftedge.microsoft.com/addons/detail/maobknkefpdflopnmebianppkclfbbbi) · [Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/smproxy/)

[Guide and ZIP archives for manual installation](browser-extension.md).

## Developer documentation

Integration for subscription providers and panels.

**Subscriptions & servers**

- [Adding a subscription](dev-docs/adding-a-subscription.md) — three ways to import
- [Subscription metadata](dev-docs/subscription-metadata.md) — response headers: branding, expiry, updates
- [Request headers](dev-docs/request-headers-client-server.md) — what the app tells you about itself
- [Link formats](dev-docs/link-formats.md) — VLESS, VMess, Trojan, Shadowsocks, WireGuard, Hysteria 2 (including Gecko), TUIC, AnyTLS, NaiveProxy, Mieru, Sudoku, Snell 6, TrustTunnel, ShadowQUIC, HTTP/HTTPS, deep links
- [Hiding the subscription URL](dev-docs/hiding-the-subscription-url-hide-settings.md) — `hide-settings`

**Routing & censorship bypass**

- [Routing profiles](dev-docs/routing-profiles.md) — rules, DNS, auto-updating profiles
- [Censorship bypass](dev-docs/censorship-bypass.md) — TLS fragmentation, noise packets, DoH
- [WireGuard & AmneziaWG](dev-docs/wireguard-amneziawg.md) — obfuscation parameters by version
- [GeoIP / GeoSite](dev-docs/geoip-geosite.md) — your own databases for rules

**Account & tools**

- [What needs an active Provider ID](dev-docs/what-needs-an-active-provider-id.md) — what works without one and what doesn't
- [Provider portal](dev-docs/provider-portal.md) — statistics, messages, Provider ID
- [Link generators](dev-docs/tools.md) — WireGuard converter, routing builder, encrypted links
- [Documentation for AI](dev-docs/ai-assistants.md) — connect the MCP server in one command

## App settings

What is configured inside the app, and on which platforms.

- [What's configured where](settings/index.md) — the map: subscription, settings, profile
- [Connection](settings/connection.md) — run mode, MTU, auto-connect, kill switch
- [Split routing](settings/split-routing.md) — which apps and sites bypass the tunnel
- [DNS](settings/dns.md) · [Local proxy](settings/local-proxy.md) · [Multiplexing](settings/multiplexing.md)
- [System requirements](settings/system-requirements.md) — minimum OS versions

## Documentation for AI assistants

The documentation has **its own MCP server**: an assistant connects in one command and then
finds the right page by itself, instead of inventing header names.

```
claude mcp add --transport http smproxy-docs "https://provider.smproxy.io/provider/mcp?lang=en"
```

Setup for Cursor, VS Code, Codex and others is on the
[Documentation for AI](dev-docs/ai-assistants.md) page.

If your assistant has no MCP support, point it at the whole documentation in one file:
[llms-full.txt](https://docs.smproxy.io/llms-full.txt); the page index is at
[llms.txt](https://docs.smproxy.io/llms.txt).

## The app

Downloads and release notes: [GitLab](https://gitlab.com/smproxy/smproxy-binary/-/packages) ·
Website: [smproxy.io](https://smproxy.io)

- [Panel setup](dev-docs/panel-setup.md) — 3x-ui, Remnawave, Marzban, PasarGuard, Hiddify
