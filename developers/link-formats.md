# Link formats

Everything the client accepts, in one place. All schemes are case-insensitive.

### Server links

| Scheme | Payload |
|---|---|
| `vless://` `vmess://` `trojan://` `ss://` `socks://` | standard share links, as issued by any panel |
| `wireguard://` · `amneziawg://` · `awg://` · `wg://` | base64 of a **plain WireGuard `.conf`** — the same text the official client takes — or base64 of xray-style JSON settings |
| `hysteria2://` · `hy2://` | accepted and stored, but **not yet supported by xray-core** — such a server will not connect |

A `#fragment` sets the display name (percent-encoded). It may also carry a server
description — see *Server description* above.

**Base64 is read leniently**: standard and URL-safe alphabets, with or without padding.

### What "View config" shows

The client applies one simple rule: **if the link carries base64, it shows the decoded
content; otherwise it shows the link as it is.** So `wireguard://<base64>` displays the
readable `.conf`, while `vless://uuid@host:443?...` stays a link — there is nothing to
decode. JSON payloads are pretty-printed.

### Subscriptions

A subscription URL may return:

- **plain text** — one link per line;
- **base64** of that same list;
- **JSON** — a full xray config, or a container with several WireGuard/AmneziaWG servers:

```json
{"type":"amneziawg","version":1,"servers":[
  {"name":"Germany","config":"<base64 of .conf>"}]}
```

`type` is accepted as `amneziawg`, `awg`, `wireguard` or `wg`. A broken entry is skipped
rather than failing the whole subscription.

### DNS: why it matters

DNS is the single most common reason a working config still fails to connect.

The client resolves the **server address** before the tunnel exists — so that lookup goes
through the user's normal network. In a censored network the ISP's resolver may return a
forged answer for your domain, and the tunnel never comes up at all.

**What the client does on its own**, without any settings from you:

1. the network's **system resolvers** (the ones the OS itself uses);
2. plain DNS fallbacks — **`77.88.8.8` (Yandex)** first, which is often the only reachable
   one inside Russia when foreign resolvers are blocked, then `8.8.8.8`;
3. DoH fallbacks **paired with a bootstrap IP** — `https://doh.ffmuc.net/dns-query`
   (`5.1.66.255`), `https://unfiltered.adguard-dns.com/dns-query` (`94.140.14.140`) and a few more —
   because a DoH endpoint named by domain would itself need resolving. These are only
   tried when the user has switched on *Fallback DoH resolvers* (off by default).

They are tried in order, and they are appended **after** anything you send, so your own
DNS settings always win while these keep the client alive when yours are unreachable.

**What you can set** (see *Bypass & DNS headers* above):

| Header | Effect |
|---|---|
| `s-dns` | DNS inside the tunnel — hides which sites the user opens from the ISP |
| `s-resolve` | resolve the **server's own address** over DoH before connecting — use it when you know the local DNS is tampered with |

> [!TIP]
> If users report "connected, but nothing loads", ask for the app log first: it now says
> which resolver actually answered, and whether the server address was resolved over DoH.

### Encrypted header values

**Any** subscription header may carry its value **encrypted**, using the same `crypt1/`
prefix as the deep links — not just the routing ones:

```
routing-update-url: crypt1/<base64>
routing: crypt1/<base64>
autorouting: crypt1/<base64>
s-dns: crypt1/<base64>
s-fragment: crypt1/<base64>
s-resolve: crypt1/<base64>
s-noise: crypt1/<base64>
new-url: crypt1/<base64>
s-siteurl: crypt1/<base64>
```

The client strips the prefix, decrypts the payload and then treats the result exactly as
if it had arrived in the clear. **Without the prefix nothing changes** — existing
subscriptions keep working untouched.

This applies to every header in this document, including the branding, migration and
bypass ones. Encrypting is always optional and per-header: mix encrypted and plain values
in the same response freely.

**The encryption is exactly the one used by `smproxy://crypt1/…` links** — AES-256-GCM,
`nonce || ciphertext || tag`, base64-encoded, under the same shared key. A panel that
already issues those links needs no new code: encrypt the value, prefix it with `crypt1/`,
and put it in the header.

To get an encrypted value without writing any code, use the same generator that produces
the links — [`provider.smproxy.io/provider/crypto-link`](https://provider.smproxy.io/provider/crypto-link)
(see *Provider API* above). It returns `smproxy://crypt1/<encrypted>`; take everything
after `smproxy://` — that is `crypt1/<base64>`, exactly what the header expects.

```
POST https://provider.smproxy.io/provider/crypto-link
{ "url": "https://example.com/routing.json" }

→ { "link": "smproxy://crypt1/AbCd…" }

routing-update-url: crypt1/AbCd…
```

Both separators are accepted — `crypt1/<base64>` and `crypt1:<base64>` — but **use the
slash**: it matches the deep links, so there is one format to remember.

### Encrypted routing links

The same `crypt1/` works **inside the routing deep links**, not just in headers:

```
smproxy://routing/add/crypt1/<base64>
smproxy://routing/onadd/crypt1/<base64>
smproxy://autorouting/add/crypt1/<base64>
smproxy://autorouting/onadd/crypt1/<base64>
```

Encrypt whatever you would have put there in the clear — the profile JSON, its base64, or
the URL to fetch it from — and prefix the result with `crypt1/`. The client decrypts it
first and then treats the result exactly as before, so `add` / `onadd` / `autorouting`
keep their usual meaning.

This hides the profile URL from anyone who sees the link — in a chat, a QR code, or a
support ticket — while the link itself still works for the user who taps it.

> [!IMPORTANT]
> This is **obfuscation, not secrecy.** The key ships inside every client, so anyone who
> takes the app apart can read these values. It keeps the profile URL out of plain sight —
> away from a casual glance at traffic, or from being pasted into a chat — and nothing
> more. Do not put anything genuinely sensitive behind it.

### Deep links

Two schemes are accepted: **`smproxy://`** (current) and **`smartvpn://`** (pre-rename,
kept working for links already handed out).

| Link | Effect |
|---|---|
| `smproxy://add?url=<encoded URL>` | add a subscription |
| `smproxy://add/<https://…>` · `add/<base64 URL>` | same, path form |
| `smproxy://crypt1/<base64>` | add from an encrypted payload |
| `smproxy://routing/add/<base64\|url>` | import a routing profile, don't switch to it |
| `smproxy://routing/onadd/<base64\|url>` | import **and activate** |
| `smproxy://autorouting/add\|onadd/<url>` | same, plus keep it updated from that URL |
| `smproxy://routing/off` | turn routing off |

The payload may also be passed as `?data=<base64>`. For routing links the target may hold
the profile JSON, its base64, or another `smproxy://` link — all three resolve.

### Live subscription updates

A provider can change a subscription's bypass settings and routing **without waiting for
the next subscription re-fetch**: changes made in the provider account reach online
devices within minutes and are applied without reconnecting — new values take effect on
the next connect. The same rules apply as for the HTTP headers above (in particular, they
are honored only while the provider is **active**). The delivery mechanism is internal to
the app — nothing needs to be implemented on the subscription endpoint.

### Hiding the subscription URL — `hide-settings`

`hide-settings: 1` stops the subscription URL and its raw content from leaving the device. It puts the subscription into exactly the same state as an encrypted (`crypt1`) or hardware-bound (`addhw`) one — internally the app treats "locked" and "hidden by the provider" as one condition.

**What it blocks**

| Blocked | Detail |
|---|---|
| The URL field in the subscription editor | The field is not rendered at all — the user cannot read, copy or change the address |
| "Copy link" in the subscription menu | Removed |
| "View config" | Removed, and the config-export routine itself refuses to return anything even if called from elsewhere in the app |
| Editing the URL through an update | An edit that would change the address is ignored; the name and routing profile stay editable |

**What keeps working**

Connecting, ping, traffic statistics, subscription refresh, server list, choosing servers, routing profiles, expiry UI — the user simply cannot see or export the address.

**Values and behaviour**

| Value | Effect |
|---|---|
| `1` | Hide. Also clears any pending "unlock" request from the user. |
| `0` | Un-hide — **and also lifts a `crypt1` lock** on that subscription, if the provider set one. This is deliberate: the provider owns the link, so an explicit `0` from an active provider opens the subscription completely. |
| *(absent)* | Changes nothing — the current state is kept. The flag is **sticky**: set it once and it holds across refreshes until you send an explicit `0`. |

Anything other than `1` or `0` is ignored and logged as "value not recognised" — `on`/`off`/`true`/`false` are **not** accepted here.

Accepted as an HTTP response header, as `#hide-settings: 1` in the body, and from the provider account. **Honored only while the provider id is active** — an inactive or unknown provider cannot hide (or reveal) anything.

### Two channels, one rule: who set a value can clear it

The same keys can arrive two ways — in the **subscription response** (HTTP header or `#key:` line) and from the **provider account** (applied to online devices within minutes). They follow one rule:

| Situation | Result |
|---|---|
| The key is in the subscription response | Its value wins and the field is marked "set by the subscription" |
| The key is in the provider account | Its value wins over the subscription's and the field is marked "set by the account" |
| The key is **missing** from the account update, and the field was set **by the account** | The field is **cleared** — you removed it in the panel, so it disappears in the app |
| The key is **missing** from the account update, and the field was set **by the subscription** | The field is **kept** — the account never clears what the subscription set |
| The key is **missing** from the subscription response (or sent as `0`), and the field was set **by the subscription** | The field is **cleared** — applies to `announce`, `announce-url` and the `banner-*` keys (from Android 424 / Apple 314 / desktop 200; older builds keep the old value until a new one arrives) |

In short: **whoever wrote last, wins**, and a value can only be removed by the side that put it there. That is how you take an announcement or a banner down — clear it in the panel and it disappears on the next update; the subscription response keeps whatever it sends.

Fields with no "empty" state — the subscription name, brand links, `hide-settings` — are never auto-cleared; send a new value to change them.

⚠️ This applies to **all** keys, including bypass (`s-fragment`, `s-noise`, `s-resolve`, `s-dns`) and routing: if you set `s-fragment` from the panel and later remove it there, fragmentation switches off on the next update.

### What needs an active Provider ID — the full list

One place to check instead of hunting for the 🔒 marks. "Active" means the Provider ID sent with the subscription belongs to a provider account that is currently active. Without it, the keys in the first table are simply ignored — the subscription itself keeps working.

**Requires an active Provider ID**

| Area | Keys |
|---|---|
| Bypass | `s-fragment`, `s-noise` / `s-noises`, `s-resolve`, `s-dns` (and their INCY/Happ equivalents: `fragmentation-*`, `noises-*`, `server-address-resolve-*`) |
| Migration & fallbacks | `new-url`, `new-domain`, `fallback-url`, `fallback-domains` |
| Provider branding | `s-siteurl`, `s-sitename`, `s-tgbot` / `x-tgbot`, `sort-order`, `serverDescription` |
| Banner & contacts | `banner-text`, `banner-button-text`, `banner-button-url`, `banner-bg-color`, `banner-button-color`, `announce-url`, `support-email` |
| Expiry UI | `sub-expire`, `s-showexpire`, `sub-expire-button-text`, `sub-expire-button-link-site`, `sub-expire-button-link-tg`, `notification-subs-expire` |
| Access | `hide-settings` |

**Works with or without a Provider ID**

| Key | Note |
|---|---|
| `profile-title` / `s-title` | Subscription name |
| `profile-update-interval` | Auto-refresh interval (overrides the app-side setting) |
| `profile-web-page-url` | Provider web page |
| `announce` | The announcement text itself — but `announce-url` (making it clickable) needs an active provider |
| `support-url` | Support link |
| `subscription-userinfo` | Quota and expiry date |
| `subid` | Stable subscription id |
| `routing`, `autorouting`, `routing-update-url`, `routing-update-interval`, `routing-profile` | Routing profiles, including the deep-link command forms — a profile only carries rules, so it needs no active provider |
| `geoipurl` / `geositeurl` | Geo database addresses — subscription response only (not applied from the provider account) |

The same gating applies however the value arrives — HTTP header, `#key:` line in the body, or the provider account.

### Docs for AI assistants (MCP) and mirrors

Use the public SMProxy MCP server or the current documentation site's plain-text files:

| Source | How to connect |
|---|---|
| SMProxy provider MCP | `https://provider.smproxy.io/provider/mcp?lang=en` |
| Documentation site | [`llms.txt`](https://docs.smproxy.io/llms.txt), [`llms-full.txt`](https://docs.smproxy.io/llms-full.txt) |
| GitLab source — [`smproxy/docs`](https://gitlab.com/smproxy/docs) | Source files for the documentation site |

App binaries are available at: [`github.com/SMProxy/smproxy-binary`](https://github.com/SMProxy/smproxy-binary)
and [`gitlab.com/smproxy/smproxy-binary`](https://gitlab.com/smproxy/smproxy-binary).

## NaiveProxy, Mieru and HTTP/HTTPS proxies

SMProxy supports these protocols on Android and Android TV, iPhone and iPad, macOS, Apple TV, Windows and Linux. They use the existing subscription, routing-profile, DNS and import controls; no active Provider ID is required for importing your own server.

| Link | Transport and parameters |
|---|---|
| `naive+https://user:password@proxy.example:443?sni=proxy.example#Name` | NaiveProxy over HTTPS/HTTP/2 with the Chromium/Cronet network stack. `naive://` is an alias; default port 443. Username and password are required. |
| `mieru://<official-base64-protobuf>` | Official Mieru share link, including complete profiles and multiple servers. |
| `mierus://user:password@proxy.example?profile=Example&port=8443&protocol=TCP` | Official Mieru simple link. TCP and UDP server transports are supported. Native Mieru multiplexing and profile parameters are preserved. |
| `http-proxy://user:password@proxy.example:8080#Name` | Ordinary HTTP CONNECT proxy; authentication is optional, default port 8080. |
| `https-proxy://user:password@proxy.example:443?sni=proxy.example#Name` | HTTP CONNECT over TLS; authentication is optional, default port 443. Certificate verification is required. |

Percent-encode credentials, query values and names; put IPv6 addresses in square brackets. `certificate=` may contain an explicit PEM trust anchor for your own server. NaiveProxy and HTTPS proxy links reject `insecure=1` and `insecure=true`.

Ordinary `http://` and `https://` links remain subscription URLs. SMProxy never guesses whether a subscription URL should instead be used as a proxy.

NaiveProxy uses HTTP/2. With an explicitly compatible server, `uot=1` enables UDP-over-TCP v2; without it, UDP is not carried by this transport. HTTP/HTTPS proxies carry TCP, not arbitrary UDP. Their DNS requests use TCP or DoH through the current routing rules; failure never enables a direct fallback. Mieru carries both TCP and UDP and uses its own multiplexing, rather than VLESS Mux. Changes to a saved routing profile apply at the next tunnel start, as with other protocols.

Direct links, subscription text lists, Base64, JSON configurations, QR codes, files and SMProxy `crypt1`/`crypt2` envelopes use the same import pipeline. Device-bound imports still validate the device binding. Protected configurations remain hidden and are not revealed by Copy, Share or QR export. The public encryption API retains its existing `type: "crypt1" | "crypt2"` parameter; pass the complete proxy link unchanged as `url`.
