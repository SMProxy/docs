# SMProxy — App Settings & System Requirements (content source)

> Source content for smproxy.io. This file documents the **app's own settings** — the toggles a user controls inside SMProxy — and the **operating system requirements** per platform. It deliberately does **not** cover subscription response headers or provider-side controls; those live in `DEVDOCS.md` (section 4 onwards).
>
> Build this into the site (Claude Design) as a new **"Settings & Requirements"** section, or fold it into an existing user-facing docs area — whichever fits the current information architecture better. Everything below reflects what the apps actually do today.

---

## 1. What is configured where

SMProxy has two independent layers of configuration, and they should not be confused:

| Layer | Controlled by | Documented in |
|---|---|---|
| **Subscription / routing / branding** | The **provider**, via subscription response headers and the config body | `DEVDOCS.md` |
| **App settings** | The **user**, in the app's Settings screen | this document |

The provider's configuration always owns routing, chains, balancers and DNS rules. App settings only adjust how the **client** behaves around that configuration.

---

## 2. Connection settings

### Run mode — VPN or proxy only
*Android, Windows, Linux.*

| Mode | Behaviour |
|---|---|
| **VPN** (default) | A system tunnel captures **all** device traffic. |
| **Proxy only** | **No tunnel is created.** The app only runs local SOCKS/HTTP proxies; only apps explicitly pointed at those ports go through the connection. |

Proxy-only mode is useful when another VPN or an MDM profile already owns the system VPN slot, or when only one application should be routed.

Proxy-only mode requires SOCKS or HTTP (below) to be enabled — otherwise there would be nothing to connect to, and the app refuses to start with an explanatory message rather than showing a misleading "connected" state.

> **Not available on iOS, tvOS and macOS.** On Apple platforms the Xray core runs inside a Network Extension, which the system only keeps alive together with a VPN tunnel — remove the tunnel and there is no process left to hold a local port. iOS additionally gives apps no way to set a system proxy. Local SOCKS/HTTP proxies **do** work on Apple platforms, but only while the tunnel is up (section 3).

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

> On **Windows** this requires the signed build — see section 6.
> Not available on iOS and tvOS: the system does not permit apps to launch themselves.

---

### WireGuard / AmneziaWG: "server is not answering the handshake"

When a WireGuard or AmneziaWG tunnel is up but the server stays silent, the main screen shows a banner: *"The server is not answering the handshake — still retrying."* It appears about 20–30 seconds after connecting, keeps retrying in the background, and disappears on its own as soon as real traffic starts flowing (or when you disconnect / switch servers). The check is passive — the app only reads its own traffic counters and never sends probe requests.

If the banner never goes away, the tunnel will not work: the keys, Endpoint, and AmneziaWG obfuscation parameters must match the server exactly — contact your provider. All platforms.

## 3. Local proxy

*All platforms.* Both proxies listen on `127.0.0.1` only — never on the local network.

| Setting | Default | Notes |
|---|---|---|
| **SOCKS5 proxy** | off | Port **1080** |
| **HTTP proxy** | off | Port **8080** |
| **Username / password** | empty | One credential pair, shared by both. Both fields must be set for authentication to apply; leave empty for no authentication. |

Ports are configurable and persist when the proxy is toggled off. Defaults sit outside the `10808–10810` range on purpose, because subscription configs commonly use those ports for internal chain hops — a collision would silently drop the inbound.

On Apple platforms these proxies exist only while the tunnel is connected.

---

## 3a. DNS

*All platforms.* These live in their own **DNS** section in Settings — they apply in ordinary
VPN mode too, not only when the local proxy is in use.

### Local DNS
*All platforms.* Default **off**, port **10853**.

Resolves DNS inside the tunnel instead of through the system resolver. A subscription's own DNS section always takes precedence.

### DNS leak protection
*All platforms.* Default **on**.

Captures every DNS query the OS or an app makes (ports 53 and 853) into the tunnel, so lookups can't slip out to your ISP's resolver over the physical connection. Leave it on unless a specific setup needs the system resolver reachable directly.

### DNS‑over‑HTTPS (DoH)
*All platforms.* Default **off**.

Resolves DNS over an encrypted HTTPS connection (dnsforge.de by default) instead of plaintext UDP, so the network can't read or tamper with your lookups. You can point it at any DoH endpoint. The query is sent through the tunnel, not the physical network. A subscription's own DNS section always takes precedence; a provider can also enable DoH via a subscription header, and your toggle overrides it locally.

### Fallback DoH resolvers
*All platforms.* Default **off**.

If the resolver your provider specified doesn't answer, the address is looked up through a small built-in list instead (dnsforge.de, 42l.fr, ffmuc.net and others — all reachable without censorship and known to work with the app). With this off, a resolver that doesn't answer simply falls back to your system DNS.

Turn it on if your network blocks the resolver your provider uses.

**Which resolver is used, in order:** the provider's `s-resolve` header → the `RemoteDNSDomain` field of the active routing profile → your own setting → the built-in fallback list (if enabled) → your system DNS.

---

## 3b. Subscriptions

*All platforms.*

| Setting | Default | What it does |
|---|---|---|
| Automatic refresh | **on** | Reloads your subscriptions in the background so new servers and expiry dates stay current |
| Refresh interval | **1 hour** | How often that happens. Your value overrides whatever interval the provider suggested |
| Refresh on open | **off** | Also reloads every subscription each time you open the app |
| Collapsible subscriptions | **on** | Lets you fold a subscription's server list in the main screen. Groups start expanded; which ones you collapsed is remembered |
| Refresh all subscriptions | — | Reloads everything right now, ignoring the interval |

A subscription is also refreshed regardless of these settings when it looks expired, so a renewal on the provider's side is picked up rather than reported as "expired".

Each server can carry a short caption from the provider shown under its name in place of the protocol label (for example `Netflix / streaming` instead of `VLESS | TCP | Reality`). This only appears for subscriptions whose provider is active.

---

## 3c. Routing rules (exclusions)

*All platforms.*

Decides which traffic goes through the tunnel and which goes straight out. Three modes:

| Mode | What it does |
|---|---|
| **Off** | Everything goes through the tunnel. The provider's own routing rules still apply |
| **Bypass list** | Everything goes through the tunnel **except** the entries you list — those go direct |
| **Only list** | **Only** the entries you list go through the tunnel; everything else goes direct |

Two kinds of entry:

- **Domain** — a hostname pattern (see below)
- **IP / CIDR** — a single address (`1.2.3.4`) or a subnet (`10.0.0.0/8`). One field takes both

### Domain patterns — how they actually match

⚠️ **`*.example.com` does NOT work.** Wildcards are not part of the syntax; the asterisk is treated as a literal character and the rule silently never matches. This is the single most common mistake, because the wildcard form looks like it should work.

The entry is passed to the routing engine as-is, and it understands four forms:

| You write | What it matches |
|---|---|
| `example.com` | **Substring** — matches `example.com` and `sub.example.com`, but also `notexample.com.somewhere.net` |
| `domain:example.com` | The domain **and all its subdomains** — this is what people mean by `*.example.com` |
| `full:example.com` | **Exact match only**, no subdomains |
| `regexp:^.*\.example\.com$` | A regular expression |

**In short:** to cover a domain together with its subdomains, write `domain:example.com`. Plain `example.com` usually works too — it's a substring search, so subdomains are included — but it can match unrelated hosts that happen to contain that string.

Regular expressions are supported via the `regexp:` prefix, though for the subdomain case they are unnecessary.

### What is always tunnelled

Regardless of mode, two things are forced through the tunnel: the app's own service domains and the hosts of your subscriptions. Otherwise a subscription refresh would go out over the direct connection, and providers that filter by tunnel address would simply refuse to hand over the config.

Changing the mode or the list requires reconnecting — the app says so rather than silently restarting the tunnel.

---

## 3d. Routing profiles

*All platforms.* Default: **off** (none selected).

A **routing profile** is a complete rule set — what goes straight out, what goes through the tunnel and what is blocked, plus optional DNS. Where *Exclusions* above are a short list of addresses you maintain by hand, a profile is a ready-made set, usually supplied by your provider.

**Where profiles come from.** You import one by a link (`smproxy://routing/…`, from a message or a QR code), or it arrives with your subscription. A profile is only *added* to the list — switching it on stays your decision.

**Choosing one.** Settings → Routing → *Routing profiles*: pick a profile, or **Off** to use none. A profile marked ↻ updates itself from its source on its own schedule.

**Per subscription.** A subscription can use its own profile regardless of the global choice — set it while editing that subscription:

| Choice | Effect |
|---|---|
| *Use the global one* | The profile selected in Settings applies (default) |
| *Do not apply* | No routing at all for this subscription, even if a global profile is on |
| A profile name | That profile applies whenever you connect to this subscription's servers |

Exclusions keep working independently of profiles.

---

## 4. Censorship bypass

### TLS fragmentation
*All platforms.* Default **off**.

Splits the TLS handshake so DPI systems cannot match the SNI in a single packet. Parameters:

| Parameter | Default | Meaning |
|---|---|---|
| Packets | `tlshello` | Which packets to fragment |
| Length | `50-100` | Fragment size range, bytes |
| Interval | `10-20` | Delay between fragments, ms |
| Max split | *(empty)* | Optional cap on the number of fragments |

A provider can enable fragmentation for its own users via a subscription header (or via a check-in response). **The provider's value takes precedence over this toggle** — including when the provider turns fragmentation off; your own switch applies only when the provider sends nothing. That is deliberate: these parameters have to match what the server expects. Defaults suit most blocking setups — change them only if a specific network needs it.

### Noise packets
*All platforms.* Default **off**.

Sends junk data before the handshake so DPI cannot recognise the start of the connection. Works alongside fragmentation — the two use the same egress and do not conflict.

| Parameter | Default | Meaning |
|---|---|---|
| Type | `rand` | Junk content: `rand`, `str` or `hex` |
| Packet | `50-100` | Junk packet size range, bytes |
| Delay | `10-20` | Delay before the handshake, ms |

⚠️ As with fragmentation, **the provider's setting takes precedence over yours** — including when the provider turns it off. That is deliberate: noise has to match what the server expects. The same order applies to all four bypass features (`s-fragment`, `s-noise`, `s-dns`, `s-resolve`).

### Server address over DoH
*All platforms.* Default **off**.

Looks up the server's address over HTTPS **before** connecting. Use it where the local DNS returns a forged answer for the server's domain — without it the app would get a wrong address and never connect.

| Parameter | Default | Meaning |
|---|---|---|
| DoH resolver | dnsforge.de | Which resolver to ask |
| Resolver IP | *(empty)* | Address of the resolver itself, for networks where even its domain is poisoned |

If the resolver does not answer within a second and a half, the normal lookup is used — the setting can only help, never block a connection. The provider's setting takes precedence over yours.

---

## 4a. Multiplexing

Multiplexing carries several logical connections over one physical connection to the server. It can reduce handshake overhead, but it is not automatically better — leave both toggles off unless you have a reason.

**Mux and XMUX are independent mechanisms**, which is why there are two switches. Turning Mux off does not disable XMUX, and vice versa.

### Mux
*All platforms.* Default **off**. Works with any transport.

| Parameter | Default | Meaning |
|---|---|---|
| TCP connections | `8` | Concurrent streams per connection (−1 to 1024) |
| XUDP connections | `8` | Concurrent UDP streams (−1 to 1024) |
| QUIC handling | `reject` | What happens to QUIC inside the Mux tunnel: `reject` / `allow` / `skip` |

### XMUX
*All platforms.* Default **off**. **Applies only to the XHTTP transport** — on any other transport it does nothing.

| Parameter | Default | Meaning |
|---|---|---|
| Streams per connection | `16-32` | How many streams share one HTTP connection (a range is valid) |
| Max connections | `0` | Upper bound on connections; `0` means unlimited |

If the subscription specifies its own multiplexing settings, those always take precedence over these toggles.

---

## 5. Privacy, data and appearance

### Diagnostics
*iOS, tvOS, macOS only.* Default **off** — explicit opt-in.

Apple platforms ask for consent before sending any diagnostic check-in. This gate is intentionally Apple-only, to satisfy App Store requirements.

### Traffic statistics
*All platforms.* Default **off**. Counts uploaded/downloaded bytes locally. Nothing is transmitted.

### Signature check
*All platforms.* Default **off**. Requires subscriptions to carry a valid provider signature; unsigned subscriptions are rejected.

### Logs
Logs are grouped into separate tabs — **connections**, **subscriptions** and **statistics** (plus per-connection core logs) — each viewable, copyable and clearable in the app. Logs are trimmed automatically (oldest entries first) and never grow without bound. Nothing is uploaded.

Every individual log has its own actions, so you don't have to wipe everything to get rid of one entry:

| Action | What it does |
|---|---|
| Copy | Puts the log text on the clipboard |
| Share | Hands the log to the system share sheet as a `.log` file, so you can send it via any app — messenger, mail, cloud storage. On Windows and Linux there is no share sheet, so it saves the file wherever you choose instead |
| Clear this log | Deletes just this one log, leaving the rest untouched |

Sharing sends a file rather than pasted text, so long logs arrive as an attachment instead of an unreadable wall of text. Logs are shared only when you choose to — the app never sends them anywhere on its own.

### Theme
*All platforms.* System (default), light, or dark.

### Language
Russian and English. Follows the system language and can be changed in-app; the interface updates immediately.

### Reset
*Android, iOS, tvOS, macOS.* Removes every subscription, setting and log, returning the app to a freshly installed state.

---

## 6. System requirements

| Platform | Minimum | Architectures | Distribution |
|---|---|---|---|
| **iOS** | iOS 16 | arm64 | App Store |
| **iPadOS** | iPadOS 16 | arm64 | App Store |
| **macOS** | macOS 13 Ventura | Apple Silicon + Intel | App Store |
| **tvOS** | tvOS 17 | arm64 | App Store |
| **Android** | Android 8.0 (API 26) | arm64-v8a, armeabi-v7a | Google Play + direct APK |
| **Android TV** | Android 8.0 (API 26) | arm64-v8a, armeabi-v7a | Google Play + direct APK |
| **Windows** | Windows 10 or 11 (64-bit) | x64 | Signed installer (.exe) |
| **Linux** | glibc-based distributions | x86_64, aarch64 | .deb, .rpm |

**Windows** installs a TUN driver and therefore requires administrator rights during installation.

**Windows 7, 8 and 8.1 are not supported, nor is 32-bit Windows.** The app is built on Electron 33, which runs only on Windows 10 and newer, 64-bit; on an older or 32-bit system the executable is not even recognised as a Windows application. From desktop build 202 the installer checks this first and stops with a clear message instead of installing a copy that cannot start.

**Linux** packages install a small root helper service, so connecting does not prompt for a password every time. Proxy-only mode needs no root at all.

**Android** requires the system VPN permission, granted once on first connect. Devices with aggressive battery management may need SMProxy excluded from optimisation for the tunnel to survive extended background periods; the app's always-on option makes this more robust.

### Code signing

| Platform | Signature |
|---|---|
| **Windows** | Signed with an OV code-signing certificate issued to **RB Media FZC LLC** by Certum. The installer and every bundled executable are signed and timestamped, so Windows shows a named publisher instead of "Unknown publisher", and SmartScreen/Defender warnings are correspondingly reduced. |
| **macOS, iOS, tvOS** | Signed and notarised by Apple; distributed through the App Store. |
| **Android** | Signed with the developer key; Play builds additionally re-signed by Google Play. |
| **Linux** | Packages are not signed; verify downloads against the checksums published with each release. |

---

## 7. What SMProxy does not do

- **No servers, no VPN service.** SMProxy is a client. Connectivity comes entirely from the subscription the user imports.
- **No traffic logging.** Statistics are byte counters kept on the device.
- **No account.** Nothing to register; the subscription is the only credential.
- **Everything is free.** No paid tier, no gated features.

---

## 8. Support and news

- **Support (Telegram bot):** https://t.me/SMProxy_Support_bot — questions about the app on any platform, in Russian or English. When reporting a problem, include the platform, the app version (About screen) and, if possible, logs via the in-app **"Share logs"** button.
- **News channel (Telegram):** https://t.me/smproxy_public — release announcements and updates.
- **Built-in help:** the **Help** button inside the app (works offline) and https://smproxy.io/help.html.

SMProxy is a client: questions about a specific subscription — payment, expiry, server speed — go to the provider who issued it.
