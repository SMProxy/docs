# Subscription response headers (reference)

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
| `s-dns` | `on` \| `off` \| `<doh-url>` | built-in resolver (doh.ffmuc.net) |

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
| `geoipurl` / `geositeurl` | GeoIP / GeoSite database download (see [GeoIP / GeoSite](geoip-geosite.md)) |
| `sort-order` | Order of servers in the list: `ping` (fastest first, by measured latency — unmeasured go last), `name` (alphabetical) or `none` (as sent, the default). Unknown values are treated as `none`. **Honored only while the provider id is active.** |
| `hide-settings` | Hides the subscription URL and its config from the user — full details in the section below. `1` hides, `0` un-hides; an **absent header changes nothing**. **Honored only while the provider id is active.** |
| `new-url` | **Subscription migration — full replace.** Send it when you move users to a new subscription address: every subscription of yours (matched by `providerid`) is re-pointed to this exact URL. Hidden/encrypted subscriptions stay hidden. **Honored only while the provider id is active.** |
| `new-domain` | **Subscription migration — host only.** Same as `new-url`, but only the host (and optional `:port`) is swapped, while each user keeps their own path and token: `panel.old.com/sub/abc123` → `panel.new.com/sub/abc123`. Use this one when your users have per-user URLs. Can also be driven from the provider portal without touching your panel — see [Moving users to another domain](moving-users-to-another-domain.md). **Honored only while the provider id is active.** |
| `fallback-domains` | **Backup hosts**, comma‑separated. If the subscription host stops answering, the app tries these in order, keeping each user's own path and token. Unlike `new-domain` this changes nothing permanently — it is a way out when your main address is blocked, not a migration. Set it from the provider portal ([Moving users to another domain](moving-users-to-another-domain.md)) or send it yourself. **Honored only while the provider id is active.** |

### Identity
| Header | Purpose |
|---|---|
| `providerid` / `s-providerid` | Provider ID ([Provider ID](provider-id.md)) |
| `subid` | Stable subscription ID — lets you change the subscription URL without your users ending up with duplicates ([Subscription ID — `subid`](subscription-id-subid.md)) |

### Censorship bypass
| Header | Purpose |
|---|---|
| `s-fragment` | TLS ClientHello fragmentation to defeat SNI‑based DPI (full reference in [TLS fragmentation (DPI bypass)](tls-fragmentation-dpi-bypass.md)). **Honored only while the provider id is active.** |
| `s-dns` | DNS‑over‑HTTPS **inside the tunnel**: `on`/`1` — built‑in default resolver (doh.ffmuc.net); a URL — that resolver; `off`/`0` — disable. Details below. **Honored only while the provider id is active.** |
| `s-noise` | **Noise packets before the handshake** — junk traffic sent ahead of the connection so DPI can't recognise its start. Works alongside `s-fragment` (they use the same egress). `on`/`1` uses defaults (`rand`, packet `50-100`, delay `10-20`); `off`/`0` disables. Full form: `type=rand;packet=50-100;delay=10-20`, or positional `rand,50-100,10-20`. `type` is `rand` \| `str` \| `hex`. **Honored only while the provider id is active.** | Both spellings are accepted: `s-noise` and `s-noises`.
| `s-resolve` | **Pre‑resolve the server address over DoH** before the tunnel comes up — for networks where the local DNS forges the answer for your node's domain. `on`/`1`, `off`/`0`, or a resolver URL with an optional bootstrap IP. Details below. **Honored only while the provider id is active.** |

**`s-dns` in detail.** Resolved DNS is encrypted and sent through the tunnel, not the physical network. A `;ip=…` suffix (the `s-resolve` syntax) is ignored here — a bootstrap address is unnecessary inside the tunnel. If you want to skip name resolution entirely, put the IP straight into the URL: `https://9.9.9.10/dns-query`.

**`s-resolve` in detail.**

- Without it the client would get a wrong IP from a tampered local resolver and never connect.
- Add a bootstrap IP for the resolver itself with `;ip=…`: `https://doh.ffmuc.net/dns-query;ip=5.1.66.255` — needed where even the resolver's own domain is poisoned.
- **Several resolvers**, comma‑separated, each with its own bootstrap IP: `https://a.example/dns-query;ip=1.2.3.4, https://b.example/dns-query;ip=5.6.7.8`. They are tried in order until one answers — addresses *you* know work, instead of the client's built‑in fallback list (that one is a user‑side toggle and cannot be switched on by a header).
- The client keeps the original domain as SNI, so TLS/Reality still validate.
- If the resolver does not answer quickly, the normal lookup is used — this can only help, never block the connection.

---

### Compatibility aliases (Happ / INCY)

Headers other clients use are read as their SMProxy counterparts when the SMProxy header is absent — a panel written for Happ or INCY works without changes. Aliases are accepted both in HTTP headers and in the `#key: value` body form.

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
