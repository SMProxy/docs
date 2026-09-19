# Link generators

Ready-made tools on the website — nothing to write yourself. No registration, no sign-in
required.

| Tool | What it does |
|---|---|
| [WireGuard converter](https://smproxy.io/wireguard-link.html) | Turns a WireGuard or AmneziaWG `.conf` file into a `wireguard://` link ready to serve in a subscription |
| [Encrypted link](https://smproxy.io/link-crypto.html) | Hides the real subscription address inside an `smproxy://crypt1/…` link |
| [Device-bound link](https://smproxy.io/link-hwid.html) | Binds a subscription to one device — it opens only there (anti-sharing) |

The same operations are available as an API — see [Subscription metadata](subscription-metadata.md)
and the link-generation section of the [provider portal](provider-portal.md).

## Routing profiles

A profile is easiest to build in the in-app editor: **Settings → Routing profiles**. The
finished profile exports to a file and is served through the `routing-update-url` header —
see [Routing profiles](routing-profiles.md).
