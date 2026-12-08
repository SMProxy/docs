---
description: "SMProxy link generators for providers: create subscription links, encrypt URLs and configure device binding."
---

# Link generators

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
