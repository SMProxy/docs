# Connection


## Checking a new connection

**Android 3.0.4 (645)+ · Windows/Linux 2.0.56 (408)+ · Apple 3.0.61 (495)+**

The mandatory startup connectivity check introduced in builds Android 644, Windows/Linux 407 and Apple 494 has been removed because it could stop connections incorrectly. A new connection no longer waits for those HTTPS checks or stops after their 25-second deadline. Errors reported by the VPN core are still shown.

Opening the app preserves an active VPN and its timer. Use the separate “Check” action to test data transfer through an active connection. The “Connected” status indicates that the VPN has started; it does not guarantee that every destination is reachable.

## Run mode — VPN or proxy only

**Android, Windows, Linux**

| Mode | Behaviour |
|---|---|
| **VPN** (default) | A system tunnel captures **all** device traffic. |
| **Proxy only** | **No tunnel is created.** The app only runs local SOCKS/HTTP proxies; only apps explicitly pointed at those ports go through the connection. |

Proxy-only mode is useful when another VPN or an MDM profile already owns the system VPN slot, or when only one application should be routed. It requires SOCKS or HTTP (below) to be enabled — otherwise the app refuses to start with an explanatory message rather than showing a misleading “connected” state.

**Not available on iOS, tvOS and macOS.** On Apple platforms the Xray core runs inside a Network Extension, which the system keeps alive only together with a VPN tunnel — remove the tunnel and no process is left to hold a local port. iOS also gives apps no way to set a system proxy. Local SOCKS/HTTP proxies **do** work on Apple platforms, but only while the tunnel is up ([Local proxy](local-proxy.md)).

## Other connection settings

### MTU

1280 · 1280–1500

**All platforms**

Leave at the default unless you have a reason to change it. Higher isn't automatically better: at 1500, large downloads can stall completely on some networks, because oversized packets are silently dropped rather than fragmented.

### Preferred IP type

auto

**All platforms**

auto / ipv4 / ipv6. On auto the app routes IPv6 into the tunnel only when the device genuinely has IPv6 upstream — advertising IPv6 with no real upstream makes apps prefer AAAA records and then fail on anything routed directly.

### Kill switch

off

**All platforms**

When enabled, disconnecting is blocked while the tunnel is active, so traffic can't silently fall back to the open network.

### Silent reconnect

on

**Android, iOS, tvOS, macOS**

Restores the connection after an unexpected drop, without notifications (still written to the connection log). An explicit Connect always takes over the VPN slot even from another VPN app; a silent reconnect deliberately does not — if another VPN took the slot, SMProxy stands down.

### Auto-connect

**Startup screen — Android633+ and iOS/iPadOS3.0.54(486)+:** launching the app opens **Connection** when Auto-connect is enabled or SMProxy VPN is already connected. Otherwise it opens Subscriptions. Restoring the initial VPN status may complete asynchronously; a tab selected manually in the meantime is preserved. Later connection-state updates do not change the selected tab. Android TV and tvOS already use the connection screen as their main screen. Windows, Linux and macOS startup navigation is unchanged.


off

**All platforms**

Connects to the last used server when the app starts. Separate switches connect automatically on Wi-Fi or mobile data — see [Quick toggle](quick-toggle.md).

### Launch at boot / login

off

**Android · macOS · Windows · Linux**

On Android and Android TV, **Launch when the device starts** is off by default. It opens SMProxy after a restart; VPN connects only when Auto-connect (or a separate network auto-connect rule) is enabled. When enabling startup, grant the system permission to display over other apps. If permission is refused, the switch stays off. Some device firmware also requires allowing autostart in its own app settings. Settings backups preserve this preference, but system permissions must be granted separately on the restored device.

On macOS use **System → Launch at login**; Auto-connect is separate. iOS/iPadOS and tvOS do not support opening the app automatically after boot; use the existing tunnel auto-restore / VPN On Demand option for the connection.

On Windows this requires the signed build ([System requirements](system-requirements.md)). Not available on iOS and tvOS — the system doesn't permit apps to launch themselves.

## “The server is not answering the handshake”

**WireGuard / AmneziaWG · Android 400, iOS / macOS / tvOS 295, desktop 182 and later**

When a WireGuard or AmneziaWG tunnel is up but the server stays silent, the main screen shows a banner: *“The server is not answering the handshake — still retrying. If it never connects, contact your provider: keys, Endpoint and AmneziaWG parameters must match the server.”*

- Appears about 20–30 seconds after connecting; the app keeps retrying in the background.

- Disappears on its own as soon as real traffic starts flowing, on disconnect, or when you switch servers.

- The check is passive: the app reads its own traffic counters and never sends probe requests.

- If the banner never goes away, check server availability and ask your provider to verify the configuration, including wrong keys, Endpoint, or AmneziaWG obfuscation parameters (`S1`/`S2`, `H1`–`H4`, `Jc`…). Ask your provider for a corrected config.

## Geo database preparation before connection

On iOS, iPadOS, macOS, tvOS, Android, Windows and Linux, connecting includes a “Preparing geo databases…” phase. A missing TUN during preparation does not mean disconnection: the button remains in the connecting state until preparation and core startup finish.

Verified provider databases are cached separately for each URL for 24 hours after a successful HTTP 200 or 304. Reconnecting uses fresh cache without an HTTP request; prepared category checks are reused until the source files or selected rules change on Apple and Android. Windows/Linux use full databases. Changing the URL, a corrupt file or cache expiry triggers another download/check. Refreshing a subscription or manually refreshing databases requests the current version immediately, regardless of cache age.

If a provider database cannot be downloaded or lacks required categories, the app checks its bundled databases. It connects with those when all categories are available. Otherwise it offers cancellation or connection without geo-based rules; geo rules are never removed without the user's consent.


### Disconnect VPN when swiping away the app

**Android634+:** this switch shows a visible saved/error confirmation after writing the setting. The displayed value is read from persisted storage, as used by the VPN service. Pressing Android Back closes settings without requiring Done to apply the switch. A failed write is not shown as an enabled, saved option. Other switches and Back navigation are unchanged.


## Auto-connect progress

During startup auto-connect, the indicator shows progress while connection preparation is pending. Cancel stops the pending request. Opening the app while VPN is already active preserves the tunnel and its connection timer.
