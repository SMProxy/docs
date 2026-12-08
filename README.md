# SMProxy documentation

> **This repository is the source of the documentation site** at [docs.smproxy.io](https://docs.smproxy.io/). A copy is mirrored to [github.com/SMProxy/docs](https://github.com/SMProxy/docs), which may be unreachable in some regions.

Documentation for **[SMProxy](https://smproxy.io)** — a VPN client for VLESS, Reality,
VMess, Trojan, Shadowsocks and WireGuard/AmneziaWG. iOS, iPadOS, macOS, Apple TV,
Android, Android TV, Windows and Linux.

**Read it online: [smproxy.gitbook.io/smproxy](https://smproxy.gitbook.io/smproxy/)** — the
documentation site is built from this repository, with search and one page per topic.

| Section | For whom |
|---|---|
| [Developer documentation](https://smproxy.gitbook.io/smproxy/dev-docs) ([`developers/`](developers/)) | **Subscription providers and panel developers** — subscription formats, HTTP headers, deep links, routing profiles, WireGuard/AmneziaWG parameters, encrypted values |
| [App settings](https://smproxy.gitbook.io/smproxy/settings) ([`app/`](app/)) | **Users** — every setting in the app, what it does, which platforms have it, and system requirements |

The same content is also kept as two single files, [DEVDOCS.md](DEVDOCS.md) and
[APPDOCS.md](APPDOCS.md), for anyone who prefers one long page.

## Use with an AI assistant

The documentation site runs its own MCP server, so an assistant can search these docs and
quote the exact page.

**Claude Code:**

```
claude mcp add --transport http smproxy-docs https://smproxy.gitbook.io/smproxy/~gitbook/mcp
```

**Cursor, Codex and other MCP clients:**

```json
{ "mcpServers": { "smproxy-docs": { "url": "https://smproxy.gitbook.io/smproxy/~gitbook/mcp" } } }
```

Without MCP, point the assistant at
[llms-full.txt](https://smproxy.gitbook.io/smproxy/llms-full.txt) — the whole documentation
in one file. An index of every page is at
[llms.txt](https://smproxy.gitbook.io/smproxy/llms.txt), and any page can be fetched as
Markdown by adding `.md` to its address.

Then ask it things like "which subscription headers does SMProxy support?", "show me the
deep-link format for importing a subscription", or "which AmneziaWG parameters work on a
0.2.13 server?" — it will answer from these files rather than from guesswork.

## Downloads

Apps and release notes: **[smproxy/smproxy-binary](https://gitlab.com/smproxy/smproxy-binary)** · GitHub mirror: **[smproxy-binary/releases](https://github.com/SMProxy/smproxy-binary/releases)** (all builds via [generic packages](https://gitlab.com/smproxy/smproxy-binary/-/packages), current versions in `versions.json`)

---

© 2026 SMProxy App · RB Media FZC LLC

## SEO metadata

Each RU/EN Markdown page in `docs/` has a specific `description` in its YAML front matter. Use a `title` override when a short heading would be ambiguous in search results. Keep the visible page content and metadata consistent.

`scripts/seo.py` preserves self-canonical URLs, makes language alternates absolute, adds the default RU language fallback, Open Graph/Twitter metadata and WebSite/BreadcrumbList JSON-LD. `docs/robots.txt` points crawlers to the generated sitemap. Page URLs remain unchanged.

Validate locally with:

```sh
mkdocs build --strict --site-dir public
python3 scripts/gen_llms.py public
python3 scripts/check_seo.py public
```

The CI check covers every sitemap page: unique titles/descriptions, self-canonical URLs, reciprocal RU/EN language links, social metadata and structured-data URLs. It prevents a new page silently inheriting a generic description.

Public documentation is maintained on [GitLab](https://gitlab.com/smproxy/docs) and mirrored to [GitHub](https://github.com/SMProxy/docs). Production documentation remains at [docs.smproxy.io](https://docs.smproxy.io).
