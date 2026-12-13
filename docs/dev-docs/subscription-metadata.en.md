---
description: "SMProxy subscription metadata: HTTP headers for names, expiry, traffic, updates, branding and app settings."
---

# Subscription metadata

The subscription endpoint response is the **body** (server list) plus **metadata** (branding, expiry, updates). Metadata can be delivered **two ways**, and the client reads both.

**A.** HTTP response header

`Profile-Title: My VPN`

**B.** Comment line in the body

`#profile-title: My VPN`

★ **The HTTP header wins.** A `#key: value` line in the body is used only if there's no header of the same name. This lets you deliver metadata when you can't set headers (static hosting, Telegram files, etc.).

⇄ **On/off values.** Any header that switches a feature on or off accepts a family of equivalents, case-insensitive: `1` / `on` / `true` / `yes` all mean *enabled*, and `0` / `off` / `false` / `no` all mean *disabled*.

⚠ **Bypass features: your setting wins over the user's.** For all four bypass headers — `s-fragment`, `s-dns`, `s-noise`, `s-resolve` — the value you send takes precedence over the user's own toggle, `off` included. The user's toggle only applies when you send nothing at all. This is deliberate: these parameters have to match what your server expects, and a user switching them on their own would simply break the connection.

## Live subscription updates

A provider can change a subscription's bypass settings and routing **without waiting for the next subscription re-fetch**: changes made in the provider account reach online devices within minutes and are applied without reconnecting — new values take effect on the next connect. The same rules apply as for the HTTP headers above — in particular, they are honored only while the provider is **active**. The delivery mechanism is internal to the app: nothing needs to be implemented on the subscription endpoint.

## Body line syntax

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

## Keys

Unless an exception is stated for a key, it works both as a header `Key: value` and as a body line `#key: value`. **All free.** Provider overrides marked 🔒 require an active Provider ID.

## Branding & links

| Key (header / #body) | Purpose |
|---|---|
| `profile-title / s-title`🔒 | Subscription title (text or base64:) Without `profile-title`/`s-title` the subscription is shown under “My servers” as plain servers, without a provider header (Android 469+, Apple 2.0.17 (344)+, Windows/Linux 238+). |
| `s-sitename`🔒 | Provider/site name |
| `s-siteurl`🔒 | Provider website URL |
| `s-tgbot / x-tgbot`🔒 | Telegram bot/channel link |
| `support-url`🔒 | Support link |
| `announce`🔒 | Announcement banner text (text or base64:), up to 5 lines — longer text is ellipsized |
| `announce-url`🔒 | Makes the announcement clickable — opens this URL |
| `support-email`🔒 | Support email — adds an “Email support” button to the subscription card |
| `profile-web-page-url`🔒 | Provider web page |

## Subscription status & renewal

| Key (header / #body) | Purpose |
|---|---|
| `subscription-userinfo`🔒 | upload=…; download=…; total=…; expire=… (quota + expiry epoch) |
| `sub-expire / s-showexpire`🔒 | Show expiry status |
| `sub-expire-button-text`🔒 | Renewal button label (text or base64:) |
| `sub-expire-button-link-site`🔒 | Renewal button → website |
| `sub-expire-button-link-tg`🔒 | Renewal button → Telegram |
| `notification-subs-expire`🔒 | 1 — send “subscription expires in N days” notifications, starting 3 days before expiry. Independent of sub-expire / s-showexpire (does not control the renewal buttons and does not depend on them). Absent = no notifications. Also accepted as #notification-subs-expire: 1 in the body. |

## Updates & data

| Key (header / #body) | Purpose |
|---|---|
| `profile-update-interval`🔒 | Subscription auto-update interval (hours) |
| `geoipurl / geositeurl`🔒 | GeoIP / GeoSite database sources (section 07) |
| `sort-order`🔒 | Order of servers in the list: ping (fastest first, by measured latency — unmeasured go last), name (alphabetical) or none (as sent, the default). Unknown values are treated as none. |

## Migration & access

| Key (header / #body) | Purpose |
|---|---|
| `new-url`🔒 | Fully replace the subscription URL (migration) — see below |
| `new-domain`🔒 | Replace only the URL host: host or host:port (safe for personal links). Can also be driven from the provider portal without touching your panel — see section 05b |
| `fallback-domains`🔒 | Backup hosts, comma-separated. If the subscription host stops answering, the app tries these in order, keeping each user's own path and token. Unlike new-domain this changes nothing permanently — a way out when your main address is blocked, not a migration. Set it from the provider portal or send it yourself (section 05b) |
| `fallback-url`🔒 | Complete backup subscription URL — [retry order and example](#fallback-url) |
| `hide-settings`🔒 | Hides the subscription URL and its config from the user — full details in section 04b. 1 hides, 0 un-hides; an absent header changes nothing. |

### Fallback subscription URL — fallback-url {#fallback-url}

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

## Identification

| Key (header / #body) | Purpose |
|---|---|
| `providerid / s-providerid`🔒 | Provider ID (section 05). The s- variant is preferred; also read from the URL ?providerid= |
| `subid`🔒 | Stable subscription ID — lets you change the subscription URL without your users ending up with duplicates (section 05a) |

## Bypass

| Key (header / #body) | Purpose |
|---|---|
| `s-noise`🔒 | Noise packets before the handshake — junk traffic sent ahead of the connection so DPI can't recognise its start. Works alongside s-fragment (they share the same egress). on / 1 uses the defaults (rand, packet 50-100, delay 10-20); off / 0 disables. Full form: type=rand;packet=50-100;delay=10-20, or positional rand,50-100,10-20; type is rand, str or hex. → full details in section 08 |
| `s-resolve`🔒 | Pre-resolve the server address over DoH before the tunnel comes up — for networks where the local DNS forges the answer for your node’s domain. on / 1, off / 0, or a resolver URL with an optional bootstrap IP. → full details in section 08 |
| `s-reconnect-on-update` | Reconnect the active VPN when the connected server changes after a subscription update. Enabled by default; header overrides the local switch; no Provider ID required. |
| `s-reality-disable-pq` | Disable REALITY ML-KEM without changing the fingerprint; HTTP/file/URL; no active Provider ID. See [Censorship bypass](censorship-bypass.md). |
| `s-fragment`🔒 | TLS ClientHello fragmentation against SNI-based DPI (full reference — section 08). |
| `s-dns`🔒 | DNS-over-HTTPS inside the tunnel: on / 1 — the built-in default resolver (doh.ffmuc.net); a URL — that resolver; off / 0 — disable. → full details in section 08 |

🔒 Locked keys work **only with an active provider** — [see the full list](what-needs-an-active-provider-id.md).

## Per-app proxy (Android) — `per-app-proxy-*`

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

Send `per-app-proxy-*` as HTTP response headers; these keys are not read from body comments.

## Provider banner — `banner-*`

A banner on the subscription card, shown **only while the provider id is active** (INCY-compatible). Colors must be `#RRGGBB` — anything else is ignored and the app's own theme color is used. The button caption color is picked automatically from the button's brightness, so it stays readable on light and dark backgrounds alike.

| Header | Value & purpose |
|---|---|
| `banner-text`🔒 | text or `base64:` — banner body, up to 5 lines |
| `banner-button-text`🔒 | text or `base64:`, ≤ 25 characters — button caption |
| `banner-button-url`🔒 | a URL or a deep link — where the button leads |
| `banner-bg-color`🔒 | `#RRGGBB` — banner background |
| `banner-button-color`🔒 | `#RRGGBB` — button background |

## Bypass parameters at a glance

A summary of the four bypass headers — the detailed reference for each is in section 08.

| Header | Values |
|---|---|
| `s-reality-disable-pq` | `true` / `1` / `on` or `false` / `0` / `off`; absent inherits the local toggle (off). |
| `s-fragment` | `on` \| `off` \| `packets=<tlshello\|1-3\|all>;length=<min-max>;interval=<min-max>[;maxsplit=<n>]` · default when only `on` is sent: `packets=tlshello;length=50-100;interval=10-20` |
| `s-noise (`s-noises`)` | `on` \| `off` \| `type=<rand\|str\|hex>;packet=<value>;delay=<min-max>` · default when only `on` is sent: `type=rand;packet=50-100;delay=10-20` |
| `s-resolve` | `on` \| `off` \| `<doh-url>[;ip=<bootstrap>][, …]` · default when only `on` is sent: the built-in resolver |
| `s-dns` | `on` \| `off` \| `<doh-url>` · default when only `on` is sent: the built-in resolver (doh.ffmuc.net) |

## Compatibility with INCY / Happ header names

If you already configure another client, the app also understands their atomic keys and folds them into the equivalent setting. **Our `s-*` header always wins** — the keys below are read only when the matching `s-*` header is absent. `*-enable: 0` means explicitly off.

| Their keys | Mapped to |
|---|---|
| `fragmentation-enable · fragmentation-packets · fragmentation-length · fragmentation-interval · fragmentation-maxsplit` | `s-fragment` |
| `noises-enable · noises-type / noises-packet-type · noises-packet · noises-delay · noises-rand` | `s-noise` |
| `server-address-resolve-enable · server-address-resolve-dns-domain · server-address-resolve-dns-ip` | `s-resolve` |

`noises-rand: <n>` becomes `type=rand;packet=<n>`. `noises-rand-range` is not supported.

**Where a value can come from, and what wins:** 1) the HTTP response header — highest priority; 2) a `#key: value` line in the body (and, for routing commands, a bare `*://routing/…` line) — used when the header is absent; 3) the app's own setting — when the provider sends nothing. For the four bypass headers the provider's value wins over the user's toggle, `off` included.

Text values accept plain UTF-8 or a `base64:` prefix; any header value may also arrive `crypt1/`-encrypted.

## URL migration: `new-url` / `new-domain`

Re-point the saved subscription URL — the provider can move without the user having to re-add the subscription.

- `new-url` — replaces the whole URL (any format), the same for all subscriptions.

- `new-domain` — changes only the host (scheme, port, path, query are kept); each subscription keeps its own path/token — safe for personal URLs. If both are sent, `new-url` wins.

Applies only if the same response contains `providerid` AND that provider account is active. All local subscriptions with that providerId are migrated. The `locked` flag is preserved: a subscription from `crypt1`/`addhw` stays locked on the new URL.

## Compatibility aliases (Happ / INCY)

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

## Reconnect after an update — `s-reconnect-on-update`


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


## Appearance — subscription text sizes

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


## crypt2 metadata values

From Apple3.0.45(460), Android596 and desktop2.0.21(373), any header may also carry `crypt2/<payload>` created locally with our public key. Existing per-field Provider ID requirements and HTTP/body precedence remain unchanged. See [public key and encryption examples](deep-links-smproxy.md#crypt2-local-public-key-encryption).

## Visual examples

Screenshots of actual desktop components rendered in a browser with demo data: dark theme on the left, light theme on the right. Placement and sizing differ on mobile platforms. Numbers match the examples below. Open an image to read the text at full resolution.

Provider overrides require an active Provider ID: see the [access table](what-needs-an-active-provider-id.md). These examples do not bypass those requirements. Send only the fields you intend to set; an omitted header is not an explicit off value.

[![Title, announcement and banners in both themes](../assets/metadata/metadata-en-1-2x.png)](../assets/metadata/metadata-en-1-2x.png)

### 1. Title, usage and contact links

```http
profile-title: Example VPN
profile-web-page-url: https://vpn.example.com/account
support-url: https://vpn.example.com/support
support-email: support@example.com
subscription-userinfo: upload=0; download=25769803776; total=107374182400; expire=1830254400
```

Account, support URL and email are separate actions. `total=0` displays unlimited traffic; a positive quota displays usage progress.

### 2. Clickable announcement

```http
announce: New servers are available. Click to read the details.
announce-url: https://vpn.example.com/news
```

Without `announce-url`, the announcement is plain text. Up to five lines are shown; longer text is truncated.

### 3. Banner with a button

```http
banner-text: Invite a friend and get an extra month of service.
banner-button-text: Invite a friend
banner-button-url: https://vpn.example.com/invite
banner-button-color: #F4C95D
```

The button appears when both its text and URL are supplied. Omitting `banner-bg-color` keeps the default background.

### 4. Custom banner colors

```http
banner-text: Offer for existing subscribers
banner-button-text: Learn more
banner-button-url: https://vpn.example.com/offer
banner-bg-color: #808080
banner-button-color: #F4C95D
```

Custom colors are fixed and do not switch with the theme. Check both themes: the button caption color is chosen from its background, while the banner body text follows the app theme.

[![Renewal, expiry and appearance in both themes](../assets/metadata/metadata-en-2-2x.png)](../assets/metadata/metadata-en-2-2x.png)

### 5. Renewal through Telegram

```http
s-showexpire: 1
sub-expire-button-text: Renew subscription
sub-expire-button-link-tg: https://t.me/example_bot
```

Renewal can open **Telegram only**, **a website only**, or show **both buttons**. For website-only renewal replace `sub-expire-button-link-tg` with `sub-expire-button-link-site: https://vpn.example.com/renew`; send both headers for two buttons. `s-showexpire:1` requests the button before expiry when a renewal link is provided.

### 6. Expired subscription: website and Telegram

```http
sub-expire: 1
subscription-userinfo: upload=0; download=107374182400; total=107374182400; expire=1795608000
sub-expire-button-text: Renew subscription
sub-expire-button-link-site: https://vpn.example.com/renew
sub-expire-button-link-tg: https://t.me/example_bot
```

`sub-expire:1` does not itself mean that the subscription has already expired. Actual expiry is determined by `expire` in `subscription-userinfo`; this example uses a past date. Without explicit `s-showexpire:1`, renewal buttons for `sub-expire:1` appear at expiry or during the final three days. `notification-subs-expire:1` controls notifications separately from these buttons.

### 7. Compact spacing and 80% text

```http
s-fonts: {"text":80,"subscription-name":80}
s-layout: {"density":"compact"}
```

Sizes are numeric percentages: `80`, not `0.8` or `"80"`. Overrides affect only this subscription; individual spacing values can be supplied in `s-layout`.

### 8. Comfortable spacing and 120% text

```http
s-fonts: {"text":120,"subscription-name":120}
s-layout: {"density":"comfortable"}
```

Font sizes and density are independent: send only `s-fonts` or only `s-layout` if needed. The `server-name` and `protocol` fields of `s-fonts` control the server name and protocol caption respectively.


## Global app settings

[`s-settings`](provider-settings.md) provisions app preferences, including autostart and autoconnect. All fields require an active Provider ID; see the complete typed registry and platform limits.


[Subscription appearance: s-fonts, s-layout and s-actions](subscription-appearance.md). Action styles are not global s-settings.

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
