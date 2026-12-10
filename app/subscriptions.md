# Subscriptions

**All platforms.**

| Setting | Default · what it does |
|---|---|
| **Automatic refresh** | on — Reloads your subscriptions in the background so new servers and expiry dates stay current |
| **Refresh interval** | 1 hour — How often that happens. Your value overrides whatever interval the provider suggested |
| **Refresh on open** | off — Checks subscriptions once when a new application process starts; returning from the background or tray does not trigger this option |
| **Collapsible subscriptions** | on — Lets you fold a subscription's server list in the main screen. Groups start expanded; which ones you collapsed is remembered |
| **Refresh all subscriptions** | — — Reloads everything right now, ignoring the interval |

A subscription is also refreshed regardless of these settings when it looks expired, so a renewal on the provider's side is picked up rather than reported as “expired”.

A subscription link may also point at a **plain WireGuard / AmneziaWG `.conf`** (any URL that returns the `[Interface]` / `[Peer]` text) — it is added as a single server and refreshed like any other subscription. *Android 449, iOS / macOS / tvOS 331, desktop 218 and later.*

#### “My servers”

Every subscription imported from an HTTP or HTTPS URL appears as a separate, refreshable subscription group, even when it contains only one server or has no panel title. This also applies to plain WireGuard / AmneziaWG responses, HTTP URLs and HTTPS with self-signed certificates allowed by the subscription certificate setting. Existing subscriptions are regrouped automatically without reimporting. A single server pasted directly or imported from a local configuration file stays in **My servers**; pasted multi-server lists remain separate groups. Use the arrow or double click / double tap on the header to fold the group.

Each row shows the server address without the port: for WireGuard / AmneziaWG next to the protocol (`AmneziaWG 3.1 | 5.183.191.229`), for the rest on a line under the name; it is omitted when the name already is the address. While connected to one of these servers the header says “Connected to <name>” (a name you gave yourself wins) with a small technical line underneath showing the host you are connected to. Importing a `.conf` file does not use the file name as the server name — the server is named by its host unless you type a name. (Android 473+, iOS/macOS/tvOS 2.0.17 (350)+, Windows/Linux 243+.)


🏷
Each server can carry a short caption from the provider, shown under its name in place of the protocol label (for example `Netflix / streaming` instead of `VLESS | TCP | Reality`). This only appears for subscriptions whose provider is active.

## Filter servers by protocol

On the **Subscriptions** screen, choose **All protocols** or one of the protocols present in your saved subscriptions and personal servers. The list of choices updates when subscriptions are added, refreshed or removed. **WireGuard** and **AmneziaWG** are separate categories; all AmneziaWG versions share one category. Provider captions do not change a server’s protocol category.

The protocol filter combines with text search and shows a matching-server count. Subscription groups with no matches are hidden from these results. Filtering only changes the displayed list: it does not remove servers, change favorites, switch the selected server or disconnect the VPN. If the selected category disappears after a refresh/removal, the filter returns to **All protocols**. Importing a subscription or server clears the filter so the imported item is visible.

Available on iOS/iPadOS, macOS and tvOS **3.0.26 (412)**, Android/Android TV **544**, and Windows/Linux **297**. TV interfaces provide protocol selection next to the server list. Server protocol/transport/security labels use compact badges; provider-supplied descriptions retain their text.


### Filter servers by transport

From iOS/iPadOS, macOS and tvOS **3.0.27 (413)**, Android/Android TV **546**, and Windows/Linux **298**, a separate **All transports** filter appears beside the protocol filter. It lists only transports present in the currently selected protocol (or all saved servers when no protocol is selected). For example, choose **VLESS → XHTTP** to distinguish it from **VLESS → TCP**. VLESS is the proxy protocol, XHTTP is the transport, and REALITY/TLS are connection security settings.

Transport aliases are combined: RAW/TCP → TCP, SplitHTTP/XHTTP → XHTTP, WS/WebSocket → WebSocket and GUN/gRPC → gRPC. WireGuard and AmneziaWG use UDP; Hysteria2 and TUIC use QUIC. Filters combine with search and the server count. If a selected transport becomes unavailable after changing protocol or updating subscriptions, it resets to **All transports**. Importing an item clears both filters. Filtering does not change saved connection settings or favorites.

From iOS/iPadOS, macOS and tvOS **3.0.28 (414)**, Android/Android TV **547**, and Windows/Linux **300**, matching groups initially open when a protocol, transport or search query is selected. You can then collapse or reopen individual subscriptions and the personal-server group while keeping the filter active. The matching-server count still includes collapsed results. Changing the filter or query opens the matching groups again. This temporary filtered-list state does not change how groups are collapsed in the normal list.


### tvOS server selection and subscription refresh

On tvOS 3.0.26 (412), **Selected** has a cyan outline; **Connected** uses a green status based on the configuration actually running in the VPN extension. Selection is matched by ID or configuration, so a refreshed subscription assigning new server IDs does not remove the selection marker. Remote-control focus is separate from these statuses.

Refreshing a subscription shows a pinned progress banner and a spinner on its refresh button until completion. The subscription header also shows the last successful update date and time. A separate message reports success or failure; a failed request does not advance the successful-update timestamp.


## Server names

Server names stay on one line. Long names automatically shrink to fit the available width, down to 70% of the normal font size. Short names keep their normal size; names that still do not fit at the minimum size end with an ellipsis. The font returns to its normal size when more space becomes available.

*iOS / macOS / tvOS 2.0.33 (366), Android 496, Windows / Linux 255+.*

## Share a configuration or an individual server

On iOS, iPadOS, macOS and Android, open **View config** from the subscription or server menu, then select **Share**. A single server link such as `vless://` is sent as text; a multiline configuration is attached as a text file. The entire configuration is exported even when the preview only shows its beginning.

On Android TV, the same action displays a local-network download address. On Windows and Linux, **Share configuration** opens a Save dialog; attach the saved file in your messenger or email. Individual servers also have a sharing action in their row menu (on Apple, a server link uses **Share link**).

Sharing a subscription link remains a separate action. Configurations hidden by the provider cannot be viewed or exported.

*Available from iOS / iPadOS / macOS 2.0.42 (378), Android 505 and Windows / Linux 261.*

## Favorite servers and the Connection tab

On iOS, iPadOS, macOS and Android phones/tablets, stars control what appears on the **Connection** tab. **Subscriptions** always contains the full catalog; changing a star does not remove a server from that tab. Search and the collapse arrow work independently of favorites.

- A subscription's star selects all its servers. Tap it again to clear that selection.
- If all servers are selected, removing the star from one server keeps the others selected and clears the subscription's overall star.
- Selecting every server individually also marks the overall subscription star.
- Connection keeps the current or last selected server visible even without a star. Removing the last individual star never expands the whole subscription.
- The **My servers** overall star works the same way. Identical servers in different subscriptions have independent favorites.

Double-click/double-tap the subscription name or use its collapse arrow to fold the list. Star buttons do not collapse it.

*Favorites fixes: iOS / iPadOS / macOS 2.0.43 (379), Android 507.*

## Reconnect after a subscription update

Open **Settings → Subscriptions** and use **Reconnect when the server changes**. It is enabled by default on every platform. After a successful subscription update, the app reconnects an active VPN if the connected server’s connection settings change, for example its address, port or credentials.

Changes to the name, description, traffic counters or JSON key order do not require reconnection. A disconnected VPN is never started by this feature. A removed server or ambiguous matching names do not cause another server to be selected automatically. Disconnecting or selecting another server during the update cancels reconnection of the old connection.

A provider can override the switch for its subscription using `s-reconnect-on-update`. Without the header, the app setting applies. Available since Apple 3.0.2 (385), Android 3.0.1 (514), Windows/Linux 2.0.2 (267).

### Server chain builder

From Android 550, Windows/Linux 303 and Apple 3.0.30 (416), profiles with automatic route selection show the last actually used candidate below the active profile name. The label updates when the route changes. Probe, API and DNS records are excluded; latency results and byte counters are not used to guess a winner. Before accepted traffic is observed, the UI shows “Waiting for route”. If the source configuration disables access logging, the app does not force logging or invent a selected server. Protected endpoint addresses and internal outbound tags are not exposed; a safe server name or numbered node and its protocol/transport are shown instead. This describes provider-defined automatic routing. User-created Auto profiles are a separate feature from Android 551, desktop 304 and Apple 417.

Supported from Android 549, Windows/Linux 302 and Apple 3.0.29 (415). Apple availability depends on App Store or TestFlight review; an uploaded build is not necessarily available to all users.

The chain button beside Add opens a constructor on Android, iOS/iPadOS, macOS and Windows/Linux. Select 2–8 servers, move them into connection order and save a named profile. Entry is the first server; Exit is the last. The local map follows that order and fits the selected countries. If a country or flag is present in the server name, it is used first; otherwise the app resolves the server address and looks up that IP using the same GeoIP service as Connection check. This is the selected server IP, not the current VPN exit IP. Only the IP is sent to the GeoIP endpoint, without subscription URLs, passwords or keys. Results are cached; an unavailable country is shown as unknown and does not prevent saving.

The constructor supports ordinary Xray VLESS, VMess, Trojan, Shadowsocks and SOCKS outbounds with TCP-based transports, including XHTTP, WebSocket, gRPC and HTTPUpgrade. Android 550+, Windows/Linux 303+ and Apple 3.0.30 (416)+ also support WireGuard/AmneziaWG at the entry, intermediate and exit positions, including mixed chains. Each WireGuard hop uses an isolated userspace stack. A single-server balancer with the same server as its fallback is accepted; its routing rules are preserved and remapped to the chain. Genuine multi-server cascades, a different balancer fallback, Hysteria2/TUIC and unsupported transport dependencies are refused with a specific explanation. WireGuard profiles must have one peer; reusing the same client key with different AmneziaWG obfuscation settings in one chain is refused rather than silently applying the wrong settings. The “Remove DNS and routing rules from all hops after entry” checkbox is enabled by default. The first server in connection order owns DNS, geo rules and geo database sources; rules targeting its proxy are remapped to the full chain. DNS and routing policies of later hops are removed only in the generated snapshot. Turning the checkbox off rejects conflicting later policies instead of silently discarding them.

A chain is a separate local configuration snapshot. Source subscriptions and the active VPN are not changed; later source updates do not rebuild the snapshot. The chain does not switch directly to its destination when a hop fails. Existing application routing preferences still apply. If any source is protected, the chain remains protected. A ready chain can be sent from the phone to tvOS/Android TV through existing pairing: the complete configuration is transferred, with protected chains encrypted, and then selected using the remote.



### User-created automatic server selection

Android 551, Windows/Linux 304 and Apple 3.0.31 (417) add **Subscriptions → ⋮ → Create profile → Automatic server selection**. This is a separate user-created profile; it is never inserted into every subscription automatically. Choose all servers of one subscription, all subscriptions, or favorites; set a name and a check interval of 1, 5, 15, 30 or 60 minutes (default 15). The source follows subscription updates. The fastest responding candidate among the completed connection checks is selected. Unresponsive candidates are excluded; no direct-connection fallback is added.

The selected server keeps its complete configuration and its subscription’s DNS, routing profile, geo database sources and provider settings. Candidate rules are not flattened into one shared balancer. The actual selected server name appears under the Auto profile while connected; protected endpoint addresses stay hidden. On Android and desktop periodic checks run in the background process and reconnect when a different server is selected. Apple performs bounded sequential checks before tunnel startup; the configured interval starts a fresh tunnel session for another selection, including when the app is closed. A large list is scanned in turns to bound startup work on Apple.

The chain builder is also in **Subscriptions → ⋮ → Create profile → Server chain**. Chain and Auto forms have a pinned **Save** action and an **Add to favorites** checkbox, enabled by default. On Android 552 and newer, Save and Add to favorites are pinned at the top of both editors. Native window insets reserve the system navigation area and keyboard; the form body scrolls independently. A chain is a saved snapshot; an Auto profile refers to its live source list. User-created Auto profiles cannot be inserted as fixed hops in a chain. Android TV exposes the constructors in the add menu; Apple TV offers a separate Auto action and can use ready-made chains.


<a id="windows-companion-import"></a>

### Automatic subscription import from a companion file (Windows)

Starting with Windows 305, place `subscriptions.txt`, `subscriptions.json`, or `subscriptions.conf` beside the SMProxy installer or the installed `SMProxy.exe`. Setup copies companion files beside the installed executable. Import happens when the application next starts, for the Windows user running it; setup itself does not connect to subscription servers. Installing without launching leaves import until the first launch.

`subscriptions.txt` can contain one subscription URL per line (HTTP, HTTPS, or an SMProxy link), a Base64-encoded link/list with or without `base64:`, or a server list. A server list stays a single group. JSON and WireGuard/AmneziaWG configuration files use the regular import parser. Use UTF-8; a BOM is accepted. The maximum is 4 MiB per file. Only these three names are read; other neighboring files are ignored.

Successful entries are recorded separately for each Windows user and are not imported again on restart, even if the user later deletes the imported subscription. New entries in a changed file are imported; failed entries are retried on the next launch. Existing subscriptions with the same stored source are skipped. Imports show the usual success or error messages. Source files are not deleted. Do not distribute a file containing private subscription links or keys to unintended recipients.


### Selection progress and profile creation

On Android 553, Windows/Linux 306 and Apple 3.0.32 (418), + imports subscriptions and servers. Create Auto and chain profiles under Subscriptions → ⋮ → Create profile. The action is hidden without subscriptions; clicking outside closes the menu. Apple TV offers Auto creation and supports ready-made chains.

Initial selection shows checked candidates and offers Cancel. Sequential checks stop after three successful responses or a 25-second window. The lowest latency among completed checks wins; the entire source is not necessarily tested on every attempt. An in-flight network call may finish later, but a cancelled attempt cannot start a tunnel. Source traversal rotates between checks. The chosen server keeps its DNS, routing and geo sources.


### Connection status after selecting a server

From Android 554 and Apple 3.0.33 (419), choosing a server opens Connection with the connection status. Android scrolls to the connection control; Apple TV focuses it. Windows/Linux 307 also show the connection state and selected server above the list. Selection does not change favorites or automatically start a disconnected VPN. Existing switching behavior is preserved while connected.

Automatic refresh uses one deadline per subscription, measured from completion of its last attempt, including a failed attempt. The subscription’s `profile-update-interval` takes priority; otherwise the app interval applies. Launch refresh, background workers, timers and automatic connection do not bypass this deadline. A manual refresh can run earlier and restarts the interval when it finishes. If the selected subscription is due for refresh at startup, automatic connection waits for that refresh and uses the updated server configuration. Other subscriptions do not delay the connection. Failed refreshes retain the saved configuration; the displayed update date still refers to the last successful update.

## Import a configuration file or an image with a QR code

In **Add configuration**, choose **Config file or image with a QR code**. Select one `.conf`, `.json` or `.txt` configuration file, or an image containing a QR code. You can also drag a file into the existing import dialog where the platform supports file dragging.

Text configurations use UTF-8 and are limited to 512 KiB. QR images can be up to 20 MiB; PNG and JPEG are the most portable choices, and other image formats depend on system support. The image is processed locally. Use an image with one QR code. An unreadable image or a missing/ambiguous code produces an error; data is never truncated.

The file text or decoded QR payload appears in the same input field. Review it, optionally enter a name, then select **Add**. Links, subscriptions, Base64 and protected/device-bound links continue through the ordinary importer with the same checks. A file name does not replace the server's own name.

On phones and computers, **View config → Show QR code** exports an open single link. Protected configurations are not exposed. A generated QR supports up to 2300 UTF-8 bytes; larger configurations remain available through Copy or file sharing. Apple TV receives configurations through the existing phone-to-TV pairing flow: import the file or QR image on your phone, then send the configuration to the TV.


## Filter servers by country

Choose **All countries** before the protocol and transport filters. Countries are recognised from flags, Russian or English country names in the server name or provider description. No endpoint IP lookup is performed. **No country** shows servers without a recognised country; they remain visible under All countries.

The filters work in order: **Country → Protocol → Transport**. Protocol choices come from the selected country, and transport choices from that country and protocol. An unavailable selection resets after a subscription refresh or change of the preceding filter. Search and matching-server counts still apply. Importing an item clears the filters. Filtering only changes the list; it does not switch, stop or restart the current VPN.

Available in Apple **3.0.73 (508)**, Android/Android TV **657**, Windows/Linux **2.0.77 (429)** and browser extension **0.1.7**. In the extension the same controls apply to saved servers and, in app mode, servers supplied by a compatible SMProxy client.


## Transfer to SMProxy Lite

SMProxy Lite 1.0.1 (10) can copy saved subscriptions from the ordinary SMProxy on the same device at its first successful launch. Existing Lite subscriptions take priority and are not overwritten. The copy is performed once; later changes are independent. If the original app and its shared data were removed before Lite was installed, import a link or backup instead. Active VPN state, automatic connection settings and diagnostic consent are not copied.
