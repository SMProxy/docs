# Link generators

Ready-made tools on the website: no registration, everything is computed in the browser.

| Tool | What it does |
|---|---|
| [WireGuard / AmneziaWG link](https://smproxy.io/wireguard-link.html) | A `.conf` file → a `wireguard://` link ready to serve in a subscription |
| [Routing builder](https://smproxy.io/routing-link.html) | Builds a routing profile from plain fields: JSON, an `smproxy://routing/onadd/…` link and a QR code — no hand-written JSON |
| [Encrypted link](https://smproxy.io/link-crypto.html) | Hides the real subscription address inside an `smproxy://crypt1/…` link |
| [Device-bound link](https://smproxy.io/link-hwid.html) | Binds a subscription to one device — it opens only there |

The same operations are available as an API, see [Provider portal](provider-portal.md).
More about profiles in [Routing profiles](routing-profiles.md).
