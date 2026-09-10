# SMProxy — Developer Documentation (content source)

> Source content for the smproxy.com **Developer Docs** section — structured like happ.su/main/dev-docs, but with SMProxy's own headers, deep‑links and features. Not a copy. Build these sections into the site (Claude Design). Headers are drawn from what the app actually honors today. **Everything is currently free** — no paid tiers or gated features.

---

## 1. Overview
SMProxy is a **free, cross‑platform client** for VLESS/Reality, VMess, Trojan, Shadowsocks, Socks, WireGuard and AmneziaWG, built on the Xray core. It ships **no servers** and provides **no VPN service** — the user imports a subscription (configuration) from a provider and connects. Available on iOS, iPadOS, macOS, Apple TV, Android, Android TV, Windows and Linux.

The app is a generic client (like Happ / V2Box): it just imports a configuration and connects. Everything below — branding, routing, expiry, statistics — is driven by what the **provider** sends in the subscription response and by the provider's account.

---

## 2. Adding a configuration / subscription
Three ways to import:
- **Subscription URL** — paste an `https://…` link (returns a config body + headers).
- **QR code** — scan a QR that encodes the URL or a `smproxy://` deep‑link.
- **Deep‑link** — a `smproxy://…` link opened from a browser/message, or pasted into the add form (resolved on every platform).

The subscription body may be a list of `vless://…` links, or a base64 blob, or JSON configs. All routing/branding/expiry comes from the **response headers** (section 4).

---

## 3. Deep‑link schemes (`smproxy://`)
| Form | Meaning |
|---|---|
| `smproxy://add?url=<url-encoded https URL>` | Add a subscription by URL |
| `smproxy://add/<https URL>` or `add/<base64 of URL>` | Same, path form |
| `smproxy://crypt1/<base64 of AES‑GCM encrypted URL>` | Add an **encrypted** subscription link (URL hidden) |
| `smproxy://addhw/<base64 of AES‑GCM encrypted {"u":url,"h":hwid}>` | Add a **device‑bound** subscription — works only on the device whose HWID matches; other devices show *"link belongs to another device"* |
| `smproxy://import/<data>` | Auto‑detect and import: a subscription URL, a server link (`vless://`, `wireguard://`, …), base64 of either, or a raw WireGuard/AmneziaWG `.conf` (INCY form) |
| `smproxy://onadd/<url>` | Short form of `routing/onadd/<url>` — download a routing profile from the URL and activate it (INCY form) |
| `smproxy://connect` · `open` | Connect to the selected server (INCY form) |
| `smproxy://disconnect` · `close` | Disconnect |
| `smproxy://toggle` | Toggle the tunnel |
| `smproxy://status` | Just open the app |

**Other clients' links, pasted or scanned.** The forms above are accepted with **any scheme** when the link is pasted into the add form or scanned with the in‑app camera: `happ://add/<url>`, `incy://import/<data>`, `v2raytun://import/<url>`, `streisand://import/<url>`, `<anything>://install-sub?url=…`, `sub://<base64 url>` (Shadowrocket). Encrypted links of other clients (`happ://crypt4/`, `incy://crypt1/`) cannot be decoded — the app says so. The app does **not** claim `happ://` / `incy://` system‑wide on Android, iOS or macOS; on Windows and Linux it registers them only when no other handler is installed, so an installed Happ or INCY keeps its links.

Encryption uses a shared AES‑256‑GCM key; `addhw` binds a link to one device (anti‑sharing). Tapping a link routes through the app's deep‑link handler; pasting into the add form resolves the same forms.

---

## 3a. Request headers (client → server)

Every subscription fetch and every check‑in carries these headers, so a panel can identify the device and bind a subscription to it (a routing‑profile download carries only the `User-Agent`; geo‑database downloads carry none):

| Header | Value | Notes |
|---|---|---|
| `X-Hwid` | Stable device id | Computed once on first launch and never changes afterwards — not on app updates and not on reinstall. Shown in the app's About screen; it is what `addhw` links compare against. Each client app has its own HWID scheme, so a device bound in another client is a different HWID for the panel. |
| `X-Device-Os` | `Android` · `iOS` · `macOS` · `tvOS` · `Windows` · `Linux` | |
| `X-Ver-Os` | OS version string | e.g. `16`, `18.6`, `10.0.26200` |
| `X-Device-Model` | Device model | e.g. `SM-S942B`, `iPhone16,2`, `PC` |
| `X-Device-Locale` | `ru_RU` etc. | Device language and region. |
| `X-App-Version` | `2.0.5 (422)` | marketing version + build in one string |
| `X-App-Build` | `422` | build number alone — the value to gate on (Android 423+, Apple 313+, desktop 199+; older builds send only `X-App-Version` and the `User-Agent`) |
| `User-Agent` | `SMProxy/<version>/<build>-<OS>` | e.g. `SMProxy/2.0.5/422-Android`. Use it when you want to serve different content to different builds. |

All header names are case-insensitive.

**`User-Agent` — one format on every platform:**

```
SMProxy/<marketing version>/<build>-<OS>
```

| Platform | Example |
|---|---|
| Android | `SMProxy/2.0.5/422-Android` |
| iOS / iPadOS | `SMProxy/2.0.9/312-iOS` |
| macOS | `SMProxy/2.0.9/312-macOS` |
| tvOS | `SMProxy/2.0.9/312-tvOS` |
| Windows | `SMProxy/2.0.2/198-Windows` |
| Linux | `SMProxy/2.0.2/198-Linux` |

It is sent on every subscription fetch, on the check‑in, and when a routing profile is downloaded by URL. The build number is what you gate on — it grows on every release and never repeats, while the marketing version can stay the same across several builds. A panel that serves different content to different builds should parse the third segment:

```
^SMProxy/[^/]+/(\d+)-(Android|iOS|macOS|tvOS|Windows|Linux)$
```

Store update checks use the platform's default agent.

## 4. Subscription response headers (reference)
Sent as HTTP response headers on the subscription request. Only the headers the app **actually honors** are listed. **Text values** (`profile-title`, `s-title`, `announce`, `sub-expire-button-text`) accept **either plain UTF‑8 or a `base64:<base64>` prefix** — the app auto‑detects the format.

**On/off values.** Any header that switches a feature on or off accepts a family of equivalents, case‑insensitive: **`1` / `on` / `true` / `yes`** all mean *enabled*, and **`0` / `off` / `false` / `no`** all mean *disabled*. So `s-dns: on` and `s-dns: 1` are the same thing. Headers that additionally carry a value (like `s-dns` with a DoH URL) treat any non‑empty, non‑`off` value as *enabled with that value*.

**Header or body.** Every header below can also be supplied as a body comment line `#<key> <value>` inside the subscription body — if both are present, the **HTTP header wins**.

**Bypass features: your setting wins over the user's.** For all four bypass headers — `s-fragment`, `s-dns`, `s-noise`, `s-resolve` — the value you send takes precedence over the user's own toggle, `off` included. The user's toggle only applies when you send nothing at all. This is deliberate: these parameters have to match what your server expects, and a user switching them on their own would simply break the connection.

### Branding & links
| Header | Purpose |
|---|---|
| `profile-title` / `s-title` | Subscription / header title (text or `base64:`) |
| `s-sitename` | Provider / site name |
| `s-siteurl` | Provider site URL |
| `s-tgbot` (or `x-tgbot`) | Telegram bot / channel link |
| `support-url` | Support link |
| `announce` | Announcement banner text (text or `base64:`), up to 5 lines — longer text is ellipsized |
| `announce-url` | Makes the announcement clickable — opens this URL |
| `support-email` | Support email — adds an "Email support" button to the subscription card |
| `profile-web-page-url` | Provider web page |

#### Bypass parameters at a glance

| Header | Values | Default when only `on` is sent |
|---|---|---|
| `s-fragment` | `on` \| `off` \| `packets=<tlshello\|1-3\|all>;length=<min-max>;interval=<min-max>[;maxsplit=<n>]` — the key is `packets`, plural | `packets=tlshello;length=50-100;interval=10-20` |
| `s-noise` (`s-noises`) | `on` \| `off` \| `type=<rand\|str\|hex>;packet=<value>;delay=<min-max>` | `type=rand;packet=50-100;delay=10-20` |
| `s-resolve` | `on` \| `off` \| `<doh-url>[;ip=<bootstrap>][, <doh-url>;ip=…]` | built-in resolver |
| `s-dns` | `on` \| `off` \| `<doh-url>` | built-in resolver (dnsforge.de) |

#### Compatibility with INCY / Happ header names

If you already configure another client, the app also understands their atomic keys and folds them into the equivalent setting. **Our `s-*` header always wins** — the keys below are read only when the matching `s-*` header is absent. `*-enable: 0` means explicitly off.

| Their keys | Mapped to |
|---|---|
| `fragmentation-enable`, `fragmentation-packets`, `fragmentation-length`, `fragmentation-interval`, `fragmentation-maxsplit` | `s-fragment` |
| `noises-enable`, `noises-type` / `noises-packet-type`, `noises-packet`, `noises-delay`, `noises-rand` | `s-noise` |
| `server-address-resolve-enable`, `server-address-resolve-dns-domain`, `server-address-resolve-dns-ip` | `s-resolve` |

`noises-rand: <n>` becomes `type=rand;packet=<n>`. `noises-rand-range` is not supported — the engine has no per-byte value range.

#### Where a value can come from, and what wins

1. **HTTP response header** — highest priority.
2. **`#key: value` line in the body** (and, for routing commands, a bare `*://routing/…` line) — used when the header is absent.
3. **The app's own setting** — used when the provider sends nothing for that key. For the four bypass headers your value wins over the user's toggle, `off` included (see the note at the top).

Text values (`announce`, `banner-text`, `banner-button-text`, `profile-title`, `s-sitename`, …) accept plain UTF-8 or a `base64:` prefix. Any header value may also arrive `crypt1/`-encrypted.

#### Provider banner (`banner-*`) — INCY-compatible

Shown on the subscription card **only while the provider id is active**. Colors must be `#RRGGBB`; anything else is ignored and the app's own theme color is used. The button caption color is picked automatically from the button's brightness, so it stays readable on both light and dark colors.

| Header | Value | Purpose |
|---|---|---|
| `banner-text` | text or `base64:` | Banner body, up to 5 lines |
| `banner-button-text` | text or `base64:`, ≤25 chars | Button caption |
| `banner-button-url` | URL or deep link | Where the button leads |
| `banner-bg-color` | `#RRGGBB` | Banner background |
| `banner-button-color` | `#RRGGBB` | Button background |

### Subscription status & renewal
| Header | Purpose |
|---|---|
| `subscription-userinfo` | `upload=…; download=…; total=…; expire=…` (quota + expiry epoch) |
| `sub-expire` / `s-showexpire` | Show the expiry state |
| `sub-expire-button-text` | Renewal button caption (text or `base64:`) |
| `sub-expire-button-link-site` | Renewal button → website |
| `sub-expire-button-link-tg` | Renewal button → Telegram |
| `notification-subs-expire` | `1` — send "subscription expires in N days" notifications, starting 3 days before expiry (hours within the last day; at most one alert per day). Independent of `sub-expire` / `s-showexpire` — does not control the renewal buttons and does not depend on them. Absent = no notifications. Honored only while the provider is active. Also accepted in the body as `#notification-subs-expire: 1` |

### Refresh & data
| Header | Purpose |
|---|---|
| `profile-update-interval` | Subscription auto‑refresh interval in hours (fractions allowed, clamped to 1 h – 7 days). **Takes priority over the interval set in the app's settings**; when the header is absent, the app uses its own setting (default 1 h). The app never refreshes a subscription earlier than this interval — foregrounding the app or opening settings does not force a refresh. |
| `fallback-url` | Fallback subscription URL |
| `geoipurl` / `geositeurl` | GeoIP / GeoSite database download (see section 8) |
| `sort-order` | Order of servers in the list: `ping` (fastest first, by measured latency — unmeasured go last), `name` (alphabetical) or `none` (as sent, the default). Unknown values are treated as `none`. **Honored only while the provider id is active.** |
| `hide-settings` | Hides the subscription URL and its config from the user — full details in the section below. `1` hides, `0` un-hides; an **absent header changes nothing**. **Honored only while the provider id is active.** |
| `new-url` | **Subscription migration — full replace.** Send it when you move users to a new subscription address: every subscription of yours (matched by `providerid`) is re-pointed to this exact URL. Hidden/encrypted subscriptions stay hidden. **Honored only while the provider id is active.** |
| `new-domain` | **Subscription migration — host only.** Same as `new-url`, but only the host (and optional `:port`) is swapped, while each user keeps their own path and token: `panel.old.com/sub/abc123` → `panel.new.com/sub/abc123`. Use this one when your users have per-user URLs. Can also be driven from the provider portal without touching your panel — see section 9b. **Honored only while the provider id is active.** |
| `fallback-domains` | **Backup hosts**, comma‑separated. If the subscription host stops answering, the app tries these in order, keeping each user's own path and token. Unlike `new-domain` this changes nothing permanently — it is a way out when your main address is blocked, not a migration. Set it from the provider portal (section 9b) or send it yourself. **Honored only while the provider id is active.** |

### Identity
| Header | Purpose |
|---|---|
| `providerid` / `s-providerid` | Provider ID (section 5) |
| `subid` | Stable subscription ID — lets you change the subscription URL without your users ending up with duplicates (section 5a) |

### Censorship bypass
| Header | Purpose |
|---|---|
| `s-fragment` | TLS ClientHello fragmentation to defeat SNI‑based DPI (full reference in section 11). **Honored only while the provider id is active.** |
| `s-dns` | DNS‑over‑HTTPS **inside the tunnel**: `on`/`1` — built‑in default resolver (dnsforge.de); a URL — that resolver; `off`/`0` — disable. Details below. **Honored only while the provider id is active.** |
| `s-noise` | **Noise packets before the handshake** — junk traffic sent ahead of the connection so DPI can't recognise its start. Works alongside `s-fragment` (they use the same egress). `on`/`1` uses defaults (`rand`, packet `50-100`, delay `10-20`); `off`/`0` disables. Full form: `type=rand;packet=50-100;delay=10-20`, or positional `rand,50-100,10-20`. `type` is `rand` \| `str` \| `hex`. **Honored only while the provider id is active.** | Both spellings are accepted: `s-noise` and `s-noises`.
| `s-resolve` | **Pre‑resolve the server address over DoH** before the tunnel comes up — for networks where the local DNS forges the answer for your node's domain. `on`/`1`, `off`/`0`, or a resolver URL with an optional bootstrap IP. Details below. **Honored only while the provider id is active.** |

**`s-dns` in detail.** Resolved DNS is encrypted and sent through the tunnel, not the physical network. A `;ip=…` suffix (the `s-resolve` syntax) is ignored here — a bootstrap address is unnecessary inside the tunnel. If you want to skip name resolution entirely, put the IP straight into the URL: `https://9.9.9.10/dns-query`.

**`s-resolve` in detail.**

- Without it the client would get a wrong IP from a tampered local resolver and never connect.
- Add a bootstrap IP for the resolver itself with `;ip=…`: `https://dnsforge.de/dns-query;ip=49.12.67.122` — needed where even the resolver's own domain is poisoned.
- **Several resolvers**, comma‑separated, each with its own bootstrap IP: `https://a.example/dns-query;ip=1.2.3.4, https://b.example/dns-query;ip=5.6.7.8`. They are tried in order until one answers — addresses *you* know work, instead of the client's built‑in fallback list (that one is a user‑side toggle and cannot be switched on by a header).
- The client keeps the original domain as SNI, so TLS/Reality still validate.
- If the resolver does not answer quickly, the normal lookup is used — this can only help, never block the connection.

---

### Compatibility aliases (Happ / INCY)

Headers other clients use are read as their SMProxy counterparts when the SMProxy header is absent — a panel written for Happ or INCY works without changes. Aliases are accepted in HTTP headers, in the `#key: value` body form and in check‑in `sub-headers`.

| Other client sends | Read as | Notes |
|---|---|---|
| `subscription-name` | `profile-title` | INCY fallback name |
| `content-disposition: attachment; filename="x.txt"` | `profile-title` | filename without `.txt` / `.yaml` / `.yml`; lowest priority |
| `homepage` | `profile-web-page-url` | INCY |
| `hide-url` | `hide-settings` | `1`/`true` hides, `0`/`false` un‑hides |
| `sub-info-text` | `banner-text` | Happ "advanced announcements"; `0` = no banner |
| `sub-info-button-text` / `sub-info-button-link` | `banner-button-text` / `banner-button-url` | |
| `sub-info-color` (`red` · `blue` · `green`) | `banner-bg-color` | mapped to a hex colour |
| `sub-expire-button-link` | `sub-expire-button-link-tg` for `t.me` / `tg://`, otherwise `sub-expire-button-link-site` | Happ single‑link form |
| `routing-enable: 0` | `routing: routing/off` | Happ "disable routing" |
| `subscription-userinfo: 0` | header absent | INCY "hide the traffic block" |
| `expire=<milliseconds>` in `subscription-userinfo` | seconds | values above 32 000 000 000 are treated as ms |

The SMProxy header always wins when both are present.

## 4a. Server description

A per‑server caption displayed under the server name **instead of** the default protocol label (`VLESS | TCP | Reality`). Use it to say something the label can't — `Netflix / streaming`, `для игр`, `10 Гбит/с`. Unlike the headers above it is not sent per subscription: it rides with each individual server.

**Honored only while the provider id is active** — the same gating as `s-fragment` and `s-dns`. Without an active provider id the app falls back to the protocol label.

| Rule | Value |
|---|---|
| Field name | `serverDescription` |
| Encoding | **base64** |
| Max length | **30 characters** (longer values are truncated with `…`) |

**In share links** — inside the `#fragment`, after the title, separated by `?`:

```
vless://uuid@host:443?security=reality&type=tcp#🇳🇱 Netherlands?serverDescription=0J3QsNC00ZHQttC90YvQuQ==
```

The same syntax works for `vless://`, `trojan://`, `ss://` and `socks://`.

**In vmess links** — a field inside the base64‑encoded JSON body:

```json
{ "ps": "🇳🇱 Netherlands", "add": "host", "port": "443", "serverDescription": "0J3QsNC00ZHQttC90YvQuQ==" }
```

**In JSON configs** — inside a `meta` object next to `remarks`:

```json
{
  "remarks": "🇳🇱 Netherlands",
  "meta": { "serverDescription": "0J3QsNC00ZHQttC90YvQuQ==" },
  "outbounds": [ … ]
}
```

A value that isn't valid base64, or decodes to nothing, is ignored — the server keeps its protocol label rather than showing broken text.

---

## 5. Provider ID
Provider ID links a subscription to a **provider account**, so the provider can see **usage statistics** for their subscription. On its own it does **not** gate anything — the app works fully without it, and statistics are free. The capabilities that depend on it are provider‑driven **TLS fragmentation** (section 11), **DoH** (`s-dns`) and **server descriptions** (section 4a) — each honored only while the provider id is **active**.

**How to pass it** (any of these — if several are present, the header wins):
1. **URL query** — `…?providerid=<ProviderID>`
2. **Body comment** — a line `#providerid <ProviderID>` in the subscription body
3. **HTTP header** — `providerid:` or `s-providerid:`

You get your Provider ID (and can set a custom one) in the provider portal — see section 9.

Without a Provider ID the subscription still works fully; the provider just gets no statistics. What **does** depend on an active Provider ID is listed below — the same table is repeated at the end of this page for quick reference.

**Requires an active Provider ID**

| Area | Keys |
|---|---|
| Bypass | `s-fragment`, `s-noise` / `s-noises`, `s-resolve`, `s-dns` (and their INCY/Happ equivalents: `fragmentation-*`, `noises-*`, `server-address-resolve-*`) |
| Migration & fallbacks | `new-url`, `new-domain`, `fallback-url`, `fallback-domains` |
| Provider branding | `s-siteurl`, `s-sitename`, `s-tgbot` / `x-tgbot`, `sort-order`, `serverDescription` |
| Banner & contacts | `banner-text`, `banner-button-text`, `banner-button-url`, `banner-bg-color`, `banner-button-color`, `announce-url`, `support-email` |
| Expiry UI | `sub-expire`, `s-showexpire`, `sub-expire-button-text`, `sub-expire-button-link-site`, `sub-expire-button-link-tg`, `notification-subs-expire` |
| Access | `hide-settings` |

**Works with or without a Provider ID**

| Key | Note |
|---|---|
| `profile-title` / `s-title` | Subscription name |
| `profile-update-interval` | Auto-refresh interval (overrides the app-side setting) |
| `profile-web-page-url` | Provider web page |
| `announce` | The announcement text itself — but `announce-url` (making it clickable) needs an active provider |
| `support-url` | Support link |
| `subscription-userinfo` | Quota and expiry date |
| `subid` | Stable subscription id |
| `routing`, `autorouting`, `routing-update-url`, `routing-update-interval`, `routing-profile` | Routing profiles, including the deep-link command forms — a profile only carries rules, so it needs no active provider |
| `geoipurl` / `geositeurl` | Geo database addresses — subscription response only (not applied from the provider account) |

The same gating applies however the value arrives — HTTP header, `#key:` line in the body, or the provider account.

---

## 5a. Subscription ID — `subid`

**What it solves.** When you hand a user a *new* subscription URL — a domain migration, a
re‑issued token, a move to another panel — the app has no way to tell that it is the same
subscription. It adds a second entry, and the user ends up with two copies of the same thing.

Send a `subid` and that stops happening: the app treats a matching `subid` as **the same
subscription**, replaces its URL with the new one, and refreshes its servers in place.

**Where it can come from** (any one of these — same rules as the other metadata):

1. **HTTP header** — `subid: my-sub-42`
2. **Body comment** — a line `#subid: my-sub-42` in the subscription body
3. **URL query** — `…?subid=my-sub-42`

An HTTP header wins over a body comment, which wins over the URL.

**Format.** Letters, digits, `-`, `_` and spaces (`[A-Za-z0-9 _-]+`). Anything else is
ignored — the value is simply not stored.

**Behaviour**

| Situation | What the app does |
|---|---|
| Same URL already added | Updates that subscription (unchanged behaviour) |
| New URL, `subid` matches an existing subscription | **Updates that one**: new URL + fresh servers, keeps the user's custom name |
| New URL, `subid` is new or absent | Adds a new subscription (unchanged behaviour) |

**`subid` is optional.** Without it everything works exactly as before — duplicates are
detected by URL only. Sending it is simply a way to keep control of your users' entries when
your addresses change.

**Pick a value that never changes** for a given user's subscription. It does not have to be
secret — it is only compared with what the app already has — but it must be stable and
unique per subscription. A UUID or your internal subscription id are both fine.

Example:

```
subid: 8f3a91c2-4b77-4c1e-9a02-5e6d1f0b7c33
```

Available on all platforms: iOS, Android, macOS, Windows, Linux and Apple TV.

## 6. Pricing — everything is free
Everything described here is **free**: importing subscriptions, all section‑4 headers (branding, announce, renewal buttons, tg/support), device‑bound (`addhw`) and encrypted (`crypt1`) links, auto‑refresh, kill‑switch, split‑tunnel, themes, **usage statistics**, **messages/push** (section 7). A provider only needs a Provider ID to see statistics — and that is free too. No paid tiers, no gated features, no device‑limit charges.

---

## 7. Messages / notifications (SMProxy‑exclusive)
A provider can push **in‑app messages** to their users. Messages ride inside the Provider ID check‑in response and appear in the app's inbox (bell icon + unread badge), optionally firing a system notification. Each message: `id`, `title`, `body`, optional `date`, `type` (info/update/promo/warning), `url`, `notify`, and targeting. Read state is local to each device.

### Targeting

Compose messages at `provider.smproxy.io/provider/messages`. By default a message goes to
everyone; each filter below narrows that down, and they combine.

**Platform and app build.** Tick the platforms that should receive the message. Leave the
build field empty to reach every version of that platform, or set a condition
(`<`, `≤`, `=`, `≥`, `>`) to reach only some of them.

Build numbers are **per‑platform** — iOS 200 and Android 200 are unrelated releases — so a
condition is always tied to a platform. Ticking nothing means "all platforms"; as soon as you
tick one, the others receive nothing. That is how you send "only to users still on an old
iOS build" without touching Android:

| Ticked | Build condition | Who gets it |
|---|---|---|
| nothing | — | everyone |
| iOS | — | every iOS user |
| iOS | `< 200` | iOS users below build 200 |
| iOS, Android | iOS `< 200`, Android `< 300` | old builds on both, nothing elsewhere |

**Subscription domain.** Pick a verified domain (section 9a) to reach only the users whose
subscription is served from it — `*.example.com` for the domain and all its subdomains, or a
single host such as `sub.example.com` for that host alone. The list shows how many devices
are currently on each host.

**A single device.** Paste a HWID to send the message to exactly one device — handy when you
are helping one user through a problem.

---

## 8. GeoIP / GeoSite
The geo‑based rules used by the tunnel live **inside the imported Xray config**; they resolve against `geoip.dat` / `geosite.dat` databases. The app ships bundled databases and can fetch **updated** ones from the `geoipurl` / `geositeurl` headers (supported on **iOS, Android and desktop**); a freshly downloaded database replaces the bundled one for the engine.

> Geo databases are one half of routing; the rules that use them come either from the Xray config inside the subscription or from a **routing profile** — see section 10a. Routing profiles are delivered through the `routing` / `autorouting` / `routing-update-url` headers or a `smproxy://routing/…` link.
>
> ⚠️ For **clickable links** the scheme is `smproxy://` (and the legacy `smartvpn://`) — the OS only delivers registered schemes, so `happ://routing/…` opens another app. Inside the `routing`/`autorouting` **headers**, however, the same commands are accepted with **any** scheme word (see section 10a).

---

## 9. Provider portal
Self‑service, on **provider.smproxy.io**:

| URL | Purpose |
|---|---|
| `provider.smproxy.io/provider/register` | Register (email + password, or Google) |
| `provider.smproxy.io/provider/login` | Log in |
| `provider.smproxy.io/provider/dashboard` | Your Provider ID + set a custom ID |
| `provider.smproxy.io/provider/stats` | Usage statistics |
| `provider.smproxy.io/provider/messages` | Compose in‑app messages (section 7) |
| `provider.smproxy.io/provider/hwid-link` | Generate a device‑bound `smproxy://addhw/…` link |
| `provider.smproxy.io/provider/crypto-link` | Generate an encrypted `smproxy://crypt1/…` link |
| `provider.smproxy.io/provider/domains` | Verify your subscription domains (section 9a) |
| `provider.smproxy.io/provider/notices` | Notices you receive from us |

**Get statistics in 3 steps:** register → copy your Provider ID (or set a custom one) → put it in your subscription as the `providerid` / `s-providerid` response header. Your users' apps then populate the stats you see in the dashboard.

---

## 9a. Domain verification — statistics without a Provider ID

**What it solves.** Statistics only work when the app knows your Provider ID (section 5).
If an app build does not send it — an older release, a client you do not control, a config
imported by hand — those check‑ins land nowhere and you lose visibility of your own users.

Verify the domain your subscriptions are served from, and check‑ins **without** a Provider ID
are attributed to you automatically, based on the subscription URL the app reports.

### How to verify

1. Open `provider.smproxy.io/provider/domains` and add your domain.
   You can paste a full subscription URL — the domain is extracted for you.
2. Add the TXT record shown on the page:

   ```
   Name:  smproxy-verification.your-domain.com
   Value: 8f3a91c24b774c1e9a025e6d1f0b7c33
   ```

3. Press **Check**. DNS does not propagate instantly — if the first attempt fails, wait a
   couple of minutes and try again.

**Cloudflare shortcut.** If your DNS is on Cloudflare, press **Add via Cloudflare** instead.
You are taken to Cloudflare's consent screen, we create the TXT record for you, and the
domain is verified straight away — no copying required. We ask for DNS access only; the
record stays in place afterwards.

### What verification covers

Subdomains are included. Verifying `example.com` covers `sub.example.com`,
`eu.sub.example.com` and any other depth — you do not need to add them separately.

Matching is done on the registrable domain, so multi‑level suffixes behave correctly:
`example.co.uk` is a domain you can own, `co.uk` is not, and `evil-example.com` never
matches `example.com`.

**A domain belongs to one provider.** If someone else has already verified it, adding it
again is refused.

### Priority — Provider ID wins

| Check‑in contains | Attributed to |
|---|---|
| A Provider ID that exists | That provider — the domain is not consulted |
| No Provider ID, subscription URL on a verified domain | The domain's owner |
| A Provider ID we do not know, URL on a verified domain | The domain's owner (the unknown id is logged) |
| Neither | Nobody; the check‑in is marked unattributed |

So domain verification never overrides an explicit Provider ID — it only fills the gap when
one is missing or unusable.

### Where the domain shows up

- **Statistics** — a *Subscription domains* breakdown (how many devices per host), and the
  host under each device's `subid`. Full hosts are shown, so you can tell
  `sub.example.com` from `sub3.example.com`.
- **Messages** — you can target a message at a domain: `*.example.com` for the whole domain
  including subdomains, or a single host for just its users (section 7).

Only the host is ever displayed — subscription tokens in the URL are never shown or stored
in the interface.

---

## 9b. Moving users to another domain

Your subscription domain gets blocked, or you simply move to a new one. Both cases are
handled from the portal — you do not have to change anything in your panel, and users do not
have to re‑add their subscription.

Both rules are keyed on the **domain the request arrived at**, so you can run several at once
— one per subdomain — and remove them individually.

### Migration — `new-domain`

Open **provider.smproxy.io/provider/domains**, press **Move** next to a verified domain and
pick:

- **From** — `*.example.com` to move subscriptions from the whole domain including its
  subdomains, or a single host such as `sub.example.com` to move only that one.
- **To** — the new host. It has to be verified in the same account (section 9a), so nobody
  can point your users at a domain they do not own.

From then on, every subscription request that arrives at the old host gets a `new-domain`
header, and the app rewrites the address itself. Each user keeps their own path and token —
`old.example.com/sub/abc123` becomes `new.example.com/sub/abc123`.

Chains are refused: if `b.example.com` already has a migration of its own, you cannot make it
the destination of another one — users would be handed an address that immediately moves
again.

### Backup hosts — `fallback-domains`

Press **Backups** next to a domain and list the hosts to fall back to, one per line. Every
entry must be a verified domain of yours. The list is sent as `fallback-domains` for requests
to that domain, and the app walks it in order if the main host stops answering.

Use a migration when you have actually moved; use backups when the main address may become
unreachable and you want the app to find its own way through.

### Two delivery channels

Both rules reach the app in two independent ways:

- **Subscription response headers** — `new-domain` / `fallback-domains`, as described
  above. Requires the request to still reach one of your domains.
- **The app's service check-in** — the app periodically reports which subscription URL it
  uses (`X-Suburl`), and the check-in response carries the `new-domain` /
  `fallback-domains` you configured for that domain. The app applies them on the next
  subscription refresh: `new-domain` re-points the stored URL permanently, backup hosts
  are saved and tried whenever the main host stops answering.

The second channel matters when your subscription domain is **already unreachable**: the
check-in goes to the app's own service endpoints, so existing users still receive the
migration or the backup list even though they cannot fetch the subscription itself.
Requires an app build from late August 2026 or newer; older builds keep using headers only.

---

## 10. Generating links (API)
Two public endpoints on **provider.smproxy.io** turn a subscription URL into a ready‑to‑share `smproxy://` link. Both accept **form‑urlencoded or JSON**; both return `{ "link": "…" }`.

### Encrypted link — `crypt1`
Hides the real subscription URL inside an encrypted `smproxy://crypt1/…` link (anyone can import it; the URL stays private).

`POST https://provider.smproxy.io/public/crypto-link`

| Param | Required | Meaning |
|---|---|---|
| `url` | yes | Full subscription / config URL |

Response `200`: `{ "link": "smproxy://crypt1/<encrypted>" }` · Error `400`: `{ "error": "url required" }`

```bash
curl -X POST https://provider.smproxy.io/public/crypto-link \
     -d 'url=https://your-panel.example.com/sub/happ?token=…'
```

### Device‑bound link — `addhw`
Binds a subscription to one device's HWID — it opens only on that device (anti‑sharing).

`POST https://provider.smproxy.io/public/hwid-link`

| Param | Required | Meaning |
|---|---|---|
| `hwid` | yes | Target device HWID (from the app's About screen) |
| `url` | yes | Full subscription / config URL |

Response `200`: `{ "link": "smproxy://addhw/<encrypted {u,h}>" }` · Error `400`: `{ "error": "hwid and url required" }`

```bash
curl -X POST https://provider.smproxy.io/public/hwid-link \
     -d 'hwid=<HWID>' -d 'url=https://…'
```

Logged‑in providers can also generate these from the portal pages **`/provider/crypto-link`** and **`/provider/hwid-link`** (a form: paste the URL → get the link + a QR code).

---

## 10a. Routing profiles

A **routing profile** is a full rule set: what goes straight out, what goes through the tunnel and what is blocked, plus optional split‑DNS. It is the answer to *"my subscription is a single `vless://` link, so there is no routing inside it"* — the profile carries the routing separately from the servers.

> **Format compatibility.** The profile format is the same one Happ uses, field names included. That is deliberate: profiles travel between apps as links and files, and interoperability beats having our own naming.

### The profile

```json
{
  "Name": "Bypass RU",
  "GlobalProxy": true,
  "DirectSites": ["geosite:category-ru", "domain:gosuslugi.ru"],
  "DirectIp":    ["geoip:ru", "192.168.0.0/16"],
  "ProxySites":  ["geosite:youtube"],
  "ProxyIp":     [],
  "BlockSites":  ["geosite:category-ads-all"],
  "BlockIp":     [],
  "RemoteDNSType": "DoH", "RemoteDNSDomain": "https://dnsforge.de/dns-query",
  "DomesticDNSType": "DoU", "DomesticDNSIP": "77.88.8.8",
  "DnsHosts": { "example.com": "1.2.3.4" },
  "DomainStrategy": "IPIfNonMatch",
  "UpdateUrl": "https://example.com/routing.json",
  "UpdateInterval": 24
}
```

| Field | Meaning |
|---|---|
| `Name` | Profile name. **It is also the update key**: importing a profile with the same name replaces the old one instead of creating a duplicate. |
| `GlobalProxy` | Where unmatched traffic goes: `true` — through the tunnel, `false` — direct. |
| `DirectSites` / `ProxySites` / `BlockSites` | Domains and categories: `geosite:ru`, `domain:example.com`, `regexp:…`. |
| `DirectIp` / `ProxyIp` / `BlockIp` | IPs, subnets and `geoip:ru`. |
| `RemoteDNS*` / `DomesticDNS*` | Split‑DNS: the remote resolver answers for proxied names, the domestic one for direct names. Six fields — see **Split‑DNS fields** below. |
| `DnsHosts` | Static domain → IP mappings. |
| `DomainStrategy` | Rule matching order: `AsIs` (default), `IPIfNonMatch`, `IPOnDemand`. |
| `FakeDNS` | Accepted for compatibility (`true`/`false`, boolean or string as in Happ); the SMProxy core does not use FakeDNS, the value is ignored. |
| `UpdateUrl` | **Where to fetch a fresh copy of this profile.** With it the profile is self‑contained: hand it out as base64 or a file, and it still keeps itself up to date. |
| `LastUpdated` | Optional. Unix timestamp of the profile's last change — number or numeric string, as in Happ. Shown in the profile card and used as a **version guard** — see below. |
| `UpdateInterval` | How often to refresh, **in hours**. 12…168 (a week); 24 by default. |
| `Geositeurl` / `Geoipurl` | **Your own geo databases**, when the profile references categories the bundled set does not have. Downloaded once and re-fetched only when the file's `ETag` changes. Same effect as the `geositeurl` / `geoipurl` subscription headers — use these when the profile is handed out on its own (link or QR). |

`GlobalProxy` and `FakeDNS` are accepted both as JSON booleans and as the strings `"true"` / `"false"` that Happ and INCY emit. Fields other clients add for their own UI — `RouteOrder`, `UseChunkFiles` — are ignored: SMProxy always applies rules in the order **block → direct → proxy**.

### Split‑DNS fields

| Field | Meaning |
|---|---|
| `RemoteDNSType` | Protocol of the remote resolver: `DoH`, `DoT`, `DoQ` or `DoU` (plain UDP). |
| `RemoteDNSDomain` | Resolver address — a DoH/DoT URL such as `https://dnsforge.de/dns-query`. Empty for plain UDP. |
| `RemoteDNSIP` | Resolver IP. With a `RemoteDNSDomain` it is the **bootstrap address** of that domain — the same role `;ip=…` plays in the `s-resolve` header; without a domain it is a plain UDP resolver. |
| `DomesticDNSType` / `DomesticDNSDomain` / `DomesticDNSIP` | The same three fields for the domestic resolver (direct names). |
| `RemoteDns` / `DomesticDns` | **Legacy** spellings from older Happ/INCY profiles — an alternative to `RemoteDNSIP` / `DomesticDNSIP`. Read only when the new field is absent or empty. Do not use them in new profiles. |

How the resolvers are used:

- **Which resolver answers what.** Remote — names that go through the tunnel, domestic — names routed direct (`DirectSites`). The remote resolver is queried through the tunnel, the domestic one over the physical network.
- **`RemoteDNSDomain` is also the client's own resolver** for its service requests (subscription refresh, profile download) when the subscription sends no `s-resolve`. A routing profile therefore sets DNS for everything, not just for traffic inside the tunnel.
- **Bootstrap.** The `;ip=…` suffix of `s-resolve` does **not** work inside `RemoteDNSDomain` — there is no parsing there, the address would go out with junk at the end. Put the bootstrap address into `RemoteDNSIP`.
- **String or array — SMProxy extension.** `RemoteDNSDomain`, `RemoteDNSIP`, `DomesticDNSDomain` and `DomesticDNSIP` each accept a single string (the classic form, compatible with Happ/INCY) or an array of strings:

  ```json
  "RemoteDNSDomain": ["https://dns1.example/dns-query", "https://dns2.example/dns-query"],
  "RemoteDNSIP":     ["1.2.3.4", "5.6.7.8"]
  ```

  Order = priority: the core queries resolvers top‑down, so the second entry is the fallback for the first. `*DNSIP[i]` is the bootstrap address for `*DNSDomain[i]`; an IP without a paired domain acts as a plain resolver.
- **Fallback chain.** The profile's resolvers go first, then the DNS servers from the connection config itself (their own `domains` / `skipFallback` splits are kept). If every profile resolver is unreachable, resolution falls through to the config's servers.
- **Client support for arrays:** SMProxy from Android 411 / iOS, macOS, tvOS 305 / Windows, Linux 193. Happ, INCY and older SMProxy builds read only the string form — send a string unless you know your users are updated.

### Version guard — `LastUpdated`

When a profile with the same `Name` arrives **automatically** (subscription headers, `UpdateUrl` refresh, a link), it replaces the stored one **only if its `LastUpdated` is greater**. If either side has no timestamp, the profile is replaced unconditionally. Bump the value whenever you change the profile. Manual imports from the app UI always apply.

⚠️ **Which categories work without your own databases.** The apps ship a trimmed RU set, and
a rule pointing at a missing category makes the core **refuse the whole config** — the tunnel
does not come up at all. Available out of the box:

- `geosite:` — `category-ru`, `category-gov-ru`, `category-ads`, `direct`, `private`, `proxy`, `tor`, `torrent`
- `geoip:` — `ru`, `private`, `tor`

Anything else (`geosite:youtube`, `geosite:google`, `geosite:category-ads-all`, `geoip:us`, …)
needs `Geositeurl` / `Geoipurl` — or the matching subscription headers. The app warns the user
when a profile asks for a category it cannot resolve, and offers to connect without routing.

Rules are applied in the order **block → direct → proxy**, and they are placed **ahead of** any rules that came with the server config.

### Handing a profile to the user

**By link** — the natural way, works from a browser, a message or a QR code:

| Link | Effect |
|---|---|
| `smproxy://routing/add/<base64\|url>` | Import the profile, don't switch to it |
| `smproxy://routing/onadd/<base64\|url>` | Import **and activate** |
| `smproxy://autorouting/add/<url>` · `…/onadd/<url>` | Same, plus keep it updated from that URL |
| `smproxy://routing/off` | Turn routing off |

The payload may also be passed as `?data=<base64>`. A URL may return the profile JSON, its base64, or another `smproxy://` link — all three are accepted.

**By subscription header** — the profile arrives with the subscription itself:

| Header | Purpose |
|---|---|
| `routing` | The profile: base64, raw JSON, or a URL to fetch it from. Refreshed together with the subscription. |
| `autorouting` | A URL to fetch the profile from **and keep updating** on its own schedule. |
| `routing-update-url` | Where to update the profile from — when you don't want to put `UpdateUrl` inside the profile itself. |
| `routing-update-interval` | Update interval in hours (12…168). Clamped to that range. |
| `routing-profile` | **Which profile this subscription should use**, by name. See below. |

The `routing` / `autorouting` header values may also be **deep-link commands** — the same forms as the links above, with **any scheme word** (`smproxy://`, `happ://`, `yourapp://` — inside headers the word does not matter):

| Header value | Effect |
|---|---|
| `*://routing/add/<base64\|url>` | Import the profile into the list, **don't** assign it |
| `*://routing/onadd/<base64\|url>` | Import **and assign** to this subscription |
| `*://autorouting/add/<url>` · `…/onadd/<url>` | Same, plus keep the profile updated from that URL |
| `*://routing/off` | **Detach the profile from this subscription** — the provider switches its routing off |

The payload may be `crypt1/<base64>`-encrypted, like any other header value.

The same commands are also accepted as a **bare line in the subscription body**, right among the server links (INCY-compatible):

```
vless://uuid@server1:443?security=tls#Server1
vmess://eyJhZGQiOiAic2VydmVyMi...
incy://routing/onadd/ewogICJOYW1lIjogIl...
```

A real HTTP header or an explicit `#routing:` body header takes precedence over a bare line.

A profile arriving from a subscription is **added to the list but not switched on** — the choice stays with the user. These keys work **with or without a Provider ID**.

### Global vs per-subscription

The user picks one active profile in Settings — that is the **global** choice. A subscription can override it: if it names a profile (in its own settings, or via the `routing-profile` header), connecting to that subscription's server uses **that** profile instead of the global one.

Both are switchable off: globally in Settings (or with `routing/off`), and per subscription with *"Do not apply"* — routing is then skipped for that subscription even if a global profile is selected.

### Which profile wins

When a subscription refreshes, several of the headers above can arrive at once. They are resolved in this order:

1. **`routing` / `autorouting`** — a profile sent inline wins over one fetched from `routing-update-url`. Send the profile itself when you want to be sure exactly which version the client gets.
2. **`routing-update-url` alone** — if no profile came inline, the client fetches one from this URL and imports it. The URL works on its own; it does not need `routing` alongside it.
3. **`routing-profile`** (a name) — decides which profile the subscription *uses*, and it outranks whatever arrived in this refresh. Naming `Corporate` while also sending a profile called `Default` means the subscription uses `Corporate`; `Default` is still imported into the list.

**A name that matches nothing changes nothing.** If `routing-profile: Corporate` arrives and no profile by that name exists on the device, the subscription keeps the routing settings it already had. The client will not fall back to some other profile, and it will not clear the setting — a typo in the header can't silently reroute your users' traffic.

**The global choice is never touched.** Everything above sets the profile *for that subscription*. The profile the user picked in Settings stays as it is, and keeps applying to every other subscription. To change what a subscription uses, use `routing-profile`; there is no header that repoints the user's global selection.

**Changes apply on the next connect.** Profiles are read when the tunnel config is built, so a profile that arrives while connected takes effect after a reconnect — refreshing the subscription mid-session does not reroute live traffic.

### Routing builder

You don't have to write the JSON by hand. The builder on this page assembles a profile from plain fields and gives you three things at once:

- the finished **JSON**, ready to serve from your own URL;
- a **`smproxy://routing/onadd/…` link** that imports and activates the profile in one tap;
- a **QR code** of that link, for handing it out in chats or printing.

Fill in what you need — direct/proxy/block lists, DNS, update URL and interval — and copy the result. Everything the builder produces is the same format described above, so a profile made here can be edited by hand later, or served from your panel as the `routing` header.

---

## 11. TLS fragmentation (DPI bypass)

Deep‑packet‑inspection (DPI) systems commonly block by reading the **SNI** (the destination domain) from the **TLS ClientHello** — the first packet of every TLS/Reality handshake. **Fragmentation** splits that ClientHello into many small TCP segments sent with tiny delays, so the DPI box can't reassemble the SNI and therefore can't cut the connection by domain. It runs entirely on the stock Xray core (a `freedom` outbound with `fragment` settings) — no extra server or infrastructure.

**The app wires it for you.** You do **not** add a `fragment` outbound to your config by hand: when fragmentation is enabled, the app inserts the `fragment` outbound and re‑routes every direct TLS/Reality egress through it automatically, on **any** config — and it leaves chained (multi‑hop) servers intact, fragmenting only the hop the DPI actually sees.

### Enabling it — the `s-fragment` header
| Value | Effect |
|---|---|
| *absent* or `off` | Off (an absent header leaves any previous value as‑is) |
| `on` | On, with the app's default parameters |
| `packets=tlshello;length=50-100;interval=10-20;maxsplit=100-200` | On, with these parameters |

Sent as an HTTP response header `s-fragment:` or as a body comment `#s-fragment: packets=tlshello;length=50-100;interval=10-20`.

Parameter names are **case-insensitive** (`maxsplit` and `maxSplit` are the same key), and the packets key is **plural** — `packets=`, not `packet=`. `packet=` belongs to `s-noise`, where it means the payload.

> **Requires an active provider id.** Like every provider‑driven field, `s-fragment` is honored only while your provider id is **active**. An inactive or unknown provider cannot drive fragmentation on users' devices.

### Parameters
| Param | Format | Default | Meaning |
|---|---|---|---|
| `packets` | `tlshello` or `N-M` | `tlshello` | Which packets to fragment. `tlshello` = only the TLS ClientHello (the packet that carries the SNI) — recommended, lowest overhead. `1-3` = the first 1–3 outgoing packets. |
| `length` | `min-max` (bytes) | `50-100` | Size of each fragment, chosen at random within the range. Smaller = harder to reassemble but more overhead. |
| `interval` | `min-max` (ms) | `10-20` | Delay between consecutive fragments, random within the range. Timing jitter defeats buffer‑and‑reassemble. |
| `maxsplit` | `min-max` | *(unset)* | Optional (newer cores only). Caps the number of fragments; omit to leave it unbounded. Older cores ignore it. |

The defaults suit most networks. Tune only for a specific DPI: heavier blocking → smaller `length` and/or larger `interval`; if throughput suffers → larger `length` and smaller `interval`.

### User override
A user can also enable fragmentation and edit these same parameters themselves, in the app under **Settings → Censorship bypass → TLS fragmentation**. That switch applies **only when you send no `s-fragment` at all** — whenever you do send it, your value wins, `off` included (see §4, «Bypass features: your setting wins over the user's»). The same order applies to `s-dns`, `s-noise` and `s-resolve`.

---

## 12. WireGuard

WireGuard servers work like any other server in the app — they appear in the same list next to VLESS/Trojan/Shadowsocks, and the user picks one the same way. No separate mode, no extra setup. It runs on the stock Xray core (a `wireguard` outbound), so nothing new is needed on your side beyond emitting the config.

There are two ways to deliver one.

### A. Inside a JSON subscription

Ship a normal Xray config whose outbound has `"protocol": "wireguard"`:

```json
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

The server address shown in the app is taken from `peers[0].endpoint`. WireGuard has no `vnext` or `servers` block — the endpoint string is the only place the host lives.

**AmneziaWG fields.** The same outbound accepts obfuscation parameters — add them next to the usual ones. They are **only for AmneziaWG**; for plain WireGuard leave them out entirely (any zero value is ignored and the connection behaves exactly as before):

```json
{
  "protocol": "wireguard",
  "settings": {
    "secretKey": "…", "address": ["10.66.66.17/32"], "mtu": 1420,
    "jc": 4, "jmin": 40, "jmax": 70,
    "s1": 15, "s2": 25, "s3": 0, "s4": 0,
    "h1": 1111111, "h2": 2222222, "h3": 3333333, "h4": 4444444,
    "peers": [{ "publicKey": "…", "endpoint": "1.2.3.4:51820", "allowedIPs": ["0.0.0.0/0"] }]
  }
}
```

| Field | Meaning |
|---|---|
| `jc` | How many junk packets to send before the handshake (4–12) |
| `jmin` / `jmax` | Junk packet size bounds, bytes (about 8–80) |
| `s1` / `s2` | Prefix size for the init and response packets (15–150) |
| `s3` / `s4` | Prefix size for the cookie and transport packets (AmneziaWG 1.5+; omit when the server does not set them) |
| `h1`–`h4` | Rewritten header types — without them the packets are recognised by signature. A single number or, for AmneziaWG 3.1 servers, a range `"a-b"` as a string (`"h1": "1000-2000"`); ranges are applied from Android 428, iOS/macOS/tvOS 2.0.10 (315) and desktop 203 — older builds accept numbers only |

⚠️ **`s1`–`s4` and `h1`–`h4` must be identical on the server and in the client config**, otherwise the connection silently fails. `jc`, `jmin` and `jmax` do not have to match — each side sends its own junk.

**Server version — 3.1 and older.** The app is built on the AmneziaWG 3.1 branch and stays
compatible with every earlier one, so there is nothing to upgrade on your side. Send only the
parameters your server actually uses; anything you leave out keeps its default and is ignored.

| Added in | Parameters |
|---|---|
| 0.2.11 and earlier | `jc`, `jmin`, `jmax`, `s1`, `s2`, `h1`–`h4` |
| 0.2.13 | `s3`, `s4` |
| 0.2.16 | `i1`–`i5` |
| 3.0 | `header_protection_key`, `content_padding_addition`, `rekey_after_time`, `rekey_timeout`, `reject_after_time`, `keepalive_timeout`, `max_handshake_attempts` |
| 3.1 | `random_trailers`, `disable_cookies`, ranges `a-b` for `h1`–`h4` and `PersistentKeepalive` |

A 3.1-only parameter sent to an older server is simply not understood by it, so keep the two
sides in step: configure the client with exactly what the server runs.

### B. As a `wireguard://` link

`wireguard://<base64 of a standard .conf>` — the base64 payload is the **ordinary WireGuard config file**, exactly the text you would hand to the official client. An optional `#Name` anchor sets the display name:

```
wireguard://W0ludGVyZmFjZV0K…#🇳🇱%20Netherlands
```

Decoded, that payload is just:

```ini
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

This form works everywhere the other share links do: pasted into the add form, inside an encrypted `crypt1` link, or as one line among others in a subscription body.

### What the app does with it

| Field in `.conf` | Becomes |
|---|---|
| `Interface.PrivateKey` | `settings.secretKey` |
| `Interface.Address` | `settings.address[]` |
| `Interface.MTU` | `settings.mtu` |
| `Peer.PublicKey` | `peers[0].publicKey` |
| `Peer.PresharedKey` | `peers[0].preSharedKey` |
| `Peer.Endpoint` | `peers[0].endpoint` — and the server host/port |
| `Peer.AllowedIPs` | `peers[0].allowedIPs[]` (defaults to `0.0.0.0/0, ::/0`) |
| `Interface.DNS` | **dropped** — the Xray WireGuard outbound has no DNS field; the app resolves DNS through its own settings (capture / DoH) |

Keys are passed to the core verbatim — the app never re-encodes them.

### C. AmneziaWG — WireGuard with obfuscation

**AmneziaWG** is the same WireGuard plus obfuscation: junk packets and rewritten header types that keep DPI from recognising a WireGuard handshake.

**Link schemes.** `wireguard://`, `amneziawg://`, `awg://` and `wg://` are all accepted and parsed the same way — the payload is base64 of a standard `.conf`, with an optional `#Name` fragment:

```
amneziawg://<base64url of the .conf>#Germany
```

**Obfuscation parameters** live in `[Interface]` of that `.conf`, next to the usual keys:

```ini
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
S4 = 0            ; transport packet prefix size — optional, same
H1 = 1111111      ; rewritten header types — otherwise they are recognised by signature (3.1 servers may use a range: H1 = 1000-2000)
H2 = 2222222
H3 = 3333333
H4 = 4444444

[Peer]
PublicKey = …
Endpoint = 194.61.120.25:57932
AllowedIPs = 0.0.0.0/0,::/0
```

Leave them out and you get plain WireGuard — the app and the core behave exactly as before.
The same applies field by field: send only what your server runs. Any AmneziaWG version works,
3.1 and older — see the version table in section A.

**Several locations in one file.** A subscription URL may return a JSON container instead of links:

```json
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

---

### Notes for operators

- **IPv6 endpoints** are supported; write them the standard way, `[2606:4700:d0::a29f:c001]:2408`.
- **`keepAlive`** (seconds) maps to WireGuard's persistent keepalive. Set it when clients sit behind NAT — without it a translation can expire and the tunnel goes quiet in one direction.
- **MTU** in the config controls what the *client* sends. What the *server* sends is governed by the MTU of the `wg0` interface on your node — set both, or a path that can't carry full-size packets will pass the handshake and then stall.
- **Routing on the node matters.** `ip route get <client-ip>` must resolve via `wg0`. If it points at your default gateway, the handshake still succeeds (the daemon answers it directly) but no data ever reaches the client — a failure that looks like blocking but isn't.

---

*Draft content — refine wording per brand voice before publishing. Header list reflects what the app actually honors today; confirm exact formats before finalizing the public reference.*

---

---

## Link formats

Everything the client accepts, in one place. All schemes are case-insensitive.

### Server links

| Scheme | Payload |
|---|---|
| `vless://` `vmess://` `trojan://` `ss://` `socks://` | standard share links, as issued by any panel |
| `wireguard://` · `amneziawg://` · `awg://` · `wg://` | base64 of a **plain WireGuard `.conf`** — the same text the official client takes — or base64 of xray-style JSON settings |
| `hysteria2://` · `hy2://` | accepted and stored, but **not yet supported by xray-core** — such a server will not connect |

A `#fragment` sets the display name (percent-encoded). It may also carry a server
description — see *Server description* above.

**Base64 is read leniently**: standard and URL-safe alphabets, with or without padding.

### What "View config" shows

The client applies one simple rule: **if the link carries base64, it shows the decoded
content; otherwise it shows the link as it is.** So `wireguard://<base64>` displays the
readable `.conf`, while `vless://uuid@host:443?...` stays a link — there is nothing to
decode. JSON payloads are pretty-printed.

### Subscriptions

A subscription URL may return:

- **plain text** — one link per line;
- **base64** of that same list;
- **JSON** — a full xray config, or a container with several WireGuard/AmneziaWG servers:

```json
{"type":"amneziawg","version":1,"servers":[
  {"name":"Germany","config":"<base64 of .conf>"}]}
```

`type` is accepted as `amneziawg`, `awg`, `wireguard` or `wg`. A broken entry is skipped
rather than failing the whole subscription.

### DNS: why it matters

DNS is the single most common reason a working config still fails to connect.

The client resolves the **server address** before the tunnel exists — so that lookup goes
through the user's normal network. In a censored network the ISP's resolver may return a
forged answer for your domain, and the tunnel never comes up at all.

**What the client does on its own**, without any settings from you:

1. the network's **system resolvers** (the ones the OS itself uses);
2. plain DNS fallbacks — **`77.88.8.8` (Yandex)** first, which is often the only reachable
   one inside Russia when foreign resolvers are blocked, then `8.8.8.8`;
3. DoH fallbacks **paired with a bootstrap IP** — `https://dnsforge.de/dns-query`
   (`49.12.67.122`), `https://doh.42l.fr/dns-query` (`178.105.16.6`) and a few more —
   because a DoH endpoint named by domain would itself need resolving. These are only
   tried when the user has switched on *Fallback DoH resolvers* (off by default).

They are tried in order, and they are appended **after** anything you send, so your own
DNS settings always win while these keep the client alive when yours are unreachable.

**What you can set** (see *Bypass & DNS headers* above):

| Header | Effect |
|---|---|
| `s-dns` | DNS inside the tunnel — hides which sites the user opens from the ISP |
| `s-resolve` | resolve the **server's own address** over DoH before connecting — use it when you know the local DNS is tampered with |

> [!TIP]
> If users report "connected, but nothing loads", ask for the app log first: it now says
> which resolver actually answered, and whether the server address was resolved over DoH.

### Encrypted header values

**Any** subscription header may carry its value **encrypted**, using the same `crypt1/`
prefix as the deep links — not just the routing ones:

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

The client strips the prefix, decrypts the payload and then treats the result exactly as
if it had arrived in the clear. **Without the prefix nothing changes** — existing
subscriptions keep working untouched.

This applies to every header in this document, including the branding, migration and
bypass ones. Encrypting is always optional and per-header: mix encrypted and plain values
in the same response freely.

**The encryption is exactly the one used by `smproxy://crypt1/…` links** — AES-256-GCM,
`nonce || ciphertext || tag`, base64-encoded, under the same shared key. A panel that
already issues those links needs no new code: encrypt the value, prefix it with `crypt1/`,
and put it in the header.

To get an encrypted value without writing any code, use the same generator that produces
the links — [`provider.smproxy.io/provider/crypto-link`](https://provider.smproxy.io/provider/crypto-link)
(see *Provider API* above). It returns `smproxy://crypt1/<encrypted>`; take everything
after `smproxy://` — that is `crypt1/<base64>`, exactly what the header expects.

```
POST https://provider.smproxy.io/provider/crypto-link
{ "url": "https://example.com/routing.json" }

→ { "link": "smproxy://crypt1/AbCd…" }

routing-update-url: crypt1/AbCd…
```

Both separators are accepted — `crypt1/<base64>` and `crypt1:<base64>` — but **use the
slash**: it matches the deep links, so there is one format to remember.

### Encrypted routing links

The same `crypt1/` works **inside the routing deep links**, not just in headers:

```
smproxy://routing/add/crypt1/<base64>
smproxy://routing/onadd/crypt1/<base64>
smproxy://autorouting/add/crypt1/<base64>
smproxy://autorouting/onadd/crypt1/<base64>
```

Encrypt whatever you would have put there in the clear — the profile JSON, its base64, or
the URL to fetch it from — and prefix the result with `crypt1/`. The client decrypts it
first and then treats the result exactly as before, so `add` / `onadd` / `autorouting`
keep their usual meaning.

This hides the profile URL from anyone who sees the link — in a chat, a QR code, or a
support ticket — while the link itself still works for the user who taps it.

> [!IMPORTANT]
> This is **obfuscation, not secrecy.** The key ships inside every client, so anyone who
> takes the app apart can read these values. It keeps the profile URL out of plain sight —
> away from a casual glance at traffic, or from being pasted into a chat — and nothing
> more. Do not put anything genuinely sensitive behind it.

### Deep links

Two schemes are accepted: **`smproxy://`** (current) and **`smartvpn://`** (pre-rename,
kept working for links already handed out).

| Link | Effect |
|---|---|
| `smproxy://add?url=<encoded URL>` | add a subscription |
| `smproxy://add/<https://…>` · `add/<base64 URL>` | same, path form |
| `smproxy://crypt1/<base64>` | add from an encrypted payload |
| `smproxy://routing/add/<base64\|url>` | import a routing profile, don't switch to it |
| `smproxy://routing/onadd/<base64\|url>` | import **and activate** |
| `smproxy://autorouting/add\|onadd/<url>` | same, plus keep it updated from that URL |
| `smproxy://routing/off` | turn routing off |

The payload may also be passed as `?data=<base64>`. For routing links the target may hold
the profile JSON, its base64, or another `smproxy://` link — all three resolve.

### Live subscription updates

A provider can change a subscription's bypass settings and routing **without waiting for
the next subscription re-fetch**: changes made in the provider account reach online
devices within minutes and are applied without reconnecting — new values take effect on
the next connect. The same rules apply as for the HTTP headers above (in particular, they
are honored only while the provider is **active**). The delivery mechanism is internal to
the app — nothing needs to be implemented on the subscription endpoint.

### Hiding the subscription URL — `hide-settings`

`hide-settings: 1` stops the subscription URL and its raw content from leaving the device. It puts the subscription into exactly the same state as an encrypted (`crypt1`) or hardware-bound (`addhw`) one — internally the app treats "locked" and "hidden by the provider" as one condition.

**What it blocks**

| Blocked | Detail |
|---|---|
| The URL field in the subscription editor | The field is not rendered at all — the user cannot read, copy or change the address |
| "Copy link" in the subscription menu | Removed |
| "View config" | Removed, and the config-export routine itself refuses to return anything even if called from elsewhere in the app |
| Editing the URL through an update | An edit that would change the address is ignored; the name and routing profile stay editable |

**What keeps working**

Connecting, ping, traffic statistics, subscription refresh, server list, choosing servers, routing profiles, expiry UI — the user simply cannot see or export the address.

**Values and behaviour**

| Value | Effect |
|---|---|
| `1` | Hide. Also clears any pending "unlock" request from the user. |
| `0` | Un-hide — **and also lifts a `crypt1` lock** on that subscription, if the provider set one. This is deliberate: the provider owns the link, so an explicit `0` from an active provider opens the subscription completely. |
| *(absent)* | Changes nothing — the current state is kept. The flag is **sticky**: set it once and it holds across refreshes until you send an explicit `0`. |

Anything other than `1` or `0` is ignored and logged as "value not recognised" — `on`/`off`/`true`/`false` are **not** accepted here.

Accepted as an HTTP response header, as `#hide-settings: 1` in the body, and from the provider account. **Honored only while the provider id is active** — an inactive or unknown provider cannot hide (or reveal) anything.

### Two channels, one rule: who set a value can clear it

The same keys can arrive two ways — in the **subscription response** (HTTP header or `#key:` line) and from the **provider account** (applied to online devices within minutes). They follow one rule:

| Situation | Result |
|---|---|
| The key is in the subscription response | Its value wins and the field is marked "set by the subscription" |
| The key is in the provider account | Its value wins over the subscription's and the field is marked "set by the account" |
| The key is **missing** from the account update, and the field was set **by the account** | The field is **cleared** — you removed it in the panel, so it disappears in the app |
| The key is **missing** from the account update, and the field was set **by the subscription** | The field is **kept** — the account never clears what the subscription set |
| The key is **missing** from the subscription response (or sent as `0`), and the field was set **by the subscription** | The field is **cleared** — applies to `announce`, `announce-url` and the `banner-*` keys (from Android 424 / Apple 314 / desktop 200; older builds keep the old value until a new one arrives) |

In short: **whoever wrote last, wins**, and a value can only be removed by the side that put it there. That is how you take an announcement or a banner down — clear it in the panel and it disappears on the next update; the subscription response keeps whatever it sends.

Fields with no "empty" state — the subscription name, brand links, `hide-settings` — are never auto-cleared; send a new value to change them.

⚠️ This applies to **all** keys, including bypass (`s-fragment`, `s-noise`, `s-resolve`, `s-dns`) and routing: if you set `s-fragment` from the panel and later remove it there, fragmentation switches off on the next update.

### What needs an active Provider ID — the full list

One place to check instead of hunting for the 🔒 marks. "Active" means the Provider ID sent with the subscription belongs to a provider account that is currently active. Without it, the keys in the first table are simply ignored — the subscription itself keeps working.

**Requires an active Provider ID**

| Area | Keys |
|---|---|
| Bypass | `s-fragment`, `s-noise` / `s-noises`, `s-resolve`, `s-dns` (and their INCY/Happ equivalents: `fragmentation-*`, `noises-*`, `server-address-resolve-*`) |
| Migration & fallbacks | `new-url`, `new-domain`, `fallback-url`, `fallback-domains` |
| Provider branding | `s-siteurl`, `s-sitename`, `s-tgbot` / `x-tgbot`, `sort-order`, `serverDescription` |
| Banner & contacts | `banner-text`, `banner-button-text`, `banner-button-url`, `banner-bg-color`, `banner-button-color`, `announce-url`, `support-email` |
| Expiry UI | `sub-expire`, `s-showexpire`, `sub-expire-button-text`, `sub-expire-button-link-site`, `sub-expire-button-link-tg`, `notification-subs-expire` |
| Access | `hide-settings` |

**Works with or without a Provider ID**

| Key | Note |
|---|---|
| `profile-title` / `s-title` | Subscription name |
| `profile-update-interval` | Auto-refresh interval (overrides the app-side setting) |
| `profile-web-page-url` | Provider web page |
| `announce` | The announcement text itself — but `announce-url` (making it clickable) needs an active provider |
| `support-url` | Support link |
| `subscription-userinfo` | Quota and expiry date |
| `subid` | Stable subscription id |
| `routing`, `autorouting`, `routing-update-url`, `routing-update-interval`, `routing-profile` | Routing profiles, including the deep-link command forms — a profile only carries rules, so it needs no active provider |
| `geoipurl` / `geositeurl` | Geo database addresses — subscription response only (not applied from the provider account) |

The same gating applies however the value arrives — HTTP header, `#key:` line in the body, or the provider account.

### Docs for AI assistants (MCP) and mirrors

This guide is published in machine-readable form, from **two hosts at once** — point your
assistant at either, or both:

| Source | How to connect |
|---|---|
| GitHub — [`SMProxy/docs`](https://github.com/SMProxy/docs) | MCP server: `https://gitmcp.io/SMProxy/docs` · plain text: [`llms.txt`](https://raw.githubusercontent.com/SMProxy/docs/main/llms.txt), [`llms-full.txt`](https://raw.githubusercontent.com/SMProxy/docs/main/llms-full.txt) |
| GitLab mirror — [`smproxy/docs`](https://gitlab.com/smproxy/docs) | plain text: [`llms.txt`](https://gitlab.com/smproxy/docs/-/raw/main/llms.txt), [`llms-full.txt`](https://gitlab.com/smproxy/docs/-/raw/main/llms-full.txt) |

The mirrors carry the same content; the GitLab copy exists for networks where GitHub is
unavailable. App binaries are mirrored the same way: [`github.com/SMProxy/smproxy-binary`](https://github.com/SMProxy/smproxy-binary)
and [`gitlab.com/smproxy/smproxy-binary`](https://gitlab.com/smproxy/smproxy-binary).
