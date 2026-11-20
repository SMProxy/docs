# SMProxy — App settings

User guide · https://docs.smproxy.io/en/settings/


## App settings

Open **Settings** in SMProxy. This guide explains what each option does and how to use it. Names and availability can differ slightly between platforms. Reconnect after changing network settings; appearance settings take effect immediately.

Your subscription may supply its own connection and routing rules. Where it does, changing a local option may not replace those rules. If a setting is hidden or unavailable, ask your provider whether it is managed by the subscription.

### Choose a topic

- [Connection](https://docs.smproxy.io/en/settings/connection/)
- [Quick toggle](https://docs.smproxy.io/en/settings/quick-toggle/)
- [DNS](https://docs.smproxy.io/en/settings/dns/)
- [Censorship bypass](https://docs.smproxy.io/en/settings/censorship-bypass/)
- [Split routing](https://docs.smproxy.io/en/settings/split-routing/)
- [Routing profiles](https://docs.smproxy.io/en/settings/routing-profiles/)
- [Subscriptions](https://docs.smproxy.io/en/settings/subscriptions/)
- [Backups](https://docs.smproxy.io/en/settings/backups/)
- [Local proxy](https://docs.smproxy.io/en/settings/local-proxy/)
- [Multiplexing](https://docs.smproxy.io/en/settings/multiplexing/)
- [Privacy, data and appearance](https://docs.smproxy.io/en/settings/privacy-data-appearance/)
- [System requirements](https://docs.smproxy.io/en/settings/system-requirements/)
- [What SMProxy does not do](https://docs.smproxy.io/en/settings/what-smproxy-does-not-do/)

## Connection

### Run mode — VPN or proxy only

**Android, Windows, Linux**

| Mode | Behaviour |
|---|---|
| **VPN** (default) | A system tunnel captures **all** device traffic. |
| **Proxy only** | **No tunnel is created.** The app only runs local SOCKS/HTTP proxies; only apps explicitly pointed at those ports go through the connection. |

Proxy-only mode is useful when another VPN or an MDM profile already owns the system VPN slot, or when only one application should be routed. It requires SOCKS or HTTP (below) to be enabled — otherwise the app refuses to start with an explanatory message rather than showing a misleading “connected” state.

**Not available on iOS, tvOS and macOS.** On Apple platforms the Xray core runs inside a Network Extension, which the system keeps alive only together with a VPN tunnel — remove the tunnel and no process is left to hold a local port. iOS also gives apps no way to set a system proxy. Local SOCKS/HTTP proxies **do** work on Apple platforms, but only while the tunnel is up ([Local proxy](https://docs.smproxy.io/en/settings/local-proxy/)).

### Other connection settings

#### MTU

1280 · 1280–1500

**All platforms**

Leave at the default unless you have a reason to change it. Higher isn't automatically better: at 1500, large downloads can stall completely on some networks, because oversized packets are silently dropped rather than fragmented.

#### Preferred IP type

auto

**All platforms**

auto / ipv4 / ipv6. On auto the app routes IPv6 into the tunnel only when the device genuinely has IPv6 upstream — advertising IPv6 with no real upstream makes apps prefer AAAA records and then fail on anything routed directly.

#### Kill switch

off

**All platforms**

When enabled, disconnecting is blocked while the tunnel is active, so traffic can't silently fall back to the open network.

#### Silent reconnect

on

**Android, iOS, tvOS, macOS**

Restores the connection after an unexpected drop, without notifications (still written to the connection log). An explicit Connect always takes over the VPN slot even from another VPN app; a silent reconnect deliberately does not — if another VPN took the slot, SMProxy stands down.

#### Auto-connect

off

**All platforms**

Connects to the last used server when the app starts. Separate switches connect automatically on Wi-Fi or mobile data — see [Quick toggle](https://docs.smproxy.io/en/settings/quick-toggle/).

#### Launch at boot / login

off

**Android · macOS · Windows · Linux**

On Windows this requires the signed build ([System requirements](https://docs.smproxy.io/en/settings/system-requirements/)). Not available on iOS and tvOS — the system doesn't permit apps to launch themselves.

### “The server is not answering the handshake”

**WireGuard / AmneziaWG · Android 400, iOS / macOS / tvOS 295, desktop 182 and later**

When a WireGuard or AmneziaWG tunnel is up but the server stays silent, the main screen shows a banner: *“The server is not answering the handshake — still retrying. If it never connects, contact your provider: keys, Endpoint and AmneziaWG parameters must match the server.”*

- Appears about 20–30 seconds after connecting; the app keeps retrying in the background.

- Disappears on its own as soon as real traffic starts flowing, on disconnect, or when you switch servers.

- The check is passive: the app reads its own traffic counters and never sends probe requests.

- If the banner never goes away, check server availability and ask your provider to verify the configuration, including wrong keys, Endpoint, or AmneziaWG obfuscation parameters (`S1`/`S2`, `H1`–`H4`, `Jc`…). Ask your provider for a corrected config.

### Geo database preparation before connection

On iOS, iPadOS, macOS, tvOS, Android, Windows and Linux, connecting includes a “Preparing geo databases…” phase. A missing TUN during preparation does not mean disconnection: the button remains in the connecting state until preparation and core startup finish.

Verified provider databases are cached separately for each URL for 24 hours after a successful HTTP 200 or 304. Reconnecting uses fresh cache without an HTTP request; prepared category checks are reused until the source files or selected rules change on Apple and Android. Windows/Linux use full databases. Changing the URL, a corrupt file or cache expiry triggers another download/check. Refreshing a subscription or manually refreshing databases requests the current version immediately, regardless of cache age.

If a provider database cannot be downloaded or lacks required categories, the app checks its bundled databases. It connects with those when all categories are available. Otherwise it offers cancellation or connection without geo-based rules; geo rules are never removed without the user's consent.

## Quick toggle

Turn the tunnel on and off without opening the app. On both platforms you add the control yourself, once.

🔲

### Quick Settings tile

**Android 7 and later**

A tile in the notification shade: swipe down and tap to connect or disconnect. It shows the current state, and you never leave the app you're in. The tile doesn't appear on its own — add it once by editing your shade.

**Where to add it**

Pixel / stock Android — swipe down fully, then the ✏️ pencil

Samsung — swipe down twice, then ⋮ → Edit buttons

Xiaomi — swipe down, then ⚙️ or Sort

OnePlus / Oppo — swipe down, then pencil or ⋮ → Edit tiles

🔘

### Widget

**iOS 17 and later**

A widget with a single button, on the home screen or in Control Centre. Tap to connect or disconnect without opening the app. Connect from the app at least once first — that's when iOS asks permission for the VPN profile. The widget's state can lag a second or two behind.

**Where to add it**

Home screen — touch and hold an empty area, tap +, find SMProxy

Control Centre — swipe down from the top-right corner, tap +, then Add a control

### Connect automatically on Wi-Fi or mobile

**Android, iOS · both switches off by default**

Two switches in settings — “on Wi-Fi” and “on mobile data”. Turn on the ones you want, and the VPN comes up by itself in those networks and goes down in the rest. Disconnecting by hand is always respected: the tunnel stays down until the network changes or you connect again yourself.

| Platform | What to expect |
|---|---|
| **iOS** | The system applies the rules, so it works even when the app isn't running. Switching networks is handled for you: leave home and the tunnel comes up on mobile data, come back to Wi-Fi and it goes down again. A manual disconnect lasts until the network type changes — reconnecting to the same Wi-Fi doesn't count as a change. You can also mark trusted Wi-Fi networks by name and stay off the tunnel there. |
| **Android** | The app watches the network, so it works while the app is running. A manual disconnect lasts until the connection changes — switching Wi-Fi off and on again is enough. If the system unloads the app, auto-connect resumes on the next launch; for a guaranteed always-on tunnel use Always-on VPN in Android settings. |

Using another VPN alongside SMProxy? On iOS the rules belong to the system, so if you connect a different VPN while SMProxy isn't running, a network change can hand the slot back to SMProxy. Turn these switches off if you rely on another VPN.

## Local proxy

**All platforms.** Both proxies listen on `127.0.0.1` only — never on the local network.

| Setting | Default · notes |
|---|---|
| **SOCKS5 proxy** | off — port 1080 |
| **HTTP proxy** | off — port 8080 |
| **Username / password** | empty — one credential pair shared by both proxies. Both fields must be set for authentication to apply; leave empty for no authentication. |

Ports are configurable and persist when the proxy is toggled off. Defaults sit outside the `10808–10810` range on purpose, because subscription configs commonly use those ports for internal chain hops — a collision would silently drop the inbound. On Apple platforms these proxies exist only while the tunnel is connected.

### Set up an application

1. Open **Settings → Local proxy** and enable SOCKS5 or HTTP.
2. Connect SMProxy (or start proxy-only mode where available).
3. In the application you want to proxy, enter `127.0.0.1` and the port shown in SMProxy. Select the matching proxy type.
4. If you set authentication, enter the same username and password in that application.

Only applications configured to use this local proxy use its port. Other devices on Wi-Fi cannot connect to it.

## DNS

Open **Settings → DNS**. After changing connection-related options, reconnect the VPN. Your subscription or selected routing profile may already configure DNS; in that case, app options may not replace its rules.

### Local DNS

**Off by default · port 10853.** Enables a local DNS service. Leave it off unless your setup needs it. If you enable it, keep the suggested port unless another local service uses it, then reconnect.

### DNS leak protection

**On by default.** Sends ordinary DNS traffic through the VPN rules. Leave it enabled unless your provider asks you to change it. It does not replace the privacy settings of a browser or app that uses its own encrypted DNS.

### DNS-over-HTTPS (DoH)

**Off by default.** Uses HTTPS for DNS lookups configured by the app. This concerns website and service names during the VPN connection.

1. Enable **DNS-over-HTTPS (DoH)**.
2. Enter the complete HTTPS resolver URL supplied by your provider, or leave the field empty to use the app's default.
3. Reconnect and check that websites load.

A subscription with its own DNS configuration can determine the actual resolvers and routes. DoH encrypts lookups to the resolver; it does not by itself guarantee that every DNS request uses the tunnel.

### Server address over DoH

**Off by default.** Looks up the address of the VPN server **before** connecting. Try it when your network returns an incorrect address for the server name. It is separate from DoH for websites above.

1. Enable **Server address over DoH** in this DNS section.
2. Enter the complete URL in **DoH resolver** if your provider supplied one; otherwise leave it empty.
3. Leave **Resolver IP** empty unless your provider supplies a specific address. This helps reach the resolver when its own name cannot be resolved.
4. Reconnect to the same VPN server.

A server specified directly by IP does not need a domain lookup. The subscription or routing profile can supply its own resolver, taking precedence over your local choice.

### Fallback DoH resolvers

**Off by default.** Allows additional built-in resolvers when looking up the VPN server address if the first resolver does not answer. It does not replace every DNS resolver used by websites.

Enable this only if the server-address resolver is unreachable on your network. Additional attempts can increase connection time. If connecting remains slow, disable it again and ask your provider for a resolver reachable from your network.

### Checking a DNS problem

Reconnect and try several unrelated sites. If only one site fails, that alone does not establish a DNS problem. Open the connection log and look for lookup errors or timeouts. When contacting support, share the relevant log with the approximate failure time and say which network and server you used.

## Multiplexing

Multiplexing carries several logical connections over one physical connection to the server. It can reduce handshake overhead, but it is not automatically better — leave both toggles off unless you have a reason.

★ **Mux and XMUX are independent mechanisms**, which is why there are two switches. Turning Mux off does not disable XMUX, and vice versa.

### Mux

**All platforms · default off**

| Parameter | Default · meaning |
|---|---|
| **TCP connections** | 8 — concurrent streams per connection (−1 to 1024) |
| **XUDP connections** | 8 — concurrent UDP streams (−1 to 1024) |
| **QUIC handling** | reject — what happens to QUIC inside the Mux tunnel: reject / allow / skip |

### XMUX

**All platforms · default off · applies only to the XHTTP transport**

On any transport other than XHTTP it does nothing.

| Parameter | Default · meaning |
|---|---|
| **Streams per connection** | 16-32 — how many streams share one HTTP connection (a range is valid) |
| **Max connections** | 0 — upper bound on connections; 0 means unlimited |

If the subscription specifies its own multiplexing settings, those always take precedence over these toggles.

Open **Settings → Multiplexing**. Leave both switches off unless your provider recommends Mux or XMUX. Change one option, reconnect and compare the same sites. If performance worsens, restore the previous value and reconnect.

## Split routing

Decide what actually goes through the tunnel and what goes straight out — by address, and on Android by app. Both lists work the same way: the list itself is just a list, and a **mode** decides what it means.

### By address

**All platforms · default “bypass list”**

Add domains, IP addresses and subnets (one field takes both a single address like `1.2.3.4` and a subnet like `10.0.0.0/8`), then pick a mode:

| Mode | What it does |
|---|---|
| **Off** | The list is not applied — everything goes through the tunnel. The provider's own routing rules still apply. |
| **Bypass list** | Everything goes through the tunnel except the entries you list — those connect directly. |
| **Only list** | Only the entries you list go through the tunnel. Everything else connects directly. |

The default matches how the old exclusion list behaved, so nothing changes for existing users after an update.

⚠ **Asterisks don't work.** `*.example.com` is treated as literal text and simply never matches. To cover a domain together with its subdomains, write `domain:example.com`.

**Entries are checked before they are added** (Android 470+, iOS/macOS/tvOS 2.0.17 (347)+, Windows/Linux 241+). An IP entry must be an IPv4 or IPv6 address, optionally with a mask `1–32` / `1–128` (no `/0`, no leading zeros), or `geoip:xx`; a domain entry must be a valid host name without spaces or asterisks (`domain:` / `full:` / `regexp:` / `keyword:` / `geosite:` prefixes are allowed). An invalid entry shows the reason under the field and is not added. Entries that were already in the list are skipped when the tunnel starts and named in the log — before this check a single bad entry (for example a bare `8`) stopped the engine from starting at all. On desktop each entry has an **Edit** button next to the delete button.


#### How domain entries match

| You write | What it matches |
|---|---|
| `example.com` | A substring match — covers example.com and its subdomains, but can also catch unrelated hosts that contain the same text. |
| `domain:example.com` | The domain and all its subdomains — this is what people mean by an asterisk. |
| `full:example.com` | That exact name only, no subdomains. |
| `regexp:…` | A regular expression, for cases the forms above don't cover. |

**“Bank and government sites direct, everything else over VPN”**

Mode: bypass list — add domain:yourbank.com to the list.

**“Only one service over VPN, the rest as usual”**

Mode: only list — add just that service's domains, as domain:service.com.

### By app

**Android · default “off”**

Choose which apps use the tunnel and which go around it, with the same three modes:

| Mode | What it does |
|---|---|
| **Off** | Per-app routing is not applied; the tunnel covers every app. |
| **Bypass list** | Every app goes through the tunnel except the ones you pick — those connect directly. |
| **Only list** | Only the apps you pick go through the tunnel. Everything else connects directly. |

The picker shows each app's icon, name and package name, with search and a “show system apps” toggle — user apps only by default, system apps marked with an asterisk. On iOS, Mac and Windows, routing by address covers the same need using addresses instead of apps.

**Worth knowing**

- Changing the mode or the list takes effect after reconnecting — the app tells you instead of restarting the tunnel behind your back.

- In “only list” mode with an empty list, nothing goes through the tunnel at all and the VPN is effectively off. The app warns about this in the interface.

- Whatever the mode, the app's own service addresses and the hosts of your subscriptions always stay in the tunnel — otherwise a subscription refresh would leave over the direct connection. You don't need to add them by hand.

## Routing profiles

**All platforms · default off (none selected)**

A **routing profile** is a complete rule set — what goes straight out, what goes through the tunnel and what is blocked, plus optional DNS. Where the routing rules above are a short list of addresses you keep by hand, a profile is a ready-made set, usually supplied by your provider.

**Where profiles come from.** You import one by a link (from a message or a QR code), or it arrives with your subscription. A profile is only *added* to the list — switching it on stays your decision.

**Choosing one.** Settings → Routing → *Routing profiles*: pick a profile, or **Off** to use none. A profile marked ↻ updates itself from its source on its own schedule.

**Per subscription.** A subscription can use its own profile regardless of the global choice — set it while editing that subscription:

| Choice | Effect |
|---|---|
| **Use the global one** | The profile selected in Settings applies (default) |
| **Do not apply** | No routing profile for this subscription, even if a global profile is on |
| **A profile name** | That profile applies whenever you connect to this subscription's servers |

The routing rules above keep working independently of profiles. The profile format and how providers hand them out are in the [developer docs → routing profiles](https://docs.smproxy.io/en/dev-docs/routing-profiles/).

## Censorship bypass

Open **Settings → Censorship bypass**. These options are available on all platforms and are off by default. After changing them, disconnect and reconnect the VPN.

Try one change at a time, using the same server and network. Check that several websites and your usual apps load. If a change does not help, turn it off and reconnect before trying another option. These settings cannot fix an unavailable server or guarantee access on every network.

Your subscription may supply its own values. Those values take precedence for that subscription, so changing a local switch may not change the connection. Ask your provider if you are unsure which settings it requires.

### REALITY: disable post-quantum key exchange

**Available from Apple 2.0.39 (375), Android 2.0.6 (502), Windows/Linux 2.0.2 (258).**

Try this when a VLESS/REALITY connection appears connected but websites stall on a particular network. It makes the opening handshake smaller for fingerprints that include a post-quantum key exchange.

1. Select your VLESS/REALITY server.
2. Open **Settings → Censorship bypass** and enable **REALITY: disable post-quantum key exchange**.
3. Reconnect and open the same websites that failed before.
4. If it makes no difference, disable it and reconnect.

This applies only to REALITY. Conventional encrypted key exchange remains, but hybrid post-quantum protection for that exchange is disabled. Other protocols are unaffected. You do not need to change the server or choose an older fingerprint. A smaller handshake does not guarantee that it fits in a single packet.

The connection log shows whether the option was applied and whether the value came from the subscription or your local settings. If the selected server does not use REALITY, the option has no effect.

### TLS fragmentation

Splits the opening TLS handshake into smaller pieces. This can help on networks that interfere with connection establishment.

1. Enable **TLS fragmentation** in **Settings → Censorship bypass**.
2. Keep the initial values below for your first test.
3. Reconnect and check the same sites. Adjust values only if your provider recommends them.

| Field in the app | Initial value | Meaning |
|---|---|---|
| `packets` | `tlshello` | Fragment the opening TLS handshake |
| `length` | `50-100` | Size range of the fragments in bytes |
| `interval, ms` | `10-20` | Delay between fragments in milliseconds |
| `maxSplit` | Empty | Optional limit on the number of fragments |

Very small fragments or long delays can slow down connections. Fragmentation and the REALITY option above are separate switches; test each separately first.

### Noise packets

Adds extra data before the connection handshake. Enable **Noise packets** only when your provider recommends it for your network and server, then reconnect.

| Field | Initial value | Meaning |
|---|---|---|
| Type | `rand` | Random content; `str` and `hex` are alternatives for a provider-supplied setup |
| Packet | `50-100` | Packet size range in bytes |
| Delay, ms | `10-20` | Delay in milliseconds |

Keep these values unless your provider supplies different ones. Noise can be used with fragmentation, but enabling every option together makes it harder to tell which change helped.

### If the server name cannot be resolved

**Server address over DoH** is in **Settings → DNS**, not in Censorship bypass. It looks up the VPN server itself before connecting. See the [DNS guide](https://docs.smproxy.io/en/settings/dns/) for setup and the difference from DNS used by websites.

Provider integration formats are documented separately in the [developer reference](https://docs.smproxy.io/en/dev-docs/censorship-bypass/).

## Subscriptions

**All platforms.**

| Setting | Default · what it does |
|---|---|
| **Automatic refresh** | on — Reloads your subscriptions in the background so new servers and expiry dates stay current |
| **Refresh interval** | 1 hour — How often that happens. Your value overrides whatever interval the provider suggested |
| **Refresh on open** | off — Also reloads every subscription each time you open the app |
| **Collapsible subscriptions** | on — Lets you fold a subscription's server list in the main screen. Groups start expanded; which ones you collapsed is remembered |
| **Refresh all subscriptions** | — — Reloads everything right now, ignoring the interval |

A subscription is also refreshed regardless of these settings when it looks expired, so a renewal on the provider's side is picked up rather than reported as “expired”.

A subscription link may also point at a **plain WireGuard / AmneziaWG `.conf`** (any URL that returns the `[Interface]` / `[Peer]` text) — it is added as a single server and refreshed like any other subscription. *Android 449, iOS / macOS / tvOS 331, desktop 218 and later.*

##### “My servers”

Every subscription imported from an HTTP or HTTPS URL appears as a separate, refreshable subscription group, even when it contains only one server or has no panel title. This also applies to plain WireGuard / AmneziaWG responses, HTTP URLs and HTTPS with self-signed certificates allowed by the subscription certificate setting. Existing subscriptions are regrouped automatically without reimporting. A single server pasted directly or imported from a local configuration file stays in **My servers**; pasted multi-server lists remain separate groups. Use the arrow or double click / double tap on the header to fold the group.

In My servers, visible configurations may show the host without its port next to the protocol or below the name. Private configurations hide the endpoint; if the name was generated from the endpoint, the protocol name is shown instead. Custom names are retained. Above the connection button, one server-name line turns green while connected. Importing a `.conf` file does not use its filename as a server name.


🏷
Each server can carry a short caption from the provider, shown under its name in place of the protocol label (for example `Netflix / streaming` instead of `VLESS | TCP | Reality`). This only appears for subscriptions whose provider is active.

### Share a configuration or an individual server

On iOS, iPadOS, macOS and Android, open **View config** from the subscription or server menu, then select **Share**. A single server link such as `vless://` is sent as text; a multiline configuration is attached as a text file. The entire configuration is exported even when the preview only shows its beginning.

On Android TV, the same action displays a local-network download address. On Windows and Linux, **Share configuration** opens a Save dialog; attach the saved file in your messenger or email. Individual servers also have a sharing action in their row menu (on Apple, a server link uses **Share link**).

Sharing a subscription link remains a separate action. Configurations hidden by the provider cannot be viewed or exported.

*Available from iOS / iPadOS / macOS 2.0.42 (378), Android 505 and Windows / Linux 261.*

### Filter servers by protocol

On the **Servers** screen, choose **All protocols** or one of the protocols present in your saved subscriptions and personal servers. The list of choices updates when subscriptions are added, refreshed or removed. **WireGuard** and **AmneziaWG** are separate categories; all AmneziaWG versions share one category. Provider captions do not change a server’s protocol category.

The protocol filter combines with text search and shows a matching-server count. Subscription groups with no matches are hidden from these results. Filtering only changes the displayed list: it does not remove servers, change favorites, switch the selected server or disconnect the VPN. If the selected category disappears after a refresh/removal, the filter returns to **All protocols**. Importing a subscription or server clears the filter so the imported item is visible.

Available on iOS/iPadOS, macOS and tvOS **3.0.26 (412)**, Android/Android TV **544**, and Windows/Linux **297**. TV interfaces provide protocol selection next to the server list. Server protocol/transport/security labels use compact badges; provider-supplied descriptions retain their text.

### Filter servers by transport

From iOS/iPadOS, macOS and tvOS **3.0.27 (413)**, Android/Android TV **546**, and Windows/Linux **298**, a separate **All transports** filter appears beside the protocol filter. It lists only transports present in the currently selected protocol (or all saved servers when no protocol is selected). For example, choose **VLESS → XHTTP** to distinguish it from **VLESS → TCP**. VLESS is the proxy protocol, XHTTP is the transport, and REALITY/TLS are connection security settings.

Transport aliases are combined: RAW/TCP → TCP, SplitHTTP/XHTTP → XHTTP, WS/WebSocket → WebSocket and GUN/gRPC → gRPC. WireGuard and AmneziaWG use UDP; Hysteria2 and TUIC use QUIC. Filters combine with search and the server count. If a selected transport becomes unavailable after changing protocol or updating subscriptions, it resets to **All transports**. Importing an item clears both filters. Filtering does not change saved connection settings or favorites.

From iOS/iPadOS, macOS and tvOS **3.0.28 (414)**, Android/Android TV **547**, and Windows/Linux **300**, matching groups initially open when a protocol, transport or search query is selected. You can then collapse or reopen individual subscriptions and the personal-server group while keeping the filter active. The matching-server count still includes collapsed results. Changing the filter or query opens the matching groups again. This temporary filtered-list state does not change how groups are collapsed in the normal list.


### tvOS server selection and subscription refresh

On tvOS 3.0.26 (412), **Selected** has a cyan outline; **Connected** uses a green status based on the configuration actually running in the VPN extension. Selection is matched by ID or configuration, so a refreshed subscription assigning new server IDs does not remove the selection marker. Remote-control focus is separate from these statuses.

Refreshing a subscription shows a pinned progress banner and a spinner on its refresh button until completion. The subscription header also shows the last successful update date and time. A separate message reports success or failure; a failed request does not advance the successful-update timestamp.


## Favorites and the Servers tab

On iOS, iPadOS, macOS and Android phones/tablets, stars control what appears on **Home**. **Servers** always contains the full catalog; changing a star does not remove a server from that tab. Search and the collapse arrow work independently of favorites.

- A subscription's star selects all its servers. Tap it again to clear that selection.
- If all servers are selected, removing the star from one server keeps the others selected and clears the subscription's overall star.
- Selecting every server individually also marks the overall subscription star.
- Home keeps the current or last selected server visible even without a star. Removing the last individual star never expands the whole subscription.
- The **My servers** overall star works the same way. Identical servers in different subscriptions have independent favorites.

Double-click/double-tap the subscription name or use its collapse arrow to fold the list. Star buttons do not collapse it.

*Favorites fixes: iOS / iPadOS / macOS 2.0.43 (379), Android 507.*

### Server names

Server names stay on one line. Long names automatically shrink to fit the available width, down to 70% of the normal font size. Short names keep their normal size; names that still do not fit at the minimum size end with an ellipsis. The font returns to its normal size when more space becomes available.

*iOS / macOS / tvOS 2.0.33 (366), Android 496, Windows / Linux 255+.*


## Subscription downloads over HTTP and HTTPS

**Apple 3.0.15 (401), Android 3.0.1 (533), Windows/Linux 2.0.2 (284) and later.**

Paste the complete `http://` or `https://` URL into **Add subscription**. Plain HTTP works directly; HTTPS subscriptions can also use self-signed or otherwise untrusted certificates.

**Settings → Advanced → Allow untrusted subscription certificates** is **on by default**. Turn it off to require normal system certificate validation for HTTPS subscriptions; a self-signed, expired or incorrectly named certificate will then prevent the subscription from loading. HTTP remains supported independently of this switch.

This option applies only to fetching and refreshing subscriptions, including automatic refresh. It does not change certificate checks for VPN connections, routing-profile downloads, geo databases or application updates. The preference is included in settings backups and returns to the enabled default when settings are reset. The subscription log records whether untrusted certificates are allowed or blocked.

## Import a configuration file

Starting with Apple 3.0.14 (400), Android 3.0.1 (532), Windows 2.0.2 (283) and Linux 2.0.2 (282), you can drag one `.json`, `.txt` or `.conf` file into the import dialog. On Apple, use Finder or Files; on Android this requires a device and file manager that support dragging files between windows. File selection remains available. tvOS uses its existing import and transfer controls.

The file must contain UTF-8 text and be no larger than 512 KiB. Its contents appear in the input field for review; keep or enter an optional name, then select **Add**. The same importer handles pasted content, selected files and dropped files. A file name does not replace a server's name. Unsupported, empty and oversized files are rejected.

## Import a Base64-encoded link

**Available in Apple 3.0.13 (399) for iOS, iPadOS, macOS and tvOS; Android 3.0.1 (531); Windows/Linux 2.0.2 (279).**

Paste the complete encoded string into **Add subscription**, either as plain Base64 or with the `base64:` prefix. The decoded content must be a complete subscription URL (`https://…`) or server link (`vless://…`, `vmess://…`, `wireguard://…` and other supported protocols). SMProxy then uses the usual subscription or single-server import flow.

Standard Base64 and URL-safe Base64 are accepted, including omitted `=` padding and line breaks. The actual server parameters are preserved. Base64 is an encoding, not encryption; wrapping a protected SMProxy link does not remove its protection. Invalid strings are not treated as usable links.

You can also paste Base64 containing a complete server list with body metadata (`#profile-title:`, traffic limits and other supported headers). SMProxy imports every server into a local subscription and applies the same metadata rules as for a downloaded subscription. A list pasted without a URL cannot update automatically; its original body is saved locally. A custom name entered in the import dialog takes precedence over the body title.

### Scope of ping checks

On Home, the subscription’s ping action checks only that subscription’s favorite servers. On the Servers tab, the subscription header checks all servers in that subscription. A server’s menu checks only that server. Other subscriptions are not included and their previous results are retained. Desktop and TV connection-screen actions check the selected server; subscription headers still check their own group.

WireGuard and AmneziaWG endpoints use UDP: connecting to their port over TCP cannot measure latency. For these profiles, iOS/iPadOS, macOS, Android and Windows/Linux perform an HTTP check through an isolated tunnel even when TCP mode is selected. The test destination domain is resolved before SOCKS; HTTP Host and TLS SNI stay unchanged, and the HTTP request still travels through the tested tunnel. On tvOS, WireGuard/AmneziaWG latency checks are unavailable: the TV app cannot start an isolated WireGuard core for a pre-connection measurement.

Starting with Apple 3.0.16 (402), Android 534 and Windows/Linux 285, latency checks are available only while the VPN is disconnected. No measurements are run while connecting, connected or disconnecting. Starting with Apple3.0.21 (407), Android539 and Windows/Linux293, tapping a latency-check control in these states shows an explanation instead of silently ignoring the tap. Starting a connection cancels queued checks and discards unfinished results; disconnect before checking another server. The connection check remains a separate action for testing an active VPN.

**Apple 3.0.17 (403), Android 535 and Windows/Linux 286:** while a check is running, you can click Ping again. The new request replaces the unfinished check with the newly selected server or group. Results appear as soon as each server responds: one slow server does not hold ready answers from other servers. Loading indicators apply only to servers still being checked. On Windows/Linux, a proxy check has an overall 8-second limit, including startup and DNS; TCP checks have a 5-second limit. Existing results from servers outside the selected group are retained. Ping remains disabled while the VPN is active or changing state.




## Privacy, data & appearance

#### Diagnostics

off · opt-in

**iOS, tvOS, macOS only**

Apple platforms ask for consent before sending any diagnostic check-in. This gate is intentionally Apple-only, to satisfy App Store requirements.

#### Traffic statistics

off

**All platforms**

Counts uploaded/downloaded bytes locally. Nothing is transmitted.

With statistics on, two more toggles decide what the badge under the server name shows: **Show speed** — the current speed in Mbit/s; **Show session traffic** — bytes moved in this session. Both are off by default, so the badge is hidden until you enable one (Android 471+, iOS/macOS/tvOS 2.0.17 (348)+, Windows/Linux 241+). On desktop the toggles take effect immediately.


#### Signature check

off

**All platforms**

Requires subscriptions to carry a valid provider signature; unsigned subscriptions are rejected.

#### Logs

From Android 569, Apple 3.0.39 (436) and Windows/Linux 326, open a log and select **Search log** to find a word or phrase, ignoring case. The arrows move to the previous or next match and wrap around; the counter shows the current position and total matches. Matches are highlighted, with the current match marked separately. Search covers the loaded text: select **Show full log** first to search the entire saved file. Closing search clears the highlights without deleting the log. On mobile, the compact search bar opens only when requested. tvOS does not provide an in-app text log viewer.

Since Apple 3.0.9 (394), Android 526 and Windows/Linux 275: the default log file storage limit is **512 KiB**. Change it under **Settings → Advanced → Log file size, KiB**, next to the timeout fields. Allowed values are 128–16384 KiB; an empty or invalid value restores the 512 KiB default. The value is included in settings backups.

Opening a log shows the last **128 KiB**. Select **Show full log** to view the entire saved file. **Share/Export always sends the whole saved file**, regardless of the preview. The list loads file metadata rather than retaining the text of every log. Export copies files in small blocks. Text is loaded for the open log and released when that view closes (actual memory reclamation follows the platform runtime).


**All platforms**

Grouped into tabs — connections, subscriptions and statistics (plus per-connection core logs) — each viewable, copyable and clearable in the app. Trimmed automatically (oldest first) and never grow without bound. Nothing is uploaded.

#### Theme

System

**All platforms**

System (default), light, or dark.

#### Language

**All platforms**

Russian and English. Follows the system language and can be changed in-app; the interface updates immediately.

#### Reset

**Android, iOS, tvOS, macOS**

Removes every subscription, setting and log, returning the app to a freshly installed state.

### Log actions

Every individual log has its own actions, so you don't have to wipe everything to get rid of one entry.

| Action | What it does |
|---|---|
| **Copy** | Puts the log text on the clipboard |
| **Share** | Hands the log to the system share sheet as a .log file, so you can send it via any app — messenger, mail, cloud storage. On Windows and Linux there is no share sheet, so it saves the file wherever you choose instead |
| **Clear this log** | Deletes just this one log, leaving the rest untouched |

Sharing sends a file rather than pasted text, so long logs arrive as an attachment instead of an unreadable wall of text. Logs are shared only when you choose to — the app never sends them anywhere on its own.

## System requirements

| Platform | Minimum | Architectures | Distribution |
|---|---|---|---|
| **iOS** | iOS 16 | arm64 | App Store |
| **iPadOS** | iPadOS 16 | arm64 | App Store |
| **macOS** | macOS 13 Ventura | Apple Silicon + Intel | App Store |
| **tvOS** | tvOS 17 | arm64 | App Store |
| **Android** | Android 8.0 (API 26) | arm64-v8a, armeabi-v7a | Google Play + direct APK |
| **Android TV** | Android 8.0 (API 26) | arm64-v8a, armeabi-v7a | Google Play + direct APK |
| **Windows** | Windows 10 or 11 (64-bit) | x64 | Signed installer (.exe) |
| **Linux** | glibc-based distros | x86_64, aarch64 | .deb, .rpm |

- Windows installs a TUN driver and therefore requires administrator rights during installation.

- Windows 7, 8 and 8.1 are not supported, nor is 32-bit Windows. The app is built on Electron 33, which runs only on Windows 10 and newer, 64-bit; on an older or 32-bit system the executable is not even recognised as a Windows application. From desktop build 202 the installer checks this first and stops with a clear message instead of installing a copy that cannot start.

- Linux packages install a small root helper service, so connecting doesn't prompt for a password every time. Proxy-only mode needs no root at all.

- Android requires the system VPN permission, granted once on first connect. Devices with aggressive battery management may need SMProxy excluded from optimisation for the tunnel to survive long background periods; the always-on option makes this more robust.

### Code signing

| Platform | Signature |
|---|---|
| **Windows** | Signed with an OV code-signing certificate issued to RB Media FZC LLC by Certum. The installer and every bundled executable are signed and timestamped, so Windows shows a named publisher instead of “Unknown publisher”, and SmartScreen/Defender warnings are correspondingly reduced. |
| **macOS, iOS, tvOS** | Signed and notarised by Apple; distributed through the App Store. |
| **Android** | Signed with the developer key; Play builds additionally re-signed by Google Play. |
| **Linux** | Packages are not signed; verify downloads against the checksums published with each release. |

## Backups

Open **Settings → Backups**. Available from **3.0.1 on iOS, macOS, tvOS and Android**, and **Windows/Linux build 264**. The same `.smproxybackup` file can be restored on another supported platform.

## Create a backup

1. Select **Settings**, **Subscriptions**, or both.
2. All subscriptions are selected initially. Clear the subscriptions you do not want to include. Single servers in **My servers** are included in this selection too.
3. Optionally enable **Protect the entire backup with a password** and enter the password twice.
4. Choose **Save to file** and save the `.smproxybackup` file, or choose **Share backup**.

**Share backup** opens the system file-sharing menu on iOS, macOS and Android. On Windows/Linux it copies the generated backup file for pasting into a messenger or email client. The same subscription selection, password and encryption apply to both export actions. File sharing is available from Apple build **382**, Android **511** and desktop **265**.

Settings include connection options, DNS, censorship bypass, local proxies, appearance, subscription refresh, routing profiles and exclusions. Where supported, the selected servers for automatic Wi-Fi/mobile connections are retained. Android app selection is restored on Android; settings specific to another platform are retained for a later transfer, rather than applied to an unrelated feature.

Subscriptions include the URL, downloaded configuration, single servers, favorites, provider identifier, linked routing profiles and subscription options received in response headers. An internet connection is not required just to read the saved configurations; refreshing a subscription still requires access to its provider.

**Protected subscriptions remain encrypted inside every backup**, including a backup without an overall password. Their URLs, configurations and header options are encrypted together. Routing profile contents are also encrypted. An optional backup password adds protection to the entire file, including settings and ordinary subscriptions. Keep that password: there is no password recovery.

## Restore a backup

1. Choose **Open backup** and select the file.
2. If the backup has a password, enter it. An incorrect password or a damaged encrypted file is rejected before restoration.
3. Review the source platform, creation time and subscription list. Choose whether to restore settings, subscriptions, or both, if present.
4. Choose a subscription restore mode:
   - **Add / update matching subscriptions** preserves other subscriptions. A matching URL or subscription identifier updates the existing entry instead of creating a duplicate.
   - **Replace all subscriptions** removes the current subscription list and replaces it with the backup. Explicit confirmation is required.
5. Choose **Restore**. Reconnect the VPN to use restored network settings. On Android, close and reopen Settings to see all restored values.

Restoring a backup does not unlock a protected subscription or grant access to hidden configurations. Platform permissions, such as VPN permission, still need to be granted on the destination device.

## Apple TV and Android TV

TV devices transfer backup files through a browser on a phone or computer in the same local network:

- To export, select the backup contents and choose **Save to file** on the TV. Open the displayed address in your browser and choose **Download backup**.
- To restore, choose **Open backup** on the TV, open its displayed address in your browser, select a backup file and choose **Upload**. Enter the password and confirm restoration **on the TV**.

The address is temporary and specific to that session. Transfer stops when you leave the backup screen or after ten minutes. Files are transferred directly over the local network; this feature does not upload them to a backup service.

## What SMProxy does not do

- No servers, no VPN service — SMProxy is a client. Connectivity comes entirely from the subscription the user imports.

- No traffic logging — Statistics are byte counters kept on the device.

- No account — Nothing to register; the subscription is the only credential.

- Everything is free — No paid tier, no gated features.

Everything above reflects what the apps do today. Defaults and platform availability may change as the apps evolve.

## Reconnect after a subscription update

Open **Settings → Subscriptions** and use **Reconnect when the server changes**. It is enabled by default on every platform. After a successful subscription update, the app reconnects an active VPN if the connected server’s connection settings change, for example its address, port or credentials.

Changes to the name, description, traffic counters or JSON key order do not require reconnection. A disconnected VPN is never started by this feature. A removed server or ambiguous matching names do not cause another server to be selected automatically. Disconnecting or selecting another server during the update cancels reconnection of the old connection.

A provider can override the switch for its subscription using `s-reconnect-on-update`. Without the header, the app setting applies. Available since Apple 3.0.2 (385), Android 3.0.1 (514), Windows/Linux 2.0.2 (267).

## Refresh server links after an app update

Apple 3.0.7 (392), Android 524 and Windows/Linux 273 fix importing encryption and connection options from server links. Install the update, open **Servers**, and refresh the affected subscription. For a server you added as an individual link, import that link again. You do not need to edit the provider's link or disable certificate checks.

### Server requirements take precedence

From **Apple 3.0.8 (393), Android 525 and Windows/Linux 274**, a server that explicitly requires post-quantum exchange keeps it enabled even when the disable option is switched on. This avoids breaking newer REALITY servers. The connection log says that the server requirement takes precedence and PQ was retained. The local switch is not reset and still applies to servers without an explicit requirement.

An already saved individual VLESS link containing this requirement is recognized when connecting, without reimporting it. For older URL subscriptions, refresh the subscription after updating the app so its imported server options are regenerated.


### Opening an imported subscription or server

Since Apple 3.0.9 (394), Android 526 and Windows/Linux 275, a successful import opens the added subscription or individual server in the complete server list. The containing group expands and the list scrolls to the new entry. This applies to the add form, pasted links, files and supported app import links. Import does not switch an existing VPN connection or add the entry to favorites. The Home tab continues to show the current provider and favorites; the Servers list contains all imported entries.

On Android, the bottom Home / Servers / Settings tabs stay above the system navigation area in both gesture and three-button mode.

### Geo database update recovery

Since Apple 3.0.11 (396), Android 529 and Windows/Linux 277, a failed update keeps the last valid database from the **same source URL** available for connection. The failed update does not mark the cache as fresh. A cached database missing a required category is refreshed immediately, even within the 24-hour interval. The app switches to a bundled database only when it contains all required categories of that type; it does not discard a usable provider database for an incomplete bundled one. No routing rules are removed automatically.

### Home, refresh, and deleting servers

**Apple 3.0.19 (405), Android 537, Windows/Linux 291.** Home and subscription cards use less space. Account and support links can appear beside the connection button instead of being repeated in the card. **Apple3.0.21 (407), Android539:** on Home, this compact layout depends on the groups actually displayed there: exactly one subscription and no visible personal-server group. Other subscriptions and personal servers stored only in Servers do not prevent it. A second visible subscription, including the selected server’s subscription, keeps the normal card layout. On Windows/Linux, which has no separate Home favorites list, the compact layout applies when only one subscription is stored and there are no personal servers. Links appear only when supplied by that subscription and enabled in the interface.

Since Apple 3.0.22 (408), Android 540 and Windows/Linux 294, unlimited traffic usage appears as compact text alongside subscription metadata, without an empty progress bar. A subscription with a positive traffic allowance keeps its usage/total label and progress bar.

Since Apple 3.0.23 (409), Android 541 and Windows/Linux 295, the subscription update date and time have their own right-aligned line. Traffic and expiry details cannot push the update time out of view; the text wraps on very narrow screens or with larger system fonts.

Use the refresh arrow beside a subscription's latency check to update it. Local individual servers without an update URL have no refresh button. Deleting the connected server, or its subscription, disconnects the VPN and clears the saved selection, so the deleted server cannot be used again.

While the VPN is active, a hint explains that latency checks require disconnecting. For profiles with automatic route selection, the check preserves the subscription's balancer and waits for initial readiness; preparation time is excluded from measured latency.



## Updating the application

*Updated for Apple3.0.20 (406), Android538 and desktop292.*

Use **Check for updates** in Settings, then choose **Update** when a newer build is available.

- **Android APK, including Android TV:** the app downloads the APK and shows progress. It checks that the package belongs to SMProxy, has the same signing certificate and has a newer build number before opening Android's installer. Android may ask you to allow installation from SMProxy; return to the app after granting permission. Download failures are shown in the app rather than silently opening a browser.
- **Google Play on phones and tablets:** updates use Google Play's in-app update dialog, according to the release track available to your Google account. Google Play on Android TV uses the native store because In-App Updates is unavailable there.
- **Windows / Linux:** download progress appears inside SMProxy. The package checksum is verified before launching the installer. A system confirmation or administrator password may be needed. If downloading fails, retry in SMProxy.
- **iOS, tvOS and the current Mac App Store version:** Update opens the native App Store. These distributions receive updates through Apple. A separately distributed Mac build would require a separate signed update channel.

### First subscription and favorites

On Android and Apple platforms, the first imported subscription group is automatically added to favorites. This also applies when personal servers already exist. Personal servers alone do not count as a subscription group. Later subscriptions are not automatically favorited. You can remove the first subscription from favorites; refreshing subscriptions, restarting the app and restoring a backup do not override your saved choice. Desktop currently has no separate Home favorites list.

### Server chain builder

From Android 550, Windows/Linux 303 and Apple 3.0.30 (416), profiles with automatic route selection show the last actually used candidate below the active profile name. The label updates when the route changes. Probe, API and DNS records are excluded; latency results and byte counters are not used to guess a winner. Before accepted traffic is observed, the UI shows “Waiting for route”. If the source configuration disables access logging, the app does not force logging or invent a selected server. Protected endpoint addresses and internal outbound tags are not exposed; a safe server name or numbered node and its protocol/transport are shown instead. This describes provider-defined automatic routing. User-created Auto profiles are a separate feature from Android 551, desktop 304 and Apple 417.

Supported from Android 549, Windows/Linux 302 and Apple 3.0.29 (415). Apple availability depends on App Store or TestFlight review; an uploaded build is not necessarily available to all users.

The chain button beside Add opens a constructor on Android, iOS/iPadOS, macOS and Windows/Linux. Select 2–8 servers, move them into connection order and save a named profile. Entry is the first server; Exit is the last. The local map follows that order and fits the selected countries. If a country or flag is present in the server name, it is used first; otherwise the app resolves the server address and looks up that IP using the same GeoIP service as Connection check. This is the selected server IP, not the current VPN exit IP. Only the IP is sent to the GeoIP endpoint, without subscription URLs, passwords or keys. Results are cached; an unavailable country is shown as unknown and does not prevent saving.

The constructor supports ordinary Xray VLESS, VMess, Trojan, Shadowsocks and SOCKS outbounds with TCP-based transports, including XHTTP, WebSocket, gRPC and HTTPUpgrade. Android 550+, Windows/Linux 303+ and Apple 3.0.30 (416)+ also support WireGuard/AmneziaWG at the entry, intermediate and exit positions, including mixed chains. Each WireGuard hop uses an isolated userspace stack. A single-server balancer with the same server as its fallback is accepted; its routing rules are preserved and remapped to the chain. Genuine multi-server cascades, a different balancer fallback, Hysteria2/TUIC and unsupported transport dependencies are refused with a specific explanation. WireGuard profiles must have one peer; reusing the same client key with different AmneziaWG obfuscation settings in one chain is refused rather than silently applying the wrong settings. The “Remove DNS and routing rules from all hops after entry” checkbox is enabled by default. The first server in connection order owns DNS, geo rules and geo database sources; rules targeting its proxy are remapped to the full chain. DNS and routing policies of later hops are removed only in the generated snapshot. Turning the checkbox off rejects conflicting later policies instead of silently discarding them.

A chain is a separate local configuration snapshot. Source subscriptions and the active VPN are not changed; later source updates do not rebuild the snapshot. The chain does not switch directly to its destination when a hop fails. Existing application routing preferences still apply. If any source is protected, the chain remains protected. A ready chain can be sent from the phone to tvOS/Android TV through existing pairing: the complete configuration is transferred, with protected chains encrypted, and then selected using the remote.



### User-created automatic server selection

Android 551, Windows/Linux 304 and Apple 3.0.31 (417) add **Servers → ⋮ → Create profile → Automatic server selection**. This is a separate user-created profile; it is never inserted into every subscription automatically. Choose all servers of one subscription, all subscriptions, or favorites; set a name and a check interval of 1, 5, 15, 30 or 60 minutes (default 15). The source follows subscription updates. The fastest responding candidate among the completed connection checks is selected. Unresponsive candidates are excluded; no direct-connection fallback is added.

The selected server keeps its complete configuration and its subscription’s DNS, routing profile, geo database sources and provider settings. Candidate rules are not flattened into one shared balancer. The actual selected server name appears under the Auto profile while connected; protected endpoint addresses stay hidden. On Android and desktop periodic checks run in the background process and reconnect when a different server is selected. Apple performs bounded sequential checks before tunnel startup; the configured interval starts a fresh tunnel session for another selection, including when the app is closed. A large list is scanned in turns to bound startup work on Apple.

The chain builder is also in **Servers → ⋮ → Create profile → Server chain**. Chain and Auto forms have a pinned **Save** action and an **Add to favorites** checkbox, enabled by default. On Android 552 and newer, Save and Add to favorites are pinned at the top of both editors. Native window insets reserve the system navigation area and keyboard; the form body scrolls independently. A chain is a saved snapshot; an Auto profile refers to its live source list. User-created Auto profiles cannot be inserted as fixed hops in a chain. Android TV exposes the constructors in the server menu; Apple TV offers a Create profile menu and can use ready-made chains.


<a id="windows-companion-import"></a>

### Automatic subscription import from a companion file (Windows)

Starting with Windows 305, place `subscriptions.txt`, `subscriptions.json`, or `subscriptions.conf` beside the SMProxy installer or the installed `SMProxy.exe`. Setup copies companion files beside the installed executable. Import happens when the application next starts, for the Windows user running it; setup itself does not connect to subscription servers. Installing without launching leaves import until the first launch.

`subscriptions.txt` can contain one subscription URL per line (HTTP, HTTPS, or an SMProxy link), a Base64-encoded link/list with or without `base64:`, or a server list. A server list stays a single group. JSON and WireGuard/AmneziaWG configuration files use the regular import parser. Use UTF-8; a BOM is accepted. The maximum is 4 MiB per file. Only these three names are read; other neighboring files are ignored.

Successful entries are recorded separately for each Windows user and are not imported again on restart, even if the user later deletes the imported subscription. New entries in a changed file are imported; failed entries are retried on the next launch. Existing subscriptions with the same stored source are skipped. Imports show the usual success or error messages. Source files are not deleted. Do not distribute a file containing private subscription links or keys to unintended recipients.


### Automatic selection progress and cancellation (Android 553, desktop 306, Apple 418)

The + button imports subscriptions and servers. User-created Auto and chain profiles are in Servers → ⋮ → Create profile, hidden when no subscriptions exist. Tapping outside the menu closes it. Apple TV offers Auto creation and supports imported ready-made chains.

During initial Auto selection, the app shows how many candidates were checked and offers Cancel. Startup checks are sequential, stop after three successful responses or a 25-second check window, and choose the lowest measured latency among completed checks. An in-flight native network call may finish after the window; cancellation prevents it from starting a tunnel. Source traversal rotates between checks. This is not a guarantee of finding the fastest server across the entire source on each attempt. The selected server keeps its original DNS, routing and geo sources.


### Connection status after selecting a server

From Android554 and Apple3.0.33 (419), choosing a server in the list returns to Home, where the connection button and actual connection state are visible. Selecting a server does not change favorites or silently start a disconnected VPN; an existing connection still switches using the previous reconnect flow. Android returns the Home list to its top. Apple TV returns focus to the connection control. Desktop307 keeps both panels and shows the active/connecting server status next to the list; choosing a server reveals the top of the connection panel.


### Android: restricting VPN access to selected apps

From Android 555, “Prevent other apps from using VPN” is available in the selected-apps-only routing mode. It is **off by default**, including after upgrading. Android 10 or later is required. Reconnect to apply changes. The restriction is inactive in all-apps mode, bypass mode, with an empty selection, and in proxy-only run mode.

When enabled, connection ownership is checked against the selected app UIDs and SMProxy’s own UID before accepting TUN traffic and local TCP/UDP proxy traffic, including provider-configured internal proxy hops. Unselected or unidentified connections are rejected. Apps outside the VPN can still use their normal direct Internet connection; this is not a device-wide Internet firewall. Shared-UID packages cannot be distinguished. VPN sharing, unidentified/system traffic and ICMP forwarding may stop working with this opt-in restriction. Turn it off if needed. Provider routing, DNS, QUIC blocking and chain configuration are not rewritten. Backups preserve the setting; older backups restore it as off.


### Pausing update downloads (Windows/Linux)

From Windows/Linux 309, clicking the download button again on Home or in Settings pauses the transfer. Resume continues the download. Settings also offers cancellation, including while paused. Downloading does not change VPN state; subsequent installation restarts the app and interrupts the tunnel, so connections using it may drop.

Subscription updates show the subscription name. For the internal SMProxy placeholder that was not set by the user, Android 556 and Windows/Linux 309 show “Updating subscription server list…”. Protected subscription addresses are not revealed as a fallback name.


Android 556 and iOS/macOS 3.0.34 (420) keep the main connection controls in place as connection progress, cancellation and the session timer appear. Route names use reserved space.


## AnyTLS and Xray 26.11.9

AnyTLS uses SMProxy’s Xray 26.11.9 core. Available in Android 3.0.1 (557+) Internal testing, Android APK 558+, Apple 3.0.35 (421+) TestFlight, and Windows/Linux 2.0.2 (310+). Earlier binaries do not gain this protocol automatically; the public App Store and Google Play production versions may still use an earlier core.

`anytls://PASSWORD@vpn.example.com:443/?sni=vpn.example.com&insecure=0#AnyTLS`

The default port is 443. Percent-encode special characters in the password and name. `sni` sets the TLS server name; an IP literal does not send SNI. Certificate verification is enabled by default; only an explicit `insecure=1` disables it for this AnyTLS server. Existing certificate pinning, ALPN, ECH and fingerprint fields remain in `streamSettings.tlsSettings`.

AnyTLS is a normal `protocol: "anytls"` outbound. Its `settings` contain `address`, `port`, `password`, `idleSessionCheckInterval` (default `30s`), `idleSessionTimeout` (default `30s`), `minIdleSession` (default 0), and optional `clientMetadata` (empty by default). Session durations accept Go duration strings or numeric seconds; values must be nonnegative and no greater than 24 hours. `minIdleSession` is between 0 and 1024. Empty/zero durations select the defaults. Snake-case JSON aliases are accepted. The minimum idle count retains existing idle sessions; it does not establish new connections in advance.

URI extensions accept the same four optional session fields in camelCase, snake_case or kebab-case, e.g. `idle_session_timeout=45s&min_idle_session=2`. These extensions are SMProxy compatibility features; other clients need not recognize them.

```json
{
  "remarks": "AnyTLS",
  "outbounds": [{
    "tag": "proxy",
    "protocol": "anytls",
    "settings": {
      "address": "vpn.example.com",
      "port": 443,
      "password": "PASSWORD",
      "idleSessionCheckInterval": "30s",
      "idleSessionTimeout": "30s",
      "minIdleSession": 0,
      "clientMetadata": ""
    },
    "streamSettings": {
      "network": "tcp",
      "security": "tls",
      "tlsSettings": {"serverName": "vpn.example.com", "fingerprint": "chrome"}
    }
  }]
}
```

Place this complete object alongside AmneziaWG, VLESS, Trojan or other server objects in a subscription JSON array. DNS, routing rules and all outbounds of each full configuration are preserved; a configuration with several outbounds remains a single configuration, including its balancer/chain logic. Native Xray/SMProxy JSON is used, not an implicit conversion of arbitrary sing-box routing configurations.

Import supports direct URIs, subscription responses, Base64 with or without `base64:`, multi-server text lists, SMProxy `crypt1` envelopes, QR codes and configuration files. Protected imports remain protected. AnyTLS carries TCP and UDP-over-TCP v2, supports session reuse and server padding-scheme updates. Newest idle sessions are reused first.


### Geo database loading and cancellation

Android 558+, Apple 3.0.35 (421+) and Windows/Linux 310+ keep geo preparation cancellable. The normal network path (including an already working VPN) and physical-interface fallback are tried within a bounded request window. GeoIP and GeoSite load in parallel. Apple downloads before requesting a new VPN tunnel, preventing a tunnel from depending on its own unfinished network path. Cancelling connection preparation returns control immediately and prevents the old attempt from later starting the VPN.

A network failure preserves a valid original cached for that exact source. Bundled databases are used only when they contain the required categories; missing required geo rules produce an explicit error instead of silently changing routing. Updates never disable certificate verification for geo databases.


### Размер текста и активная подписка

В «Оформлении» можно изменить общий размер текста и отдельно размер подписей протоколов. По умолчанию названия подписок и серверов уменьшены на 10%, подписи протоколов — на 5%. Для названий подписок, названий серверов и протоколов предусмотрены отдельные настройки; общий размер текста регулируется независимо. Настройки названий доступны с Android 561, Apple 424 и Windows/Linux 312. Системное увеличение текста учитывается. Свёрнутая подписка, содержащая подключённый сервер, выделяется зелёной рамкой; при отключении VPN рамка исчезает. Доступно с Android 559, Apple 422 и Windows/Linux 311.


## Оформление — размеры текста подписки

Доступно с Android 562, Apple 3.0.35 (427), Windows/Linux 313. Все четыре размера регулируются независимо в диапазоне **60–120%**: общий текст карточки, названия подписок, названия серверов и подписи протоколов. Название выбранного сервера на главной также учитывает размер названий серверов. По умолчанию: общий текст — 100%, названия — 90%, протоколы — 95%.

Провайдер может передать эти значения в метаданных **только своей подписки**. Требуется **активный Provider ID**. Значения не записываются в общие настройки пользователя и не меняют другие подписки.

```http
s-fonts: {"text":80,"subscription-name":85,"server-name":80,"protocol":70}
```

В теле списка используется та же строка с префиксом `#s-fonts: `. Поддерживаются обычный ответ, список в Base64 и зашифрованные значения метаданных `crypt1`, как у остальных заголовков. Для панели провайдера тот же ключ передаётся в настройки панели провайдера.

| Поле JSON | Что меняет |
|---|---|
| `text` | Общий размер текста карточки и строк серверов этой подписки, включая сведения о трафике, сроке действия, обновлении и контакты |
| `subscription-name` | Название подписки |
| `server-name` | Названия серверов в списках и выбранного сервера на главной |
| `protocol` | Подписи протоколов и транспортов |

Все значения — **числа в процентах**, например `80`, а не `0.8` и не строка `"80"`. Разрешены 60–120 включительно. Неизвестные поля, неверный тип, значения вне диапазона и некорректный JSON игнорируются. Отсутствующее поле использует локальную настройку пользователя. `text` задаёт общий масштаб, остальные размеры дополнительно масштабируют соответствующую подпись. Системное увеличение шрифта сохраняется; размеры областей нажатия не уменьшаются.

После исчезновения `s-fonts` из ответа подписки её оформление возвращается к локальным настройкам, если значением не владеет панель провайдера. Для настройки панели провайдера действует общее правило владения: панель очищает только свои значения. При неактивном или отсутствующем Provider ID настройки провайдера не применяются.


## Оформление — плотность и отступы

Тема находится в начале раздела «Оформление». Кнопка «Сбросить размеры текста» возвращает общие размеры текста к стандартным значениям; «Сбросить отступы» находится над настройками плотности. Размер самого экрана настроек не меняется от этих ползунков. Значение применяется после отпускания ползунка. Сброс не удаляет подписки и не меняет параметры оформления, переданные активным провайдером для его подписки.

Доступно с Android 562, Apple 3.0.35 (427), Windows/Linux 314. Раздел **Настройки → Оформление → Плотность и отступы** содержит общие настройки всех карточек. Значения заданы в **dp**, логических единицах Android, которые масштабируются по плотности экрана; это не физические пиксели и не проценты размера шрифта.

Плотность: `compact` (компактная), `normal` (обычная, по умолчанию), `comfortable` (свободная). Выбор пресета сбрасывает отдельные отступы на значения этого пресета. Затем каждый отступ можно изменить независимо. «Сбросить отступы» возвращает обычный пресет.

| Параметр | Диапазон dp | Компактная / обычная / свободная | Что и зачем меняет |
|---|---|---|---|
| `card-padding-x` | 6–24 | 6 / 10 / 16 | Отступ слева и справа внутри шапки подписки: место между краем карточки и текстом/действиями |
| `card-padding-y` | 0–16 | 0 / 2 / 8 | Отступ сверху и снизу внутри шапки подписки |
| `info-gap` | 0–12 | 0 / 1 / 6 | Промежуток между строками контактов, трафика, срока действия и времени обновления |
| `server-padding-y` | 2–16 | 4 / 9 / 12 | Отступ внутри строки сервера над и под названием/протоколом |
| `server-gap` | 0–12 | 0 / 6 / 8 | Дополнительное расстояние между соседними строками серверов |
| `card-gap` | 0–24 | 6 / 10 / 16 | Дополнительное расстояние между карточками подписок |

Размеры шрифтов регулируются отдельно через `s-fonts`. Отступы не уменьшают области нажатия кнопок; строка сервера сохраняет минимум 48 dp, поэтому дальнейшее уменьшение отступа может перестать менять её высоту.

### Передача провайдером — `s-layout`

```http
s-layout: {"density":"compact","card-padding-x":8,"info-gap":2,"server-gap":0}
```

В теле подписки:

```text
#s-layout: {"density":"compact","card-padding-x":8,"info-gap":2,"server-gap":0}
vless://…
```

Поддерживаются обычный список, список целиком в Base64, зашифрованное значение `crypt1` и доставка через настройки панели провайдера. HTTP-заголовок главнее строки в теле. Требуется **активный Provider ID**; настройки применяются **только к этой подписке**, не записываются в общие настройки и не меняют соседние подписки.

Если провайдер передал `density`, сначала применяется этот пресет, затем отдельные числовые поля JSON. Если `density` не передан, основой служат общие настройки пользователя. Неизвестные поля игнорируются — объект можно расширять в будущем. Неверный тип, число вне диапазона и неверное имя пресета не применяются. При удалении параметра действуют общие правила владения заголовками: подписка снимает свои значения, панель — только свои. При неактивном провайдере используются локальные настройки. Единицы соответствуют платформе: Android — dp, iOS/macOS — pt, Windows/Linux — CSS px. На tvOS значения базовой сетки масштабируются в 1,5 раза, область фокуса строки — минимум 66 pt. Старые версии игнорируют этот необязательный параметр.

## About and Home statistics

**About** includes **GitLab** and **Release history** links. Release history opens in the app’s language; Apple TV shows QR codes to open the links on a phone.

Home does not reserve an empty statistics area while the VPN is disconnected. Connection progress and enabled statistics retain their own area during a connection; speed and session traffic are shown only when their respective settings are enabled.


### Server panel on Windows and Linux

Use **Hide servers** in the top bar to give the connection screen the full window width. The connection button and other content stay centered in the available area. **Show servers** remains visible in the top bar to restore the list. The app remembers this choice across launches. Importing a subscription opens the panel and scrolls to the imported group.


### Grouping URL subscriptions

Every subscription imported from an HTTP or HTTPS URL appears as a separate, refreshable subscription group, even when it contains only one server or has no panel title. This also applies to plain WireGuard / AmneziaWG responses, HTTP URLs and HTTPS with self-signed certificates allowed by the subscription certificate setting. Existing subscriptions are regrouped automatically without reimporting. A single server pasted directly or imported from a local configuration file stays in **My servers**; pasted multi-server lists remain separate groups. Use the arrow or double click / double tap on the header to fold the group.

## Ошибки подключения

Ошибка подключения остаётся в одной плашке внизу экрана и не блокирует управление. Новая ошибка заменяет предыдущую. Плашку можно закрыть вручную; при новой попытке подключения старая ошибка убирается. Текст содержит название подписки и сервера, протокол и транспорт. Адрес показывается только для открытых конфигураций; в закрытых конфигурациях адреса скрываются также в подробностях ошибки. Кнопка «Скопировать ошибку» копирует показанный текст. На tvOS вместо буфера обмена доступен QR-код.

Та же ошибка записывается в общий журнал приложения независимо от `loglevel` Xray, включая `none`. Скрытые адреса в этой записи не раскрываются.


## Windows window and Settings navigation {#windows-window-and-navigation}

Windows 2.0.2 (320) shows its window when launched, including at login. Launching again opens the running client and restores a minimized window. Login startup retains its 30-second delay; auto-connect waits for network readiness.

Returning from Exclusions or another settings subpage preserves the Settings scroll position and expanded groups. Setting values are reloaded to reflect changes made in subpages.

In Windows 2.0.2 (321), Auto-connect is in System, immediately below Launch at login. It is configured separately from login startup.
