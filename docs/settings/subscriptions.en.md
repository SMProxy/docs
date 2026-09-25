# Subscriptions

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

#### “My servers”

Servers added by a single link, a `.conf` file or a subscription URL whose panel never sent a name (`profile-title` / `s-title`) live in one panel, **My servers**, without a provider header. Once a panel has sent a name, that subscription stays a regular subscription even if a later refresh comes without the header. The panel folds and unfolds with the arrow or a double click / double tap on its header, like subscriptions.

Each row shows the server address without the port: for WireGuard / AmneziaWG next to the protocol (`AmneziaWG 3.1 | 5.183.191.229`), for the rest on a line under the name; it is omitted when the name already is the address. While connected to one of these servers the header says “Connected to <name>” (a name you gave yourself wins) with a small technical line underneath showing the host you are connected to. Importing a `.conf` file does not use the file name as the server name — the server is named by its host unless you type a name. (Android 473+, iOS/macOS/tvOS 2.0.17 (350)+, Windows/Linux 243+.)


🏷
Each server can carry a short caption from the provider, shown under its name in place of the protocol label (for example `Netflix / streaming` instead of `VLESS | TCP | Reality`). This only appears for subscriptions whose provider is active.
