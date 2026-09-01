# SMProxy documentation

> **This is the official GitLab mirror** of [github.com/SMProxy/docs](https://github.com/SMProxy/docs) — kept for regions where GitHub is blocked.

Documentation for **[SMProxy](https://smproxy.io)** — a VPN client for VLESS, Reality,
VMess, Trojan, Shadowsocks and WireGuard/AmneziaWG. iOS, iPadOS, macOS, Apple TV,
Android, Android TV, Windows and Linux.

| File | For whom |
|---|---|
| [DEVDOCS.md](DEVDOCS.md) | **Subscription providers and panel developers** — subscription formats, HTTP headers, deep links, routing profiles, WireGuard/AmneziaWG parameters, encrypted values |
| [APPDOCS.md](APPDOCS.md) | **Users** — every setting in the app, what it does, which platforms have it, and system requirements |

## Use with an AI assistant

These documents are plain Markdown, so an assistant can read them directly.

**Claude Code:**

```
claude mcp add --transport http smproxy-docs https://gitmcp.io/SMProxy/docs
```

**Cursor, Codex and other MCP clients:**

```json
{ "mcpServers": { "smproxy-docs": { "url": "https://gitmcp.io/SMProxy/docs" } } }
```

Then ask it things like "which subscription headers does SMProxy support?", "show me the
deep-link format for importing a subscription", or "which AmneziaWG parameters work on a
0.2.13 server?" — it will answer from these files rather than from guesswork.

## Downloads

Apps and release notes: **[smproxy-binary/releases](https://github.com/SMProxy/smproxy-binary/releases)** · GitLab mirror: **[smproxy/smproxy-binary](https://gitlab.com/smproxy/smproxy-binary)** (all builds via [generic packages](https://gitlab.com/smproxy/smproxy-binary/-/packages), current versions in `versions.json`)

---

© 2026 SMProxy App · RB Media FZC LLC
