---
description: "Which SMProxy features require an active Provider ID: restrictions, available capabilities and provider integration requirements."
---

# What needs an active Provider ID

One place to check instead of hunting for the 🔒 marks. **Active** means the Provider ID sent with the subscription belongs to a provider account that is currently active. Without it the keys in the first table are simply ignored — the subscription itself keeps working.

<!-- provider-gating:start -->
## 🔒Requires an active Provider ID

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

## ✓Works with or without a Provider ID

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
<!-- provider-gating:end -->

See [Fallback-Url: backup address order and example](subscription-metadata.md#fallback-url).

## In-app support

In-app tickets require an active Provider ID and support enabled in the provider dashboard. This is separate from the ordinary `support-url` link, which still does not require an active ID. [User guide](../settings/subscriptions.en.md#in-app-provider-support).


[Subscription appearance: s-fonts, s-layout and s-actions](subscription-appearance.md). Action styles are not global s-settings.

`s-appearance` requires an active Provider ID and affects only its own subscription card and connection button.

## Own proxy configurations

NaiveProxy, Mieru, Sudoku, Snell 6, TrustTunnel, ShadowQUIC, HTTP/HTTPS proxy links and QR-image file import do not require an active Provider ID. Provider-only appearance, support and subscription restrictions keep their existing gates.

`s-hide-protocol` requires an active Provider ID. See [server descriptions](server-description.md).
