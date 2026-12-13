# SMProxy — Developer Documentation

> Integration guide for subscription providers and panel developers. Kept in sync with the
> documentation site at https://docs.smproxy.io — that site is the source of truth.


## Overview

SMProxy App is a **free cross-platform client** for Vless/Reality, VMess, Trojan, Shadowsocks, Socks, WireGuard, AmneziaWG, Hysteria 2, TUIC v5 and AnyTLS, built on the Xray core. The app **does not provide servers** and **is not a VPN service** — the user imports a subscription (config) from a provider and connects. Available on iOS, iPadOS, macOS, Apple TV, Android, Android TV, Windows and Linux.

It's a universal client: it imports a config and connects. Everything else — branding, routing, expiry, statistics — is determined by what the **provider** returns in the subscription response and by the provider account settings.

📘

**Reading these docs with an AI assistant**

This documentation is published as a machine-readable source, so Claude Code, Cursor, Codex and other MCP clients can read the real header formats and deep links instead of guessing them.

```
claude mcp add --transport http smproxy-docs "https://provider.smproxy.io/provider/mcp?lang=en"
```

[Setup for other clients →](ai-assistants.md)

---

## Pricing — everything is free right now

SMProxy App is in active development and open testing, so **all features are free right now** and will stay that way for a long time: subscription import, all section-04 headers, device-bound (`addhw`) and encrypted (`crypt1`) links, auto-update, kill-switch, split-tunnel, themes, statistics and messages/push. There are no paid plans and no locked features.

✓Subscription import

✓All response headers

✓addhw & crypt1

✓Auto-update

✓Kill-switch

✓Split-tunnel

✓Themes

✓Statistics

✓Messages / push

🌱
In the future, once the project leaves the testing stage, some features may change. We'll announce any changes openly and in advance — what's available now will stay free for the whole beta period.

### Provider-controlled fields

Locked keys are provider-controlled branding/behaviour (site/Telegram buttons, renewal UI, `fallback-url`, migration and `hide-settings`). They apply only when the response contains `providerid` and the provider account is active.

If the provider is not active (no `providerid`, unknown, or inactive account), these fields are force-reset on every update (so a foreign/stale provider can't swap buttons or fallback). They're restored as soon as the provider is active again.

**Not gated** (always work): `profile-title`, `s-title`, `profile-update-interval`, `subscription-userinfo`, `announce`, `support-url`, `profile-web-page-url`, `providerid`, `geoipurl`/`geositeurl`.

---

## What needs an active Provider ID

One place to check instead of hunting for the 🔒 marks. **Active** means the Provider ID sent with the subscription belongs to a provider account that is currently active. Without it the keys in the first table are simply ignored — the subscription itself keeps working.

### 🔒Requires an active Provider ID

| Capability | Keys and purpose |
|---|---|
| App settings | `s-settings` — all keys, including autostart/autoconnect. [Contract and complete registry](provider-settings.md). |
| Provider bypass and DNS | `s-fragment`, `s-noise`, `s-noises`, `s-resolve`, `s-dns`; compatible `fragmentation-*`, `noises-*`, `server-address-resolve-*`. User-selected local settings do not require a Provider ID. |
| Migration and fallbacks | `new-url`, `new-domain`, `fallback-url`, `fallback-domains`. Migration requires the active provider identifier in the response. |
| Provider buttons | `s-siteurl`, `s-sitename`, `s-tgbot`, `x-tgbot` — website and Telegram. |
| Server list | `sort-order` — ordering; `serverDescription` — additional server description. |
| Banner text and button | `banner-text`, `banner-button-text`, `banner-button-url`. Compatible names: `sub-info-text`, `sub-info-button-text`, `sub-info-button-link`. |
| Banner colors | `banner-bg-color`, `banner-button-color` — `#RRGGBB`; compatible `sub-info-color` selects the background. |
| Additional contacts | `announce-url` — announcement link; `support-email` — support email. Plain `announce` and `support-url` work without an active Provider ID. |
| Text sizes | `s-fonts`: `text`, `subscription-name`, `server-name`, `protocol`. Appearance overrides apply only to this subscription. |
| Density and spacing | `s-layout`: `density`, `card-padding-x`, `card-padding-y`, `info-gap`, `server-padding-y`, `server-gap`, `card-gap`. Applies only to this subscription. |
| Renewal and expiry UI | `sub-expire`, `s-showexpire`, `sub-expire-button-text`, `sub-expire-button-link-site`, `sub-expire-button-link-tg`, compatible `sub-expire-button-link`; `notification-subs-expire` controls alerts. The ordinary expiry date from `subscription-userinfo` requires no Provider ID. |
| Hiding settings | `hide-settings`, compatible `hide-url` — provider-requested URL/config visibility. This is separate from protection of an imported encrypted link. |
| Per-app VPN — Android | `per-app-proxy-enable`, `per-app-proxy-mode`, `per-app-proxy-list`, `per-app-proxy-list-set`, `per-app-proxy-list-invert`. Other platforms do not apply these keys. |
| Technical captions | `s-hide-protocol`: `1` hides protocol/transport captions, search and filter categories; `0` restores them. Names, countries and connection rules are preserved. |

### ✓Works with or without a Provider ID

| Key or capability | Note |
|---|---|
| Import and connections | HTTP/HTTPS subscriptions, text/Base64, supported server links and JSON; protocols, user-created chains and automatic selection do not require a Provider ID. |
| `profile-title`, `s-title`, compatible `subscription-name` | Subscription name. Every HTTP/HTTPS source remains a separate refreshable subscription, even without these keys and with only one server. |
| `profile-update-interval` | Refresh interval in hours. |
| `profile-web-page-url`, compatible `homepage` | Profile/account web page. Separate from provider-controlled `s-siteurl` / `s-sitename`. |
| `announce` | Announcement text. Clickable `announce-url` needs an active Provider ID. |
| `support-url` | Support link. Separate from `support-email`. |
| `subscription-userinfo` | Usage, quota and ordinary expiry date. `total=0` means unlimited. |
| `subid` | Stable subscription identifier. |
| `routing`, `autorouting`, `routing-update-url`, `routing-update-interval`, `routing-profile` | Routing profiles, including deep-link commands. Compatible `routing-enable` follows the same semantics and requirements. |
| `s-reconnect-on-update` | Reconnect after updating the connected server; overrides the local setting. |
| `s-reality-disable-pq` | REALITY ML-KEM compatibility setting. |
| `geoipurl`, `geositeurl` | Geo database sources from subscription responses. |
| Local appearance | User-selected theme, text sizes, density and spacing. Only provider-supplied `s-fonts` / `s-layout` / `s-actions` overrides need an active Provider ID. |

Active Provider ID status is checked for the particular subscription. Unknown or inactive IDs do not authorize provider overrides; importing and connecting still work. Fields with inactive-provider clearing lose their old values; other fields follow their individual documented behavior.

The active-provider requirement is the same across supported delivery channels: HTTP headers, `#key: value` body lines and the provider portal. This does not mean every key is supported in every channel. In particular, send Android `per-app-proxy-*` values as subscription HTTP response headers.

Formats, values and examples: [metadata, banners and appearance](subscription-metadata.md), [panel setup](panel-setup.md), [setting ownership](two-channels-one-rule-who-set-a-value-can-clear-it.md).

---

## Adding a subscription

Three import methods:

🔗

**Subscription link**

Paste an https://… link — the server returns the config body and headers.

📷

**QR code**

Scan a QR encoding a URL or an smproxy:// deep-link.

⚡ **Deep-link**

An smproxy://… link opened from a browser/message or pasted into the add form — resolved on all platforms.

The subscription body can be a list of `vless://…`, base64links, a base64 blob, JSON configs — or a **plain WireGuard / AmneziaWG `.conf`** (`[Interface]` / `[Peer]`, exactly the text the official client takes; all AmneziaWG parameters are honoured). A `.conf` body yields one server; the URL can be anything that serves the text (a panel endpoint, a static file, a paste). All routing, branding and expiry arrive in the **response headers** (section 04).

---

## Import a Base64-encoded link

**Available in Apple 3.0.13 (399) for iOS, iPadOS, macOS and tvOS; Android 3.0.1 (531); Windows/Linux 2.0.2 (279).**

Paste the complete encoded string into **Add subscription**, either as plain Base64 or with the `base64:` prefix. The decoded content must be a complete subscription URL (`https://…`) or server link (`vless://…`, `vmess://…`, `wireguard://…` and other supported protocols). SMProxy then uses the usual subscription or single-server import flow.

Standard Base64 and URL-safe Base64 are accepted, including omitted `=` padding and line breaks. The actual server parameters are preserved. Base64 is an encoding, not encryption; wrapping a protected SMProxy link does not remove its protection. Invalid strings are not treated as usable links.

You can also paste Base64 containing a complete server list with body metadata (`#profile-title:`, traffic limits and other supported headers). SMProxy imports every server into a local subscription and applies the same metadata rules as for a downloaded subscription. A list pasted without a URL cannot update automatically; its original body is saved locally. A custom name entered in the import dialog takes precedence over the body title.



## Subscription metadata

The subscription endpoint response is the **body** (server list) plus **metadata** (branding, expiry, updates). Metadata can be delivered **two ways**, and the client reads both.

**A.** HTTP response header

`Profile-Title: My VPN`

**B.** Comment line in the body

`#profile-title: My VPN`

★ **The HTTP header wins.** A `#key: value` line in the body is used only if there's no header of the same name. This lets you deliver metadata when you can't set headers (static hosting, Telegram files, etc.).

⇄ **On/off values.** Any header that switches a feature on or off accepts a family of equivalents, case-insensitive: `1` / `on` / `true` / `yes` all mean *enabled*, and `0` / `off` / `false` / `no` all mean *disabled*.

⚠ **Bypass features: your setting wins over the user's.** For all four bypass headers — `s-fragment`, `s-dns`, `s-noise`, `s-resolve` — the value you send takes precedence over the user's own toggle, `off` included. The user's toggle only applies when you send nothing at all. This is deliberate: these parameters have to match what your server expects, and a user switching them on their own would simply break the connection.

### Live subscription updates

A provider can change a subscription's bypass settings and routing **without waiting for the next subscription re-fetch**: changes made in the provider account reach online devices within minutes and are applied without reconnecting — new values take effect on the next connect. The same rules apply as for the HTTP headers above — in particular, they are honored only while the provider is **active**. The delivery mechanism is internal to the app: nothing needs to be implemented on the subscription endpoint.

### Body line syntax

- Starts with # , then a key [A-Za-z0-9-]+ , then the value.

- The colon is optional — #profile-title My VPN also works.

- The key is case-insensitive.

- The first occurrence of a key wins; duplicates are ignored.

- The body is scanned both as-is and after full base64 decoding — it works for plain text and for a single base64 blob (the usual vless-link format).

- A body that starts with `[Interface]` is treated as a WireGuard / AmneziaWG `.conf` before any JSON or base64 detection (Android 449, iOS / macOS / tvOS 331, desktop 218 and later).

- Only the keys in the table below are read from the body; lines with other keys are ignored.

**base64 for non-ASCII (e.g. Cyrillic)**

Text fields can be encoded by prefixing `base64:` — works in both header and body. Applies to `profile-title`, `s-title`, `announce`, `sub-expire-button-text`.
`#profile-title: base64:TXkgVlBO → “My VPN”`

### Keys

Unless an exception is stated for a key, it works both as a header `Key: value` and as a body line `#key: value`. **All free.** Provider overrides marked 🔒 require an active Provider ID.

### Branding & links

| Key (header / #body) | Purpose |
|---|---|
| `profile-title / s-title`🔒 | Subscription title (text or base64:) |
| `s-sitename`🔒 | Provider/site name |
| `s-siteurl`🔒 | Provider website URL |
| `s-tgbot / x-tgbot`🔒 | Telegram bot/channel link |
| `support-url`🔒 | Support link |
| `announce`🔒 | Announcement banner text (text or base64:), up to 5 lines — longer text is ellipsized |
| `announce-url`🔒 | Makes the announcement clickable — opens this URL |
| `support-email`🔒 | Support email — adds an “Email support” button to the subscription card |
| `profile-web-page-url`🔒 | Provider web page |

### Subscription status & renewal

| Key (header / #body) | Purpose |
|---|---|
| `subscription-userinfo`🔒 | upload=…; download=…; total=…; expire=… (quota + expiry epoch) |
| `sub-expire / s-showexpire`🔒 | Show expiry status |
| `sub-expire-button-text`🔒 | Renewal button label (text or base64:) |
| `sub-expire-button-link-site`🔒 | Renewal button → website |
| `sub-expire-button-link-tg`🔒 | Renewal button → Telegram |
| `notification-subs-expire`🔒 | 1 — send “subscription expires in N days” notifications, starting 3 days before expiry. Independent of sub-expire / s-showexpire (does not control the renewal buttons and does not depend on them). Absent = no notifications. Also accepted as #notification-subs-expire: 1 in the body. |

### Updates & data

| Key (header / #body) | Purpose |
|---|---|
| `profile-update-interval`🔒 | Subscription auto-update interval (hours) |
| `fallback-url`🔒 | Complete backup subscription URL; tried after fallback-domains. Requires an active Provider ID. |
| `geoipurl / geositeurl`🔒 | GeoIP / GeoSite database sources (section 07) |
| `sort-order`🔒 | Order of servers in the list: ping (fastest first, by measured latency — unmeasured go last), name (alphabetical) or none (as sent, the default). Unknown values are treated as none. |

### Migration & access

| Key (header / #body) | Purpose |
|---|---|
| `new-url`🔒 | Fully replace the subscription URL (migration) — see below |
| `new-domain`🔒 | Replace only the URL host: host or host:port (safe for personal links). Can also be driven from the provider portal without touching your panel — see section 05b |
| `fallback-domains`🔒 | Backup hosts, comma-separated. If the subscription host stops answering, the app tries these in order, keeping each user's own path and token. Unlike new-domain this changes nothing permanently — a way out when your main address is blocked, not a migration. Set it from the provider portal or send it yourself (section 05b) |
| `hide-settings`🔒 | Hides the subscription URL and its config from the user — full details in section 04b. 1 hides, 0 un-hides; an absent header changes nothing. |

### Identification

| Key (header / #body) | Purpose |
|---|---|
| `providerid / s-providerid`🔒 | Provider ID (section 05). The s- variant is preferred; also read from the URL ?providerid= |
| `subid`🔒 | Stable subscription ID — lets you change the subscription URL without your users ending up with duplicates (section 05a) |

### Bypass

| Key (header / #body) | Purpose |
|---|---|
| `s-noise`🔒 | Noise packets before the handshake — junk traffic sent ahead of the connection so DPI can't recognise its start. Works alongside s-fragment (they share the same egress). on / 1 uses the defaults (rand, packet 50-100, delay 10-20); off / 0 disables. Full form: type=rand;packet=50-100;delay=10-20, or positional rand,50-100,10-20; type is rand, str or hex. → full details in section 08 |
| `s-resolve`🔒 | Pre-resolve the server address over DoH before the tunnel comes up — for networks where the local DNS forges the answer for your node’s domain. on / 1, off / 0, or a resolver URL with an optional bootstrap IP. → full details in section 08 |
| `s-reconnect-on-update` | Reconnect an active VPN after the connected server changes on subscription refresh. Boolean; defaults to the local switch (enabled). HTTP/body/URL; no Provider ID required. |
| `s-reality-disable-pq` | REALITY only: remove X25519MLKEM768, keep the selected fingerprint. HTTP/body/URL; boolean; default false; no Provider ID required. See the REALITY compatibility section. |
| `s-fragment`🔒 | TLS ClientHello fragmentation against SNI-based DPI (full reference — section 08). |
| `s-dns`🔒 | DNS-over-HTTPS inside the tunnel: on / 1 — the built-in default resolver (doh.ffmuc.net); a URL — that resolver; off / 0 — disable. → full details in section 08 |

🔒 Locked keys work **only with an active provider** — [see the full list](#what-needs-an-active-provider-id).

### Per-app proxy (Android) — `per-app-proxy-*`

Drive the user's "Proxy for apps" screen from the subscription — the same keys Happ uses, so one panel serves both apps. Android only: iOS/macOS/tvOS and desktop have no per-app routing and ignore these keys.

| Key (HTTP response header) | Purpose |
|---|---|
| `per-app-proxy-enable`🔒 | `1` / `0` — turn the feature on or off. `1` without a mode keeps the user's current mode (bypass if it was off). |
| `per-app-proxy-mode`🔒 | `off` · `on` — only the listed apps go through the tunnel · `bypass` — the listed apps go around the tunnel, everything else through it. |
| `per-app-proxy-list`🔒 | Package names, comma-separated, **added** to the user's selection. Apps not installed yet are kept and picked up on the first connection after they appear. |
| `per-app-proxy-list-set`🔒 | Same format, but **replaces** the selection entirely. |
| `per-app-proxy-list-invert`🔒 | Same format; selects **every installed app except** the listed ones. |

Lists accept `,` `;` or whitespace as separators and the `base64:` prefix. A given set of values is applied **once**: the app remembers what it applied, so users can still adjust the selection by hand and a routine refresh won't undo them — send different values to push a new selection. Changes take effect on the next connection (Android fixes the app set when the tunnel starts).

```
per-app-proxy-enable: 1
per-app-proxy-mode: bypass
per-app-proxy-list: ru.sberbankmobile,ru.alfabank.mobile.android,com.idamob.tinkoff.android,ru.yandex.yandexmaps
```

### Provider banner — `banner-*`

A banner on the subscription card, shown **only while the provider id is active** (INCY-compatible). Colors must be `#RRGGBB` — anything else is ignored and the app's own theme color is used. The button caption color is picked automatically from the button's brightness, so it stays readable on light and dark backgrounds alike.

| Header | Value & purpose |
|---|---|
| `banner-text`🔒 | text or `base64:` — banner body, up to 5 lines |
| `banner-button-text`🔒 | text or `base64:`, ≤ 25 characters — button caption |
| `banner-button-url`🔒 | a URL or a deep link — where the button leads |
| `banner-bg-color`🔒 | `#RRGGBB` — banner background |
| `banner-button-color`🔒 | `#RRGGBB` — button background |

### Bypass parameters at a glance

A summary of the four bypass headers — the detailed reference for each is in section 08.

| Header | Values |
|---|---|
| `s-fragment` | `on` \| `off` \| `packets=<tlshello\|1-3\|all>;length=<min-max>;interval=<min-max>[;maxsplit=<n>]` · default when only `on` is sent: `packets=tlshello;length=50-100;interval=10-20` |
| `s-noise (`s-noises`)` | `on` \| `off` \| `type=<rand\|str\|hex>;packet=<value>;delay=<min-max>` · default when only `on` is sent: `type=rand;packet=50-100;delay=10-20` |
| `s-resolve` | `on` \| `off` \| `<doh-url>[;ip=<bootstrap>][, …]` · default when only `on` is sent: the built-in resolver |
| `s-dns` | `on` \| `off` \| `<doh-url>` · default when only `on` is sent: the built-in resolver (doh.ffmuc.net) |

### Compatibility with INCY / Happ header names

If you already configure another client, the app also understands their atomic keys and folds them into the equivalent setting. **Our `s-*` header always wins** — the keys below are read only when the matching `s-*` header is absent. `*-enable: 0` means explicitly off.

| Their keys | Mapped to |
|---|---|
| `fragmentation-enable · fragmentation-packets · fragmentation-length · fragmentation-interval · fragmentation-maxsplit` | `s-fragment` |
| `noises-enable · noises-type / noises-packet-type · noises-packet · noises-delay · noises-rand` | `s-noise` |
| `server-address-resolve-enable · server-address-resolve-dns-domain · server-address-resolve-dns-ip` | `s-resolve` |

`noises-rand: <n>` becomes `type=rand;packet=<n>`. `noises-rand-range` is not supported.

**Where a value can come from, and what wins:** 1) the HTTP response header — highest priority; 2) a `#key: value` line in the body (and, for routing commands, a bare `*://routing/…` line) — used when the header is absent; 3) the app's own setting — when the provider sends nothing. For the four bypass headers the provider's value wins over the user's toggle, `off` included.

Text values accept plain UTF-8 or a `base64:` prefix; any header value may also arrive `crypt1/`-encrypted.

### URL migration: `new-url` / `new-domain`

Re-point the saved subscription URL — the provider can move without the user having to re-add the subscription.

- `new-url` — replaces the whole URL (any format), the same for all subscriptions.

- `new-domain` — changes only the host (scheme, port, path, query are kept); each subscription keeps its own path/token — safe for personal URLs. If both are sent, `new-url` wins.

Applies only if the same response contains `providerid` AND that provider account is active. All local subscriptions with that providerId are migrated. The `locked` flag is preserved: a subscription from `crypt1`/`addhw` stays locked on the new URL.

### Compatibility aliases (Happ / INCY)

Headers other clients use are read as their SMProxy counterparts when the SMProxy header is absent — a panel written for Happ or INCY works without changes. Aliases are accepted both in HTTP headers and in the `#key: value` body form.

| Other client sends | Read as |
|---|---|
| `subscription-name` | `profile-title` — INCY fallback name |
| `content-disposition: attachment; filename="x.txt"` | `profile-title` — filename without `.txt` / `.yaml` / `.yml`; lowest priority |
| `homepage` | `profile-web-page-url` — INCY |
| `hide-url` | `hide-settings` — `1`/`true` hides, `0`/`false` un-hides |
| `sub-info-text` | `banner-text` — Happ “advanced announcements”; `0` = no banner |
| `sub-info-button-text / sub-info-button-link` | `banner-button-text` / `banner-button-url` |
| `sub-info-color (red · blue · green)` | `banner-bg-color` — mapped to a hex colour |
| `sub-expire-button-link` | `sub-expire-button-link-tg` for `t.me` / `tg://`, otherwise `sub-expire-button-link-site` — Happ single-link form |
| `routing-enable: 0` | `routing: routing/off` — Happ “disable routing” |
| `subscription-userinfo: 0` | header absent — INCY “hide the traffic block” |
| `expire=<milliseconds> in subscription-userinfo` | seconds — values above 32 000 000 000 are treated as ms |

The SMProxy header always wins when both are present.

---

## Fallback subscription URL — fallback-url

`Fallback-Url` supplies a complete backup URL for fetching the same subscription. Supported on Android, iOS/iPadOS, macOS, tvOS, Windows and Linux.

```http
S-Providerid: YOUR_PROVIDER_ID
Fallback-Domains: backup1.example.com, backup2.example.com
Fallback-Url: https://backup.example.com/sub/USER_TOKEN
```

When loading the primary URL fails, the client tries addresses in this order:

1. The saved primary subscription URL.
2. Hosts from `Fallback-Domains`, in their listed order, keeping the primary URL's path, query and user token.
3. The complete URL from `Fallback-Url`.

A successful fallback refresh does not itself replace the saved primary URL. Permanent migration is controlled separately by `new-url` / `new-domain`.

**Requires an active Provider ID.** Send `providerid` or `s-providerid` in the subscription response; fallback metadata is retained and applied only while that provider is active. The client must receive and save the backup addresses in a successful response before the primary address becomes unavailable.

The body-comment form is also supported:

```text
#fallback-url: https://backup.example.com/sub/USER_TOKEN
```

The HTTP header takes priority over the body comment. Supply this user's backup subscription URL, including their token. If both the saved subscription and a fallback response contain `subid`, different values cause the client to reject that fallback response.


## Request headers (client → server)

Every native app subscription fetch carries these headers, so a panel can identify the device and bind a subscription to it (a routing-profile download carries only the `User-Agent`; geo-database downloads carry none):

| Header | Value |
|---|---|
| `X-Hwid` | **Stable device id**. Computed once on first launch and never changes afterwards — not on app updates and not on reinstall. Shown in the app’s About screen; it is what `addhw` links compare against. Each client app has its own HWID scheme, so a device bound in another client is a different HWID for the panel. |
| `X-Device-Os` | `Android` · `iOS` · `macOS` · `tvOS` · `Windows` · `Linux` |
| `X-Ver-Os` | OS version string — e.g. `16`, `18.6`, `10.0.26200` |
| `X-Device-Model` | Device model — e.g. `SM-S942B`, `iPhone16,2`, `PC` |
| `X-Device-Locale` | `ru_RU` etc. — device language and region |
| `X-App-Version` | `2.0.5 (422)` — marketing version + build in one string |
| `X-App-Build` | `422` — build number alone — the value to gate on (Android 423+, Apple 313+, desktop 199+; older builds send only `X-App-Version` and the `User-Agent`) |
| `User-Agent` | `SMProxy/<version>/<build>-<OS>` — e.g. `SMProxy/2.0.5/422-Android`. Use it when you want to serve different content to different builds |

All header names are case-insensitive.

### `User-Agent` — one format on every platform

```
SMProxy/<marketing version>/<build>-<OS>
```

| Platform | Example |
|---|---|
| Android | `SMProxy/2.0.5/422-Android` |
| Android TV | `SMProxy/2.0.6/506-AndroidTV` |
| iOS / iPadOS | `SMProxy/2.0.9/312-iOS` |
| macOS | `SMProxy/2.0.9/312-macOS` |
| tvOS | `SMProxy/2.0.9/312-tvOS` |
| Windows | `SMProxy/2.0.2/198-Windows` |
| Linux | `SMProxy/2.0.2/198-Linux` |

It is sent on every subscription fetch and whenever a routing profile is downloaded by URL. **The build number is what you gate on** — the third segment grows on every release and never repeats, while the marketing version can stay the same across several builds. A panel that serves different content to different builds should parse it like this:

```
^SMProxy/[^/]+/(\d+)-(AndroidTV|Android|iOS|macOS|tvOS|Windows|Linux|BrowserChromium|BrowserEdge|BrowserFirefox)$
```

From Android build 506, TVs and TV boxes send the `-AndroidTV` suffix; phones and tablets keep `-Android`. TV detection uses television UI mode or the Leanback/television system features. Older builds also sent `-Android` on TVs. `X-Device-Os` remains `Android`; use `User-Agent` to distinguish TVs.

---

## Browser extension: User-Agent and installation ID

Starting with extension 0.1.6 (build 6), subscription requests send `X-Hwid: smpb-<UUID>` and `User-Agent: SMProxy/<version>/<build>-BrowserChromium`, `-BrowserEdge`, or `-BrowserFirefox`. External IP checks use this User-Agent too, but do not send `X-Hwid`. Ordinary web pages retain their browser User-Agent and do not receive this identifier.

The extension's `X-Hwid` is a random installation identifier for one browser profile, not a hardware HWID or the SMProxy app's device ID. It survives extension updates and browser restarts. Clearing extension data, uninstalling, or using another profile creates a new ID. It is not synced between browsers. Providers can count installations against subscription limits, but this is not protection against limit evasion. Browsers do not provide a hardware HWID; the extension does not invent a device model or OS version.

Examples: `SMProxy/0.1.6/6-BrowserChromium`, `SMProxy/0.1.6/6-BrowserEdge`, `SMProxy/0.1.6/6-BrowserFirefox`. Extension build numbers are independent of native app builds; compare versions within the same client family. Use `(?i)^SMProxy/` for general detection. Standalone extension support is limited to HTTP/HTTPS and SOCKS; other protocols require a compatible app. These headers do not imply support for all native client features.

Version 0.1.1 used the ordinary browser User-Agent without an installation ID.

## Browser extension: User-Agent and installation ID

Starting with extension 0.1.6 (build 6), subscription requests send `X-Hwid: smpb-<UUID>` and `User-Agent: SMProxy/<version>/<build>-BrowserChromium`, `-BrowserEdge`, or `-BrowserFirefox`. External IP checks use this User-Agent too, but do not send `X-Hwid`. Ordinary web pages retain their browser User-Agent and do not receive this identifier.

The extension's `X-Hwid` is a random installation identifier for one browser profile, not a hardware HWID or the SMProxy app's device ID. It survives extension updates and browser restarts. Clearing extension data, uninstalling, or using another profile creates a new ID. It is not synced between browsers. Providers can count installations against subscription limits, but this is not protection against limit evasion. Browsers do not provide a hardware HWID; the extension does not invent a device model or OS version.

Examples: `SMProxy/0.1.6/6-BrowserChromium`, `SMProxy/0.1.6/6-BrowserEdge`, `SMProxy/0.1.6/6-BrowserFirefox`. Extension build numbers are independent of native app builds; compare versions within the same client family. Use `(?i)^SMProxy/` for general detection. Standalone extension support is limited to HTTP/HTTPS and SOCKS; other protocols require a compatible app. These headers do not imply support for all native client features.

Version 0.1.1 used the ordinary browser User-Agent without an installation ID.

## Appearance — subscription text sizes

Theme selection is at the top of Appearance. Reset text sizes restores the global font defaults; Reset spacing sits above the density controls. Resetting these preferences preserves subscriptions and their active provider’s appearance overrides.

Available from Android 562, Apple 3.0.35 (427), and Windows/Linux 313. Four sizes can be adjusted independently from **60–120%**: general card text, subscription names, server names, and protocol labels. The selected server label on Home also follows the server-name size. Defaults: general text 100%, names 90%, protocol labels 95%.

Providers can supply these values in metadata for **that subscription only**. An **active Provider ID** is required. Overrides never write to the user's global preferences or change another subscription.

```http
s-fonts: {"text":80,"subscription-name":85,"server-name":80,"protocol":70}
```

In a server-list body use the same value after `#s-fonts: `. Plain responses, Base64 lists and `crypt1`-encrypted metadata values are supported like other headers. Provider-panel delivery uses the same key in provider-panel settings.

| JSON field | Scope |
|---|---|
| `text` | General text in this subscription's card and server rows, including traffic, expiry, update time and contacts |
| `subscription-name` | Subscription name |
| `server-name` | Server names in lists and the selected server label on Home |
| `protocol` | Protocol and transport labels |

Values must be **numeric percentages**, such as `80`, not `0.8` or the string `"80"`. The inclusive range is 60–120. Unknown fields, wrong types, out-of-range values and malformed JSON are ignored. Missing fields inherit the user's local preference. `text` sets the general scale; the other fields additionally scale their respective labels. System font enlargement remains respected and touch targets do not shrink.

When the subscription response stops sending `s-fonts`, local preferences apply again unless the value belongs to provider-panel delivery. provider-panel settings follows the existing ownership rule: the panel clears only values it set. Overrides are not applied while the Provider ID is absent or inactive.


## Server description

A per-server caption shown under the server name **in addition to** the default protocol label (`VLESS | TCP | Reality`). Use it to say something the label can't — *Netflix / streaming*, *for gaming*, *10 Gbps*. Unlike the keys above it is not sent per subscription: it rides with each individual server.

🔒 **Honored only while the provider id is active** — the same gating as `s-fragment` and `s-dns`. Without an active provider id the app falls back to the protocol label.

| Rule | Value |
|---|---|
| `serverDescription` | Field name |
| **base64** | Encoding in links (plain text in JSON configs) |

### In share links

Inside the `#fragment`, after the title, separated by `?`:

```
vless://uuid@host:443?security=reality&type=tcp#🇳🇱 Netherlands?serverDescription=TmV0ZmxpeCAvIHN0cmVhbWluZw==
```

The same syntax works for `vless://`, `trojan://`, `ss://` and `socks://`.

### In vmess links

A field inside the base64-encoded JSON body:

```
{ "ps": "🇳🇱 Netherlands", "add": "host", "port": "443", "serverDescription": "TmV0ZmxpeCAvIHN0cmVhbWluZw==" }
```

### In JSON configs

Inside a `meta` object next to `remarks` — here the value is **plain text**, not base64:

```
{
  "remarks": "🇳🇱 Netherlands",
  "meta": { "serverDescription": "Netflix / streaming" },
  "outbounds": [ … ]
}
```

In links, a value that isn't valid base64, or decodes to nothing, is ignored — the server keeps its protocol label rather than showing broken text.

---

## Subscription ID — `subid`

**What it solves.** When you hand a user a *new* subscription URL — a domain migration, a re-issued token, a move to another panel — the app has no way to tell it is the same subscription. It adds a second entry and the user ends up with two copies of the same thing.

Send a `subid` and that stops happening: the app treats a matching `subid` as **the same subscription**, replaces its URL with the new one and refreshes its servers in place.

**Where it can come from (any one — same rules as the other metadata)**

1. HTTP header — `subid: my-sub-42`
2. Body comment — a line `#subid: my-sub-42` in the subscription body
3. URL query — `…?subid=my-sub-42`

An HTTP header wins over a body comment, which wins over the URL. **Format:** letters, digits, `-`, `_` and spaces (`[A-Za-z0-9 _-]+`). Anything else is ignored — the value is simply not stored.

| Situation | What the app does |
|---|---|
| Same URL already added | Updates that subscription (unchanged behaviour) |
| New URL, subid matches an existing subscription | Updates that one: new URL + fresh servers, keeps the user's custom name |
| New URL, subid is new or absent | Adds a new subscription (unchanged behaviour) |

**`subid` is optional.** Without it everything works exactly as before — duplicates are detected by URL only. Sending it is simply a way to keep control of your users' entries when your addresses change.

Pick a value that **never changes** for a given user's subscription. It doesn't have to be secret — it is only compared with what the app already has — but it must be stable and unique per subscription. A UUID or your internal subscription id are both fine.

**Example**

`subid: 8f3a91c2-4b77-4c1e-9a02-5e6d1f0b7c33`

Available on all platforms: iOS, Android, macOS, Windows, Linux and Apple TV.

---

## Hiding the subscription URL — `hide-settings`

`hide-settings: 1` stops the subscription URL and its raw content from leaving the device. It puts the subscription into exactly the same state as an encrypted (`crypt1`) or hardware-bound (`addhw`) one — internally the app treats “locked” and “hidden by the provider” as one condition.

### What it blocks

| Blocked | Detail |
|---|---|
| The URL field in the subscription editor | The field is not rendered at all — the user cannot read, copy or change the address |
| “Copy link” in the subscription menu | Removed |
| “View config” | Removed, and the config-export routine itself refuses to return anything even if called from elsewhere in the app |
| Editing the URL through an update | An edit that would change the address is ignored; the name and the routing profile stay editable |

### What keeps working

Connecting, ping, traffic statistics, subscription refresh, the server list, choosing servers, routing profiles, the expiry UI — the user simply cannot see or export the address.

### Values and behaviour

| Value | Effect |
|---|---|
| `1` | Hide. Also clears any pending “unlock” request from the user. |
| `0` | Un-hide — **and also lifts a `crypt1` lock** on that subscription, if the provider set one. This is deliberate: the provider owns the link, so an explicit `0` from an active provider opens the subscription completely. |
| *absent* | Changes nothing — the current state is kept. The flag is **sticky**: set it once and it holds across refreshes until you send an explicit `0`. |

Anything other than `1` or `0` is ignored and logged as “value not recognised” — `on` / `off` / `true` / `false` are **not** accepted here.

Accepted as an HTTP response header, as `#hide-settings: 1` in the body, and from the provider account. **Honored only while the provider id is active** — an inactive or unknown provider cannot hide (or reveal) anything.

---

## Two channels, one rule: who set a value can clear it

The same keys can arrive two ways — in the **subscription response** (an HTTP header or a `#key:` line) and from the **provider account** (applied to online devices within minutes). They follow one rule:

| Situation | Result |
|---|---|
| The key is in the subscription response | Its value wins and the field is marked “set by the subscription” |
| The key is in the provider account | Its value wins over the subscription’s and the field is marked “set by the account” |
| The key is **missing** from the account update, and the field was set **by the account** | The field is **cleared** — you removed it in the panel, so it disappears in the app |
| The key is **missing** from the account update, and the field was set **by the subscription** | The field is **kept** — the account never clears what the subscription set |

In short: **whoever wrote last, wins**, and a value can only be removed by the side that put it there. That is how you take an announcement or a banner down — clear it in the panel and it disappears on the next update; the subscription response keeps whatever it sends.

Fields with no “empty” state — the subscription name, brand links, `hide-settings` — are never auto-cleared; send a new value to change them.

⚠️ This applies to **all** keys, including bypass (`s-fragment`, `s-noise`, `s-resolve`, `s-dns`) and routing: if you set `s-fragment` from the panel and later remove it there, fragmentation switches off on the next update.

---

## Link formats

Everything the client accepts, in one place. All schemes are case-insensitive.

### Server links

| Scheme | Payload |
|---|---|
| `vless:// vmess:// trojan:// ss:// socks://` | Standard share links, as issued by any panel |
| `wireguard:// · amneziawg:// · awg:// · wg:// · vpn://` | base64 of a plain WireGuard .conf — the same text the official client takes — or base64 of xray-style JSON settings |
| `hysteria2:// · hy2://` | Hysteria 2: `hysteria2://<auth>@host:port?sni=…&insecure=0&obfs=salamander&obfs-password=…#name`. TLS over QUIC (ALPN h3) is implied; `obfs=salamander` with `obfs-password` enables Salamander obfuscation. `pinSHA256` (comma-separated SHA-256 of the certificate DER) pins the certificate. From Android 582, Apple 3.0.39 (447) and Windows/Linux 339, explicit `insecure=1` disables certificate verification for this Hysteria 2 server; verification stays enabled by default. JSON uses `streamSettings.tlsSettings.allowInsecure: true`. `ech` (base64 ECHConfigList) and `fp` (uTLS fingerprint) are passed through. Port hopping (`mport`) is supported in Android 566+, Apple 3.0.37 (432)+ and Windows/Linux 319+, including Salamander obfuscation. Android 469+, iOS/macOS/tvOS 2.0.17 (344)+, Windows/Linux 238+. |
| `tuic:// · tuic5://` | TUIC v5: `tuic://<uuid>:<password>@host:port?sni=…&alpn=h3&congestion_control=bbr&udp_relay_mode=native&pinSHA256=…#name` (the v2rayN / sing-box share format). TLS over QUIC; `congestion_control`: bbr · cubic · new_reno; `udp_relay_mode`: native (QUIC datagrams) · quic (streams). `pinSHA256` pins a self-signed certificate — `allow_insecure=1` alone is not supported by the core. TCP and UDP (with fragmentation) are relayed. Android 469+, Windows/Linux 240+, iOS/macOS/tvOS 2.0.17 (346)+; `tuic5://` alias and pasting into the “Add servers” form on iOS: Android 475+, Windows/Linux 246+, Apple 2.0.18 (355)+. |
| `anytls://` | AnyTLS over TLS: `anytls://PASSWORD@vpn.example.com:443/?sni=vpn.example.com&insecure=0#AnyTLS`. Default port: 443. Percent-encode the password and name. Certificate verification is enabled; `insecure=1` disables it only for this AnyTLS server. JSON, Base64, crypt1 and QR import are supported. [Parameters and JSON example](#anytls-and-xray-26119). |

**Base64 is read leniently** — standard and URL-safe alphabets, with or without padding.

A `#fragment` sets the display name (percent-encoded). It may also carry a server description — see section 04a.

### What “View config” shows

The client applies one simple rule: **if the link carries base64, it shows the decoded content; otherwise it shows the link as it is**. So `wireguard://<base64>` displays the readable `.conf`, while `vless://uuid@host:443?…` stays a link — there is nothing to decode. JSON payloads are pretty-printed.

### Subscriptions

A subscription URL may return:

- **plain text** — one link per line;

- **base64** of that same list;

- **JSON** — a full xray config, or a container with several WireGuard/AmneziaWG servers:

```
{"type":"amneziawg","version":1,"servers":[
  {"name":"Germany","config":"<base64 of .conf>"}]}
```

`type` is accepted as `amneziawg`, `awg`, `wireguard` or `wg`. A broken entry is skipped rather than failing the whole subscription.

### Encrypted header values

Header values can be sent in a closed form, so links and settings don't travel around in the open. **Any** subscription header may carry its value encrypted, using the same `crypt1/` prefix as the deep links:

```
routing-update-url: crypt1/<base64>
routing: crypt1/<base64>
autorouting: crypt1/<base64>
s-dns: crypt1/<base64>
s-fragment: crypt1/<base64>
s-resolve: crypt1/<base64>
s-noise: crypt1/<base64>
new-url: crypt1/<base64>
s-siteurl: crypt1/<base64>
```

The client strips the prefix, decrypts the payload and then treats the result exactly as if it had arrived in the clear. **Without the prefix nothing changes** — existing subscriptions keep working untouched. Encryption is **optional and per-header**: a single response can freely mix encrypted and plain values.

**The encryption is exactly the one used by `smproxy://crypt1/…` links** — AES-256-GCM, `nonce || ciphertext || tag`, base64-encoded, under the same shared key. A panel that already issues those links needs no new code: encrypt the value, prefix it with `crypt1/`, and put it in the header.

### Public encryption API

`POST https://provider.smproxy.io/public/crypto-link` — no authentication; accepts JSON or form-urlencoded.

| Request field | Required | Meaning |
|---|---|---|
| `url` | Yes | Original UTF-8 value to encrypt. |
| `type` | No | `crypt1` or `crypt2`. Omit it to use **crypt1**. |

The response contains `type` (the format actually used), `link` (complete import link), and `cryptedPart` (ciphertext only). For a metadata value, concatenate `type + "/" + cryptedPart`. An unknown type returns HTTP 400.

Default request and response:

```http
POST /public/crypto-link
Content-Type: application/json

{"url":"https://example.com/routing.json"}
```

```json
{"type":"crypt1","link":"smproxy://crypt1/<payload>","cryptedPart":"<payload>"}
```

Explicit crypt2:

```sh
curl -X POST https://provider.smproxy.io/public/crypto-link \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com/routing.json","type":"crypt2"}'
```

```json
{"type":"crypt2","link":"smproxy://crypt2/<payload>","cryptedPart":"<payload>"}
```

The equivalent form request is:

```sh
curl -X POST https://provider.smproxy.io/public/crypto-link \
  --data-urlencode 'url=https://example.com/routing.json' \
  --data-urlencode 'type=crypt2'
```

For example, use `routing-update-url: crypt2/<payload>` with the crypt2 response. Local public-key encryption is also available; it does not require the API.

[Encrypted link generator →](https://smproxy.io/link-crypto.html) — public, no sign-in needed. All tools: [Link generators](tools.md).

Both separators are accepted — `crypt1/<base64>` and `crypt1:<base64>` — but **use the slash**: it matches the deep links, so there is one format to remember.

⚠ **This is obfuscation, not secrecy.** The key ships inside every client, so anyone who takes the app apart can read these values. It keeps the profile URL out of plain sight — away from a casual glance at traffic, or from being pasted into a chat — and nothing more. Do not put anything genuinely sensitive behind it.

### Deep links

Two schemes are accepted: **`smproxy://`** (current) and `smartvpn://` (pre-rename, kept working for links already handed out). That applies to **clickable links only** — the OS hands a link to the app registered for its scheme. Inside the `routing` / `autorouting` headers any scheme word is accepted (section 07a).

Besides its own schemes the app is registered for `vpn://` (WireGuard/AmneziaWG links, all platforms) and, on Android 469+ and iOS/macOS/tvOS 2.0.17 (346)+, for `hysteria2://`, `hy2://`, `tuic://` and `tuic5://` — a server link of these kinds opens in SMProxy straight from the browser or a messenger.

| Link | Effect |
|---|---|
| `smproxy://add?url=<encoded URL>` | Add a subscription |
| `smproxy://add/<https://…> · add/<base64 URL>` | Same, path form |
| `smproxy://crypt1/<base64>` | Add from an encrypted payload |
| `smproxy://crypt2/<base64>` | Local public-key encrypted import (Apple460+, Android596+, desktop373+); see crypt2 below. |
| `smproxy://routing/add/<base64\|url>` | Import a routing profile, don't switch to it |
| `smproxy://routing/onadd/<base64\|url>` | Import and activate |
| `smproxy://autorouting/add\|onadd/<url>` | Same, plus keep it updated from that URL |
| `smproxy://routing/off` | Turn routing off |

The payload may also be passed as `?data=<base64>`. For routing links the target may hold the profile JSON, its base64, or another `smproxy://` link — all three resolve.

---

## Routing profiles

A **routing profile** is a full rule set: what goes straight out, what goes through the tunnel and what is blocked, plus optional split-DNS. It answers *“my subscription is a single `vless://` link, so there is no routing inside it”* — the profile carries routing separately from the servers.

★ **Format compatibility.** The profile format is the same one Happ uses, field names included. That's deliberate: profiles travel between apps as links and files, and interoperability beats our own naming.

### The profile

```
{
  "Name": "Bypass RU",
  "GlobalProxy": true,
  "useChunkFiles": true,
  "useTags": ["geoip:ru", "geosite:youtube"],
  "DirectSites": ["geosite:category-ru", "domain:gosuslugi.ru"],
  "DirectIp":    ["geoip:ru", "192.168.0.0/16"],
  "ProxySites":  ["geosite:youtube"],
  "BlockSites":  ["geosite:category-ads-all"],
  "RemoteDNSType": "DoH", "RemoteDNSDomain": "https://doh.ffmuc.net/dns-query",
  "DomesticDNSType": "DoU", "DomesticDNSIP": "77.88.8.8",
  "DnsHosts": { "example.com": "1.2.3.4" },
  "DomainStrategy": "IPIfNonMatch",
  "UpdateUrl": "https://example.com/routing.json",
  "UpdateInterval": 24,
  "LastUpdated": 1756600000
}
```

| Field | Meaning |
|---|---|
| `Name` | Profile name. It is also the update key: importing a profile with the same name replaces the old one instead of creating a duplicate. |
| `GlobalProxy` | Where unmatched traffic goes: true — through the tunnel, false — direct. |
| `useChunkFiles` / `UseChunkFiles` | Default: `false`. Accepts `true`/`false` and strings `"true"`/`"false"`. Passes only categories referenced by rules and `useTags` to the core. Supported on Apple from 2.0.21 (364), Android from 2.0.6 (493); Windows/Linux use full databases. |
| `useTags` / `UseTags` | Default: `[]`. Additional categories with `geoip:` / `geosite:` prefixes, e.g. `["geoip:ru", "geosite:youtube"]`. Effective only with `useChunkFiles: true`; does not create rules. Missing categories are skipped unless required by rules. |
| `DirectSites / ProxySites / BlockSites` | Domains and categories: geosite:ru, domain:example.com, regexp:… |
| `DirectIp / ProxyIp / BlockIp` | IPs, subnets and geoip:ru. |
| `RemoteDNS* / DomesticDNS*` | Split-DNS: the remote resolver answers for proxied names, the domestic one for direct names. Six fields — see “Split-DNS fields” below. |
| `DnsHosts` | Static domain → IP mappings. |
| `DomainStrategy` | Rule matching order: AsIs (default), IPIfNonMatch, IPOnDemand. |
| `FakeDNS` | Accepted for compatibility (true/false, boolean or string as in Happ); the SMProxy core does not use FakeDNS, the value is ignored. |
| `UpdateUrl` | Where to fetch a fresh copy of this profile. With it the profile is self-contained: hand it out as base64 or a file and it still keeps itself up to date. |
| `UpdateInterval` | How often to refresh, in hours. 12…168 (a week); 24 by default. |
| `LastUpdated` | Optional. Unix timestamp of the profile’s last change — number or numeric string, as in Happ. Shown in the profile card and used as a version guard — see below. |

Rules are applied in the order **block → direct → proxy**, and they sit **ahead of** any rules that came with the server config.

`GlobalProxy` and `FakeDNS` are accepted both as JSON booleans and as the strings `"true"` / `"false"` that Happ and INCY emit. Fields other clients add for their own UI — `RouteOrder` — are ignored: SMProxy always applies rules in the order **block → direct → proxy**.

## Optimized geo files: useChunkFiles and useTags

Available on iOS/iPadOS, macOS (Mac Catalyst) and tvOS from **2.0.21 (364)**, and Android/Android TV from **2.0.6 (493)**. Windows and Linux are unchanged and use full databases; these fields have no effect there.

```json
{
  "useChunkFiles": true,
  "useTags": ["geoip:ru", "geosite:youtube"]
}
```

| Field | Default | Meaning |
|---|---|---|
| `useChunkFiles` | `false` | Accepts JSON `true`/`false` and strings `"true"`/`"false"`. Enables trimming before passing geo files to Xray. Alias: `UseChunkFiles`. |
| `useTags` | `[]` | An array of additional categories with mandatory `geoip:` or `geosite:` prefixes. Alias: `UseTags`. Adds categories to the selection; does not create routing rules. Ignored when trimming is disabled. |

The client retains the union of categories referenced by the subscription JSON (routing and DNS), its applied routing profile, active user exclusions, and `useTags`. Attributes such as `geosite:google@cn` retain the complete category with its attributes; Xray applies the attribute filter. Standard `ext:geoip.dat:tag`, `ext-ip:geoip.dat:tag`, and `ext:geosite.dat:tag` references are also included.

The prepared set belongs to the subscription. Switching between its servers reuses that set without cutting or parsing geo files again. Switching subscriptions reuses each subscription's cached set. Changed source content or a changed selection triggers preparation of a new set. All configurations retained in the subscription contribute references, so the set remains usable by every server.

Full originals are cached by source URL and shared between subscriptions using the same URL. Original ETags and SHA-256 values are kept separately from derived files. A fresh original cache is reused for 24 hours. During revalidation of a cached original, an optional adjacent `.dat.sha256` file (64 hexadecimal characters) can avoid downloading unchanged content. Otherwise ETag/HTTP 304 is used when available. Trimming never overwrites the original or its HTTP metadata. Without server hashes or ETags, a freshness check may require downloading the original again.

If the provider database cannot be downloaded or lacks a category required by a rule, the client checks its bundled database. If that also lacks required categories, it offers connection without geo rules, requiring user consent. A missing category referenced **only** in `useTags` is skipped with a diagnostic warning. If trimming fails but the selected full databases are valid and complete, the client uses those full databases.


### Split-DNS fields

| Field | Meaning |
|---|---|
| `RemoteDNSType` | Protocol of the remote resolver: `DoH`, `DoT`, `DoQ` or `DoU` (plain UDP). |
| `RemoteDNSDomain` | Resolver address — a DoH/DoT URL such as `https://doh.ffmuc.net/dns-query`. Empty for plain UDP. |
| `RemoteDNSIP` | Resolver IP. With a `RemoteDNSDomain` it is the **bootstrap address** of that domain — the same role `;ip=…` plays in the `s-resolve` header; without a domain it is a plain UDP resolver. |
| `DomesticDNSType / DomesticDNSDomain / DomesticDNSIP` | The same three fields for the domestic resolver (direct names). |
| `RemoteDns / DomesticDns` | **Legacy** spellings from older Happ/INCY profiles — an alternative to `RemoteDNSIP` / `DomesticDNSIP`. Read only when the new field is absent or empty. Do not use them in new profiles. |

How the resolvers are used:

- **Which resolver answers what.** Remote — names that go through the tunnel, domestic — names routed direct (`DirectSites`). The remote resolver is queried through the tunnel, the domestic one over the physical network.

- **`RemoteDNSDomain` is also the client's own resolver** for its service requests (subscription refresh, profile download) when the subscription sends no `s-resolve`. A routing profile therefore sets DNS for everything, not just for traffic inside the tunnel.

- **Bootstrap.** The `;ip=…` suffix of `s-resolve` does **not** work inside `RemoteDNSDomain` — there is no parsing there, the address would go out with junk at the end. Put the bootstrap address into `RemoteDNSIP`.

- **Fallback chain.** The profile's resolvers go first, then the DNS servers from the connection config itself (their own `domains` / `skipFallback` splits are kept). If every profile resolver is unreachable, resolution falls through to the config's servers.

- **Client support for arrays:** SMProxy from Android 411 / iOS, macOS, tvOS 305 / Windows, Linux 193. Happ, INCY and older SMProxy builds read only the string form — send a string unless you know your users are updated.

**String or array — an SMProxy extension.** `RemoteDNSDomain`, `RemoteDNSIP`, `DomesticDNSDomain` and `DomesticDNSIP` each accept a single string (the classic form, compatible with Happ/INCY) or an array of strings:

```
"RemoteDNSDomain": ["https://dns1.example/dns-query", "https://dns2.example/dns-query"],
"RemoteDNSIP":     ["1.2.3.4", "5.6.7.8"]
```

Order = priority: the core queries resolvers top-down, so the second entry is the fallback for the first. `*DNSIP[i]` is the bootstrap address for `*DNSDomain[i]`; an IP without a paired domain acts as a plain resolver.

### Version guard — `LastUpdated`

When a profile with the same `Name` arrives **automatically** (subscription headers, an `UpdateUrl` refresh, a link), it replaces the stored one **only if its `LastUpdated` is greater**. If either side has no timestamp, the profile is replaced unconditionally. Bump the value whenever you change the profile. Manual imports from the app UI always apply.
[🧩 — **Don't write the JSON by hand** — The builder assembles a profile from plain fields and gives you the JSON, an smproxy://routing/onadd/… link and its QR code. Everything runs in your browser. — Routing builder →](https://smproxy.io/routing-link.html)

### Handing a profile to the user

**By link** — the natural way: from a browser, a message or a QR code.

| Link | Effect |
|---|---|
| `smproxy://routing/add/<base64\|url>` | Import the profile, don't switch to it |
| `smproxy://routing/onadd/<base64\|url>` | Import and activate |
| `smproxy://autorouting/add/<url> · …/onadd/<url>` | Same, plus keep it updated from that URL |
| `smproxy://routing/off` | Turn routing off |

The payload may also be passed as `?data=<base64>`. A URL may return the profile JSON, its base64, or another `smproxy://` link — all three are accepted.

**By subscription header** — the profile arrives with the subscription itself.

| Header | Purpose |
|---|---|
| `routing` | The profile: base64, raw JSON, or a URL to fetch it from. Refreshed together with the subscription. |
| `autorouting` | A URL to fetch the profile from and keep updating on its own schedule. |
| `routing-update-url` | Where to update the profile from — when you don't want UpdateUrl inside the profile itself. |
| `routing-update-interval` | Update interval in hours (12…168). Clamped to that range. |
| `routing-profile` | Which profile this subscription should use, by name. |

A profile arriving from a subscription is **added to the list but not switched on** — the choice stays with the user. These keys work with or without a Provider ID.

**Headers take deep-link commands too.** The value of `routing` / `autorouting` may be a deep-link command — the same forms as the clickable links, with **any scheme word** (`smproxy://`, `happ://`, `yourapp://`): inside a header the word before `://` does not matter.

| Header value | Effect |
|---|---|
| `*://routing/add/<base64\|url>` | Import the profile into the list, **don’t** assign it |
| `*://routing/onadd/<base64\|url>` | Import **and assign** to this subscription |
| `*://autorouting/add/<url> · …/onadd/<url>` | Same, plus keep the profile updated from that URL |
| `*://routing/off` | **Detach the profile from this subscription** — the provider switches its routing off |

The payload may be `crypt1/<base64>`-encrypted, like any other header value.

If unrelated text follows a base64 link in the header after whitespace, the app can import the first token only when it decodes to a complete JSON profile with a non-empty `Name`. Incomplete data is not repaired; raw JSON, URLs and encrypted values are not truncated. Providers should still send a clean value without trailing text.

The same commands are also accepted as a **bare line in the subscription body**, right among the server links (INCY-compatible):

```
vless://uuid@server1:443?security=tls#Server1
vmess://eyJhZGQiOiAic2VydmVyMi...
incy://routing/onadd/ewogICJOYW1lIjogIl...
```

A real HTTP header, or an explicit `#routing:` body header, takes precedence over a bare line.

### Global vs per-subscription

The user picks one active profile in Settings — the **global** choice. A subscription can override it: if it names a profile (in its own settings, or via the `routing-profile` header), connecting to that subscription's server uses **that** profile instead. Both are switchable off: globally in Settings (or with `routing/off`), and per subscription with *“Do not apply”*.

### Which profile wins

When a subscription refreshes, several of the headers above can arrive at once. They are resolved in this order:

1
**`routing` / `autorouting`** — a profile sent inline wins over one fetched from `routing-update-url`. Send the profile itself when you want to be sure exactly which version the client gets.

2
**`routing-update-url` alone** — if no profile came inline, the client fetches one from this URL and imports it. The URL works on its own; it does not need `routing` alongside it.

3
**`routing-profile` (a name)** — decides which profile the subscription *uses*, and it outranks whatever arrived in this refresh. Naming `Corporate` while also sending a profile called `Default` means the subscription uses `Corporate`; `Default` is still imported into the list.

**A name that matches nothing changes nothing.** If `routing-profile: Corporate` arrives and no profile by that name exists on the device, the subscription keeps the routing settings it already had. The client will not fall back to some other profile, and it will not clear the setting — a typo in the header can't silently reroute your users' traffic.

**The global choice is never touched.** Everything above sets the profile *for that subscription*. The profile the user picked in Settings stays as it is, and keeps applying to every other subscription. To change what a subscription uses, use `routing-profile`; there is no header that repoints the user's global selection.

**Changes apply on the next connect.** Profiles are read when the tunnel config is built, so a profile that arrives while connected takes effect after a reconnect — refreshing the subscription mid-session does not reroute live traffic.

**Which resolver is used, in order**

the `s-resolve` header → the `RemoteDNSDomain` field of the active routing profile → the user's own setting → the built-in list (if the user enabled it) → the system resolver.

`s-resolve: off` disables pre-resolving altogether — the profile is not picked up in that case.

---

## Censorship bypass

**WHY IT MATTERS**

**D.** PI systems often block by **SNI** (the destination domain) read from the **TLS ClientHello** — the first packet of every TLS/Reality handshake. **Fragmentation** splits that ClientHello into many tiny TCP segments with micro-delays, so DPI can't reassemble the SNI → can't see the domain → can't cut by domain. It runs entirely on the stock Xray core (a `freedom` outbound with `fragment` settings) — with no extra server or infrastructure.

The four parameters below solve different problems and are often used together.

✓ **The app configures everything for you.** You do NOT need to add a `fragment` outbound manually: when enabled, the app inserts it and routes all direct TLS/Reality traffic through it on ANY config, leaving multi-hop chains untouched — only the hop the DPI sees gets fragmented.

### 08.1 · `s-fragment` — TLS fragmentation

### Enabling — the `s-fragment`

| Value | Effect |
|---|---|
| `absent / off` | Off (an absent header leaves the previous value unchanged) |
| `on` | On, with default parameters |
| `packets=tlshello;length=50-100;interval=10-20;maxsplit=100-200` | On, with these parameters |

Sent as the HTTP response header `s-fragment:` or as a body comment line `#s-fragment: packets=tlshello;length=50-100;interval=10-20`.

🔒 **Requires an active Provider ID.** Like any provider-controlled field, `s-fragment` is honoured only while your Provider ID is active. An inactive or unknown provider can't enable fragmentation on users' devices.

### Parameters

| Parameter | Format · default · description |
|---|---|
| `packets` | tlshello or N-M · default tlshelloWhich packets to fragment. tlshello — only the TLS ClientHello (carries the SNI); recommended, minimal overhead. 1-3 — the first 1–3 outbound packets. |
| `length` | min-max (bytes) · default 50-100Fragment size, random within the range. Smaller = harder to reassemble but more overhead. |
| `interval` | min-max (ms) · default 10-20Delay between fragments, random within the range. Jitter hinders buffering and reassembly. |
| `maxsplit` | min-max · default unsetOptional (newer cores only). Caps the number of fragments; without it, unlimited. Older cores ignore it. |

Defaults suit most networks. Tune for a specific DPI: harder blocking → smaller `length` and/or larger `interval`; slower speed → larger `length` and smaller `interval`.

Parameter names are **case-insensitive** (`maxsplit` and `maxSplit` are the same key), and the packets key is **plural** — `packets=`, not `packet=`. `packet=` belongs to `s-noise`, where it means the payload.

### ⚙️Users can enable it themselves

A user can also enable fragmentation and edit the same parameters manually — in the app: **Settings → Bypass → TLS fragmentation**, independently of the provider. When enabled manually, their parameters take priority over the header.

### 08.2 · `s-noise` — noise packets

Junk traffic sent ahead of the connection so DPI can't recognise its start. It works **alongside fragmentation** — they share the same egress, and together they cover both the start of the connection and what's inside it.

Values: `on` / `1` uses the defaults (`rand`, packet 50-100, delay 10-20); `off` / `0` disables it. Full form is `type=rand;packet=50-100;delay=10-20`, or positional `rand,50-100,10-20`; `type` accepts `rand`, `str` or `hex`.

Both spellings of the header are accepted — `s-noise` and `s-noises`.

### 08.3 · `s-resolve` — pre-resolving the server address

Resolves the server address over DoH **before the tunnel comes up**. Use it where the local DNS returns a forged answer for your node's domain: without it the client gets a wrong IP and simply never connects.

Values: `on` / `1` uses the default resolver (doh.ffmuc.net); `off` / `0` disables it; a URL sets your own.

Where even the resolver's own domain is poisoned, add a bootstrap IP with `;ip=…` — for example `https://doh.ffmuc.net/dns-query;ip=5.1.66.255`. The original domain stays as SNI, so TLS/Reality still validate. If the resolver doesn't answer within a second and a half the normal lookup is used — the parameter can only help, never block the connection.

**Several resolvers** can be listed, separated by commas, each with its own bootstrap IP — they are tried in order until one answers. A single address behaves exactly as before: it is the same format without commas.

```
s-resolve: https://a.example/dns-query;ip=1.2.3.4, https://b.example/dns-query;ip=5.6.7.8
```

A list beats the app's built-in set: you name the resolvers you *know* work on your users' networks, which the built-in list cannot know. It also can't be switched on by a header at all — only by the user's own toggle.

### 08.4 · `s-dns` — DNS-over-HTTPS in the tunnel

Encrypts ordinary DNS queries inside the tunnel. Values: `on` / `1` enables the built-in default resolver (doh.ffmuc.net); a URL such as `https://doh.ffmuc.net/dns-query` sets your own; `off` / `0` disables it. Resolved DNS travels through the tunnel, not the physical network.

**Order of application**

Provider parameters **always outrank the user's own settings**, `off` included. When the user configures it themselves, the order is: fragmentation → noise → DoH.

---

## GeoIP / GeoSite

The Geo rules the tunnel uses live **inside the imported Xray config** and are resolved against the `geoip.dat` / `geosite.dat` databases. The app ships with built-in databases and can download **updated** ones from the `geoipurl` / `geositeurl` headers (supported on iOS, Android and desktop OSes); a freshly downloaded database replaces the built-in one for the engine.

## Geo database preparation before connection

On iOS, iPadOS, macOS, tvOS, Android, Windows and Linux, connecting includes a “Preparing geo databases…” phase. A missing TUN during preparation does not mean disconnection: the button remains in the connecting state until preparation and core startup finish.

Verified provider databases are cached separately for each URL for 24 hours after a successful HTTP 200 or 304. Reconnecting uses fresh cache without an HTTP request; on Apple 364+ and Android 493+, prepared sets and category checks are reused until source files or the selection change. Windows/Linux are unchanged. Changing the URL, a corrupt file or cache expiry triggers another download/check. Refreshing a subscription or manually refreshing databases requests the current version immediately, regardless of cache age.

If a provider database cannot be downloaded or lacks required categories, the app checks its bundled databases. It connects with those when all categories are available. Otherwise it offers cancellation or connection without geo-based rules; geo rules are never removed without the user's consent.

### Categories in bundled databases

Extracted directly from the bundled `.dat` files updated on **30 November 2026** (Apple 3.0.54 / build 487, Android 3.0.1 / build 635, Windows/Linux 2.0.44 / build 396). This is a snapshot of these database versions; app updates or provider downloads can change the available categories.

| Platforms | Dataset | GeoIP categories | GeoSite categories |
|---|---|---:|---:|
| iOS / iPadOS / macOS / tvOS / Android | RU | 3 | 9 |
| Windows / Linux x64 / Linux ARM64 | Full | 260 | 1565 |

Use `geoip:<category>` for IP rules and `geosite:<category>` for domain rules. For example, `geoip:ru` is present in both datasets. Names below omit the prefix. A country in GeoIP does not imply a category with the same name in GeoSite.

#### Apple / Android — RU

##### `geoip.dat` — 3 categories

```text
private, ru, tor
```

##### `geosite.dat` — 9 categories

```text
category-ads, category-gov-ru, category-ru, direct, ipcheck, private, proxy, tor, torrent
```

#### Windows / Linux — full databases

##### `geoip.dat` — 260 categories

```text
ad, ae, af, ag, ai, al, am, ao, aq, ar, as, at, au, aw, ax, az, ba, bb, bd, be, bf, bg, bh, bi,
bj, bl, bm, bn, bo, bq, br, bs, bt, bv, bw, by, bz, ca, cc, cd, cf, cg, ch, ci, ck, cl,
cloudflare, cloudfront, cm, cn, co, cr, cu, cv, cw, cx, cy, cz, de, dj, dk, dm, do, dz, ec, ee,
eg, eh, er, es, et, facebook, fastly, fi, fj, fk, fm, fo, fr, ga, gb, gd, ge, gf, gg, gh, gi,
gl, gm, gn, google, gp, gq, gr, gs, gt, gu, gw, gy, hk, hm, hn, hr, ht, hu, id, ie, il, im, in,
io, iq, ir, is, it, je, jm, jo, jp, ke, kg, kh, ki, km, kn, kp, kr, kw, ky, kz, la, lb, lc, li,
lk, lr, ls, lt, lu, lv, ly, ma, mc, md, me, mf, mg, mh, mk, ml, mm, mn, mo, mp, mq, mr, ms, mt,
mu, mv, mw, mx, my, mz, na, nc, ne, netflix, nf, ng, ni, nl, no, np, nr, nu, nz, om, pa, pe, pf,
pg, ph, pk, pl, pm, pn, pr, private, ps, pt, pw, py, qa, re, ro, rs, ru, rw, sa, sb, sc, sd, se,
sg, sh, si, sj, sk, sl, sm, sn, so, sr, ss, st, sv, sx, sy, sz, tc, td, telegram, tf, tg, th,
tj, tk, tl, tm, tn, to, tor, tr, tt, tv, tw, twitter, tz, ua, ug, um, us, uy, uz, va, vc, ve,
vg, vi, vn, vu, wf, ws, xk, ye, yt, za, zm, zw
```

##### `geosite.dat` — 1565 categories

```text
0x0, 115, 1337x, 17zuoye, 18comic, 2ch, 2gis, 2kgames, 36kr, 4399, 4chan, 4pda, 4plebs, 51job,
54647, 58tongcheng, 5ch, 6park, 7tv, 800best, 8btc, 928plus, 9news, 9to5, aamgame, abc, abema,
accuweather, acer, acfun, actalis, activision, activision-blizzard, adblock, adblockplus,
addthis, addtoany, adguard, adidas, adjust, adobe, adobe-activation, aerogard, afdian, afp,
agilebits, agora, aiqicha, airbnb, airchina, airwick, aisiku, aixcoder, akamai, akiko, alibaba,
alibabacloud, aligames, aliyun, aliyun-drive, aljazeera, alphabet, amap, amazon, amazontrust,
amc, amd, amp, amplitude, anaconda, anandtech, android, anexia, anime, anker, annas-archive,
anon-v, anthropic, ap, apa, aparat, apifox, apipost, apkcombo, apkmirror, apkpure, apple, apple-
cn, apple-dev, apple-intelligence, apple-music, apple-pki, apple-podcasts, apple-tvplus, apple-
update, appledaily, applysquare, aptoide, archive, archiveofourown, archivetoday, archlinux,
arphic, artstation, asahi, askdiandian, asobo, asproex, asus, atlassian, att, attwatchtv,
autodesk, autoru, auxgroup, avaxhome, aviasales, avito, avmoo, awempire, aws, aws-cn, azure,
b3log, bahamut, baidu, baishancloud, baltamatica, bamtech, bandcamp, bandwagonhost, bangumi,
barrons, bbc, bdsmhub, beats, beget, beisen, bestbuy, bestchange, bestore, bestv, betboom,
bethesda, betterexplained, bilibili, bilibili-cdn, bilibili-game, bilibili2, binance, bing,
bitauto, bitflyer, bitly, bitrix, bitsquare, bitwarden, bjyouth, blender, blizzard, blogspot,
bloomberg, bluearchive, bluepoch, bluepoch-games, bluesky, blurams, bmw, boboporn, boc, bohemia,
bongacams, booking, books, boomerang, bootcdn, bootstrap, borneoschematics, boslife, boxun,
boylove, braveux, brazzers, bridgestone, brightcove, brilliant, broadcom, btdig, bttzyw,
bushiroad, buymeacoffee, buypass, bybit, bytedance, bytedance-ai-!cn, c-span, cabletv, cainiao,
calgoncarbon, cambridge, camwhores, canon, canonical, canva, capitalonline, carrotquest, cas,
casimages, catchplay, category-acg, category-ads, category-ads-all, category-ads-and-telemetry,
category-ads-ir, category-ai-!cn, category-ai-chat-!cn, category-ai-cn, category-ai-ru,
category-android-app-download, category-anticensorship, category-antivirus, category-automobile-
cn, category-bank-cn, category-bank-ir, category-bank-jp, category-bank-mm, category-bank-ru,
category-betting-ru, category-blog-cn, category-bourse-ir, category-browser-!cn, category-cas,
category-cdn-!cn, category-cdn-cn, category-collaborate-cn, category-communication, category-
companies, category-consent-management, category-container, category-cryptocurrency, category-
ddns, category-dev, category-dev-cn, category-documents-cn, category-doh, category-ecommerce,
category-ecommerce-ru, category-education-cn, category-education-ir, category-education-ru,
category-electronic-cn, category-emby, category-enhance-gaming, category-enterprise-query-
platform-cn, category-entertainment, category-entertainment-cn, category-entertainment-ru,
category-finance, category-flight-simulator, category-food-cn, category-forums, category-forums-
ir, category-forums-ru, category-game-accelerator-cn, category-game-platforms-download,
category-games, category-games-!cn, category-games-cn, category-gov-ir, category-gov-ru,
category-hospital-cn, category-httpdns-cn, category-insurance-ir, category-ip-geo-detect,
category-ipfs, category-ir, category-logistics-cn, category-media, category-media-cn, category-
media-ir, category-media-ru, category-media-ru-blocked, category-medicine-ru, category-mobile-
repair, category-mooc-cn, category-netdisk-!cn, category-netdisk-cn, category-network-security-
cn, category-news-ir, category-novel, category-ntp, category-ntp-cn, category-ntp-jp, category-
number-verification-cn, category-olympiad-in-informatics, category-orgs, category-outsource-cn,
category-password-management, category-payment-ir, category-porn, category-proxy-tunnels,
category-pt, category-public-tracker, category-remote-control, category-retail-ru, category-ru,
category-scholar-!cn, category-scholar-cn, category-scholar-hk, category-scholar-ir, category-
scholar-uk, category-securities-cn, category-shopping-ir, category-social-media-!cn, category-
social-media-cn, category-social-media-ir, category-speedtest, category-stun, category-tech-ir,
category-tech-media, category-tech-media-ru, category-telemetry, category-tm, category-travel-
ir, category-travel-ru, category-urlshortner, category-voip, category-vpnservices, category-web-
archive, category-wiki-cn, cavporn, cbs, ccb, cctv, cdek, cdn77, cdprojekt, ceno, cerebras,
cern, certinomis, certum, changyou, chaoxing, chatango, chatwhores, cheetahmobile, chegg,
chesscom, china-list, chinabroadnet, chinamobile, chinanews, chinapost, chinapower, chinaso,
chinatelecom, chinatower, chinaunicom, chinaz, cian, cisco, citic, citizenlab, cityu-hk,
ciweimao, ck101, clarivate, clearasil, clearbit, clips4sale, cloudcone, cloudconvert,
cloudflare, cloudflare-cn, cloudflare-ipfs, cloudinary, cloudns, clubhouse, cmb, cn, cnb, cnbc,
cnbeta, cnblogs, cnet, cnki, cnn, code, codeberg, codecademy, codeforces, coding, coinone,
collabora, colorfulclouds, comfy, comfy-ui-launcher, comodo, comssone, connectivity-check,
contentful, coolapk, coomer, copymanga, corel, costco, coupang, coursera, cowlevel, cowtransfer,
craigslist, creativecommons, csdn, csis, ctexcel, ctrip, ctyun, cuhk, cuinc, curseforge, cursor,
cuttly, cybertrust, cygames, cylink, dailymail, dailymotion, dandanplay, dandanzan, dangdang,
dart, dazn, dcard, ddmaicai, debian, decryptipastore, dedao, deepin, deepseek, deezer, dell,
demonoid, deppon, deribit, dettol, deviantart, dewu, didi, digicert, digitalocean,
digitalplayground, dingdatech, dingtalk, discord, discourse, discoveryplus, discuz, disney,
disqus, divar, dji, dlercloud, dlsite, dmit, dmm, dmm-porn, dnspod, docker, doi, dola,
dongchedi, dongjiao, douban, doubao, douyin, douyu, dowjones, dribbble, dropbox, drweb,
dslreports, dsn-host, duckduckgo, duitang, duolingo, duowan, durex, duyaoss, dw, dwion, dyna,
dynu, dzen, ea, eastmoney, easylist, ebay, ebuyer, economist, eduhk, edx, egghead, ehentai,
electron, eleme, elevenlabs, elsevier, embark, embedly, embl, emojipedia, eneba, enfa,
entermediadb, entrust, envato, envybox, epicbrowser, epicgames, epochmediagroup, erolabs,
escapefromtarkov, eset, espn, espressif, esri, ethereum, everbright, evernote, f-droid,
facebook, facebook-dev, faceit, falungong, familymart, fandom, fanfiction, fans66, fansta,
farfetch, faronics, fastlane, fastly, faststone, fcbox, fedora, feedly, feishu, fengxing,
fflogs, fibank, ficbook, figma, filimo, finish, firebase, firefox, flatpak, flibusta, flickr,
flowus, flowwow, flutter, fluxer, flyio, focuschina, fonbet, fontawesome, fontexplorer, fonts,
fontshop, fontsinuse, forbes, formula1, forza, fox, fqnovel, framer, freebuff, freecodecamp,
freenode, ft, ftv, funpay, futu, fzdm, gaijin, gamersky, gamesplanet, gandi, ganji, gannett,
garena, gateio, geetest, gemfury, genotek-ru, geolocation-!cn, geolocation-cn, gettyimages,
getui, gfw, gfycat, ggsel, giffgaff, gigabyte, gimy, gismeteo, gitbook, gitee, github, github-
copilot, github1s, gitlab, gitv, globalsign, globalvoices, globo, glyphs, gmo-internet, godaddy,
gofundme, gog, golang, goodreads, google, google-cn, google-deepmind, google-gemini, google-
play, google-registry, google-registry-tld, google-scholar, google-trust-services, googlefcm,
goproxy, gracg, grafanalabs, grapheneos, gravatar, greatfire, gree, groq, group-ib, growingio,
gucci, guo, guokr, habr, haier, hainanairlines, haitang, hamivideo, hanyi, harpercollins,
hashicorp, haskell, haveibeenpwned, hbo, hcaptcha, hdrezka, headhunter, hentaichen, hentaivn,
herogame, heroku, hetzner, heyzo, hikvision, hinet, hinet-eca, hisense, hitun, hkbn, hkbu,
hkedcity, hketgroup, hkgolden, hkt, hku, hkust, hm, homebrew, homedepot, hongkongpost, honor,
hooligapps, hotstar, hoyoverse, hp, hpe, hsbc, hsbc-cn, huanghuagang, huawei, huawei-dev,
huaweicloud, hubblephone, huffpost, hugecore, huggingface, hujiang, hulu, humblebundle, hunantv,
huobi, hupu, hupun, hurricaneelectric, huya, hypergryph, ibkr, ibm, icable, icbc, icloud,
icloudprivaterelay, ideco-ru, identrust, idg, ieee, ifanr, ifast, iflytek, ihuman, iina, ikea,
illgames, illusion, illusion-nonofficial, imagebam, imagecurl, imageshack, imagetwist, imdb,
imgbb, imgix, imgur, imperialcollege, infowars, infrapedia, inoreader, inshot, insider,
instagram, intel, intel-dev, intercom, internet-archive, intsig, intuit, ipip, iqiyi, isgd,
ishumei, itchio, itiger, itunes, ixbt, ixsystems, iyf, jable, japonx, java, javbus, javcc,
javdb, javwide, jd, jetbrains, jetbrains-ai, jfrog, jianshu, jibencaozuo, jiemian, jiguang,
jinshuju, jiyukobo, jkf, jlc, johren, jquery, jsdelivr, jtexpress, juejin, jushuitan, justav,
justmysocks, jutongbao, jwplayer, kaggle, kakao, kanzhongguo, kaspersky, kechuang, keep, kemono,
kernel, keybase, khanacademy, kick, kindle, kindle4rss, kingkonglive, kingsoft, kinopoisk,
kinopub, kkbox, kktv, kodi, kodik, konachan, konami, kontur, koolearn, kraken, ku6, kuaidi100,
kuaikan, kuaishou, kuaiyikeji, kubakuba, kubernetes, kucoin, kugou, kurogames, kuwo, kyodonews,
lagou, landian, lantern, lanzou, laracasts, lark, lark-global, lastfm, lastpass, launchpad,
lavteam, le, lenovo, lethalhardcore, letsencrypt, lg, lianjia, liberapay, libgen, librewolf,
liepin, lifewire, ligastavok, lighter, lihkg, likee, limelight, linakesi, line, linguee,
linkedin, linotype, linux, linuxdo, lisiku, litv, livejournal, liveperson, lizhi, lkcoffee,
localbitcoins, localizejs, logitech, londonreal, longbridge, louisvuitton, lowiro, ltn, lumion,
lysol, madshi, mafengwo, magnit, mailcom, mailru, mailru-group, mainichi, manhuagui, manhuaren,
manorama, manoto, manus, maocloud, mapbox, marvel, mastercard, masterclass, matrix, matters,
mcdonalds, mdn, meadjohnson, mediachinesegroup, medium, meduza, mega, megafon, meipian, meitu,
meituan, meizu, messenger, meta, metabrainz, metacritic, metart, miaomiaozhe, microsoft,
microsoft-dev, microsoft-pki, midea, mihoyo, mihoyo-cn, mikrotik, mindbox, mindgeek, mindgeek-
porn, mini, miniso, miraheze, missav, misskey, misskey-universe, mit, mixi, mobile01, mocha,
modrinth, mogujie, mojang, moji, momo, mongodb, monotype, moonvy, morisawa, mortein, mosmetro,
motorola, movefree, moxing, mozilla, msi, msn, mts-ru, mubi, mucinex, mudvod, muji, musixmatch,
mvideo, mxroute, mydirtyhobby, myfonts, myoffice-ru, myradio, mytvsuper, mzed, n26, n3ro,
narwal, nationalgeographic, naver, nbcuniversal, neowin, netcraze, netcup, netease, netflav,
netflix, netlify, neuralink, newegg, newgrounds, newscorp, newsmax, nexitally, nexo, nexon,
nexusmods, nga, nginx, ngrok, nhk, nic-ru, nicegram, niconico, nike, nikkan-gendai, nikke,
nikkei, nintendo, nist, nixos, nodejs, nodeseek, noip, nordstrom, nordvpn, notion, now,
nowcoder, npmjs, nudevista, nurofen, nutaku, nvidia, nyaa, nypost, nytimes, oan, oculus, ogury,
ok, okaapps, okjike, okko, okx, olevod, onedrive, onekey, oneplus, ookla-speedtest, op, openai,
opencollective, openjsfoundation, openrec, opensourceinsights, openspeedtest, openstreetmap,
openweather, openwrt, openx, oppo, oracle, oreilly, organicmaps, origin, oschina, oskelly, osu,
otpbank, oup, overclockers-ru, ozon, pagecdn, panasonic, pandanet, paofuyun, paskoocheh,
pastebin, patreon, pawchive, paypal, pbs, pccw, pchome, pearson, peppy, perl, perplexity,
petrochina, pgyer, phoenix, picacg, picsee, pikpak, pinduoduo, pingan, pingcap, pinggy, pingpe,
pingsx, pinkcore, pinterest, piratebay, pixhost, pixiv, pixnet, playboy, playcover, playstation,
plex, plutotv, pocketcasts, poe, polocloud, polymer, polyu, polyv, pornhub, pornpros, positive-
technologies, postimages, pptv, primevideo, private, progress, projectmoon, projectpoi,
projectsekai, proquest, protonmail, pstorage, ptt, pubg, pubmatic, pugpig, purikonejp, python,
qcc, qcloud, qianxin, qihoo360, qimao, qingcloud, qingtingfm, qiniu, qixin, qnap, qt, qualcomm,
quantil, quip, quora, qwant, qweather, radiko, raiffeisenbank, rakuten, rarbg, razer, rb,
reabble, readthedocs, reagroup, realclear, realitykings, realtype, rebrandly, reddit, redhat,
redis, redotpay, redtube, regru, remnawave, renren, reurl, reuters, rferl, riot, roblox,
rockstar, roku, rossiyasegodnya, rostelecom, rsshub, rsshub-3rd, rt, rthk, ruanmei, ruby,
rubychina, ruleoflaw, rumble, rust, ruten, rutracker, rutube, safepal, sakurafrp, salesforce,
samsung, sankei, sb, sber, sberbank, scala, scaleflex, scenesource, schoopia, schwab, sci, sci-
hub, sciencedirect, scmp, scp, seasun, secom, sectigo, segment, segmentfault, sehuatang,
selectel, sentry, servicepipe, setapp, setn, sf-express, shadowsockscom, shanbay, sharethis,
shireyishunjian, shopee, shopify, shorturl, showtimeanytime, shuqi, signal, sina,
singtaonewscorp, sinopec, sitepoint, skillshare, sky, skyeng, skyperfect, slack, slideshare,
sling, smartone, smena, smtiaojiaoshi, smzdm, snap, snapcraft, snapp, snk, snodehome, softbank,
softether, sogou, sohu, sokolov, sonemic, sony, sonypictures, soundcloud, soundofhope,
sourceforge, sourcehut, soyjakparty, spacemail, spaceship, spacex, spankbang, speedtest,
spiceworks, spotify, springer, squareup, squirrelvpn, sslcom, ssrcloud, st, stackexchange,
stackpath, stage1st, standardchartered, starbucks, starfieldtech, starplus, startpage,
starworld, staticfile, steam, steaminventoryhelper, steamunlocked, steemit, sto-express,
straitsx, streamable, strepsils, strikingly, stripe, subscene, suishouji, sumkoo, suning,
supercell, supersonic, surflite, suruga-ya, svp, swag, swift, swisssign, sxl, symantec,
symantec-pki, synology, t2-ru, taboola, taihe, taikang, tailscale, take-two, talkatone, taomee,
taptap, target, taylorfrancis, tbank-ru, tcl, teambition, teamspeak, teamviewer, technogym,
techpowerup, techtimes, ted, telegram, telekom, temp-mail, tencent, tencent-dev, tencent-games,
tencent-tme, tendcloud, terabox, termux, tesla, test, test-ipv6, tex, tgbus, theboringcompany,
theguardian, theinitium, thelinuxfoundation, theporndude, thescoregroup, thesun, thetimes,
thetype, thomsonreuters, threads, tiancity, tianyancha, tidal, tidelift, tiktok, tilda, timeweb,
tinyurl, tld-!cn, tld-cn, tld-opennic, tld-ru, tmdb, tmtpost, tokyo-sports, tokyo-toshokan,
tonec, tongcheng, tongfang, tor, torproject, trackernetwork, trae, translatewiki, transtelecom,
trello, trustasia, trustwallet, trustwave, truyen-hentai, tsquare, tube8, tubi, tumblr,
tutanota, tvb, tvdb, tver, twca, twilio, twitch, twitter, typekit, typenetwork, typography,
uber, ubiquiti, ubisoft, ubuntu, ubuntukylin, uc, ucloud, ucoz, udacity, udemy, udn, umeng,
unext, unionpay, unity, unitychina, uoliv, upai, usersdrive, uu-chat, v2ray, v8, vancl, vanish,
vaptcha, vatsim, veet, vercel, verisign, verisign-pki, verizon, vgtime, viber, vilavpn, vimeo,
visa, visualarts, viu, vivo, vixengroup, vk, vmware, voanews, vodafone, vokino, volcengine,
volmoe, volvo, voxmedia, vpngate, vrcdn, vrchat, vrzwk, vultr, w3schools, wallhaven, walmart,
wanfang, wangsu, wanmei, wantmedia, wargaming, wasu, watchout, wbgames, weathercn, webex,
webflow, webnovel, webtype, weiphone, wenshushu, westerndigital, whatsapp, wholefoodsmarket,
whoosh, wikidot, wikihow, wikimedia, wildberries, win-extra, win-spy, win-update, windsurf,
windy, wink, winline, wise, wisekey, wish, wistia, wiwide, wix, wjx, wolai, woolite, wordpress,
wps, wsj, wwe, wynd, x, x5, xai, xbox, xd, xda, xdty, xedge, xhamster, xiaoheihe, xiaohongshu,
xiaomi, xiaomi-ai, xiaomi-iot, xiaoyuzhou, ximalaya, xingkongwuxianmedia, xingrz, xnxx, xtom,
xueersi, xueqiu, xunlei, xvideos, yahoo, yandex, ycombinator, ymtc, ynet, ynoproject, yokaverse,
yomiuri, yostar, youjizz, youku, youmind, youporn, youquan, youtube, youzan, yto-express,
yuanbei, yuanfudao, yuewen, yuketang, yundaex, yunfanjiasu, yunlaopo, yy, z-library, z3x-team,
zaobao, zb, zdns, zee, zeetv, zendesk, zeplin, zhangtao, zhihu, zhimeishe, zhubajie, ziroom,
zoho, zoom, zotero, zscaler, zte, zto-express, zuoyebang, zynga
```

#### File checksums

| Dataset | File | SHA256 |
|---|---|---|
| Apple / Android | `geoip.dat` | `38f24252fc6d355e45bf9f96ee5a4b86bbc0afe48e36527a3924d0025aa9c5ce` |
| Apple / Android | `geosite.dat` | `bcf9684e9854b59c7ef901c368e1fbee609d4fa3d6075776d59778fca5fdfd9f` |
| Windows / Linux | `geoip.dat` | `9dc8e7de8db8300ce27b606f4a30632265713d2f33bcc568c0d2c44c825c8687` |
| Windows / Linux | `geosite.dat` | `65ce12cab5027d4cdc96df194315d3ab819af47ebf071430ae9f283b88561d93` |

---

## WireGuard/AmneziaWG

WireGuard and AmneziaWG servers behave like any others: they sit in the same list next to VLESS/Trojan/Shadowsocks and the user picks them the same way. There is no separate mode and no extra setup. It runs on the stock Xray core (a `wireguard` outbound) — nothing new is required on the provider side beyond the config itself.

### Option A — in a JSON subscription

A normal Xray config whose outbound has `"protocol": "wireguard"`:

```
{
  "remarks": "🇳🇱 Netherlands — WG",
  "outbounds": [{
    "tag": "proxy",
    "protocol": "wireguard",
    "settings": {
      "secretKey": "<client private key>",
      "address": ["10.0.0.2/32"],
      "mtu": 1420,
      "peers": [{
        "publicKey": "<server public key>",
        "preSharedKey": "<optional>",
        "endpoint": "example.com:51820",
        "allowedIPs": ["0.0.0.0/0", "::/0"],
        "keepAlive": 25
      }]
    }
  }]
}
```

The server address shown in the app comes from `peers[0].endpoint`. WireGuard has no `vnext` or `servers` block — the endpoint string is the only place the host lives.

**AmneziaWG fields.** The same outbound accepts obfuscation parameters — add them next to the usual ones. They are **only for AmneziaWG**; for plain WireGuard leave them out entirely (any zero value is ignored and the connection behaves exactly as before).

```
{
  "protocol": "wireguard",
  "settings": {
    "secretKey": "…",
    "address": ["10.66.66.17/32"],
    "mtu": 1420,
    "jc": 4, "jmin": 40, "jmax": 70,
    "s1": 15, "s2": 25, "s3": 0, "s4": 0,
    "h1": 1111111, "h2": 2222222, "h3": 3333333, "h4": 4444444,
    "peers": [
      { "publicKey": "…", "endpoint": "1.2.3.4:51820", "allowedIPs": ["0.0.0.0/0"] }
    ]
  }
}
```

| Field | Meaning |
|---|---|
| `jc` | How many junk packets to send before the handshake (4–12) |
| `jmin / jmax` | Junk packet size bounds, bytes (about 8–80) |
| `s1 / s2` | Prefix size for the init and response packets (15–150) |
| `s3 / s4` | Prefix size for the cookie and transport packets; optional — omit when the server does not set them |
| `h1–h4` | Rewritten header types — without them the packets are recognised by signature. A single number or, for AmneziaWG 3.1 servers, a range "a-b" as a string ("h1": "1000-2000"); ranges are applied from Android 428, iOS/macOS/tvOS 2.0.10 (315) and desktop 203 — older builds accept numbers only |

⚠ `s1`–`s4` and `h1`–`h4` **must be identical on the server and in the client config**, otherwise the connection silently fails: the tunnel comes up but no traffic passes. `jc`, `jmin` and `jmax` do not have to match — each side sends its own junk.

**Server version — 3.1 and older.** The app is built on the AmneziaWG 3.1 branch and stays compatible with every earlier one, so there is nothing to upgrade on your side. Send only the parameters your server actually uses; anything you leave out keeps its default and is ignored.

| Added in | Parameters |
|---|---|
| 0.2.11 and earlier | `jc, jmin, jmax, s1, s2, h1–h4` |
| 0.2.13 | `s3, s4` |
| 0.2.16 | `i1–i5` |
| 3.0 | `header_protection_key, content_padding_addition, rekey_after_time, rekey_timeout, reject_after_time, keepalive_timeout, max_handshake_attempts` |
| 3.1 | `random_trailers, disable_cookies, ranges a-b for h1–h4 and PersistentKeepalive` |

A 3.1-only parameter sent to an older server is simply not understood by it, so keep the two sides in step: configure the client with exactly what the server runs.

### Option B — a wireguard:// link

`wireguard://<base64 of a standard .conf>` — the base64 holds an **ordinary WireGuard configuration file**, exactly the text you hand to the official client. An optional `#Name` anchor sets the displayed title:

```
wireguard://W0ludGVyZmFjZV0K…#🇳🇱%20Netherlands
```

The decoded payload is simply:

```
[Interface]
PrivateKey = <client private key>
Address = 10.0.0.2/32
DNS = 1.1.1.1

[Peer]
PublicKey = <server public key>
PresharedKey = <optional>
Endpoint = example.com:51820
AllowedIPs = 0.0.0.0/0, ::/0
```

This form works everywhere the other share links do: pasting into the add form, inside an encrypted `crypt1` link, or as a line in the subscription body.

**Build a link without writing code**

Paste a `.conf` into the helper page — it assembles the `wireguard://` link and a QR code right in your browser, with no outbound requests.
[Open the link builder →](https://smproxy.io/wireguard-link.html)

Keys are passed to the core as-is — the app does not re-encode them.

### Client-side import

From Android 379, iOS/macOS 2.0.3 (277+) and desktop 169 the add screen takes a WireGuard/AmneziaWG config in four ways — you can hand configs to users in any of them:

1. **A `.conf` file** — the “Choose config file” button (Android, iOS, macOS, Windows, Linux; Apple TV has no file picker — it adds configs from the phone).
2. **Raw config text** — the `[Interface]…[Peer]` body pasted straight into the add field, on every platform.
3. **A link that serves the config** — an https address returning the `.conf` text itself. Many panels hand out configs exactly this way.
4. **A scheme link or QR** — `wireguard://` / `amneziawg://` / `awg://` / `wg://` / `vpn://` carrying base64 of the config, as described above.

AmneziaWG obfuscation parameters (`Jc`, `Jmin`, `Jmax`, `S1`, `S2`, `H1`–`H4`) are picked up from `[Interface]` in all four. Older builds accept the scheme link and QR only.

### C. AmneziaWG — WireGuard with obfuscation

**AmneziaWG** is the same WireGuard plus obfuscation: junk packets and rewritten header types that keep DPI from recognising a WireGuard handshake.

**Link schemes.** `wireguard://`, `amneziawg://`, `awg://`, `wg://` and `vpn://` are all accepted and parsed the same way — the payload is base64 of a standard `.conf`, with an optional `#Name` fragment.

```
amneziawg://<base64url of the .conf>#Germany
```

**Obfuscation parameters** live in `[Interface]` of that `.conf`, next to the usual keys:

```
[Interface]
PrivateKey = …
Address = 10.66.66.17/32
MTU = 1420
Jc = 4            ; how many junk packets to send before the handshake
Jmin = 40         ; junk packet size, lower bound
Jmax = 70         ; junk packet size, upper bound
S1 = 15           ; init packet prefix size
S2 = 25           ; response packet prefix size
S3 = 0            ; cookie packet prefix size — optional, omit unless the server sets it
S4 = 0            ; transport packet prefix size — same
H1 = 1111111      ; rewritten header types — otherwise recognised by signature (3.1 servers may use a range: H1 = 1000-2000)
H2 = 2222222
H3 = 3333333
H4 = 4444444

[Peer]
PublicKey = …
Endpoint = 194.61.120.25:57932
AllowedIPs = 0.0.0.0/0,::/0
```

Leave them out and you get plain WireGuard — the app and the core behave exactly as before. The same applies field by field: send only what your server runs. Any AmneziaWG version works, 3.1 and older — see the version table in section A.
[🛠️ — **Build the link from a .conf** — The generator takes AmneziaWG configs too — obfuscation parameters carry over as-is. Everything runs in your browser. — Link generator →](https://smproxy.io/wireguard-link.html)

**Several locations in one file.** A subscription URL may return a JSON container instead of links:

```
{
  "type": "amneziawg",
  "version": 1,
  "servers": [
    { "name": "Germany",     "config": "<base64url of the .conf>" },
    { "name": "Netherlands", "config": "<base64url of the .conf>" }
  ]
}
```

`type` is accepted as `amneziawg`, `awg`, `wireguard` or `wg`. A malformed entry is skipped without taking the rest of the list down with it.

### Notes for operators

- **IPv6 endpoints** are supported, written the standard way: `[2606:4700:d0::a29f:c001]:2408`.

- **`keepAlive`** (seconds) — persistent keepalive. Starting with Android654, Windows/Linux425, Apple505 and SMProxy Lite7, the client uses 25 seconds when the field is absent. Explicit values, including `0` to disable it and supported AmneziaWG ranges, are preserved. The default is added only to the runtime configuration at tunnel startup.

- **MTU in the config controls what the client sends.** What the server sends is set by the MTU of the `wg0` interface on the node — configure both, otherwise a path that can't carry full-size packets will pass the handshake and then stall.

- **Routing on the node matters:** `ip route get <client ip>` must resolve via `wg0`. If it points at the default gateway the handshake still succeeds (the daemon answers it directly) but data never reaches the client. Looks like blocking — it isn't.

---

## Deep-links (`smproxy://`)

| Form | Meaning |
|---|---|
| `smproxy://add?url=<url-encoded https URL>` | Add a subscription by URL |
| `smproxy://add/<https URL> · add/<base64 URL>` | Same, as a path |
| `smproxy://crypt1/<base64 AES-GCM of the encrypted URL>` | Add an encrypted subscription link (URL hidden) |
| `smproxy://addhw/<base64 AES-GCM {"u":url,"h":hwid}>` | Device-bound subscription — works only on the device with a matching HWID; on others: “link belongs to another device”. |
| `smproxy://addhw/crypt2/<payload>` | Device-bound crypt2 link; requires updated clients, see [compatibility](#addhw-crypt2). |
| `smproxy://import/<data>` | Auto-detect and import: a subscription URL, a server link (vless://, wireguard://, …), base64 of either, or a raw WireGuard/AmneziaWG .conf (INCY form) |
| `smproxy://onadd/<url>` | Short form of routing/onadd/<url> — download a routing profile from the URL and activate it (INCY form) |
| `smproxy://connect · open` | Connect to the selected server (INCY form) |
| `smproxy://disconnect · close` | Disconnect |
| `smproxy://toggle` | Toggle the tunnel |
| `smproxy://status` | Just open the app |

crypt1 uses a shared AES-256-GCM key; crypt2 uses the published public key. `addhw` binds a link to a matching device HWID. Tapping a link goes through the deep-link handler; pasting into the add form accepts the same forms.

**Other clients' links, pasted or scanned.** The forms above are accepted with **any scheme** when the link is pasted into the add form or scanned with the in-app camera: `happ://add/<url>`, `incy://import/<data>`, `v2raytun://import/<url>`, `streisand://import/<url>`, `<anything>://install-sub?url=…`, `sub://<base64 url>` (Shadowrocket). Encrypted links of other clients (`happ://crypt4/`, `incy://crypt1/`) cannot be decoded — the app says so. The app does **not** claim `happ://` / `incy://` system-wide on Android, iOS or macOS; on Windows and Linux it registers them only when no other handler is installed, so an installed Happ or INCY keeps its links.

---

## Messages & notifications

SMProxy exclusive

A provider can send users **in-app messages**. They arrive inside the Provider ID check response and land in the app inbox (bell icon + unread counter), optionally triggering a system notification.

Each message has: `id`, `title`, `body`, optionally `date`, `type` (info/update/promo/warning), `url`, `notify` and `targeting`. Read status is stored locally per device.

### Targeting

Compose messages in the provider portal. By default a message goes to everyone; each filter below narrows that down, and they combine.

#### Platform and app build

Tick the platforms that should receive the message. Leave the build field empty to reach every version of that platform, or set a condition (`<`, `≤`, `=`, `≥`, `>`) to reach only some of them.

Build numbers are **per-platform** — iOS 200 and Android 200 are unrelated releases — so a condition is always tied to a platform. Ticking nothing means “all platforms”; as soon as you tick one, the others receive nothing. That is how you reach users still on an old iOS build without touching Android:

| Ticked | Build condition · Who gets it |
|---|---|
| nothing | — · everyone |
| iOS | — · every iOS user |
| iOS | `< 200` · iOS users below build 200 |
| iOS, Android | iOS `< 200`, Android `< 300` · old builds on both, nothing elsewhere |

#### Subscription domain

Pick a verified domain to reach only the users whose subscription is served from it — `*.example.com` for the domain and all its subdomains, or a single host such as `sub.example.com` for that host alone. The portal shows how many devices are currently on each host.

Requires a verified domain — see [Domain verification](#domains) (section 05a).

#### A single device

Paste a HWID to send the message to exactly one device — useful when you are walking one user through a problem.

---

## Link generators

Ready-made tools on the website: no registration required. Local formats run in the browser; crypt1 and device binding use the API.

| Tool | What it does |
|---|---|
| [WireGuard / AmneziaWG link](https://smproxy.io/wireguard-link.html) | A `.conf` file → a `wireguard://` link ready to serve in a subscription |
| [Routing builder](https://smproxy.io/routing-link.html) | Builds a routing profile from plain fields: JSON, an `smproxy://routing/onadd/…` link and a QR code — no hand-written JSON |
| [Encrypted link](https://smproxy.io/link-crypto.html) | Creates `smproxy://crypt1/…` or locally encrypted `smproxy://crypt2/…` links |
| [Device-bound link](https://smproxy.io/link-hwid.html) | Binds a subscription to one device — it opens only there |

The website generators let you choose **crypt1** or **crypt2** when encrypting. **crypt1 remains selected by default** and calls the existing SMProxy API. **crypt2 encrypts locally in your browser** with the published public key; the input is not uploaded. This choice is available in the encrypted-link, Base64 and WireGuard/AmneziaWG generators. Device-bound `addhw` generation still uses its existing API. crypt2 requires Android/Android TV build 596+, Windows/Linux 2.0.21 (373)+ or Apple 3.0.45 (460)+. See [crypt2 format and examples](deep-links-smproxy.md#crypt2-local-public-key-encryption).

The existing crypt1 and device-binding APIs are documented in [Provider portal](provider-portal.md).
More about profiles in [Routing profiles](routing-profiles.md).

---

## Documentation for AI

You can connect the SMProxy documentation to an AI assistant, and it will answer questions
about headers, deep links and parameters from the real pages instead of inventing them. No
registration, the server is public.

### Connect in one command

The server address is `https://provider.smproxy.io/provider/mcp?lang=en`.

=== "Claude Code"

    ```bash
    claude mcp add --transport http smproxy-docs "https://provider.smproxy.io/provider/mcp?lang=en"
    ```

=== "Claude Desktop"

    In **Settings → Developer → Edit config**, file `claude_desktop_config.json`:

    ```json
    {
      "mcpServers": {
        "smproxy-docs": {
          "command": "npx",
          "args": ["-y", "mcp-remote", "https://provider.smproxy.io/provider/mcp?lang=en"]
        }
      }
    }
    ```

=== "Cursor"

    In `~/.cursor/mcp.json`, or `.cursor/mcp.json` inside the project:

    ```json
    {
      "mcpServers": {
        "smproxy-docs": { "url": "https://provider.smproxy.io/provider/mcp?lang=en" }
      }
    }
    ```

=== "VS Code"

    In `.vscode/mcp.json` inside the project:

    ```json
    {
      "servers": {
        "smproxy-docs": { "type": "http", "url": "https://provider.smproxy.io/provider/mcp?lang=en" }
      }
    }
    ```

=== "Codex CLI"

    In `~/.codex/config.toml`:

    ```toml
    [mcp_servers.smproxy-docs]
    command = "npx"
    args = ["-y", "mcp-remote", "https://provider.smproxy.io/provider/mcp?lang=en"]
    ```

=== "Windsurf"

    In `~/.codeium/windsurf/mcp_config.json`:

    ```json
    {
      "mcpServers": {
        "smproxy-docs": { "serverUrl": "https://provider.smproxy.io/provider/mcp?lang=en" }
      }
    }
    ```

Restart your editor after connecting.

### What the server can do

| Tool | What it does |
|---|---|
| `search_docs` | Search the documentation, with snippets around each match |
| `get_page` | One page in full, as Markdown |
| `list_pages` | Table of contents: every page with its section and description |

### Choose the documentation language

Select the default documentation language in the MCP server URL:

- English: `https://provider.smproxy.io/provider/mcp?lang=en`
- Russian: `https://provider.smproxy.io/provider/mcp?lang=ru`

Example connection using English documentation:

```sh
claude mcp add --transport http smproxy-docs "https://provider.smproxy.io/provider/mcp?lang=en"
```

For Russian documentation, replace `lang=en` with `lang=ru`.
In other MCP clients, use the selected URL in the existing HTTP server URL field.
For an existing connection, update its URL in the client settings and reconnect.

The URL language is used when `search_docs`, `get_page`, or `list_pages` is called
without a `lang` argument, or with an empty/null argument. Override it for one call
by providing a tool argument: for example, `"lang":"ru"` overrides `?lang=en`.
With no URL language and no tool language argument, the default is Russian.

Priority: tool argument `lang` → URL parameter `lang` → URL alias `l` → Russian.
An empty URL `lang` falls back to `l`. Supported values are `ru` and `en`;
an unknown non-empty URL value falls back to Russian.
The short form `?l=en` is supported, but use `?lang=en` in documentation examples.

Language is resolved independently for every HTTP request. Clients must preserve
the URL query string for subsequent MCP requests. Search queries can be written
in Russian or English regardless of the response language.
If a page has no translation in the selected language, the available version is
returned; `get_page` marks this fallback in a response comment.
This setting selects the documentation language, not the AI assistant's reply language.

Opening the endpoint in a browser returns HTTP405 with connection instructions:
it is an HTTP MCP endpoint, not an HTML page. Use an MCP client that sends JSON-RPC
requests over POST.

Example tool call overriding the URL default for a single request:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "get_page",
    "arguments": {
      "path": "settings/provider-support",
      "lang": "en"
    }
  }
}
```

### What to ask

- "which subscription response headers does SMProxy support?"
- "what stops working without an active Provider ID?"
- "show me the deep-link format for importing a subscription"
- "which AmneziaWG version introduced the i1–i5 parameters?"

The last one doubles as a check: the correct answer is **0.2.16**. That fact is not in a
model's general knowledge, so a correct answer means the assistant is really reading the docs.

### Without MCP

If your assistant has no MCP support, point it at the whole documentation in one file:

```
https://docs.smproxy.io/llms-full.txt
```

A page index lives at [llms.txt](https://docs.smproxy.io/llms.txt). Any page is available as
Markdown by adding `.md` to its address.

---

## Provider portal

The portal at **[provider.smproxy.io](https://provider.smproxy.io/provider/register)** provides self-service registration, a Provider ID, usage statistics, in-app messages and link generators. It is free.

[Create an account](https://provider.smproxy.io/provider/register) · [Sign in](https://provider.smproxy.io/provider/login)

### Portal sections

The portal also manages client settings for your subscriptions, subscription cards, backup addresses and user messages.

| Section | What you can do |
|---|---|
| Home | View your Provider ID, account status and summary. |
| Statistics | View devices, first appearances, activity, platforms and app versions; open an individual HWID's history. |
| Messages | Create in-app messages and select recipients and delivery conditions. |
| Domains | Verify ownership, configure subscription migrations and backup addresses, and open settings for a domain. |
| Client settings | Set shared values and per-domain overrides for censorship bypass, routing, appearance and contacts. |
| Encrypted link | Generate an encrypted subscription link; see [Link generators](tools.md). |
| HWID link | Generate a device-bound link. |
| Account | Configure a custom Provider ID, description, logo, website, Telegram and two-factor authentication. |

The portal supports Russian and English. On mobile, open sections through the navigation menu.

### Statistics in three steps

1. Register.
2. Copy your Provider ID, or set your own.
3. Send it with the subscription as the `providerid` or `s-providerid` response header.

Your users then appear in the portal statistics. See [Provider ID](provider-id.md) and [What needs an active Provider ID](what-needs-an-active-provider-id.md).

### Client settings

#### Where to find them

Open **Client settings** in the portal menu to configure shared provider values.

For one domain, open **Domains → Settings** beside that domain. These values apply to subscriptions whose host matches that verified domain.

Using the portal does not require adding each selected field to your subscription server's response manually. Values apply to subscriptions on your account's verified domains. The portal does not edit your panel's configuration. Direct subscription headers are a separate integration method described in [Subscription metadata](subscription-metadata.md).

Application depends on the client version, when it receives the settings and the rules for each field. Saving a form does not mean every device has already received the changes. Connection-related settings may require a VPN reconnection.

#### Shared values and domain overrides

There are two levels:

- **Global settings** provide the base values for the provider's domains.
- **Domain settings** override those values for one domain.

At the global level, an unset field supplies no value. At the domain level, **Inherit** keeps the global value. Where available, the inherited value is shown beside the field.

| Action | Result |
|---|---|
| Inherit | The domain uses the shared value. |
| Disable | Supplies an explicit disabled value, such as `off`, overriding a shared enabled value for that domain. |
| Do not send | Where supported, suppresses the field even if it is configured globally. This does not necessarily reset a value already saved by the client. |

You can temporarily disable an entire level without deleting its entered values. Disabling a domain level restores inheritance from global settings. Disabling the global level skips its values, while individual domain settings remain effective.

#### Copying and value encryption

Copy settings from the global level or another domain in your account into the current level. This **replaces the set**, rather than filling only missing fields. Check the source before copying.

Some fields support encrypted values. The portal produces `crypt1/…` values understood by the app. This encrypts one setting and is different from generating an encrypted link for the entire subscription.

Fragmentation, noise, DNS and server-address resolution offer **Custom parameters**. Entered parameters remain as a draft when switching to enabled or disabled; the draft itself is not applied to the client.

#### Censorship bypass

| Field | Key | Purpose and example |
|---|---|---|
| TLS fragmentation | `s-fragment` | Splits TLS ClientHello. Enable defaults or enter custom parameters: `packets=tlshello;length=50-100;interval=10-20`. |
| REALITY: disable post-quantum key exchange | `s-reality-disable-pq` | Removes ML-KEM from the REALITY handshake while preserving the selected fingerprint. May help with stalls or timeouts. Ordinary TLS is unchanged. Enable/disable only, without custom parameters. |
| Noise packets | `s-noise` | Adds noise before the connection. Example: `type=rand;packet=50-100;delay=10-20`. |
| In-tunnel DNS (DoH) | `s-dns` | Configures DoH for in-tunnel DNS, subject to the configuration's routing rules. Use the built-in resolver or a custom HTTPS URL. |
| Resolve server address | `s-resolve` | Resolves the VPN server through DoH before connecting. Multiple resolvers can be separated by commas; an optional bootstrap IP uses `;ip=`. Example resolver: `https://doh.ffmuc.net/dns-query`. |

`s-reality-disable-pq` accepts `on/off`, `true/false` and `1/0`, case-insensitively. Explicit disable keeps the original preset even if the user enabled the local switch. When no value is supplied, the local app behavior applies. Reconnect after a change.

For portal-managed REALITY settings, use Apple **2.0.40 (376)**, Android **2.0.6 (503)** or Windows/Linux **2.0.2 (259)** and an active provider account, as with fragmentation. Direct subscription headers, URLs and files have different eligibility rules: they work without an active Provider ID. See [Feature eligibility](what-needs-an-active-provider-id.md) for other fields.

See [Censorship bypass](censorship-bypass.md), including [REALITY limitations and behavior](censorship-bypass.md#reality-disable-post-quantum-key-exchange).

#### Routing

| Field | Key | Purpose |
|---|---|---|
| Routing profile | `routing` | A profile URL, base64 value or JSON. Refreshed with the subscription. |
| Auto-updating profile | `autorouting` | Profile URL that the app subsequently refreshes itself. |
| Profile update URL | `routing-update-url` | Source for profile updates; can be set separately. |
| Update interval | `routing-update-interval` | 12–168 hours; default 24. |
| Profile name | `routing-profile` | Selects the profile for this subscription's servers, overriding the user's global choice. The portal accepts up to 64 characters. |

The routing refresh interval and subscription refresh interval are different settings. See [Routing profiles](routing-profiles.md) for formats and examples.

#### Subscription card

| Field | Key | Purpose |
|---|---|---|
| Subscription name | `profile-title` | Name in the subscription list; up to 128 characters. |
| Service name | `s-sitename` | Service name on the subscription card; up to 128 characters. |
| Website | `s-siteurl` | Service website link. |
| Telegram | `s-tgbot` | Bot or channel; `@username` is accepted. |
| Subscription page | `profile-web-page-url` | Link to the user's account page from the subscription card. |
| Subscription refresh | `profile-update-interval` | Positive whole number of hours between subscription updates. |

Enter ordinary text without manually encoding it as base64: the portal encodes the relevant text fields for you.

#### Announcement and banner

| Field | Key | Purpose |
|---|---|---|
| Announcement | `announce` | Text above the server list. |
| Announcement link | `announce-url` | Makes the announcement clickable; without announcement text, nothing is displayed. |
| Banner | `banner-text` | Text block on the subscription card. |
| Banner button | `banner-button-text` | Button label, up to 25 characters. |
| Button link | `banner-button-url` | Ordinary URL or deep-link. |
| Banner background | `banner-bg-color` | Color as `#RRGGBB`. |
| Button color | `banner-button-color` | Color as `#RRGGBB`; the app selects the text color automatically. |

Announcement and banner text support up to five lines and 500 characters in the portal. Colors require six hexadecimal digits: short forms and color names are not accepted.

#### Contacts and subscription access

| Field | Key | Purpose |
|---|---|---|
| Support link | `support-url` | Link for contacting support. |
| Support email | `support-email` | Email support button on the subscription card. |
| Subscription access in the app | `hide-settings` | Controls visibility of the subscription address and related actions. |

Subscription access has special states:

- **Hide (`1`)** hides the subscription address, link copying, config viewing and address editing. Connections, servers, statistics and profiles remain available.
- **Show (`0`)** restores access and unlocks the imported link if it was locked.
- **Do not send** supplies no value; it does not automatically undo an existing hidden state.

To undo previously configured hiding, explicitly choose **Show**. See [Hiding the subscription URL](hiding-the-subscription-url-hide-settings.md).

#### Example: a shared setting with one exception

1. Verify your subscription domains under **Domains**.
2. In **Client settings**, enable global TLS fragmentation and save.
3. For a domain that does not need fragmentation, open **Settings**, select disabled and save.
4. Leave other domains on **Inherit** to use the shared enabled value.
5. Check a test device; reconnect to apply connection-related changes.

To temporarily remove the exception, disable that domain's settings level. It inherits global values again. Enable the level to restore the exception.

### Domains, migrations and backup addresses

Two verification methods are available:

- **DNS TXT:** add the record shown in the portal and press **Check**. Cloudflare can add the record automatically after you grant permission.
- **HTML file:** place the generated `smproxy-verify.html` on the required host. This verifies that exact host, rather than the parent domain or neighboring subdomains.

#### Verify a host with an HTML file

Use this method when you can upload a file to the website but cannot edit DNS records.

1. Open **Domains** and select HTML-file verification.
2. Add the exact subscription host, such as `sub.example.com`.
3. Download **`smproxy-verify.html`** from the portal. Keep its generated `<meta>` verification token unchanged.
4. Place it at the website root, accessible at `https://sub.example.com/smproxy-verify.html` without login.
5. Check that the server returns that file, rather than a login page, placeholder or redirect to another host.
6. Press **Check** in the portal. Successful verification shows the verified status and exact-host scope.

Verification tries HTTPS with a valid certificate first, then HTTP if HTTPS retrieval fails. If the file is found but its token does not match, download the current file from the portal and replace the old content.

Verifying `sub.example.com` by file does **not** verify `example.com`, `other.example.com` or subdomains below `sub.example.com`. Verify each additional host separately. Use DNS TXT to cover the parent domain and its subdomains.

#### Migrations and fallbacks

For verified domains, you can configure:

- **Migration:** an old-to-new address rule using `new-domain`.
- **Domain backup addresses:** fallback addresses for subscriptions on that domain.
- **Global subscription backup domains:** configured in global client settings and appended after each domain's own backup addresses. Only verified domains belonging to your account are accepted.

Migration changes the primary address; fallback supplies an alternative when the primary cannot be reached. See [Domain verification](domain-verification-statistics-without-a-provider-id.md) and [Moving users to another domain](moving-users-to-another-domain.md).

### Statistics

View daily, weekly and monthly charts, new and returning devices, and filters by period, OS, model, HWID and new devices only.

**A device is new within a particular provider's account**, based on its first appearance there. A device previously used with a different provider can therefore be new to your service. The new-device label relates to the selected period, or the current day when no date filter is selected.

The table includes OS, model, app version, last activity and subscription identifier where available. Open a device's HWID history or subscription update log for more detail. Available information depends on the app version; a missing value alone does not indicate a fault.

Statistics are not your VPN panel's billing records or an availability check for every VPN server.

### Messages

Create an in-app message with a title, text, type, link and notification option. This is not an email or Telegram broadcast.

Select recipients using your provider's users, a specific HWID, a subscription domain or known subdomain, platform, an app build-number condition, or interface language.

For DNS-verified domains, `*.example.com` targets the domain and its subdomains. For an HTML-verified host, select the exact host.

The form also offers a message ID and date. The date belongs to the message and does not itself guarantee delivery at a scheduled time. The message appears when received by the app.

An account-specific sending interval applies to ordinary providers, including targeted messages; do not assume a single fixed limit for every account. See [Messages & notifications](messages-notifications.md).

### Account and security

Register with email, sign in with email/password or Google, and recover your password by email.

Under **Account**, you can set a custom Provider ID, enable TOTP two-factor authentication, obtain backup codes, disable 2FA with confirmation, edit your service description, upload a logo or use an image URL, set website and Telegram links, and enter a Telegram channel title and description.

Save backup codes separately when shown during setup. Each code is single-use. With 2FA enabled, TOTP is also required after Google sign-in.

The interface recommends a square 512×512 logo in PNG/JPG/GIF.

The provider account profile and subscription-card appearance are separate: description and logo belong under **Account**, while subscription-card fields belong under **Client settings**.

---

## Provider ID

Provider ID links a subscription to a **provider account** so the provider can see **usage statistics** for their subscription. A Provider ID is not required to import subscriptions or connect. An active account is required for provider-supplied settings listed below.

**How to send it (any method)**

1. URL query — `…?providerid=<ProviderID>`
2. Comment in the subscription body — line `#providerid <ProviderID>`
3. HTTP response header — `providerid:` or `s-providerid:`

If several are provided, the **HTTP header** takes priority. You get your Provider ID (and the option to set a custom one) in the provider portal — see section 08.

✓ Without a Provider ID the subscription still works fully; the provider just gets no statistics. What **does** depend on an active Provider ID is listed below — see the tables below.

### 🔒Requires an active Provider ID

| Capability | Keys and purpose |
|---|---|
| App settings | `s-settings` — all keys, including autostart/autoconnect. [Contract and complete registry](provider-settings.md). |
| Provider bypass and DNS | `s-fragment`, `s-noise`, `s-noises`, `s-resolve`, `s-dns`; compatible `fragmentation-*`, `noises-*`, `server-address-resolve-*`. User-selected local settings do not require a Provider ID. |
| Migration and fallbacks | `new-url`, `new-domain`, `fallback-url`, `fallback-domains`. Migration requires the active provider identifier in the response. |
| Provider buttons | `s-siteurl`, `s-sitename`, `s-tgbot`, `x-tgbot` — website and Telegram. |
| Server list | `sort-order` — ordering; `serverDescription` — additional server description. |
| Banner text and button | `banner-text`, `banner-button-text`, `banner-button-url`. Compatible names: `sub-info-text`, `sub-info-button-text`, `sub-info-button-link`. |
| Banner colors | `banner-bg-color`, `banner-button-color` — `#RRGGBB`; compatible `sub-info-color` selects the background. |
| Additional contacts | `announce-url` — announcement link; `support-email` — support email. Plain `announce` and `support-url` work without an active Provider ID. |
| Text sizes | `s-fonts`: `text`, `subscription-name`, `server-name`, `protocol`. Appearance overrides apply only to this subscription. |
| Density and spacing | `s-layout`: `density`, `card-padding-x`, `card-padding-y`, `info-gap`, `server-padding-y`, `server-gap`, `card-gap`. Applies only to this subscription. |
| Renewal and expiry UI | `sub-expire`, `s-showexpire`, `sub-expire-button-text`, `sub-expire-button-link-site`, `sub-expire-button-link-tg`, compatible `sub-expire-button-link`; `notification-subs-expire` controls alerts. The ordinary expiry date from `subscription-userinfo` requires no Provider ID. |
| Hiding settings | `hide-settings`, compatible `hide-url` — provider-requested URL/config visibility. This is separate from protection of an imported encrypted link. |
| Per-app VPN — Android | `per-app-proxy-enable`, `per-app-proxy-mode`, `per-app-proxy-list`, `per-app-proxy-list-set`, `per-app-proxy-list-invert`. Other platforms do not apply these keys. |
| Technical captions | `s-hide-protocol`: `1` hides protocol/transport captions, search and filter categories; `0` restores them. Names, countries and connection rules are preserved. |

### ✓Works with or without a Provider ID

| Key or capability | Note |
|---|---|
| Import and connections | HTTP/HTTPS subscriptions, text/Base64, supported server links and JSON; protocols, user-created chains and automatic selection do not require a Provider ID. |
| `profile-title`, `s-title`, compatible `subscription-name` | Subscription name. Every HTTP/HTTPS source remains a separate refreshable subscription, even without these keys and with only one server. |
| `profile-update-interval` | Refresh interval in hours. |
| `profile-web-page-url`, compatible `homepage` | Profile/account web page. Separate from provider-controlled `s-siteurl` / `s-sitename`. |
| `announce` | Announcement text. Clickable `announce-url` needs an active Provider ID. |
| `support-url` | Support link. Separate from `support-email`. |
| `subscription-userinfo` | Usage, quota and ordinary expiry date. `total=0` means unlimited. |
| `subid` | Stable subscription identifier. |
| `routing`, `autorouting`, `routing-update-url`, `routing-update-interval`, `routing-profile` | Routing profiles, including deep-link commands. Compatible `routing-enable` follows the same semantics and requirements. |
| `s-reconnect-on-update` | Reconnect after updating the connected server; overrides the local setting. |
| `s-reality-disable-pq` | REALITY ML-KEM compatibility setting. |
| `geoipurl`, `geositeurl` | Geo database sources from subscription responses. |
| Local appearance | User-selected theme, text sizes, density and spacing. Only provider-supplied `s-fonts` / `s-layout` / `s-actions` overrides need an active Provider ID. |

Active Provider ID status is checked for the particular subscription. Unknown or inactive IDs do not authorize provider overrides; importing and connecting still work. Fields with inactive-provider clearing lose their old values; other fields follow their individual documented behavior.

The active-provider requirement is the same across supported delivery channels: HTTP headers, `#key: value` body lines and the provider portal. This does not mean every key is supported in every channel. In particular, send Android `per-app-proxy-*` values as subscription HTTP response headers.

Formats, values and examples: [metadata, banners and appearance](subscription-metadata.md), [panel setup](panel-setup.md), [setting ownership](two-channels-one-rule-who-set-a-value-can-clear-it.md).

---

## Domain verification — statistics without a Provider ID

Verify the domain serving your subscriptions to see its users in the provider portal, including subscriptions without a Provider ID.

Open [Domains](https://provider.smproxy.io/provider/domains?lang=en) and choose a verification method. You can paste a full subscription URL; the portal extracts the host.

### DNS TXT: parent domain and subdomains

1. Add the domain in the portal.
2. Create the TXT record with the exact name and value shown there.
3. Press **Check**. If DNS has not propagated, wait and try again.

For Cloudflare, **Add via Cloudflare** creates the record automatically after you grant permission. The record stays in DNS after verification.

DNS verification of `example.com` covers `sub.example.com`, `eu.sub.example.com` and other subdomains. Multi-level suffixes are handled correctly: `example.co.uk` is registrable, while `co.uk` is not. `evil-example.com` does not match `example.com`.

### HTML file: exact host only

Use this method when you can upload a file to the website but cannot edit DNS.

1. Select **HTML file** and add the exact host, such as `sub.example.com`.
2. Download **`smproxy-verify.html`** from the portal. Keep its generated `<meta>` verification token unchanged.
3. Place it at `https://sub.example.com/smproxy-verify.html`, accessible without authentication.
4. Ensure the server returns the file itself, rather than a placeholder, login page or redirect to another host.
5. Press **Check** in the portal. Success shows the verified status and exact-host scope.

Verification tries HTTPS with a valid certificate first, then HTTP if retrieval fails. If the token does not match, download the current file from the portal and replace the old one.

HTML verification of `sub.example.com` does **not** cover `example.com`, `other.example.com` or subdomains below `sub.example.com`. Verify other hosts separately, or use DNS TXT for the parent domain.

### Provider ID and management scope

If a subscription specifies an existing Provider ID, its users belong to that provider. A verified domain helps identify the owner when the ID is absent or unknown; it does not override an explicitly specified existing ID.

A verified domain belongs to one provider. A domain already assigned to an account cannot be claimed by another account.

### Where domains are used

- **Statistics:** subscription-domain breakdown and a host in the device row. `sub.example.com` and `sub3.example.com` remain distinct.
- **Messages:** target a specific host; DNS verification also supports `*.example.com` and its subdomains. HTML verification supports the exact host only.
- **Client settings:** per-domain overrides in addition to shared values.
- **Migrations and backup addresses:** rules for your own verified domains.

The domain list shows the host, not a secret token from a subscription URL. See [Provider portal](provider-portal.md) for settings and [Moving users to another domain](moving-users-to-another-domain.md) for migrations.

---

## Moving users to another domain

Your subscription domain gets blocked, or you simply move to a new one. Both cases are handled from the portal — you do not have to change anything in your panel, and users do not have to re-add their subscription.

Both rules are keyed on the **domain the request arrived at**, so you can run several at once — one per subdomain — and remove them individually.

### Migration — `new-domain`

Open [provider.smproxy.io/provider/domains](https://provider.smproxy.io/provider/domains?lang=en), press **Move** next to a verified domain and pick:

- **From** — `*.example.com` to move subscriptions from the whole domain including its subdomains, or a single host such as `sub.example.com` to move only that one.

- **To** — the new host. It has to be verified in the same account, so nobody can point your users at a domain they do not own.

From then on, every subscription request that arrives at the old host gets a `new-domain` header, and the app rewrites the address itself. Each user keeps their own path and token:

```
old.example.com/sub/abc123  →  new.example.com/sub/abc123
```

⛔
**Chains are refused.** If `b.example.com` already has a migration of its own, you cannot make it the destination of another one — users would be handed an address that immediately moves again.

### Backup hosts — `fallback-domains`

Press **Backups** next to a domain and list the hosts to fall back to, one per line. Every entry must be a verified domain of yours. The list is sent as `fallback-domains` for requests to that domain, and the app walks it in order if the main host stops answering.

Use a migration when you have actually moved; use backups when the main address may become unreachable and you want the app to find its own way through.

### Two delivery channels

Both rules reach the app in two independent ways:

- **Subscription response headers** — `new-domain` / `fallback-domains`, as described above. Requires the request to still reach one of your domains.

- **The app's own service channel** — the app also picks up the `new-domain` / `fallback-domains` you configured for your domain over its own service connection, without fetching the subscription. They are applied on the next subscription refresh: `new-domain` re-points the stored URL permanently, backup hosts are saved and tried whenever the main host stops answering.

The second channel matters when your subscription domain is **already unreachable**: it runs over the app's own service endpoints, so existing users still receive the migration or the backup list even though they cannot fetch the subscription itself.

Requires an app build from late August 2026 or newer; older builds keep using headers only.

---


## REALITY: disable post-quantum key exchange

**Available starting with iOS/macOS/tvOS 2.0.39 (375), Android 2.0.6 (502), Windows/Linux 2.0.2 (258).** Off by default. Open **Settings → Censorship bypass → REALITY: disable post-quantum key exchange**. Reconnect to apply changes.

### Why this exists

Modern Chrome, Firefox and Safari presets can include the hybrid `X25519MLKEM768` group with a 1216-byte key share in TLS ClientHello. This often makes ClientHello span more than one TCP segment. On some networks, DPI or intermediate equipment may interfere with that handshake: the VPN appears connected but requests stall, or connections time out. This is only one possible cause of stalls.

When enabled, SMProxy keeps the selected fingerprint, removes **only `X25519MLKEM768` from supported_groups and key_share**, and rebuilds ClientHello, matching sing-box's REALITY client behavior. Other preset extensions remain. This does not select an older `hellochrome_120` fingerprint and is independent of TLS fragmentation. Presets without ML-KEM, such as `ios`, need no such modification.

Only outbound **REALITY** connections are affected, including REALITY outbounds in chains. Ordinary TLS, WireGuard/AmneziaWG, Hysteria2 and TUIC are unchanged. REALITY ML-DSA authentication is not disabled. Conventional X25519 key exchange remains, but hybrid post-quantum protection for key agreement is disabled. ClientHello size also depends on the fingerprint, SNI and other extensions: a single TCP segment and successful bypass are **not guaranteed**.

### Subscription control — `s-reality-disable-pq`

No active Provider ID is required. Applies only to servers belonging to that subscription, never to other subscriptions.

| Value | Effect |
|---|---|
| `true`, `1`, `on` | Remove the REALITY ML-KEM group and key share |
| `false`, `0`, `off` | Keep the original preset, even when the local toggle is on |
| Absent | Inherit the local toggle (off by default) |

Values are case-insensitive; quoted `"true"` and `"false"` also work. Invalid values do not enable the setting. Standard `crypt1/…` header-value decryption is supported.

**HTTP response header on the subscription URL:**

```http
s-reality-disable-pq: true
```

**First lines of a text file containing share links (local import or server response):**

```text
#s-reality-disable-pq: true
vless://UUID@vpn.example.com:443?security=reality&fp=chrome&...
```

**Subscription URL or direct-link query parameter:**

```text
https://panel.example.com/subscription?s-reality-disable-pq=true
vless://UUID@vpn.example.com:443?security=reality&fp=firefox&s-reality-disable-pq=true&...
```

Source precedence: **HTTP header → file/body comment → URL query → local toggle**. Explicit `false` has the same priority as `true`. Removing the subscription value restores the local setting after refresh unless a separately managed provider header still supplies it. For a full JSON configuration, use an HTTP header or URL query rather than putting a comment before JSON. Our engine receives `streamSettings.realitySettings.disablePq` as a JSON boolean.

### Verification

Reconnect to the same server. For each REALITY outbound the connection log records whether disabling PQ is enabled or disabled and its source: server link/configuration, subscription, or local settings. A separate reason is logged when a server requirement preserves PQ despite the requested disable. Toggle changes are logged with a reconnect reminder. Non-REALITY outbounds are unaffected.

Compare on the same network and server; first disable TLS fragmentation and change only this setting. Server-side tcpdump shows TCP sizes and segmentation; the application log shows the effective setting and handshake errors. If connections still stall without PQ, further investigation is required: a small ClientHello alone proves neither the network nor the server is healthy.

## Reconnect when a subscription changes — `s-reconnect-on-update`

Available on Apple 3.0.2 (385), Android 3.0.1 (514), Windows/Linux 2.0.2 (267). No active Provider ID is required. The local setting is enabled by default. An explicit valid header overrides the local setting for that subscription; absent or invalid values use the local setting.

Accepted values: `true`, `false`, `1`, `0`, `on`, `off` (case-insensitive; quoted boolean strings are accepted). Encrypted `crypt1/` header values are supported. An HTTP response header takes precedence over a body comment and the subscription URL query parameter.

```http
s-reconnect-on-update: true
```

Body alternative:

```text
#s-reconnect-on-update: false
```

URL alternative:

```text
https://panel.example.com/subscription?s-reconnect-on-update=true
```

After saving a successful refresh, only an active connection using the changed server is restarted. Match first uses a unique unchanged configuration, then an unambiguous name and protocol in the same subscription. Keep names unique and stable when changing server endpoints. Removed or ambiguous entries do not trigger automatic server selection. Names, descriptions and JSON object key order do not trigger a restart. Changing other connection parameters may trigger it. The setting and subscription override are included in portable backups.

## Server links: encryption and transport parameters

From Apple 3.0.7 (392), Android 524 and Windows/Linux 273, server-link import preserves VLESS `encryption` (including VLESS Encryption), REALITY `pqv` and `spx`, TLS `alpn`/`ech`/`pcs`/`vcn`, and supported transport parameters. `pqv` maps to `realitySettings.mldsa65Verify`; `spx` maps to `realitySettings.spiderX`. XHTTP `extra` is retained as a complete JSON object, including nested objects and value types. VMess QR `scy`, `fp` and ALPN are preserved; both VMess QR JSON and URI links are accepted. SOCKS credentials and plaintext SIP002 Shadowsocks 2022 userinfo are also retained.

For links that were already imported, update the subscription after installing the new app. Reimport a standalone server link to rebuild its stored configuration. Export still uses the original server link when available.

Only parameters supported by the bundled core can be used. Generic TLS `allowInsecure`, external Shadowsocks plugins and obsolete mKCP seed/header layouts are not enabled by importing their names. Explicit certificate-verification opt-out is supported only for AnyTLS and Hysteria 2. From Apple 3.0.8 (393), Android 525 and Windows/Linux 274, `support-x25519mlkem768=true` in a VLESS link is mapped to `realitySettings.disablePq=false` and takes precedence over subscription/client PQ defaults. The URI parameter itself is not an Xray JSON field. TLS key shares, VLESS Encryption and REALITY ML-DSA verification are separate mechanisms.

### REALITY per-server PQ requirement (Apple 3.0.8 / Android 525 / desktop 274)

For VLESS links, use `support-x25519mlkem768=true` when the server requires the hybrid TLS key exchange. Import writes the core-supported boolean `realitySettings.disablePq=false`. In raw JSON, set that boolean directly. Explicit per-outbound JSON booleans (`false` or `true`) override the subscription header and application default; absent/non-boolean values inherit the existing defaults. Thus one outbound can require PQ while another keeps its own policy. The original link's explicit requirement also applies to already stored individual VLESS links.

Priority: explicit link requirement → explicit per-outbound `disablePq` boolean → subscription value → application setting. Connection logs report the effective value and source; no server credentials or keys are included. `pqv` / `mldsa65Verify` alone is not treated as a requirement for a particular TLS key exchange, and VLESS Encryption is left unchanged.

## Encrypted individual server import

`anytls://` links also open directly in SMProxy (Android 557+, Apple 421+, Windows/Linux 310+).

**Encrypted individual servers (Apple 3.0.10 / build 395, Android build 528, Windows/Linux build 276).** The payload of `smproxy://crypt1/…` may also be a supported individual server URI, including WireGuard/AmneziaWG, VLESS, VMess, Trojan, Shadowsocks, SOCKS, Hysteria2, TUIC or AnyTLS (AnyTLS requires Android 557+, Apple 421+ or Windows/Linux 310+). Encrypt the complete server URI using the same AES-GCM envelope as a subscription URL. Import is local; the decoded URI is not fetched as an HTTP subscription. The imported server remains closed: its URI and configuration are hidden, and protected content stays encrypted in backups even without a backup password. Unsupported URI schemes and invalid ciphertext are rejected.

### Geo database update recovery

Since Apple 3.0.11 (396), Android 529 and Windows/Linux 277, a failed update keeps the last valid database from the **same source URL** available for connection. The failed update does not mark the cache as fresh. A cached database missing a required category is refreshed immediately, even within the 24-hour interval. The app switches to a bundled database only when it contains all required categories of that type; it does not discard a usable provider database for an incomplete bundled one. No routing rules are removed automatically.

### Local chain configuration snapshots

Android 549+, Windows/Linux 302+ and Apple 3.0.29 (415)+ recognize a generated JSON configuration with `meta.smproxyChain = {version: 1, hops: [...]}`. Each ordered hop records `order`, the visible server name and an optional ISO country code. The outbound array is exit-first: `proxy`, then `smproxy-chain-N` down to `smproxy-chain-0`. Each inner outbound uses `streamSettings.sockopt.dialerProxy` to refer to the preceding hop in connection order. The first server’s DNS and routing rules are retained. Its original proxy target is remapped to `proxy`, the full chain, and a final TCP/UDP catch-all rule targets `proxy`. Auxiliary direct/block/DNS outbounds referenced by the entry rules are retained. `meta.smproxyChain.stripIntermediate` records the checkbox and `sources` carries `geoipURL`, `geositeURL` and `routingProfile` for portable imports and TV pairing. Source encryption, REALITY, TLS and transport settings are copied unchanged; existing dependent configurations are not flattened.

This marked profile is a local snapshot rather than a refreshable subscription URL. It can be imported as JSON and transported through TV pairing. Protected snapshots use the existing `smproxy://crypt1/…` envelope; import recognizes this specific chain structure and preserves the protection flag. Other encrypted link formats keep their existing behavior. A failed hop is not replaced with a direct outbound.



From Android 550, Windows/Linux 303 and Apple 3.0.30 (416), chain envelopes also permit `wireguard` outbounds, including AmneziaWG settings. Intermediate WireGuard endpoint datagrams use `streamSettings.sockopt.dialerProxy`; each WireGuard hop sets `settings.noKernelTun: true` for stack isolation. Endpoint keys, peer settings and obfuscation parameters are preserved. Single-member balancers are normalized only when they select the same sole proxy and have no different fallback; their entry rules are remapped instead of discarded. Multi-member selection is not flattened.


### Local automatic-selection definitions

From Android 551, Windows/Linux 304 and Apple 3.0.31 (417), locally created Auto profiles use the reserved `meta.smproxyAuto` version 2 marker with `scope` (`subscription`, `all`, `favorites`), `subscriptionId` and `interval` (seconds). This is a client-managed reference to subscriptions stored on that device, not a provider HTTP header or an Xray balancer. The unresolved definition is blocked; the client must select a responding complete server config before starting the tunnel. Candidate DNS, routing rules, routing profile and geo sources retain their original subscription ownership. A standalone definition does not carry or recreate its referenced subscriptions; transfer the relevant subscriptions with the application backup/pairing flow.


<a id="windows-companion-import"></a>

### Automatic subscription import from a companion file (Windows)

Starting with Windows 305, place `subscriptions.txt`, `subscriptions.json`, or `subscriptions.conf` beside the SMProxy installer or the installed `SMProxy.exe`. Setup copies companion files beside the installed executable. Import happens when the application next starts, for the Windows user running it; setup itself does not connect to subscription servers. Installing without launching leaves import until the first launch.

`subscriptions.txt` can contain one subscription URL per line (HTTP, HTTPS, or an SMProxy link), a Base64-encoded link/list with or without `base64:`, or a server list. A server list stays a single group. JSON and WireGuard/AmneziaWG configuration files use the regular import parser. Use UTF-8; a BOM is accepted. The maximum is 4 MiB per file. Only these three names are read; other neighboring files are ignored.

Successful entries are recorded separately for each Windows user and are not imported again on restart, even if the user later deletes the imported subscription. New entries in a changed file are imported; failed entries are retried on the next launch. Existing subscriptions with the same stored source are skipped. Imports show the usual success or error messages. Source files are not deleted. Do not distribute a file containing private subscription links or keys to unintended recipients.


### Automatic selection progress and cancellation (Android 553, desktop 306, Apple 418)

The + button imports subscriptions and servers. User-created Auto and chain profiles are in Servers → ⋮ → Create profile, hidden when no subscriptions exist. Tapping outside the menu closes it. Apple TV offers Auto creation and supports imported ready-made chains.

During initial Auto selection, the app shows how many candidates were checked and offers Cancel. Startup checks are sequential, stop after three successful responses or a 25-second check window, and choose the lowest measured latency among completed checks. An in-flight native network call may finish after the window; cancellation prevents it from starting a tunnel. Source traversal rotates between checks. This is not a guarantee of finding the fastest server across the entire source on each attempt. The selected server keeps its original DNS, routing and geo sources.


### Connection status after selecting a server

From Android554 and Apple3.0.33 (419), choosing a server in the list returns to Home, where the connection button and actual connection state are visible. Selecting a server does not change favorites or silently start a disconnected VPN; an existing connection still switches using the previous reconnect flow. Android returns the Home list to its top. Apple TV returns focus to the connection control. Desktop307 keeps both panels and shows the active/connecting server status next to the list; choosing a server reveals the top of the connection panel.


### Android: restricting VPN access to selected apps

From Android 555, “Prevent other apps from using VPN” is available in the selected-apps-only routing mode. It is **off by default**, including after upgrading. Android 10 or later is required. Reconnect to apply changes. The restriction is inactive in all-apps mode, bypass mode, with an empty selection, and in proxy-only run mode.

When enabled, connection ownership is checked against the selected app UIDs and SMProxy’s own UID before accepting TUN traffic and local TCP/UDP proxy traffic, including provider-configured internal proxy hops. Unselected or unidentified connections are rejected. Apps outside the VPN can still use their normal direct Internet connection; this is not a device-wide Internet firewall. Shared-UID packages cannot be distinguished. VPN sharing, unidentified/system traffic and ICMP forwarding may stop working with this opt-in restriction. Turn it off if needed. Provider routing, DNS, QUIC blocking and chain configuration are not rewritten. Backups preserve the setting; older backups restore it as off.


### Pausing update downloads (Windows/Linux)

From Windows/Linux 309, clicking the download button again on Home or in Settings pauses the transfer. Resume continues the download. Settings also offers cancellation, including while paused. Downloading does not change VPN state; subsequent installation restarts the app and interrupts the tunnel, so connections using it may drop.

Subscription updates show the subscription name. For the internal SMProxy placeholder that was not set by the user, Android 556 and Windows/Linux 309 show “Updating subscription server list…”. Protected subscription addresses are not revealed as a fallback name.


Android 556 and iOS/macOS 3.0.34 (420) keep the main connection controls in place as connection progress, cancellation and the session timer appear. Route names use reserved space.


## AnyTLS and Xray 26.11.9

AnyTLS uses SMProxy’s Xray 26.11.9 core. Available in Android 3.0.1 (557+) Internal testing, Android APK 558+, Apple 3.0.35 (421+) TestFlight, and Windows/Linux 2.0.2 (310+). Earlier binaries do not gain this protocol automatically; the public App Store and Google Play production versions may still use an earlier core.

`anytls://PASSWORD@vpn.example.com:443/?sni=vpn.example.com&insecure=0#AnyTLS`

The default port is 443. Percent-encode special characters in the password and name. `sni` sets the TLS server name; an IP literal does not send SNI. Certificate verification is enabled by default; only an explicit `insecure=1` disables it for this AnyTLS server. Existing certificate pinning, ALPN, ECH and fingerprint fields remain in `streamSettings.tlsSettings`.

AnyTLS is a normal `protocol: "anytls"` outbound. Its `settings` contain `address`, `port`, `password`, `idleSessionCheckInterval` (default `30s`), `idleSessionTimeout` (default `30s`), `minIdleSession` (default 0), and optional `clientMetadata` (empty by default). Session durations accept Go duration strings or numeric seconds; values must be nonnegative and no greater than 24 hours. `minIdleSession` is between 0 and 1024. Empty/zero durations select the defaults. Snake-case JSON aliases are accepted. The minimum idle count retains existing idle sessions; it does not establish new connections in advance.

URI extensions accept the same four optional session fields in camelCase, snake_case or kebab-case, e.g. `idle_session_timeout=45s&min_idle_session=2`. These extensions are SMProxy compatibility features; other clients need not recognize them.

```json
{
  "remarks": "AnyTLS",
  "outbounds": [{
    "tag": "proxy",
    "protocol": "anytls",
    "settings": {
      "address": "vpn.example.com",
      "port": 443,
      "password": "PASSWORD",
      "idleSessionCheckInterval": "30s",
      "idleSessionTimeout": "30s",
      "minIdleSession": 0,
      "clientMetadata": ""
    },
    "streamSettings": {
      "network": "tcp",
      "security": "tls",
      "tlsSettings": {"serverName": "vpn.example.com", "fingerprint": "chrome"}
    }
  }]
}
```

Place this complete object alongside AmneziaWG, VLESS, Trojan or other server objects in a subscription JSON array. DNS, routing rules and all outbounds of each full configuration are preserved; a configuration with several outbounds remains a single configuration, including its balancer/chain logic. Native Xray/SMProxy JSON is used, not an implicit conversion of arbitrary sing-box routing configurations.

Import supports direct URIs, subscription responses, Base64 with or without `base64:`, multi-server text lists, SMProxy `crypt1` envelopes, QR codes and configuration files. Protected imports remain protected. AnyTLS carries TCP and UDP-over-TCP v2, supports session reuse and server padding-scheme updates. Newest idle sessions are reused first.


### Geo database loading and cancellation

Android 558+, Apple 3.0.35 (421+) and Windows/Linux 310+ keep geo preparation cancellable. The normal network path (including an already working VPN) and physical-interface fallback are tried within a bounded request window. GeoIP and GeoSite load in parallel. Apple downloads before requesting a new VPN tunnel, preventing a tunnel from depending on its own unfinished network path. Cancelling connection preparation returns control immediately and prevents the old attempt from later starting the VPN.

A network failure preserves a valid original cached for that exact source. Bundled databases are used only when they contain the required categories; missing required geo rules produce an explicit error instead of silently changing routing. Updates never disable certificate verification for geo databases.


## Appearance — density and spacing

Available from Android 562, Apple 3.0.35 (427), and Windows/Linux 314. **Settings → Appearance → Density and spacing** contains global card layout preferences. Values use **dp**, Android logical units that scale with screen density, rather than physical pixels or font-size percentages.

Density: `compact`, `normal` (default), or `comfortable`. Selecting a preset resets individual spacing to that preset; each spacing value can then be adjusted separately. Reset spacing restores the normal preset.

| Parameter | Range, dp | Compact / normal / comfortable | Purpose |
|---|---|---|---|
| `card-padding-x` | 6–24 | 6 / 10 / 16 | Left and right padding inside the subscription header |
| `card-padding-y` | 0–16 | 0 / 2 / 8 | Top and bottom padding inside the subscription header |
| `info-gap` | 0–12 | 0 / 1 / 6 | Space between contact, traffic, expiry and update-time rows |
| `server-padding-y` | 2–16 | Android: 4 / 9 / 12; Apple 449+ / Windows/Linux 343+: 2 / 4 / 12 | Padding inside each server row above and below its name/protocol |
| `server-gap` | 0–12 | 0 / 6 / 8 | Additional spacing between server rows |
| `card-gap` | 0–24 | 6 / 10 / 16 | Additional spacing between subscription cards |

Font sizes are separate (`s-fonts`). Touch targets do not shrink: server rows retain a minimum height of 48 dp, so reducing padding further may stop reducing the row's height.

### Provider delivery — `s-layout`

```http
s-layout: {"density":"compact","card-padding-x":8,"info-gap":2,"server-gap":0}
```

In a subscription body:

```text
#s-layout: {"density":"compact","card-padding-x":8,"info-gap":2,"server-gap":0}
vless://…
```

Plain server lists, whole-list Base64, `crypt1`-encrypted values and provider-panel settings delivery are supported. HTTP headers take priority over body lines. An **active Provider ID** is required. Overrides apply **only to that subscription**, never write global preferences and never change another subscription.

A supplied `density` selects the base preset; explicit numeric JSON fields override it. Without `density`, the user's global layout is the base. Unknown fields are ignored for future extension. Wrong types, out-of-range numbers and unknown preset names are ignored. Removal follows existing header ownership: a subscription clears its own values, while panel delivery clears only its own. Inactive providers use local preferences. Units follow the platform: Android dp, iOS/macOS pt, and Windows/Linux CSS px. tvOS scales the base spacing grid by 1.5 and retains a minimum row focus height of 66 pt. Older app versions ignore the optional parameter.


## Panel setup for SMProxy


Providers can serve **plain server links with metadata**, a **Base64-encoded list**, or **complete Xray JSON configurations**. JSON is not required for subscription names, usage, expiry, support or appearance. Use it when a connection needs full-config settings that cannot be represented by a share link or supported metadata.

Checked against panel source code on 19 November 2026. UI labels and available options vary by version and fork; setting keys below help identify the actual controls. A protocol supported by SMProxy is not necessarily emitted by every panel format.

## What to send

A good starting point is the original subscription URL, a server-link list, and standard response headers:

```http
Profile-Title: base64:U01Qcm94eSBkZW1v
Subscription-Userinfo: upload=0; download=1048576; total=0; expire=0
Profile-Update-Interval: 12
Support-Url: https://provider.example.com/support
Profile-Web-Page-Url: https://provider.example.com/account
```

`total=0` means unlimited; `expire=0` means no expiry. A nonzero expiry is Unix time in seconds. Traffic values are bytes and the refresh interval is hours, not minutes.

Supported metadata can instead be included in a text-list body:

```text
#profile-title: base64:U01Qcm94eSBkZW1v
#subscription-userinfo: upload=0; download=1048576; total=0; expire=0
#profile-update-interval: 12
#support-url: https://provider.example.com/support
vless://00000000-0000-0000-0000-000000000000@vpn.example.com:443?security=tls&sni=vpn.example.com&type=tcp#Demo
```

This illustrates the format, not a working server. Base64-encode the **whole text including metadata**. Do not insert comments into JSON. An actual HTTP header takes precedence over the same body key. Only [supported keys](subscription-metadata.md) are read.

Optional per-subscription appearance:

```text
#s-providerid: YOUR_PROVIDER_ID
#s-fonts: {"text":80,"subscription-name":85,"server-name":80,"protocol":70}
#s-layout: {"density":"compact","card-padding-x":8,"info-gap":2,"server-gap":0}
```

The Provider ID must belong to an active provider account. Without it, `s-fonts` and `s-layout` are ignored. They affect only this subscription. See [appearance](subscription-metadata.md) and [Provider ID requirements](what-needs-an-active-provider-id.md). Use the same names without `#` in HTTP headers.

### When the panel has no field for a header

Use built-in settings for standard metadata. SMProxy-specific keys such as `s-fonts` and `s-layout` must be supplied explicitly through supported custom response headers, a text subscription template, or your own handler/reverse proxy **on the subscription route only**. Otherwise a panel change is needed. Putting metadata in a server name does not make it a response header.

For Base64, assemble the links and comments first, then encode the result. For JSON, use HTTP response headers. Enabling JSON does not automatically add appearance settings or a Provider ID.

## Identifying SMProxy

SMProxy sends its own User-Agent, shaped as `SMProxy/<version>/<build>-<platform>`. Match **`(?i)^SMProxy/`** rather than a specific build or Android only.

Do not impersonate Happ, INCY, Clash or v2rayNG: panels may return different settings and node sets. `Accept: application/json` is not a universal request for Xray configuration; JSON may also be sing-box configuration or account status.

### Why not append `Happ-compatible` to the User-Agent

Panels recognize Happ differently: the checked 3x-ui matches the standalone word `happ` anywhere in the string, while Remnawave and Marzban expect a `Happ/` prefix. Appending `Happ-compatible` after `SMProxy/...` is therefore not capability negotiation. It enables Happ settings on one panel and does nothing on another. Support for individual headers does not guarantee support for another client's encrypted payloads, commands or every setting. Keep SMProxy's own identity and add a panel-side SMProxy rule.

## 3x-ui

Open **Settings → Subscription → Formats** (labels vary by version).

- **Text/Base64:** enable subscriptions (`subEnable`). `subEncrypt=true` Base64-encodes the list; it is not encryption. Share the actual `subPath` URL. Set `subTitle`, `subSupportUrl`, profile-page settings and `subUpdates` (hours).
- **Separate JSON URL:** enable `subJsonEnable` and share the panel-generated URL using `subJsonPath`.
- **JSON on the ordinary URL for SMProxy:** additionally enable `subJsonAutoDetect` and set `subJsonUserAgentRegex=(?i)^SMProxy/`. Ensure an earlier Clash matcher does not intercept it.

The checked version **omits TUIC and AmneziaWG from JSON output**. Prefer text/Base64 for mixed subscriptions and compare all nodes before switching. Some Happ/INCY descriptions and special settings are UA-gated; they do not automatically reach SMProxy. Do not append `html=1` or `view=html` to an application subscription URL.

## Remnawave

In **Subscription → Response Rules**, add an enabled rule **above a general matching rule**:

- Header: `User-Agent`; operator: starts with (`STARTS_WITH`); value: `SMProxy/`; case sensitivity: off. Alternatively use `REGEX` with `^SMProxy/` and case sensitivity off; do not use the inline `(?i)` flag in JavaScript regex.
- Response: **XRAY_BASE64** for server links or **XRAY_JSON** for full configuration.
- Set profile metadata in subscription/profile settings and supported custom response headers.

Rules can inspect other request headers too. The known-client fallback for JSON at the base URL does not include SMProxy: use an explicit rule. A `/json` suffix works only when the administrator permits format selection by path. Node availability can depend on output format and client capabilities; compare the complete list.

## Marzban

The ordinary URL returns Base64 links for an unrecognized User-Agent. Set `SUB_PROFILE_TITLE`, `SUB_SUPPORT_URL` and `SUB_UPDATE_INTERVAL`; metadata is delivered as HTTP headers.

Use **`.../<token>/v2ray-json`** for explicit JSON or `.../<token>/v2ray` for Base64, preserving the panel URL prefix and token. `USE_CUSTOM_JSON_DEFAULT` and `USE_CUSTOM_JSON_FOR_*` still rely on known-client detection; enabling them does not register SMProxy. Returning JSON to SMProxy at the base URL requires a panel/fork change. Do not change the client's identity to work around this.

## PasarGuard

In subscription settings, add a **client rule** before a general or blocking rule:

```json
{"pattern":"(?i)^SMProxy/","target":"links_base64","response_headers":{}}
```

`links` selects plain text, `links_base64` selects Base64 and `xray` selects Xray JSON. This is one rule, not a complete settings file. Enable the corresponding format. The checked version returns **406 Client not supported** when no rule matches.

Set title, support, interval and other subscription metadata in subscription settings. Rule-level `response_headers` can add values. Placement **header / body_start / body_end** sends metadata as HTTP headers or `#key: value` comments at the beginning/end of text or Base64 output. For JSON, use HTTP headers rather than comments. SMProxy Provider ID requirements still apply.

## Hiddify

Use URLs generated by the user's subscription page:

- `/sub`: plain server links;
- `/sub64`: Base64 server links;
- `/xray`: Xray JSON;
- `/auto`: UA/settings-based selection with a link-list fallback.

These are suffixes within the private user URL, not paths to append at the domain root. Preserve the secret prefix and user ID. Configure title/branding and support in profile/branding settings. Shared response headers contain title, usage, quota, expiry and interval. Do not assume `/auto` selects JSON for SMProxy; use the explicit Xray URL when required, then compare all nodes.

## Verify before distributing

1. Import and refresh in current SMProxy: check title, usage/unlimited status, expiry, support and node count.
2. Test plain text and Base64, including body metadata. JSON MIME type alone proves nothing: the body must be compatible Xray configuration, not sing-box or account status.
3. Check every protocol/transport you distribute, especially AmneziaWG, TUIC, Hysteria 2 and AnyTLS. Do not switch to a format that loses nodes.
4. Verify refresh uses the same URL. An HTTP error, empty body or HTML page is not a valid replacement subscription.
5. Keep real subscription tokens, configurations and passwords out of public reports. Share sanitized headers and response structure for diagnostics.

[Link formats](link-formats.md) · [Metadata and appearance](subscription-metadata.md) · [Request headers](request-headers-client-server.md) · [Routing](routing-profiles.md)

## Source references

- [3x-ui (5297fd3)](https://github.com/MHSanaei/3x-ui/blob/5297fd3c8495d80fab97ae511553fa545c69e913/internal/sub/controller.go)
- [Remnawave (6853666)](https://github.com/remnawave/backend/blob/6853666801d6d1925b6aec55824106100485777a/src/modules/subscription-response-rules/services/response-rules-matcher.service.ts)
- [Marzban (7f396db)](https://github.com/Gozargah/Marzban/blob/7f396db3e703d71a28060bc9ce4a532ec64cb1f4/app/routers/subscription.py)
- [PasarGuard (2b75db1)](https://github.com/PasarGuard/panel/blob/2b75db15cb0019a00252c59f9d1c34e6082a121f/app/operation/subscription.py)
- [Hiddify (704e640)](https://github.com/hiddify/Hiddify-Panel/blob/704e64035b84253613ad44c8314afc3fd69cf395/hiddifypanel/panel/user/user.py)

## WireGuard / AmneziaWG URI-shaped links

Android 573, Apple 439 and Windows/Linux 332 also accept `amneziawg://PRIVATE_KEY@host:port?publickey=PUBLIC_KEY&address=10.0.0.2%2F32#Name` and the equivalent `wireguard://`, `awg://` and `wg://` forms. Percent-encode keys, query values and the name; the default port is 51820. This is an additional format: existing Base64 `.conf` links remain supported.

The URI is normalized through the same `.conf` parser. Supported fields include `publickey`, `presharedkey`, `address`, `dns`, `mtu`, `allowedips`, `keepalive`/`persistentkeepalive`; AWG options `jc`, `jmin`, `jmax`, `s1`–`s4`, `h1`–`h4` (including ranges), `headerprotectionkey`, `contentpaddingaddition`, the rekey/reject/keepalive timers, `maxhandshakeattempts`, `i1`–`i5`, `disablecookies` and `randomtrailers`. Query field names are case-insensitive; hyphen/underscore spelling variants normalize to the same field. IPv6 endpoints are supported. The existing `.conf` option rules apply. Native Amnezia WG/AWG containers are described below.


## Native Amnezia containers

Starting with Android 574, Apple 440 and Windows/Linux 334, WG/AmneziaWG imports also accept native Amnezia JSON containers packed as **Base64URL(uint32 big-endian uncompressed size + zlib(JSON))** (Qt `qCompress`). The same container is recognized for `vpn://`, `wireguard://`, `amneziawg://`, `awg://` and `wg://`; this is content-based decoding, not a special case limited to `vpn://`. A Base64-encoded uncompressed JSON container is accepted too. Existing plain Base64 `.conf` links and URI-shaped links continue to work.

The importer selects the container named by `defaultContainer`, reads `awg.last_config` or `wireguard.last_config` (JSON string or object), and extracts its `config` INI text. A direct INI string in `last_config` is accepted. The original configuration goes through the existing WG/AWG parser, preserving its keys, ranges and obfuscation fields; `description` supplies the name unless the link has a `#Name` fragment. An unsupported selected container is rejected rather than silently selecting another VPN. This support covers WG/AWG payloads; it does not add OpenVPN or other unsupported native protocols.

The compressed input is limited to 1 MiB of Base64 text and 4 MiB after decompression. Invalid size, corrupted zlib data and containers without a complete `[Interface]`/`[Peer]` configuration are rejected. Outer SMProxy encrypted links, Base64 wrappers and QR import continue through the same import pipeline.


<a id="crypt2"></a>

<a id="addhw-crypt2"></a>

## Device-bound crypt2 links (addhw)

**Supported by Android / Android TV 597+, Apple 461+, Windows / Linux 374+. Android and desktop builds are published; Apple 461 is uploaded to App Store Connect; TestFlight availability and store release depend on Apple review.** Earlier clients must use the legacy crypt1 form. Ordinary crypt2 links have their separate, earlier minimum versions below.

- Legacy/default: `smproxy://addhw/<crypt1-payload>` — unchanged.
- New: `smproxy://addhw/crypt2/<crypt2-payload>`.
- Updated clients also accept explicit `smproxy://addhw/crypt1/<crypt1-payload>`; use the legacy form when supporting older clients.
- The legacy `smartvpn://` scheme accepts the same forms. Foreign schemes do not unlock HWID links.

Encrypt the UTF-8 JSON **object** `{"u":"https://example.com/sub/abc","h":"DEVICE_HWID"}`. `u` must be an HTTP(S) subscription URL; `h` is the HWID shown by SMProxy on the target device. The crypt2 payload uses exactly the public key/envelope documented below, without a nested `smproxy://crypt2/` prefix inside the payload.

The client decrypts first, checks the HWID case-insensitively, then imports the URL through the existing device-bound path. A wrong HWID, invalid JSON/URL or failed authentication tag is rejected; there is no unbound fallback. Import via clicking, QR and pasting follows the same check. This is a client-side binding, not server-side authentication.

For local generation, pass `JSON.stringify({u: url, h: hwid})` to the published crypt2 encoder, then replace only its leading `smproxy://crypt2/` with `smproxy://addhw/crypt2/`. Do not encrypt the subscription URL alone: the binding requires both fields.

### HWID generator API

`POST https://provider.smproxy.io/public/hwid-link` — no authentication; JSON and form-urlencoded are supported.

| Request field | Required | Meaning |
|---|---|---|
| `url` | Yes | HTTP(S) subscription URL. |
| `hwid` | Yes | Target SMProxy device HWID. |
| `type` | No | `crypt1` or `crypt2`; defaults to **crypt1**. |

Default request: `{"url":"https://example.com/sub/abc","hwid":"DEVICE_HWID"}`.

Default response:

```json
{"type":"crypt1","link":"smproxy://addhw/<payload>","cryptedPart":"<payload>"}
```

For crypt2:

```sh
curl -X POST https://provider.smproxy.io/public/hwid-link \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com/sub/abc","hwid":"DEVICE_HWID","type":"crypt2"}'
```

```json
{"type":"crypt2","link":"smproxy://addhw/crypt2/<payload>","cryptedPart":"<payload>"}
```

```sh
curl -X POST https://provider.smproxy.io/public/hwid-link \
  --data-urlencode 'url=https://example.com/sub/abc' \
  --data-urlencode 'hwid=DEVICE_HWID' \
  --data-urlencode 'type=crypt2'
```

`type` in the response identifies the encryption actually used. `cryptedPart` is only the encrypted JSON, without `addhw/` or `crypt2/`. Use `link` unchanged for import/QR. Invalid type returns HTTP 400. The website [HWID generator](https://smproxy.io/link-hwid.html) also has a type selector, defaulting to crypt1.

## crypt2: local public-key encryption

Available from Apple (iOS, macOS, tvOS) **3.0.45 (460)**, Android / Android TV **3.0.1 (596)** and Windows / Linux **2.0.21 (373)**. Older clients do not support `crypt2`; use `crypt1` for those versions. Existing `crypt1` links and the current API remain compatible.

A panel or provider can generate `crypt2` entirely locally with the public key below. There is no API call, registration or Provider ID requirement for encryption/import. Provider-gated metadata retains its normal active-Provider-ID requirements after decryption.

- Import / QR: `smproxy://crypt2/<payload>` (legacy `smartvpn://crypt2/` also accepted).
- Encrypted response-header or body-metadata value: `crypt2/<payload>`; `crypt2:<payload>` is also accepted for metadata.
- Routing: `smproxy://routing/onadd/crypt2/<payload>`; encrypt the routing JSON or source URL as the plaintext.
- The plaintext is the original UTF-8 value, not its Base64 representation. Subscription URLs, supported individual server links, lists and routing payloads follow the same import checks as `crypt1`.
- Encrypted subscriptions retain the same hidden-URL/config behavior as `crypt1`, including backup and TV transfer. This is independent of the existing provider-authorized `hide-settings: 0` override.

### Public key

Save this complete SPKI PEM as `crypt2-public.pem`. It is safe to distribute; **do not generate your own replacement key pair**: clients need the matching private key. Key ID: `b9e3c20a4eaedb4d` (first eight raw bytes of SHA-256 of the DER SPKI).

```pem
-----BEGIN PUBLIC KEY-----
MIIBojANBgkqhkiG9w0BAQEFAAOCAY8AMIIBigKCAYEA0er4HtHHZXM0LV3XUyoi
26NdshuR/ypxRQpFGpwBXI6l4VWr6Leln+VG16OH1FaHLNhrSX3bPTlEi0ZsLiH1
D3WQsi7pFJsYl3/zBXHo/ExEfbJDcHWL+iW/xw2W5vCfAikKH0Rcikc4UpwE0Isp
v7PiAMHsBEBz6ymFIW8XGeWEJk/m9y3ve+TalimHXukQSiR9TrdRCHaoihi+PvxS
QZt0CVmiaLye3kEeZ0cP6SP8DQVA3FOLmrhv9Q9zoEn9w2bMFsZlpSQ4+sO9ekFJ
yv9lTc5vXATlNqrWw+yPlJFK9x6mRslVwfG8w6KfsEts2ywRgGifX/aWjGYBZ02K
6anJIAnr9EfXe/lzN5+mRfWGeR8cPO8tXB3RGrvpFfsL8v//xGoYAr38m93CIDIT
UQd3LvFgTo9xh1PAaSpQAziZZznPADqhH0SvYNbnWumbpGdk/yZjvxSsZfriavf3
4qIgAxdLrdXVp98f7cXiRR95bhoCPRyS+QaRZAP/pGlbAgMBAAE=
-----END PUBLIC KEY-----
```

Only the public key is published here. The matching private key is embedded in the clients and must not be included in panel examples. This enables local encryption without distributing the decryption key to panel code; it does not make a client-held private key impossible to extract, and encryption does not authenticate the provider.

### Exact interoperable format

1. Generate a fresh random 32-byte AES key and a fresh random 12-byte nonce for every encryption.
2. Encrypt the AES key with RSA-3072 OAEP: digest **SHA-256**, MGF1 digest **SHA-256**, empty label. The wrapped key is exactly 384 bytes. Do not use OAEP's SHA-1 defaults.
3. Encrypt the original UTF-8 text with AES-256-GCM, that key and nonce, a 16-byte tag and the exact 14-byte ASCII additional authenticated data `SMProxy crypt2` (no newline/NUL).
4. Concatenate **raw bytes**: `keyId[8] || wrappedKey[384] || nonce[12] || ciphertext[N] || tag[16]`. Total: `N + 420` bytes. Key ID is bytes `b9 e3 c2 0a 4e ae db 4d`, not its hexadecimal ASCII spelling.
5. Encode with URL-safe Base64 without padding and prefix with `smproxy://crypt2/` for an import link or `crypt2/` for a metadata value. Clients also accept standard Base64 and padding. Do not percent-encode or Base64-wrap the plaintext before encryption.

Never reuse the AES key/nonce. Unknown key IDs, malformed or modified envelopes, failed OAEP/GCM validation and invalid UTF-8 are rejected. Generated links are intentionally different on each invocation; compare their decrypted plaintext, not byte-for-byte ciphertext. `crypt2` is not a signature.

### Local encryption examples

All examples below read only `crypt2-public.pem`, print a complete import link and require no private key or network request. For a metadata value replace the leading `smproxy://crypt2/` with `crypt2/`; for routing append that value after `smproxy://routing/onadd/`.

### Node.js (standard library)

```javascript
// Node.js standard library; reads only the public key.
const crypto = require('node:crypto');
const fs = require('node:fs');
function encryptCrypt2(text, publicPem) {
  const publicKey = crypto.createPublicKey(publicPem);
  const spki = publicKey.export({ type: 'spki', format: 'der' });
  const keyId = crypto.createHash('sha256').update(spki).digest().subarray(0, 8);
  const key = crypto.randomBytes(32), nonce = crypto.randomBytes(12);
  const wrapped = crypto.publicEncrypt({ key: publicKey, padding: crypto.constants.RSA_PKCS1_OAEP_PADDING, oaepHash: 'sha256' }, key);
  if (wrapped.length !== 384) throw new Error('SMProxy crypt2 requires its RSA-3072 public key');
  const cipher = crypto.createCipheriv('aes-256-gcm', key, nonce);
  cipher.setAAD(Buffer.from('SMProxy crypt2', 'utf8'));
  const body = Buffer.concat([cipher.update(text, 'utf8'), cipher.final()]);
  return 'smproxy://crypt2/' + Buffer.concat([keyId, wrapped, nonce, body, cipher.getAuthTag()]).toString('base64url');
}
module.exports = { encryptCrypt2 };
if (require.main === module) {
  if (process.argv.length !== 4) throw new Error('Usage: node encrypt-crypt2.js crypt2-public.pem "https://example.com/sub/abc"');
  console.log(encryptCrypt2(process.argv[3], fs.readFileSync(process.argv[2], 'utf8')));
}
```

```sh
node encrypt-crypt2.js crypt2-public.pem "https://example.com/sub/abc"
```

### Python 3 + cryptography

```python
# pip install cryptography
import base64, hashlib, os, sys
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def encrypt_crypt2(text, public_pem):
    public = serialization.load_pem_public_key(public_pem)
    spki = public.public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    kid = hashlib.sha256(spki).digest()[:8]
    key, nonce = os.urandom(32), os.urandom(12)
    wrapped = public.encrypt(key, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
    if len(wrapped) != 384:
        raise ValueError('SMProxy crypt2 requires its RSA-3072 public key')
    sealed = AESGCM(key).encrypt(nonce, text.encode('utf-8'), b'SMProxy crypt2')
    payload = base64.urlsafe_b64encode(kid + wrapped + nonce + sealed).decode().rstrip('=')
    return 'smproxy://crypt2/' + payload

if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('Usage: python encrypt-crypt2.py crypt2-public.pem "https://example.com/sub/abc"')
    with open(sys.argv[1], 'rb') as f:
        print(encrypt_crypt2(sys.argv[2], f.read()))
```

```sh
python -m pip install cryptography
python encrypt-crypt2.py crypt2-public.pem "https://example.com/sub/abc"
```

### Go (standard library)

```go
package main

import (
    "crypto/aes"
    "crypto/cipher"
    "crypto/rand"
    "crypto/rsa"
    "crypto/sha256"
    "crypto/x509"
    "encoding/base64"
    "encoding/pem"
    "fmt"
    "io"
    "os"
)

func encryptCrypt2(text string, publicPEM []byte) (string, error) {
    block, _ := pem.Decode(publicPEM)
    if block == nil { return "", fmt.Errorf("invalid public key") }
    parsed, err := x509.ParsePKIXPublicKey(block.Bytes)
    if err != nil { return "", err }
    public, ok := parsed.(*rsa.PublicKey)
    if !ok || public.Size() != 384 { return "", fmt.Errorf("RSA-3072 public key required") }
    kid := sha256.Sum256(block.Bytes)
    key, nonce := make([]byte, 32), make([]byte, 12)
    if _, err = io.ReadFull(rand.Reader, key); err != nil { return "", err }
    if _, err = io.ReadFull(rand.Reader, nonce); err != nil { return "", err }
    wrapped, err := rsa.EncryptOAEP(sha256.New(), rand.Reader, public, key, nil)
    if err != nil { return "", err }
    blockCipher, err := aes.NewCipher(key)
    if err != nil { return "", err }
    gcm, err := cipher.NewGCM(blockCipher)
    if err != nil { return "", err }
    out := append([]byte{}, kid[:8]...)
    out = append(out, wrapped...)
    out = append(out, nonce...)
    out = gcm.Seal(out, nonce, []byte(text), []byte("SMProxy crypt2"))
    return "smproxy://crypt2/" + base64.RawURLEncoding.EncodeToString(out), nil
}

func main() {
    if len(os.Args) != 3 { panic("Usage: go run encrypt-crypt2.go crypt2-public.pem URL") }
    public, err := os.ReadFile(os.Args[1]); if err != nil { panic(err) }
    link, err := encryptCrypt2(os.Args[2], public); if err != nil { panic(err) }
    fmt.Println(link)
}
```

```sh
go run encrypt-crypt2.go crypt2-public.pem "https://example.com/sub/abc"
```

### PHP 8.5+ + OpenSSL

```php
<?php
// PHP 8.5+ with OpenSSL: the final parameter explicitly selects OAEP SHA-256.
function encryptCrypt2(string $text, string $publicPem): string {
    $public = openssl_pkey_get_public($publicPem);
    if ($public === false) throw new RuntimeException('Invalid public key');
    $details = openssl_pkey_get_details($public);
    if ($details === false || $details['type'] !== OPENSSL_KEYTYPE_RSA || $details['bits'] !== 3072) {
        throw new RuntimeException('RSA-3072 public key required');
    }
    $spki = base64_decode(preg_replace('/-----[^-]+-----|\s/', '', $details['key']), true);
    $kid = substr(hash('sha256', $spki, true), 0, 8);
    $key = random_bytes(32); $nonce = random_bytes(12);
    if (!openssl_public_encrypt($key, $wrapped, $public, OPENSSL_PKCS1_OAEP_PADDING, 'sha256')) {
        throw new RuntimeException('RSA encryption failed');
    }
    $body = openssl_encrypt($text, 'aes-256-gcm', $key, OPENSSL_RAW_DATA, $nonce, $tag, 'SMProxy crypt2', 16);
    if ($body === false) throw new RuntimeException('AES encryption failed');
    return 'smproxy://crypt2/' . rtrim(strtr(base64_encode($kid . $wrapped . $nonce . $body . $tag), '+/', '-_'), '=');
}
if ($argc !== 3) throw new RuntimeException('Usage: php encrypt-crypt2.php crypt2-public.pem URL');
echo encryptCrypt2($argv[2], file_get_contents($argv[1])) . PHP_EOL;
```

```sh
php encrypt-crypt2.php crypt2-public.pem "https://example.com/sub/abc"
```

PHP before 8.5 cannot select the required OAEP digest with this built-in function: use a library with explicit OAEP SHA-256/MGF1 SHA-256 support instead of changing the padding. [PHP API reference](https://www.php.net/manual/en/function.openssl-public-encrypt.php).

<a id="plain-vless"></a>

## VLESS without TLS

From Apple **3.0.46 (462)**, Android / Android TV **598**, and Windows / Linux **2.0.23 (375)**, SMProxy accepts VLESS configurations with `security=none` and `encryption=none` for public IP addresses and domains as well as private endpoints. This restores compatibility with existing providers' plain VLESS configurations; there is no extra switch or subscription header.

The supplied connection settings are preserved: SMProxy does not automatically add TLS, REALITY or VLESS Encryption. TLS certificate verification and the requirements of transports such as XDrive remain unchanged. Existing saved plain VLESS configurations can be used after updating the application; the subscription does not need to be recreated for this core compatibility change.

## Visual metadata examples

Browser-rendered desktop component screenshots in dark/light themes and complete response-header snippets: [subscription metadata visual examples](https://docs.smproxy.io/en/dev-docs/subscription-metadata/#visual-examples). Covers title/contact links/usage, announce, banners and colors, Telegram-only/site-only/combined renewal, actual expiry, fonts and density. Renewal accepts `sub-expire-button-link-site`, `sub-expire-button-link-tg`, or both; do not omit Telegram from examples. `sub-expire:1` is not proof that the expiry timestamp has passed.


# Provider-controlled app settings

Corrected scope separation: Android615, Apple3.0.50(475), Windows/Linux2.0.35(387). Older clients may ignore keys they do not recognize. Store availability is independent of this contract.
`s-settings` is an optional subscription response header containing a JSON object. **Every setting requires an active Provider ID** supplied in the same response (`s-providerid`, compatible `providerid`). An unknown or inactive ID cannot change settings.

```http
s-providerid: YOUR_PROVIDER_ID
s-settings: {"version":1,"settings":{"autoConnect":true,"launchAtLogin":true,"launchAtBoot":true,"autoConnectOnWifi":true,"autoConnectOnMobile":false,"theme":"dark"}}
```

## Application and precedence

- The command applies when the **selected subscription** is loaded/refreshed; on a fresh installation without a selected server, the first subscription is eligible. Refreshing another subscription does not change global settings.
- This saves user preferences; it does not lock the settings interface. The user can edit them. The next response from the selected active provider can set explicitly listed values again. Deactivating the Provider ID blocks new writes but does not reset preferences already saved.
- An omitted header, omitted key or JSON `null` **changes nothing**. `false`, `0` and a permitted empty string are explicit values. JSON booleans are `true`/`false`, not strings or numeric flags.
- HTTP takes precedence over a same-name `#s-settings: {...}` body line, including a whole-list Base64 subscription. Existing encrypted metadata values `crypt1/…` and `crypt2/…` are supported. Do not Base64-wrap the JSON itself.
- Limit: 32768 UTF-8 bytes after decryption, single-line JSON without CR/LF; strings are limited to 4096 bytes. Unknown keys are ignored. An invalid type or value of a known key rejects the entire command before preference writes. Settings unsupported by the platform are not applied.
- Core parameters take effect on the next connection. This does not bypass manual VPN disconnection or force an immediate reconnect. On Android the UI process writes settings; a background VPN-process subscription refresh alone does not apply `s-settings`.
- Autostart: `launchAtBoot` is Android-only; `launchAtLogin` is Windows/Linux/macOS. Starting an app at OS boot is unavailable on iOS/iPadOS/tvOS. VPN consent, login-item approval, notification permission and battery restrictions remain controlled by the OS. A failed system operation is not reported as successful autostart.
- `s-settings` changes global preferences. Existing `s-fonts`, `s-layout`, `s-dns`, `s-fragment` and other subscription overrides retain their separate contracts and connection precedence. Routing and Android application lists use existing routing-/per-app-proxy headers. Servers, personal URLs, HWID, accounts, cryptographic keys, deletion and export commands are not settings in this command.

## Complete registry

Only 19 app-wide behavior preferences belong in this list. Apple launchAtLogin and showInMenuBar apply to macOS only.

[Machine-readable JSON Schema](https://docs.smproxy.io/assets/provider-settings-v1.schema.json).

| Key | Type / accepted values | Platforms |
|---|---|---|
| `autoConnect` | boolean | Apple, Android, Windows/Linux |
| `autoConnectOnWifi` | boolean | Apple, Android |
| `autoConnectOnMobile` | boolean | Apple, Android |
| `launchAtLogin` | boolean | Apple, Windows/Linux |
| `liveActivityEnabled` | boolean | Apple |
| `silentReconnect` | boolean | Apple, Android |
| `disconnectOnTaskRemoved` | boolean | Android625+; default `true` from631 (`false` in625–630); explicit saved values are preserved |
| `enableTrafficStats` | boolean | Apple, Android, Windows/Linux |
| `appTextSize` | integer; -3…3 | Apple |
| `theme` | string: `system`, `light`, `dark` | Apple, Android, Windows/Linux |
| `subAutoRefresh` | boolean | Apple, Android, Windows/Linux |
| `subRefreshOnOpen` | boolean | Apple, Android, Windows/Linux |
| `collapsibleSubs` | boolean | Apple, Android, Windows/Linux |
| `showSpeed` | boolean | Apple, Android, Windows/Linux |
| `showSessionTraffic` | boolean | Apple, Android, Windows/Linux |
| `launchAtBoot` | boolean | Android |
| `autoConnectDelaySeconds` | integer; 0…300 | Windows/Linux |
| `appLanguage` | string: `system`, `ru`, `en` | Apple, Android, Windows/Linux |
| `showInMenuBar` | boolean | Apple |

Android advanced timing controls are available from build 614. An empty string restores the built-in timing; `*Sec` uses seconds, `*Ms` milliseconds and `advLogSizeKb` KB. Use a positive integer represented as a string.

## Subscription appearance and connection metadata

[Subscription appearance — s-fonts, s-layout, s-actions](subscription-appearance.md). These fields are removed from `s-settings`: they must not modify other subscriptions. DNS/bypass/reconnect/update interval use their dedicated headers.

## Complete local-settings scope audit

All99 local preferences were classified:19 app-wide,41 subscription,39 local-only. A local or backup preference is not automatically a remote API. Device security, local proxies, diagnostics and connection-engine preferences without a dedicated subscription contract are not accepted by `s-settings`; they remain editable locally. Removed keys are ignored and never rewrite global preferences. Previously saved values are not reset automatically.

| Preference | Scope | Delivery |
|---|---|---|
| `autoConnect` | application | s-settings |
| `autoConnectOnWifi` | application | s-settings |
| `autoConnectOnMobile` | application | s-settings |
| `launchAtLogin` | application | s-settings |
| `liveActivityEnabled` | application | s-settings |
| `requireSignCheck` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `killSwitch` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `pingMode` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `pingUrl` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `pingMethod` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `silentReconnect` | application | s-settings |
| `enableTrafficStats` | application | s-settings |
| `textScale` | subscription | s-fonts: text |
| `subscriptionNameScale` | subscription | s-fonts: subscription-name |
| `serverNameScale` | subscription | s-fonts: server-name |
| `appTextSize` | application | s-settings |
| `theme` | application | s-settings |
| `mtu` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `advCheckTimeoutMs` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `allowUntrustedSubscriptionTLS` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `advLogSizeKb` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `neBufferKB` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `preferredIpType` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `socksEnabled` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `socksPort` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `socksUser` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `socksPassword` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `httpInboundEnabled` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `httpPort` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `proxyExternalBind` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `proxyBindAddress` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `localDnsEnabled` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `localDnsPort` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `dnsCapture` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `dohEnabled` | subscription | s-dns |
| `dohCascadeEnabled` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `dohUrl` | subscription | s-dns |
| `reconnectOnSubscriptionUpdate` | subscription | s-reconnect-on-update |
| `realityDisablePq` | subscription | s-reality-disable-pq |
| `fragmentEnabled` | subscription | s-fragment |
| `noiseEnabled` | subscription | s-noise |
| `noiseType` | subscription | s-noise |
| `noisePacket` | subscription | s-noise |
| `noiseDelay` | subscription | s-noise |
| `resolveAddressEnabled` | subscription | s-resolve |
| `resolveAddressDoh` | subscription | s-resolve |
| `resolveAddressBootstrapIP` | subscription | s-resolve |
| `fragmentPackets` | subscription | s-fragment |
| `fragmentLength` | subscription | s-fragment |
| `fragmentInterval` | subscription | s-fragment |
| `fragmentMaxSplit` | subscription | s-fragment |
| `muxEnabled` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `muxConcurrency` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `muxXudpConcurrency` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `muxXudpProxyUDP443` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `xmuxEnabled` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `xmuxMaxConcurrency` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `xmuxMaxConnections` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `subAutoRefresh` | application | s-settings |
| `subRefreshIntervalHours` | subscription | profile-update-interval |
| `subRefreshOnOpen` | application | s-settings |
| `collapsibleSubs` | application | s-settings |
| `showSpeed` | application | s-settings |
| `showSessionTraffic` | application | s-settings |
| `pingProxyMode` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `runMode` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `launchAtBoot` | application | s-settings |
| `autoConnectDelaySeconds` | application | s-settings |
| `advDnsTimeoutMs` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `appLanguage` | application | s-settings |
| `devMode` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `showInMenuBar` | application | s-settings |
| `protocolScale` | subscription | s-fonts: protocol |
| `layoutDensity` | subscription | s-layout: density |
| `layout.card-padding-x` | subscription | s-layout: card-padding-x |
| `layout.card-padding-y` | subscription | s-layout: card-padding-y |
| `layout.info-gap` | subscription | s-layout: info-gap |
| `layout.server-padding-y` | subscription | s-layout: server-padding-y |
| `layout.server-gap` | subscription | s-layout: server-gap |
| `layout.card-gap` | subscription | s-layout: card-gap |
| `action.check.button` | subscription | s-actions: check.button |
| `action.check.scale` | subscription | s-actions: check.scale |
| `action.check.size` | subscription | s-actions: check.size |
| `action.check.style` | subscription | s-actions: check.style |
| `action.account.button` | subscription | s-actions: account.button |
| `action.account.scale` | subscription | s-actions: account.scale |
| `action.account.size` | subscription | s-actions: account.size |
| `action.account.style` | subscription | s-actions: account.style |
| `action.support.button` | subscription | s-actions: support.button |
| `action.support.scale` | subscription | s-actions: support.scale |
| `action.support.size` | subscription | s-actions: support.size |
| `action.support.style` | subscription | s-actions: support.style |
| `advWifiReturnSec` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `advNetStableSec` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `advLostRecheckSec` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `advDupWindowSec` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |
| `advCoreStartSec` | local-only | Local Settings; connection-specific options may be supplied in server configuration where supported. |


# Оформление подписки

Провайдер задаёт оформление **своей подписки** отдельными заголовками ответа. Это не глобальная команда `s-settings`. Требуется активный `s-providerid`; импорт обычной подписки и подключение не требуют Provider ID.

```http
s-providerid: YOUR_PROVIDER_ID
s-fonts: {"text":90,"subscription-name":95}
s-layout: {"density":"compact","info-gap":2}
s-actions: {"check":{"button":true,"scale":110,"size":0,"style":"glass"},"account":{"button":true,"style":"outline"},"support":{"scale":110}}
```

## Три отдельных заголовка

| Заголовок | Что меняет |
|---|---|
| `s-fonts` | Размеры текста, названия подписки, сервера и протокола: `text`, `subscription-name`, `server-name`, `protocol`; числа 60–120 в процентах. |
| `s-layout` | Плотность `compact`, `normal`, `comfortable` и отступы карточки/строк. |
| `s-actions` | Оформление действий `check` («Проверить»), `account` («Личный кабинет»), `support` («Поддержка»). |

Полные значения `s-fonts` и `s-layout`: [метаданные подписки](subscription-metadata.md#оформление--размеры-текста-подписки).

## Кнопки — s-actions

Поддерживается с Android 615, Apple 3.0.50 (475), Windows/Linux 2.0.35 (387). Каждое действие содержит независимый объект с необязательными полями:

| Поле | Значение |
|---|---|
| `button` | JSON `true` — кнопка; `false` — исходный вид ссылки. Без настройки меняется только шрифт. |
| `scale` | Число 75–150 процентов: `110` = 110%, не `1.1`. |
| `size` | Целое `0` компактная, `1` обычная, `2` крупная. Влияет только при `button:true`. |
| `style` | `glass`, `filled`, `outline`. Влияет только при `button:true`. |

Исходное оформление приложения: ссылка, шрифт 100%, размер кнопки 0, стиль glass. Пользователь может изменить локальные базовые настройки в «Оформление → Кнопки действий».

## Область действия и приоритет

- Кабинет и поддержка используют оформление своей карточки. «Проверить» использует подписку выбранного сервера; без неё действуют локальные настройки. Две подписки одного провайдера тоже независимы.
- Заголовки не записывают значения в глобальные предпочтения. Явно заданное поле активной подписки перекрывает локальный параметр только при её отображении. Остальные поля берутся локально.
- Отсутствующий заголовок/поле или JSON `null` не задаёт override. `false` и `0` — явные значения. При исчезновении заголовка или деактивации провайдера возвращается локальное оформление. Для полей из панели провайдера сохраняется существующее правило: каждый источник очищает только свои значения.
- HTTP имеет приоритет над одноимённой строкой `#s-actions: {...}` в теле; поддерживаются whole-list Base64 и существующие crypt1/crypt2 значения метаданных.
- JSON до 8192 байт UTF-8, без CR/LF. Невалидное известное поле отменяет весь `s-actions`; неизвестные поля игнорируются. Не кодируйте числовые поля в Base64.
- Оформление не создаёт отсутствующие ссылки и не включает поддержку. Встроенная поддержка требует активного Provider ID, включения поддержки и поддерживаемого протокола.

## Что остаётся общим

Тема, язык, масштаб всего приложения, автозапуск и автоподключение относятся ко всему приложению. [Настройки приложения от провайдера](provider-settings.md) содержат только отдельный разрешённый список `s-settings`; там больше нет шрифтов карточки, отступов и `action.*`.

**Совместимость:** Android 614 / Apple 474 / Desktop 386 принимали ошибочный расширенный `s-settings`, сохранявший оформление глобально. Обновите клиент и замените `action.*`, `layout.*` и шрифты в этом заголовке отдельными `s-actions`, `s-layout`, `s-fonts`. Новые клиенты эти старые ключи игнорируют. Ранее сохранённые локальные значения не сбрасываются автоматически: их прежнее пользовательское значение неизвестно; при необходимости используйте локальный сброс оформления.


# Subscription appearance

Providers style **their own subscription** using separate response headers. These are not the global `s-settings` command. An active `s-providerid` is required. Ordinary subscription import and connections do not require a Provider ID.

```http
s-providerid: YOUR_PROVIDER_ID
s-fonts: {"text":90,"subscription-name":95}
s-layout: {"density":"compact","info-gap":2}
s-actions: {"check":{"button":true,"scale":110,"size":0,"style":"glass"},"account":{"button":true,"style":"outline"},"support":{"scale":110}}
```

## Three separate headers

| Header | Purpose |
|---|---|
| `s-fonts` | Text, subscription name, server name and protocol sizes: `text`, `subscription-name`, `server-name`, `protocol`; numeric percentages 60–120. |
| `s-layout` | Density (`compact`, `normal`, `comfortable`) and card/row spacing. |
| `s-actions` | Styles for `check` (Check), `account` (Account), `support` (Support). |

Full `s-fonts` and `s-layout` values: [subscription metadata](subscription-metadata.md).

## Action controls — s-actions

Supported from Android 615, Apple 3.0.50 (475), Windows/Linux 2.0.35 (387). Each action is an independent object with optional fields:

| Field | Value |
|---|---|
| `button` | JSON `true`: button; `false`: original link appearance. Changing text size alone does not enable a button. |
| `scale` | Numeric percentage 75–150: `110` means 110%, not `1.1`. |
| `size` | Integer `0` compact, `1` regular, `2` large. Used only when `button:true`. |
| `style` | `glass`, `filled`, `outline`. Used only when `button:true`. |

App defaults: link appearance, 100% text size, compact button size 0, glass style. Local defaults remain editable under Appearance → Action controls.

## Scope and precedence

- Account and Support use their own card's subscription. Check uses the selected server's subscription; without one it uses local defaults. Two subscriptions from the same provider remain independent.
- Headers do not write global preferences. Explicit fields from an active subscription override local defaults only while displaying that subscription. Other fields inherit local defaults.
- Missing header/field or JSON `null` means no override. `false` and `0` are explicit values. Header removal or provider deactivation restores local appearance. Provider-panel values retain the existing ownership rule: each source clears only its own values.
- HTTP takes priority over a same-name `#s-actions: {...}` body line. Whole-list Base64 and existing crypt1/crypt2 metadata values are supported.
- JSON limit: 8192 UTF-8 bytes, no CR/LF. An invalid known field invalidates the entire `s-actions`; unknown fields are ignored. Do not Base64-wrap numeric fields.
- Styling does not create missing links or enable support. In-app support still requires an active Provider ID, support enablement and a supported protocol.

## Global app preferences

Theme, language, overall app text size, autostart and autoconnect belong to the app. [Provider app settings](provider-settings.md) now use a separate `s-settings` allowlist without card fonts, spacing or `action.*`.

**Compatibility:** Android 614 / Apple 474 / Desktop 386 accepted an incorrectly broad `s-settings` that saved appearance globally. Update clients and replace those `action.*`, `layout.*` and font keys with `s-actions`, `s-layout`, `s-fonts`. New clients ignore the old keys. Previously saved local values are not reset automatically: their earlier user values are unknown. Use the local appearance reset if needed.


## Стекло и главная кнопка — s-appearance

Заголовок `s-appearance` задаёт оформление только своей подписки. Требуется активный Provider ID. Он не записывает глобальные настройки приложения.

```http
s-appearance: {"glass":2,"connect-scale":85}
s-actions: {"check":{"button":true,"size":0,"style":"glass"},"account":{"button":true,"size":1},"support":{"button":true,"size":1}}
```

| Поле s-appearance | Значение и область действия |
|---|---|
| `glass` | Целое `0` — выключено, `1` — умеренное, `2` — выраженное. Карточка этой подписки и круг подключения, когда выбран её сервер. Навигация и остальные карточки используют свои настройки. |
| `connect-scale` | Число 75–125 процентов. `85` уменьшает круг подключения до 85%; `100` сохраняет исходный размер. Меняются круг и занимаемое им место; списки и кнопки действий не масштабируются. |

Оба поля необязательны. Без `glass` используется локальное «Оформление → Жидкое стекло», без `connect-scale` — 100%. `null` не задаёт override; `0` для стекла — явное отключение. После удаления заголовка или деактивации Provider ID возвращаются локальные значения. JSON — до 8192 байт UTF-8, без CR/LF; неверное известное поле отменяет весь объект, неизвестные поля игнорируются. HTTP имеет приоритет над `#s-appearance: {...}` в теле; поддерживается существующее шифрование метаданных. Две подписки одного провайдера независимы. Системное уменьшение прозрачности/анимации сохраняет приоритет.

Размеры и стиль «Проверить», «Личный кабинет», «Поддержка» остаются в `s-actions`; шрифты — в `s-fonts`, плотность и отступы — в `s-layout`. `s-settings` не следует использовать для оформления подписки.

Поддерживается начиная с Android 619 / Apple 479 / Windows/Linux 2.0.39 (391). Доступность сборки зависит от канала распространения и ревью; предыдущие 618 / 478 / 390 заголовок игнорируют.


## Glass and the main connection button — s-appearance

The `s-appearance` header overrides only its own subscription. An active Provider ID is required. It never writes global app preferences.

```http
s-appearance: {"glass":2,"connect-scale":85}
s-actions: {"check":{"button":true,"size":0,"style":"glass"},"account":{"button":true,"size":1},"support":{"button":true,"size":1}}
```

| s-appearance field | Value and scope |
|---|---|
| `glass` | Integer `0` Off, `1` Moderate, `2` Strong. Applies to this subscription's card and connection orb while one of its servers is selected. Navigation and other cards retain their own settings. |
| `connect-scale` | Number 75–125 percent. `85` scales the connection orb and its layout space to 85%; `100` retains its original size. Lists and action controls are not scaled. |

Both fields are optional. Missing `glass` uses local Appearance → Liquid glass; missing `connect-scale` uses 100%. `null` means no override; glass `0` explicitly disables the effect. Removing the header or deactivating the Provider ID restores local defaults. JSON is limited to 8192 UTF-8 bytes without CR/LF. An invalid known field rejects the entire object; unknown fields are ignored. HTTP wins over a `#s-appearance: {...}` body line; existing metadata encryption is supported. Two subscriptions from the same provider remain independent. System transparency and motion accessibility preferences retain priority.

Check, Account and Support sizes/styles remain in `s-actions`; fonts use `s-fonts`, density and spacing use `s-layout`. Do not use `s-settings` for subscription appearance.

Supported starting with Android619 / Apple479 / Windows/Linux2.0.39(391). Availability depends on distribution channel and review; previous618/478/390 builds ignore this header.

# Бэкенд: все настройки и оформление подписки

Проверено по исходникам Apple, Android и Windows/Linux 27.11.2026. Это справочник для реализации выдачи метаданных провайдером.

## Совместимость

- `s-actions`, изоляция `s-fonts`/`s-layout` и ограниченный `s-settings`: Android 615+, Apple 475+, Desktop 387+.
- `s-appearance`: реализованы начиная с Android 619 / Apple 479 / Desktop 391. Android618 / Apple478 / Desktop390 их не содержат. Доступность конкретной сборки зависит от канала распространения и ревью; выдавайте поля по номеру сборки клиента.

## Куда класть параметры

| Заголовок | Что меняет | Область |
|---|---|---|
| `s-appearance` | Стекло карточки/круга, размер главной кнопки | Только эта подписка |
| `s-actions` | Проверить, Личный кабинет, Поддержка | Только эта подписка |
| `s-fonts` | Размеры текста | Только эта подписка |
| `s-layout` | Плотность списка и отступы | Только эта подписка |
| `s-settings` | 19 общих настроек приложения из таблицы ниже | Сохранённые настройки приложения; только от выбранной подписки |

Все перечисленные заголовки требуют активного Provider ID. Используйте HTTP-заголовки ответа **маршрута подписки**, не всех ответов сайта. Допустимы одноимённые строки `#имя: значение` в теле, включая Base64-кодированную подписку. HTTP побеждает тело. Не заворачивайте JSON в дополнительный Base64. Существующее шифрование метаданных сохраняется.

## Готовый пример ответа

```http
s-providerid: YOUR_ACTIVE_PROVIDER_ID
s-appearance: {"glass":2,"connect-scale":85}
s-fonts: {"text":100,"subscription-name":90,"server-name":90,"protocol":95}
s-layout: {"density":"compact","card-padding-x":8,"info-gap":2,"server-gap":0}
s-actions: {"check":{"button":true,"scale":100,"size":0,"style":"glass"},"account":{"button":true,"scale":100,"size":0,"style":"glass"},"support":{"button":true,"scale":100,"size":0,"style":"glass"}}
s-settings: {"version":1,"settings":{"autoConnect":true,"launchAtLogin":true,"launchAtBoot":true}}
```

Не отправляйте все значения «на всякий случай»: отсутствующее поле оставляет пользователю его локальный выбор.

## s-appearance

| Поле | Тип / диапазон | Результат |
|---|---|---|
| `glass` | integer 0…2 | 0 выключено, 1 умеренное, 2 выраженное |
| `connect-scale` | number 75…125, проценты | 85 = 85% исходного диаметра и занимаемого места; fallback 100% |

Стекло влияет только на карточку этой подписки и круг подключения при выборе её сервера. Навигация и соседние подписки не меняются. Размеры списка, кнопок действий и текста задаются отдельно. Без `glass` — локальная интенсивность, без `connect-scale` — 100%. Системные accessibility-настройки имеют приоритет. `null` = нет override; `glass:0` = явное отключение. JSON до 8192 UTF-8 байт без CR/LF; неверное известное поле отклоняет весь объект, неизвестные поля игнорируются.

[JSON Schema](../assets/subscription-appearance-v1.schema.json).

## s-actions — три независимых действия

Корневые ключи `check`, `account`, `support` содержат объекты с такими полями:

| Поле | Тип / диапазон | Результат |
|---|---|---|
| `button` | boolean | true — кнопка, false — ссылка |
| `scale` | number 75…150, проценты | Размер надписи; 110 = 110%, не 1.1 |
| `size` | integer 0…2 | 0 компактная, 1 обычная, 2 крупная; только при button:true |
| `style` | string: glass, filled, outline | Стекло, заливка, контур; только при button:true |

Без override: ссылка, scale100, size0, styleglass (или сохранённая пользователем настройка). Изменение одного шрифта не превращает ссылку в кнопку. Кабинет и поддержка принадлежат своей карточке; «Проверить» — подписке выбранного сервера. JSON до 8192 байт без CR/LF; неверное известное поле отклоняет весь объект.

## s-fonts

Все четыре поля — числа 60…120 процентов: `text`, `subscription-name`, `server-name`, `protocol`. Например `{"text":100,"server-name":90}`. Это множители размеров соответствующих надписей, не команда изменения глобальных предпочтений. Неизвестные и невалидные отдельные поля игнорируются; не отправляйте проценты строкой.

## s-layout

| Поле | Тип / диапазон |
|---|---|
| `density` | compact / normal / comfortable |
| `card-padding-x` | number 6…24 |
| `card-padding-y` | number 0…16 |
| `info-gap` | number 0…12 |
| `server-padding-y` | number 2…16 |
| `server-gap` | number 0…12 |
| `card-gap` | number 0…24 |

Размеры — логические единицы платформы (pt/dp/CSS px). Явные числовые поля перекрывают preset density. Если density не задана, базой остаются локальные отступы; неверные отдельные значения игнорируются. Мобильные и desktop preset сохраняют плотность своей платформы.

## s-settings — полный разрешённый список

Формат: `{"version":1,"settings":{...}}`. Не добавляйте сюда action.*, layout.*, glassLevel, шрифты, DNS, обход или адреса серверов: они не являются глобальными provisioning-ключами. Неизвестные и неподдерживаемые платформой ключи игнорируются; неверный тип известного поля отменяет команду до записи. JSON до 32768 UTF-8 байт, без CR/LF. null/отсутствие не меняют сохранённое значение.

| Ключ | Тип / диапазон | Платформы |
|---|---|---|
| `autoConnect` | boolean | Apple, Android, Windows/Linux |
| `autoConnectOnWifi` | boolean | Apple, Android |
| `autoConnectOnMobile` | boolean | Apple, Android |
| `launchAtLogin` | boolean | Apple, Windows/Linux |
| `liveActivityEnabled` | boolean | Apple |
| `silentReconnect` | boolean | Apple, Android |
| `enableTrafficStats` | boolean | Apple, Android, Windows/Linux |
| `appTextSize` | integer; -3…3 | Apple |
| `theme` | string: `system`, `light`, `dark` | Apple, Android, Windows/Linux |
| `subAutoRefresh` | boolean | Apple, Android, Windows/Linux |
| `subRefreshOnOpen` | boolean | Apple, Android, Windows/Linux |
| `collapsibleSubs` | boolean | Apple, Android, Windows/Linux |
| `showSpeed` | boolean | Apple, Android, Windows/Linux |
| `showSessionTraffic` | boolean | Apple, Android, Windows/Linux |
| `launchAtBoot` | boolean | Android |
| `autoConnectDelaySeconds` | integer; 0…300 | Windows/Linux |
| `appLanguage` | string: `system`, `ru`, `en` | Apple, Android, Windows/Linux |
| `showInMenuBar` | boolean | Apple |

Apple launchAtLogin — только Mac Catalyst; showInMenuBar — Mac. Разрешения ОС/регистрация автозапуска могут отказать. Команда не обходит ручное отключение, чужой VPN или системное разрешение и не обещает немедленного подключения. Удаление s-settings **не откатывает** уже сохранённые предпочтения. На Android запись настроек выполняет UI-процесс, не фоновый :vpn.

## Приоритет и очистка

Оформление — overlay: активная подписка перекрывает локальный fallback только указанными полями. Две подписки одного провайдера независимы. Удаление заголовка/поля или деактивация провайдера возвращает локальное оформление. s-settings — отдельная модель: явная запись сохранённых общих предпочтений, не overlay.

Для смены одного поля внутри JSON отправляйте полный желаемый объект этого заголовка: объект заменяется целиком, это не JSON Merge Patch. HTTP-заголовок имеет приоритет над одноимённой строкой в теле подписки.

Не присылайте персональные URL/HWID/ключи в публичных примерах.

# Backend: subscription appearance and application settings

Verified against Apple, Android and Windows/Linux source on 2026-11-27. This reference covers metadata returned by the subscription route.

## Compatibility and scope

The scoped s-actions/s-fonts/s-layout contract and restricted s-settings are supported by Android615+, Apple475+, Desktop387+. **s-appearance start with Android619 / Apple479 / Desktop391**. Builds618/478/390 do not include them. Distribution availability depends on the release channel and review; gate by the actual client build.

Return an active s-providerid with these headers on the subscription route only. HTTP overrides same-name #header: value body lines, including a whole-list Base64 subscription. Existing metadata encryption is supported; do not add a separate Base64 wrapper around JSON. Omit fields you do not intend to override.

```http
s-providerid: YOUR_ACTIVE_PROVIDER_ID
s-appearance: {"glass":2,"connect-scale":85}
s-fonts: {"text":100,"subscription-name":90,"server-name":90,"protocol":95}
s-layout: {"density":"compact","card-padding-x":8,"info-gap":2,"server-gap":0}
s-actions: {"check":{"button":true,"scale":100,"size":0,"style":"glass"},"account":{"button":true,"size":0,"style":"glass"},"support":{"button":true,"size":0,"style":"glass"}}
s-settings: {"version":1,"settings":{"autoConnect":true,"launchAtLogin":true,"launchAtBoot":true}}
```

## s-appearance

| Field | Type / allowed values | Scope |
|---|---|---|
| glass | integer 0 Off, 1 Moderate, 2 Strong | Own subscription card and selected server's connection orb; navigation is unaffected |
| connect-scale | number 75–125 percent, default100 | Orb diameter and its layout space, not lists or action controls |

Missing glass uses the local preference. Missing connect-scale uses100%. null means no override; glass0 explicitly disables it. Both fields are optional. Limit8192 UTF-8 bytes without CR/LF. Invalid known values reject the entire object; unknown fields are ignored. Two subscriptions from the same provider remain independent. Accessibility transparency/motion preferences retain priority. [JSON Schema](../assets/subscription-appearance-v1.schema.json).

## s-actions

Independent objects check, account and support each accept:

| Field | Type / range | Meaning |
|---|---|---|
| button | boolean | true button, false original link |
| scale | number75–150 percent | Text size;110 means110%, not1.1 |
| size | integer0–2 | Compact / Normal / Large; only with button:true |
| style | glass / filled / outline | Only with button:true |

Defaults are local preferences (built-in link, scale100, size0, glass). Text scaling alone never enables a button. Account and Support use their own card; Check uses the selected server's subscription. Limit8192 UTF-8 bytes without CR/LF; invalid known fields reject the whole object.

## s-fonts and s-layout

All four s-fonts fields are numeric percentages60–120: text, subscription-name, server-name, protocol. They override only the corresponding subscription text. Unknown or invalid individual fields are ignored.

| s-layout field | Type / range |
|---|---|
| density | compact / normal / comfortable |
| card-padding-x | number6–24 |
| card-padding-y | number0–16 |
| info-gap | number0–12 |
| server-padding-y | number2–16 |
| server-gap | number0–12 |
| card-gap | number0–24 |

Logical platform units (pt/dp/CSS px). Explicit values override density presets. Without density, local spacing supplies the base. Invalid individual values are ignored. Platform presets preserve native density.

## s-settings: complete allowlist

Use {"version":1,"settings":{...}}. This provisions saved app preferences only from the selected subscription with an active Provider ID. It is not a reversible appearance overlay. Unsupported keys/platforms are ignored; an invalid known typed value rejects the command before writes. Limit32768 UTF-8 bytes without CR/LF. Missing/null values leave saved preferences untouched. Do not place action.*, layout.*, glassLevel, fonts, DNS, fragmentation or server endpoints here.

| Key | Type / allowed values | Platforms |
|---|---|---|
| `autoConnect` | boolean | Apple, Android, Windows/Linux |
| `autoConnectOnWifi` | boolean | Apple, Android |
| `autoConnectOnMobile` | boolean | Apple, Android |
| `launchAtLogin` | boolean | Apple, Windows/Linux |
| `liveActivityEnabled` | boolean | Apple |
| `silentReconnect` | boolean | Apple, Android |
| `enableTrafficStats` | boolean | Apple, Android, Windows/Linux |
| `appTextSize` | integer; -3…3 | Apple |
| `theme` | string: `system`, `light`, `dark` | Apple, Android, Windows/Linux |
| `subAutoRefresh` | boolean | Apple, Android, Windows/Linux |
| `subRefreshOnOpen` | boolean | Apple, Android, Windows/Linux |
| `collapsibleSubs` | boolean | Apple, Android, Windows/Linux |
| `showSpeed` | boolean | Apple, Android, Windows/Linux |
| `showSessionTraffic` | boolean | Apple, Android, Windows/Linux |
| `launchAtBoot` | boolean | Android |
| `autoConnectDelaySeconds` | integer; 0…300 | Windows/Linux |
| `appLanguage` | string: `system`, `ru`, `en` | Apple, Android, Windows/Linux |
| `showInMenuBar` | boolean | Apple |

Apple launchAtLogin is Mac Catalyst only; showInMenuBar is Mac only. OS registration/permissions may fail. Provisioning never bypasses manual disconnect, another VPN or OS consent, and does not force an immediate connection. Removing s-settings does not restore previous preferences. Android writes app preferences only from the UI process, not background :vpn.

## Replacement and removal

Appearance headers are subscription-only overlays over local defaults. Missing fields, removed headers and inactive providers restore local appearance. Each JSON object replaces the previous object for that header; it is not JSON Merge Patch. HTTP response headers take priority over same-name subscription body lines. Saved app provisioning is different: s-settings values persist after removal. Keep personal URLs, HWID and keys outside public documentation.

На tvOS главная кнопка прямоугольная: масштабируется её оформление, штатная область фокуса пульта сохраняется.
On tvOS the main control is rectangular: its visual appearance scales while native remote-focus geometry is preserved.


## Telegram operator integration

In-app support tickets can be forwarded to a dedicated provider Telegram bot. Configure it under Customer support → Telegram for operators in the provider dashboard. This is separate from s-tgbot and the ordinary subscription support link. Setup, chat binding, allowed numeric operator IDs and reply rules: https://docs.smproxy.io/en/settings/provider-support/#telegram-for-operators .

# Connect your support system to SMProxy

[Download OpenAPI 3.1 (JSON)](https://docs.smproxy.io/assets/support-operator-api.openapi.json) · [In-app support](https://docs.smproxy.io/en/settings/provider-support/)

Operator API v1. Updated 30 November 2026. This guide is for provider owners and CRM developers.

## What this integration does

Subscribers open support conversations inside SMProxy. Your team can reply from the provider dashboard, Telegram or your own software. All interfaces use the same tickets, messages, attachments, status and read counters. This API does not create a separate history or require an app update.

This is a server-to-server operator API. A key can access your provider's conversations, including messages, attachments and diagnostic context. Never ship it in SMProxy, mobile applications, public JavaScript or URLs. Use a separate key for each integration.

## 1. Create a key

- Sign into your provider dashboard and open Support. Enable in-app support. Your Provider ID must be active and included in the subscriber's subscription.

- Expand “API for your support system”. Choose a descriptive name, such as “Production CRM”, and a lifetime of 1–365 days. The default is 90 days; up to 10 active keys are allowed.

- Select the required scopes and click Create key. Copy the secret immediately: it is shown once. Only its SHA-256 hash is stored on the server.

- Save the key in your server's secret manager or environment, then hide the secret in the dashboard. Do not commit it or log request headers.

Scopes are independent:

- read: ticket list/details, messages, events and capabilities.

- reply: send messages to existing tickets.

- manage: mark read, close and reopen tickets.

- files: upload and read attachments.

A full CRM normally needs all four; monitoring needs read. A key cannot create other keys, change support settings or Telegram, or create a ticket on behalf of a customer.

## 2. Endpoint and authentication

Use the same hostname as your provider dashboard followed by /provider/support/api/v1/rpc. For example:

```text
https://provider.smproxy.io/provider/support/api/v1/rpc

```

Only HTTPS is supported. Authenticate with a server-side Bearer key. Provider identity comes from the key, never from request payload.

Every request is POST with Content-Type: application/json and Authorization: Bearer <key>. Query strings and unknown fields are rejected. Maximum request body: 2 MiB. The body contains op and payload. Include every required payload field, including null and empty arrays in the examples.

```bash
export SUPPORT_BASE='https://provider.smproxy.io'
# Load SUPPORT_API_KEY from your secret manager. Do not enable set -x.
curl --fail-with-body "$SUPPORT_BASE/provider/support/api/v1/rpc" \
  -H "Authorization: Bearer $SUPPORT_API_KEY" \
  -H 'Content-Type: application/json' \
  --data '{"op":"capabilities.get","payload":{}}'

```

Success:

```json
{"ok":true,"request_id":"SERVER_UUID","result":{"read":true,"send":true,"create":false,"attachments":true,"reason":null}}

```

request_id is a server-generated diagnostic reference, not an idempotency key. Business errors include error.code. Some transport failures may have an empty body. Never treat a 200 response with missing or invalid JSON as a successful operation.

## 3. List and open tickets

```json
{"op":"ticket.list","payload":{"cursor":null,"limit":20,"status":null}}

```

status is null for all tickets, awaiting_support, awaiting_customer or closed. limit: 1–50.

result contains items, next_cursor and sync_cursor. Repeat ticket.list with next_cursor and the same status until next_cursor is null. Save the first sync_cursor for events.poll, so changes during initial synchronization are not missed. Cursors are opaque and bound to the provider, API key and filter. Snapshot cursors expire after 10 minutes; restart with null on CURSOR_EXPIRED.

A ticket includes id, subject, status, created_at, updated_at, last_message_seq, customer_read_seq, operator_read_seq, unread_count, last_message, customer_reference and context. API dates are UTC ISO8601 strings ending in Z. Diagnostic context may include app/OS version, platform, device model, locale and HWID. HWID is not an identity credential and cannot be used to access another customer's history.

```json
{"op":"ticket.get","payload":{"ticket_id":"TICKET_UUID"}}

```

result contains ticket. UUID values in this guide are placeholders; replace them with actual IDs. Missing or foreign IDs return NOT_FOUND.

## 4. Read messages and acknowledge them

```json
{"op":"message.list","payload":{"ticket_id":"TICKET_UUID","after_seq":0,"limit":50}}

```

result contains items, next_after_seq and has_more. Continue with next_after_seq until has_more is false. limit: 1–100. A message has id, ticket_id, seq, author, text, attachments and created_at. seq increases within its ticket; do not substitute timestamps or array indexes.

Listing or reading messages does not mark them as read. After your team has processed messages, acknowledge the last processed sequence:

```json
{"op":"ticket.read","payload":{"mutation_id":"NEW_UUID","ticket_id":"TICKET_UUID","through_seq":12}}

```

through_seq is a message sequence, not an unread count. Operator read state is shared with the dashboard and Telegram.

## 5. Send a reply safely

```json
{"op":"message.send","payload":{"mutation_id":"NEW_UUID","ticket_id":"TICKET_UUID","text":"Hello! We are checking your connection.","attachment_ids":[]}}

```

Text is limited to 10,000 characters. Empty text is allowed when attachments are present. An operator reply changes the state to awaiting_customer. Closed tickets reject new messages; reopen first.

All mutations except repeatable chunk upload require mutation_id, a UUID for one logical action. Generate and persist it before sending. On a timeout, lost connection or 5xx, retry the exact same payload with the same mutation_id. A new UUID can create a duplicate reply. Reusing an ID with different content returns IDEMPOTENCY_CONFLICT.

Idempotency is scoped to provider, API key and operation. message.send results have no automatic expiry; other mutation results last 7 days. After rotating keys, do not blindly retry uncertain old sends: inspect the conversation first.

## 6. Close and reopen

```json
{"op":"ticket.close","payload":{"mutation_id":"NEW_UUID","ticket_id":"TICKET_UUID"}}

```

```json
{"op":"ticket.reopen","payload":{"mutation_id":"ANOTHER_UUID","ticket_id":"TICKET_UUID"}}

```

These require manage. History remains readable and tickets can be closed when support is disabled. Replies, reopening and new attachments require enabled support and an active provider. Disabling support does not erase history.

## 7. Upload an attachment

Uploading requires files; attaching it to a reply requires reply. Use the same key for upload and send. A different key cannot take over an unfinished upload.

Allowed: PNG, JPEG, WebP and UTF-8 text/plain. Up to 4 files and 20 MiB total per message, 10 MiB per file, or 5 MiB for text/plain. Images must not contain EXIF/XMP or extra metadata. Normalize them before upload; the server validates exact bytes and SHA-256, it does not silently rewrite them. Filenames are 1–255 characters without slash or backslash.

1. Compute lowercase hex SHA-256 of the exact file bytes.

```json
{"op":"attachment.begin","payload":{"mutation_id":"NEW_UUID","ticket_id":"TICKET_UUID","filename":"diagnostic.txt","mime":"text/plain","size":123,"sha256":"64_LOWERCASE_HEX_CHARACTERS"}}

```

The result contains upload_id, chunk_size=262144 and expires_at. An unfinished upload lasts 24 hours.

2. Split the file into 262144-byte chunks, except for the final shorter chunk. index starts at zero. data is unpadded Base64URL, not standard Base64.

```json
{"op":"attachment.chunk","payload":{"upload_id":"UPLOAD_UUID","index":0,"data":"BASE64URL_BYTES"}}

```

Repeating identical bytes at the same index is safe. Different bytes return CHUNK_CONFLICT.

3. Complete the upload; the server validates its size, SHA-256 and format.

```json
{"op":"attachment.complete","payload":{"mutation_id":"NEW_UUID","upload_id":"UPLOAD_UUID"}}

```

The result contains attachment metadata.

4. Put upload_id in message.send attachment_ids. Only a successful send makes the file permanent. The same upload cannot be attached twice.

## 8. Download an attachment

Read id, chunk_count, size and sha256 from message items[].attachments. Fetch each part in index order:

```json
{"op":"attachment.read","payload":{"attachment_id":"ATTACHMENT_UUID","index":0}}

```

result contains attachment_id, index, data, chunk_sha256 and has_more. Decode unpadded Base64URL, verify each chunk hash, join bytes and verify the complete size and SHA-256. Never use a supplied filename as a filesystem path or execute received files. There are no public download URLs; each part requires a valid key.

## 9. Poll for events

```json
{"op":"events.poll","payload":{"cursor":null,"limit":100}}

```

For initial synchronization, use sync_cursor from ticket.list. cursor:null starts at the current moment and does not return old history. Save next_cursor and poll every 20 seconds. When has_more is true, fetch the next page immediately. Results contain events, next_cursor, has_more and unread_total.

Event types include ticket.created, message.created, ticket.read, ticket.state_changed and capabilities.changed. Tolerate new event types; reload the current ticket when ticket_id is present. Event cursors last 30 days. On expiry, synchronize ticket.list and start a new event cursor. Do not busy-loop when there are no events.

## 10. Configure signed webhooks

In the API section of the dashboard, enter your HTTPS handler URL and confirm replacement. Only port 443 and public destinations are supported. URL credentials, query strings, localhost, private/link-local/reserved addresses, DNS resolving to such addresses and redirects are rejected. Point to the final handler URL.

Copy the signing secret immediately. Saving the URL creates a new secret and generation. Only future events are delivered; the previous queue is not forwarded to a different destination. Payloads contain event metadata only, without message text, files or context. Fetch details through the API.

```json
{"v":1,"id":"DELIVERY_UUID","provider_id":"YOUR_PROVIDER_ID","event":{"id":"EVENT_UUID","type":"message.created","ticket_id":"TICKET_UUID","message_seq":2,"at":"2026-11-30T12:00:00.000000000Z"}}

```

The delivery ID equals event.id and remains stable on retries.

```text
Content-Type: application/json
X-SMProxy-Delivery: UUID
X-SMProxy-Timestamp: UNIX_SECONDS
X-SMProxy-Signature: sha256=LOWERCASE_HEX

```

Compute HMAC-SHA256 using the issued secret string as UTF-8 bytes and the signed message timestamp + "." + exact raw HTTP body bytes. Do not Base64-decode the secret. Timestamps and signatures may change on retries; the event identity does not.

```python
import hashlib, hmac, time

def verify(raw_body: bytes, headers, secret: str) -> bool:
    timestamp = headers.get("X-SMProxy-Timestamp", "")
    try:
        if abs(int(time.time()) - int(timestamp)) > 300:
            return False
    except (ValueError, TypeError):
        return False
    expected = "sha256=" + hmac.new(
        secret.encode(), timestamp.encode() + b"." + raw_body,
        hashlib.sha256,
    ).hexdigest()
    return hmac.compare_digest(expected, headers.get("X-SMProxy-Signature", ""))

```

Verify before parsing JSON or taking action. Store delivery IDs with a unique constraint. In one transaction, register the event and enqueue your internal work; return 200/204 only after commit. Return 2xx for a duplicate already durably accepted ID too.

Delivery is at-least-once: retries may happen even after your handler accepted an event, for example when its response was lost. Handlers must be idempotent. The HTTP timeout is 10 seconds. Non-2xx, redirects, DNS/TLS failures and timeouts trigger exponential retries, up to 8 attempts; jobs expire after 7 days. Ordering is not guaranteed; reload current state.

The dashboard shows the latest 20 delivery jobs with attempts, done, error and updated_at. done=true with a nonempty error means permanently stopped, not success. Disabling stops new events and queued old-generation delivery. An HTTP request already in flight may finish. Reconcile via ticket.list/events.poll after exhausted delivery.

## 11. Errors and limits

- 401 UNAUTHORIZED: invalid, revoked or expired key. Replace it; revocation applies immediately to subsequent operations.

- 403 FORBIDDEN: missing scope or operation not exposed by this API. Even an administrator provider's key is restricted to its own tenant.

- 403 SUPPORT_DISABLED / PROVIDER_INACTIVE: replies and new uploads are unavailable.

- 404 NOT_FOUND: missing object or a different provider's object.

- 409 TICKET_CLOSED / IDEMPOTENCY_CONFLICT / CHUNK_CONFLICT: inspect state and the original action, do not blindly retry with a new mutation ID.

- 400 VALIDATION_ERROR: unknown/missing fields, invalid UUID, format, length or limits.

- 400 CURSOR_EXPIRED / UPLOAD_EXPIRED: restart the list or upload.

- 413: request body exceeds 2 MiB.

- 429 RATE_LIMITED: honor Retry-After when present; otherwise use exponential backoff with jitter. Key RPC, messages, upload bytes and IP safety limits still apply.

- 500/503: service, storage or migration issue; retry later with unchanged mutation_id and payload.

Some transport failures may have no JSON body. Keep the request_id, UTC timestamp, operation and HTTP status for diagnostics. Do not put keys, signing secrets, complete conversations or attachment data in public logs.

## 12. Rotate or revoke keys

Create a replacement with minimal scopes, update your CRM and test capabilities.get and ticket.list. Then revoke the old key in the dashboard. Its cursors and unfinished uploads do not transfer; start them again. Shared history, statuses and read state remain intact.

Do not rotate midway through an uncertain send. Check its outcome in message.list first. If a key was exposed, revoke it promptly and review your integration's activity.

## 13. Acceptance checklist

- A subscriber's test ticket appears in ticket.list.

- Your reply is visible in SMProxy/dashboard, and an identical mutation retry creates no duplicate.

- Messages become read only after ticket.read; closing/reopening synchronizes across interfaces.

- Attachments round-trip with matching size and SHA-256.

- Foreign provider keys cannot read the ticket; a read-only key cannot reply.

- Expired/revoked keys are rejected; rotation does not delete history.

- Webhook signatures/timestamps are checked and duplicate delivery IDs are harmless.

- Temporary handler failure produces retries, not silent loss.

- Only your operators and server can access keys and conversation data.

## NaiveProxy, Mieru and HTTP/HTTPS proxies

SMProxy supports these protocols on Android and Android TV, iPhone and iPad, macOS, Apple TV, Windows and Linux. They use the existing subscription, routing-profile, DNS and import controls; no active Provider ID is required for importing your own server.

| Link | Transport and parameters |
|---|---|
| `naive+https://user:password@proxy.example:443?sni=proxy.example#Name` | NaiveProxy over HTTPS/HTTP/2 with the Chromium/Cronet network stack. `naive://` is an alias; default port 443. Username and password are required. |
| `mieru://<official-base64-protobuf>` | Official Mieru share link, including complete profiles and multiple servers. |
| `mierus://user:password@proxy.example?profile=Example&port=8443&protocol=TCP` | Official Mieru simple link. TCP and UDP server transports are supported. Native Mieru multiplexing and profile parameters are preserved. |
| `http-proxy://user:password@proxy.example:8080#Name` | Ordinary HTTP CONNECT proxy; authentication is optional, default port 8080. |
| `https-proxy://user:password@proxy.example:443?sni=proxy.example#Name` | HTTP CONNECT over TLS; authentication is optional, default port 443. Certificate verification is required. |

Percent-encode credentials, query values and names; put IPv6 addresses in square brackets. `certificate=` may contain an explicit PEM trust anchor for your own server. NaiveProxy and HTTPS proxy links reject `insecure=1` and `insecure=true`.

Ordinary `http://` and `https://` links remain subscription URLs. SMProxy never guesses whether a subscription URL should instead be used as a proxy.

NaiveProxy uses HTTP/2. With an explicitly compatible server, `uot=1` enables UDP-over-TCP v2; without it, UDP is not carried by this transport. HTTP/HTTPS proxies carry TCP, not arbitrary UDP. Their DNS requests use TCP or DoH through the current routing rules; failure never enables a direct fallback. Mieru carries both TCP and UDP and uses its own multiplexing, rather than VLESS Mux. Changes to a saved routing profile apply at the next tunnel start, as with other protocols.

Direct links, subscription text lists, Base64, JSON configurations, QR codes, files and SMProxy `crypt1`/`crypt2` envelopes use the same import pipeline. Device-bound imports still validate the device binding. Protected configurations remain hidden and are not revealed by Copy, Share or QR export. The public encryption API retains its existing `type: "crypt1" | "crypt2"` parameter; pass the complete proxy link unchanged as `url`.


### Additional extension headers

Only subscription requests send the browser metadata that is actually available:

| Header | Source and value |
|---|---|
| `X-Device-Os` | `runtime.getPlatformInfo()`: Windows, macOS, Linux, Android, ChromeOS, OpenBSD or iOS, when the browser returns a known OS family. |
| `X-Device-Locale` | Browser UI locale, such as `ru_RU` or `en_US`; a region is not invented when only a language is available. |
| `X-App-Version` | Extension version and build: `0.1.6 (6)`. |
| `X-App-Build` | Extension build number: `6`, independent of native app builds. |
| `X-Device-Model` | Only a nonempty model actually returned by the browser's Client Hints API. Usually absent on desktop browsers. |

`X-Ver-Os` is omitted: the OS family is available, but an exact version is not guaranteed. Unavailable fields are omitted. These fields, like X-Hwid, are not added to ordinary pages or IP checks.


### Additional extension headers

Only subscription requests send the browser metadata that is actually available:

| Header | Source and value |
|---|---|
| `X-Device-Os` | `runtime.getPlatformInfo()`: Windows, macOS, Linux, Android, ChromeOS, OpenBSD or iOS, when the browser returns a known OS family. |
| `X-Device-Locale` | Browser UI locale, such as `ru_RU` or `en_US`; a region is not invented when only a language is available. |
| `X-App-Version` | Extension version and build: `0.1.6 (6)`. |
| `X-App-Build` | Extension build number: `6`, independent of native app builds. |
| `X-Device-Model` | Only a nonempty model actually returned by the browser's Client Hints API. Usually absent on desktop browsers. |

`X-Ver-Os` is omitted: the OS family is available, but an exact version is not guaranteed. Unavailable fields are omitted. These fields, like X-Hwid, are not added to ordinary pages or IP checks.

## Hiding technical captions — `s-hide-protocol`

Default: protocol and transport are visible; `serverDescription` supplements rather than replaces them. An **active Provider ID** can send `s-hide-protocol: 1` to hide technical captions for the subscription, including automatic selection, chain catalogues and app-mode browser integration. The server stays available by name and country, but does not match protocol/transport searches or filtered selections, and its technical categories are excluded from filter choices. This is display/search policy; connection configuration, DNS and routing are unchanged. It is not encryption of the configuration.

Send `s-hide-protocol: 0` to show the captions again. Only literal `1` and `0` are accepted; missing or invalid values leave the saved choice unchanged. The setting is per subscription and persists until an explicit change. Accepted as an HTTP response header, a `#s-hide-protocol: 1` body header, or the same key in the provider account. The existing active-provider and header-decryption rules apply. Standalone browser-only mode has no provider telemetry account; native app mode respects the native client's visibility policy.

```http
s-hide-protocol: 1
```

## Sudoku, Snell 6 and TrustTunnel

These additions are prepared for the next client release. Use the same import from clipboard, file, QR image or encrypted SMProxy link as other server configurations. The browser extension delegates these protocols to the SMProxy app; it does not implement them in browser-only mode.

| Protocol | Link | Supported mode |
|---|---|---|
| TrustTunnel | `tt://?BASE64URL_TLV` | Official v0/v1/v2 share format; TLS with HTTP/2 or HTTP/3 CONNECT and UDP2. Certificate validation is enabled. |
| Snell 6 | `snell://EXAMPLE_PSK_CHANGE_ME@server.example:443?version=6&mode=default#Name` | TCP with authenticated encryption; UDP carried within the connection. `mode=unshaped` is also supported and retains encryption. |
| Sudoku | `sudoku://BASE64URL_JSON` | TCP, HTTP/HTTPS (legacy, stream, poll, auto) and WebSocket masking; builtin ASCII/entropy/directional appearance, pure or packed downlink, TCP and UDP-over-TCP. ChaCha20-Poly1305 or AES-128-GCM. |

The Snell URL is SMProxy's explicit link format. Percent-encode the PSK and name, and put IPv6 hosts in brackets. Snell4/5 links and unsafe/raw encryption modes are not accepted.

A Sudoku link contains URL-safe Base64 without padding, encoding a JSON object such as:

```json
{"n":"Example Sudoku","h":"server.example","p":443,"k":"EXAMPLE_SHARED_KEY_CHANGE_ME","a":"entropy","e":"chacha20-poly1305","x":true,"hd":true}
```

`x:true` means packed downlink; false or absent means pure Sudoku downlink. `hd:true` selects raw TCP. Otherwise `hm` selects `legacy` (default), `stream`, `poll`, `auto` or `ws`. For stream/poll/auto/ws, `ht:true` enables HTTPS/WSS with certificate validation; `hh` sets the HTTP host and `hy` sets the path root (one segment, letters/digits/underscore/hyphen). Legacy is an HTTP prelude, not a CDN tunnel. `auto` tries stream for up to 5 seconds, then poll, within a total 15-second opening timeout; it never falls back to raw or bypasses TLS. `a` may be `ascii`, `entropy`, `up_ascii_down_entropy` or `up_entropy_down_ascii`. Custom layouts and session multiplexing currently return an unsupported-setting error.

For a verified HTTPS tunnel, an example payload is:

```json
{"n":"Example Sudoku HTTPS","h":"server.example","p":443,"k":"EXAMPLE_SHARED_KEY_CHANGE_ME","hm":"auto","ht":true,"hh":"server.example","hy":"vpn","x":true}
```

The server must enable the matching HTTP mode and path root; TLS requires a valid certificate for the selected hostname. Legacy mode does not support `ht:true`.

TrustTunnel supports HTTP/2 and HTTP/3 (UDP/QUIC to the server), selected by the official share field. HTTP/3 uses standard TLS and does not accept a custom TLS fingerprint. Anti-DPI/client-random options, unsupported TLS profiles and subscription-only `tt` references are rejected. Use a server link with the required credentials. Unsupported settings cause a visible error; they are not silently discarded and do not enable direct traffic.

Country/protocol/transport filters, automatic selection, chains and provider technical-caption privacy use the same rules as other protocols. Readiness and manual checks run through the selected tunnel. New protocol imports do not introduce a separate VPN service.

## ShadowQUIC и Hysteria 2 Gecko

Параметр `alpn` задаёт ALPN сервера: например `alpn=custom-quic` или упорядоченный список `alpn=custom%2F1%2Ch3`. Если параметр отсутствует, используется `h3`; явно пустое значение отклоняется.

ShadowQUIC — отдельный прокси-протокол поверх QUIC с JLS-аутентификацией. Импортируйте ссылку явного формата SMProxy:

```text
shadowquic://USER:PASSWORD@server.example:443?sni=cover.example&alpn=h3&udp-over-stream=1#Name
```

Логин, пароль и имя кодируются percent-encoding; IPv6-адрес заключается в квадратные скобки. `sni` — имя маскировки на сервере; поддержан также `server-name`. `udp-over-stream=1` передаёт UDP через QUIC-потоки, `0` или отсутствие параметра выбирает датаграммы; `over-stream` — совместимый псевдоним. Обычный режим ограничен 1100 байтами полезной UDP-нагрузки; для более крупных пакетов выбирайте потоки. Неизвестные/повторяющиеся параметры и включённый `zero-rtt` отклоняются. 0-RTT в SMProxy отключён. Нужен доступный UDP; это не прокси HTTP/3 CONNECT.

Gecko — экспериментальная маскировка Hysteria 2, а не отдельный протокол. Используется обычная ссылка:

```text
hysteria2://PASSWORD@server.example:443?sni=server.example&obfs=gecko&obfs-password=EXAMPLE_OBFS_PASSWORD#Name
```

Режим Gecko и пароль маскировки должны совпадать на обеих сторонах. Gecko добавляет дробление и случайное дополнение QUIC-рукопожатия поверх Salamander. В SMProxy диапазон размеров — 512–1200 байт. `obfs=salamander` сохраняет прежний режим; неизвестная маскировка и пустой пароль не игнорируются. TLS-проверка сертификата сохраняется. Ссылки проходят обычный импорт, подписки, QR-коды, изображения с QR-кодом и шифрованный импорт; функции доступности и маршрутизации остаются общими.

## Browser extension: adding one proxy

The Add proxy form accepts HTTP, HTTPS and SOCKS5 address/port, with optional
login/password. A pasted host:port, user:password@host:port,
host:port:user:password or complete proxy URI fills the fields. Passwords stay
hidden. Add and connect saves and connects; Save only does not alter a connection.
Authenticated SOCKS5 is standalone in Firefox, app-required in Chrome/Edge.
Existing link/list/file/subscription import is preserved. Ordinary HTTPS URLs in
that separate importer remain subscriptions, while the proxy form treats them as
explicit single proxies. No new subscription header or telemetry contract is added.

## Mikan and shared panel metadata

Available from Android 665, Apple Full 518 / Lite 20, Windows/Linux 438 and browser extension 0.1.13. APK downloads receive the current client independently of Google Play review.

Header names are case-insensitive. Explicit SMProxy/standard headers win over compatible aliases, including an explicit empty or disabled value. HTTP wins over a body comment with the same name. The panel administrator can set native SMProxy headers using custom response headers; compatible branding never creates a provider ID or changes provider activation.

| Header | SMProxy behavior |
|---|---|
| `X-Mikan-Groups` | Reads bounded `base64:` JSON v1. Displays each group's own remaining quota, unlimited status or use of shared traffic. Keeps group accounting separate from `Subscription-Userinfo`. `left` is authoritative; `extra` is not added again. |
| `X-Mikan-Sections` | Reads bounded `base64:` JSON v1. Displays the section name beside servers with an exact matching original remark. Preserves server order, IDs, filters and selections. A null proxy list means association is unknown. |
| `X-Mikan-Conn` | Stores the whole opaque string, without numeric conversion. Does not enable polling of Mikan/Kabosu-only `/app/` endpoints. |
| `X-Mikan-Offline: true` | Shows that the panel is unavailable and the response is cached. Does not disconnect, restart or reconfigure an active VPN. |
| `X-Hwid-Active` | Records that panel device binding is enabled. This alone is not an error. |
| `X-Hwid-Max-Devices-Reached`, `X-Hwid-Limit` | Shows a device-limit warning. These response flags are shared with Remnawave. |
| `X-Hwid-Not-Supported` | Shows that the panel did not accept the device ID. Explicit `X-SVPNError` takes precedence in the native error field. |
| `Profile-Description` | Displays a separate plain or `base64:` description without replacing the subscription name. |
| `Subscription-Refill-Date` | Displays the next traffic reset date from Unix seconds. |

Mikan branding requires `X-Branding-Enabled: true` on phones/TV or `X-Brand-Desktop-Enabled: true` on desktop, including Mac Catalyst and browser extensions. The other family is not silently substituted. Reads service name, user display name and device counts; the user display name never becomes a device ID. Colors and HTTPS logo URLs are validated and retained as metadata, without changing the app's global theme or automatically downloading images.

When native fields are absent, `X-Brand-Support-URL` supplies `support-url`, `X-Brand-Renew-URL` supplies `profile-web-page-url`, and `X-Brand-Bot-URL` supplies `s-tgbot`. Desktop uses the corresponding `X-Brand-Desktop-*` names (`Devices-Limit` / `Devices-Used` for device counts). Links accept HTTPS or Telegram schemes without embedded credentials; logos require HTTPS. Disabling/removing branding removes only its derived links, preserving explicit native values. Existing native/INCY aliases have priority over brand fallbacks.

Clients keep their real SMProxy User-Agent and device headers and request `X-Mikan-Features: groups, conn, sections`. They do not impersonate Mikan/Kabosu or claim Citrus `fragment` support. Missing/malformed group metadata preserves the previous quotas; valid v1 `groups: []` clears them. Missing sections clears section captions on a successful refresh. Invalid or future-version metadata never deletes valid server configurations. The native clients also accept these fields in subscription body comments and pass encrypted header values through their existing crypt1/crypt2 decoder. Standalone browser mode does not gain native configuration decryption.

Sources: [Mikan specification](https://miroshka000.github.io/mikan/en/subscriptions/spec/), [Remnawave HWID contract](https://github.com/remnawave/panel/blob/main/docs/features/hwid-device-limit.md), [INCY app management](https://docs.incy.cc/en/app-management/). Existing Happ/INCY aliases remain supported; `banner-url` additionally falls back to `banner-button-url`. This adds metadata interoperability, not Clash/Mihomo YAML configuration support.

### ShadowQUIC / Gecko capability build thresholds

First builds supporting ShadowQUIC and Hysteria 2 Gecko: Android/Android TV **660**, iOS/macOS/tvOS **511**, Windows/Linux **432**. Custom ALPN in ShadowQUIC links is supported from Android/Android TV **662**, Apple **513**, Windows/Linux **435**. Panels must only send default `h3` links without an `alpn` parameter to earlier builds; newer builds can also omit it for default `h3`. These are capability thresholds by build number, not statements about availability in a particular store.

Source: https://docs.smproxy.io/en/dev-docs/link-formats/#shadowquic-and-hysteria-2-gecko
