# Connection settings

### Run mode — VPN or proxy only
*Android, Windows, Linux.*

| Mode | Behaviour |
|---|---|
| **VPN** (default) | A system tunnel captures **all** device traffic. |
| **Proxy only** | **No tunnel is created.** The app only runs local SOCKS/HTTP proxies; only apps explicitly pointed at those ports go through the connection. |

Proxy-only mode is useful when another VPN or an MDM profile already owns the system VPN slot, or when only one application should be routed.

Proxy-only mode requires SOCKS or HTTP (below) to be enabled — otherwise there would be nothing to connect to, and the app refuses to start with an explanatory message rather than showing a misleading "connected" state.

> **Not available on iOS, tvOS and macOS.** On Apple platforms the Xray core runs inside a Network Extension, which the system only keeps alive together with a VPN tunnel — remove the tunnel and there is no process left to hold a local port. iOS additionally gives apps no way to set a system proxy. Local SOCKS/HTTP proxies **do** work on Apple platforms, but only while the tunnel is up ([Local proxy](local-proxy.md)).

### MTU
*All platforms.* Default **1280**, range **1280–1500**.

Leave at the default unless you have a reason to change it. Higher values are not automatically better: at 1500 large downloads can stall completely on some networks, because oversized packets are silently dropped rather than fragmented.

### Preferred IP type
*All platforms.* `auto` (default), `ipv4`, `ipv6`.

On `auto` the app routes IPv6 into the tunnel only when the device genuinely has IPv6 connectivity upstream. This matters: advertising IPv6 with no real upstream makes apps prefer AAAA records and then fail on anything routed directly.

### Kill switch
*All platforms.* Default **off**.

When enabled, disconnecting is blocked while the tunnel is active, so traffic cannot silently fall back to the open network.

### Silent reconnect
*Android, iOS, tvOS, macOS.* Default **on**.

Automatically restores the connection after an unexpected drop, without notifications. Reconnects are still written to the connection log, so they remain auditable. Turn it off if you prefer a dropped tunnel to stay dropped.

An explicit **Connect** always takes over the VPN slot, even from another VPN app. A *silent* reconnect deliberately does not: if another VPN took the slot, SMProxy stands down instead of fighting it.

### Auto-connect
*All platforms.* Default **off**. Connects to the last used server when the app starts.

### Launch at boot / login
*Android (boot), macOS, Windows, Linux (login).* Default **off**.

> On **Windows** this requires the signed build — see [System requirements](system-requirements.md).
> Not available on iOS and tvOS: the system does not permit apps to launch themselves.

---

### WireGuard / AmneziaWG: "server is not answering the handshake"

When a WireGuard or AmneziaWG tunnel is up but the server stays silent, the main screen shows a banner: *"The server is not answering the handshake — still retrying."* It appears about 20–30 seconds after connecting, keeps retrying in the background, and disappears on its own as soon as real traffic starts flowing (or when you disconnect / switch servers). The check is passive — the app only reads its own traffic counters and never sends probe requests.

If the banner never goes away, the tunnel will not work: the keys, Endpoint, and AmneziaWG obfuscation parameters must match the server exactly — contact your provider. All platforms.
