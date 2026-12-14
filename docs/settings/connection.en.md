---
description: "VPN connection settings in SMProxy: automatic connections, recovery, network switching and tunnel behavior."
---

# Connection


## Starting from saved configurations

From Android 3.0.17 (666), Apple Full 3.0.84 (519), Lite 1.0.12 (21) and Windows/Linux 2.0.87 (439), connections use the saved server without waiting for a subscription refresh. VPN can start first when the panel is unavailable outside the tunnel. Background refresh runs independently. Opening the app preserves an active or starting VPN session. Android keeps a tile connection request when opening the app to start VPN or request permission. If no server has been saved, import a configuration first.

## Checking a new connection

**Android 3.0.6 (652) · Windows/Linux 2.0.71 (423) · Apple 3.0.68 (503); SMProxy Lite 1.0 (5)**

After the core starts, the app shows **Checking connection** with an attempt counter. **Connected** appears after a successful HTTPS response through the selected VPN server or balancer. This applies to every protocol; a running process alone does not confirm data transfer.

During the first 20 seconds, failed attempts keep the checking state. If connectivity remains unverified, the app shows **Server unavailable**. The tunnel stays running and checks continue; a successful reply restores Connected without reconnecting. The previous mandatory check that stopped VPN after 25 seconds is not restored. Errors from the core are still shown.

## WireGuard and AmneziaWG keepalive

When a peer has no `PersistentKeepalive` (`keepAlive` in JSON), SMProxy uses **25 seconds** at tunnel startup. This maintains the NAT mapping during idle periods. An explicit provider value is preserved: `0` disables persistent keepalive, and supported AmneziaWG ranges remain unchanged. The value is added only to the runtime configuration; the saved subscription is not rewritten. Active connections are not restarted: the change takes effect the next time the tunnel starts.

Applies to Android654, Windows/Linux425, Apple505 and SMProxy Lite7. Keepalive helps preserve a NAT mapping; it does not guarantee server availability or correct invalid keys or obfuscation parameters.

## Manual check results

DNS validates a DNS answer over DoH inside the active tunnel, rather than testing a website. DNS, internet access and external IP results appear as each stage finishes. Every IP lookup has a 5-second deadline; after a timeout the next endpoint is actually tried. Closing the check cancels its requests. If the dedicated internet test endpoint is unavailable but the external IP is obtained through the same tunnel, internet access is confirmed.

Android653, Apple504 / SMProxy Lite6 and Windows/Linux424 fix request cancellation and sequential manual-check attempts. The check preserves VPN and its timer; connected-session requests never fall back to a direct connection.

## Which connection is being checked

**Android 656, Windows/Linux 427, Apple 507 and SMProxy Lite 9:** the check shows the subscription name and server name above its results. A separately imported server shows only the server name. Long names wrap without being cut off. The label identifies the running connection, rather than a different server selected for the next start. When VPN is disconnected, it explicitly says that the current network is being checked.

## Two-minute latency chart

The connection-check window shows measurements from the last **120 seconds**, with up to 120 vertical bars. Green means a reply within **800 ms**, yellow means above 800 ms, and red means no response. The latest result and the number of lost responses appear beside the chart.

This measures an HTTPS response through the current VPN chain or balancer, not ICMP ping. Requests use the running core’s diagnostic path and never fall back to a direct connection on failure. Probes run sequentially about once per second; each request is bounded to approximately 7 seconds. A slow request does not start parallel probes, and gaps without measurements are not counted as lost responses.

Measurements run while the check window is open and the app is active. Closing the window, backgrounding or minimizing the app stops probes and cancels the current request. A new VPN session clears the history; Retry for the full check preserves it. The chart never disconnects or restarts VPN, changes routes or DNS, or resets the connection timer.

Available from Android 3.0.9 (655), Windows/Linux 2.0.74 (426), Apple 3.0.71 (506) and SMProxy Lite 1.0 (8).

## Connected server availability

Only the current connection is checked, including its proxy chain or automatic balancer. HTTPS requests use the running core’s pinned diagnostic path and never fall back to the physical network on failure. In Apple 3.0.79 (514) and Lite 1.0.7 (16), after a bounded startup check, repeated measurements run only while the app is open. A short check lease expires after backgrounding; checks resume on return. Android and Windows/Linux keep checking in the VPN process. Results from an earlier session are discarded.

A successful check shows **Server online · N ms**. This measures an HTTPS response through the server, not ICMP ping, and does not guarantee that every destination is reachable. A failure can also mean the test destination or network is unavailable. Delays between attempts are 1 second during initial checking, 5 seconds when unavailable and 30 seconds after success; each request is bounded to approximately 7 seconds.

Checks never disconnect or restart VPN, change routes or DNS, or reset the connection timer. Manual connection checks and latency checks for other servers remain separate actions.


## Connection diagnostics

Use **Connection check → Copy diagnostics** at any time: while a check is running, after it finishes, or when VPN is not working. An error panel is not required. **Copy error** in a failure panel also includes diagnostics. Available in Apple Full 3.0.82 (517), Lite 1.0.10 (19), Android 3.0.15 (664) and Windows/Linux 2.0.85 (437).

The report includes the app and OS version, check states, available connection stages and a filtered recent journal excerpt. Essential stages are stored locally regardless of full logging settings; developer mode is not required. When logging is disabled or unavailable, available states and check results remain in the report.

Server addresses (IP, domains and SNI, including single-label hostnames), configuration links, credentials and keys are removed before copying. Device identifiers and browsing history are not added. Processing is local, with no automatic transmission.

Timestamped events cover the last two minutes of the current connection; Apple may also include a bounded core-error tail from the current attempt. Reports are limited to 3800 characters and 16 KiB, with at most 32 KiB read per file. On Apple TV the button displays a QR code with a compact diagnostic summary up to 1 KiB.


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

### Disconnect VPN when swiping away the app

**Android634+:** this switch shows a visible saved/error confirmation after writing the setting. The displayed value is read from persisted storage, as used by the VPN service. Pressing Android Back closes settings without requiring Done to apply the switch. A failed write is not shown as an enabled, saved option. Other switches and Back navigation are unchanged.


**Android631 and later · on by default (625–630: off by default)**

Available under Connection. An explicitly saved choice is preserved on update. When enabled, swiping the SMProxy card away from recent apps stops VPN as a manual disconnect. Auto-connect does not immediately reconnect it on the same network. When disabled, VPN and its notification continue after the app card is removed. Switching apps or returning to the home screen does not disconnect VPN.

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

Since Apple 3.0.11 (396), Android 529 and Windows/Linux 277, a failed update keeps the last valid database from the **same source URL** available for connection. The failed update does not mark the cache as fresh. A cached database missing a required category is refreshed immediately, even within the 24-hour interval. The app switches to a bundled database only when it contains all required categories of that type; it does not discard a usable provider database for an incomplete bundled one. No routing rules are removed automatically.

## Connection errors

A connection error remains in one panel at the bottom without blocking app controls. A new error replaces the previous one. Close it manually or start another connection attempt to clear it. The message includes the subscription and server names, protocol, and transport. The endpoint is shown only for configurations whose details are visible; hidden configurations also redact endpoints from error details. Copy error copies the displayed message. On tvOS, use its QR code instead of the clipboard.

The same error is written to the general app log regardless of the Xray `loglevel`, including `none`. Hidden endpoints remain redacted in this entry.

## Switching network adapters

Windows/Linux 2.0.2 (327) automatically restore the selected connection when the physical route changes, for example when switching from Ethernet to Wi-Fi. While no network is available, the app shows a waiting state and lets you cancel. Once the new route stabilizes, the engine restarts with the same profile. Failed attempts retry with a delay, without parallel starts.

This applies to WireGuard/AmneziaWG and TCP/QUIC protocols. Recovery depends on server availability on the new network; existing TCP sessions can break when the external address changes. Manual disconnection cancels further retries.

## Connection check — country flag

The manual external-IP and country check first tries HTTPS `/public/ip` URLs using the current telemetry domain list. Built-in order: `data.smproxy.io`, `data.smproxy.com`, `data.smartvpnapp.com`, `data.smvpnapp.com`; a saved server-provided list takes priority, with built-ins retained as fallbacks. It then tries `https://ipwho.is/`, `https://api.country.is/`, and `http://ip-api.com/json` in order. The current stage and an “Attempt N of M” counter are shown; DNS and HTTP waits are bounded to 5 seconds per attempt. Each IP lookup request has a 5-second deadline; the first valid response ends the lookup. This applies only to the manual external-IP and country lookup: the periodic connected-server availability indicator is unchanged. When VPN is connected, manual DNS, internet and IP checks use the running core’s pinned diagnostic path through the selected VPN server or balancer, including SMProxy domains even when the profile sends them directly. A missing or failed diagnostic path is reported as a failed check; requests never fall back to the physical network and never restart VPN. With VPN off, direct diagnostics remain available. Available from Android649, Apple500 and Windows/Linux421.

The connection check shows a country flag alongside the external IP and country/city when the IP lookup response includes a two-letter country code. It uses the existing IP lookup response, without an extra country request. No flag is shown when the code is unavailable. Tapping the address still copies only the IP. Available from Android 571, Apple 437 and Windows/Linux 330. Windows/Linux use SVG flags so display does not depend on emoji font support.


## Auto-connect progress

During startup auto-connect, the indicator shows progress while connection preparation is pending. Cancel stops the pending request. Opening the app while VPN is already active preserves the tunnel and its connection timer.

## Windows: adapter already exists

Windows 2.0.82 (434) adds recovery for virtual network adapter startup failures reporting “The file already exists” (`0x800700B7`). This is a local adapter error before the VPN server connection. The app can reopen an existing adapter or recover from a stale adapter identity; it does not take over an active session or bypass permission failures. If the error persists after updating, send the app log to support.
