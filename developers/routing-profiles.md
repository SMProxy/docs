# Routing profiles

A **routing profile** is a full rule set: what goes straight out, what goes through the tunnel and what is blocked, plus optional split‑DNS. It is the answer to *"my subscription is a single `vless://` link, so there is no routing inside it"* — the profile carries the routing separately from the servers.

> **Format compatibility.** The profile format is the same one Happ uses, field names included. That is deliberate: profiles travel between apps as links and files, and interoperability beats having our own naming.

### The profile

```json
{
  "Name": "Bypass RU",
  "GlobalProxy": true,
  "useChunkFiles": true,
  "useTags": ["geoip:ru", "geosite:youtube"],
  "DirectSites": ["geosite:category-ru", "domain:gosuslugi.ru"],
  "DirectIp":    ["geoip:ru", "192.168.0.0/16"],
  "ProxySites":  ["geosite:youtube"],
  "ProxyIp":     [],
  "BlockSites":  ["geosite:category-ads-all"],
  "BlockIp":     [],
  "RemoteDNSType": "DoH", "RemoteDNSDomain": "https://doh.ffmuc.net/dns-query",
  "DomesticDNSType": "DoU", "DomesticDNSIP": "77.88.8.8",
  "DnsHosts": { "example.com": "1.2.3.4" },
  "DomainStrategy": "IPIfNonMatch",
  "UpdateUrl": "https://example.com/routing.json",
  "UpdateInterval": 24
}
```

| Field | Meaning |
|---|---|
| `Name` | Profile name. **It is also the update key**: importing a profile with the same name replaces the old one instead of creating a duplicate. |
| `GlobalProxy` | Where unmatched traffic goes: `true` — through the tunnel, `false` — direct. |
| `useChunkFiles` / `UseChunkFiles` | Default: `false`. Accepts `true`/`false` and strings `"true"`/`"false"`. Passes only categories referenced by rules and `useTags` to the core. Supported on Apple from 2.0.21 (364), Android from 2.0.6 (493); Windows/Linux use full databases. |
| `useTags` / `UseTags` | Default: `[]`. Additional categories with `geoip:` / `geosite:` prefixes, e.g. `["geoip:ru", "geosite:youtube"]`. Effective only with `useChunkFiles: true`; does not create rules. Missing categories are skipped unless required by rules. |
| `DirectSites` / `ProxySites` / `BlockSites` | Domains and categories: `geosite:ru`, `domain:example.com`, `regexp:…`. |
| `DirectIp` / `ProxyIp` / `BlockIp` | IPs, subnets and `geoip:ru`. |
| `RemoteDNS*` / `DomesticDNS*` | Split‑DNS: the remote resolver answers for proxied names, the domestic one for direct names. Six fields — see **Split‑DNS fields** below. |
| `DnsHosts` | Static domain → IP mappings. |
| `DomainStrategy` | Rule matching order: `AsIs` (default), `IPIfNonMatch`, `IPOnDemand`. |
| `FakeDNS` | Accepted for compatibility (`true`/`false`, boolean or string as in Happ); the SMProxy core does not use FakeDNS, the value is ignored. |
| `UpdateUrl` | **Where to fetch a fresh copy of this profile.** With it the profile is self‑contained: hand it out as base64 or a file, and it still keeps itself up to date. |
| `LastUpdated` | Optional. Unix timestamp of the profile's last change — number or numeric string, as in Happ. Shown in the profile card and used as a **version guard** — see below. |
| `UpdateInterval` | How often to refresh, **in hours**. 12…168 (a week); 24 by default. |
| `Geositeurl` / `Geoipurl` | **Your own geo databases**, when the profile references categories the bundled set does not have. Downloaded once and re-fetched only when the file's `ETag` changes. Same effect as the `geositeurl` / `geoipurl` subscription headers — use these when the profile is handed out on its own (link or QR). |

`GlobalProxy` and `FakeDNS` are accepted both as JSON booleans and as the strings `"true"` / `"false"` that Happ and INCY emit. Fields other clients add for their own UI — `RouteOrder` — are ignored: SMProxy always applies rules in the order **block → direct → proxy**.

### Split‑DNS fields

| Field | Meaning |
|---|---|
| `RemoteDNSType` | Protocol of the remote resolver: `DoH`, `DoT`, `DoQ` or `DoU` (plain UDP). |
| `RemoteDNSDomain` | Resolver address — a DoH/DoT URL such as `https://doh.ffmuc.net/dns-query`. Empty for plain UDP. |
| `RemoteDNSIP` | Resolver IP. With a `RemoteDNSDomain` it is the **bootstrap address** of that domain — the same role `;ip=…` plays in the `s-resolve` header; without a domain it is a plain UDP resolver. |
| `DomesticDNSType` / `DomesticDNSDomain` / `DomesticDNSIP` | The same three fields for the domestic resolver (direct names). |
| `RemoteDns` / `DomesticDns` | **Legacy** spellings from older Happ/INCY profiles — an alternative to `RemoteDNSIP` / `DomesticDNSIP`. Read only when the new field is absent or empty. Do not use them in new profiles. |

How the resolvers are used:

- **Which resolver answers what.** Remote — names that go through the tunnel, domestic — names routed direct (`DirectSites`). The remote resolver is queried through the tunnel, the domestic one over the physical network.
- **`RemoteDNSDomain` is also the client's own resolver** for its service requests (subscription refresh, profile download) when the subscription sends no `s-resolve`. A routing profile therefore sets DNS for everything, not just for traffic inside the tunnel.
- **Bootstrap.** The `;ip=…` suffix of `s-resolve` does **not** work inside `RemoteDNSDomain` — there is no parsing there, the address would go out with junk at the end. Put the bootstrap address into `RemoteDNSIP`.
- **String or array — SMProxy extension.** `RemoteDNSDomain`, `RemoteDNSIP`, `DomesticDNSDomain` and `DomesticDNSIP` each accept a single string (the classic form, compatible with Happ/INCY) or an array of strings:

  ```json
  "RemoteDNSDomain": ["https://dns1.example/dns-query", "https://dns2.example/dns-query"],
  "RemoteDNSIP":     ["1.2.3.4", "5.6.7.8"]
  ```

  Order = priority: the core queries resolvers top‑down, so the second entry is the fallback for the first. `*DNSIP[i]` is the bootstrap address for `*DNSDomain[i]`; an IP without a paired domain acts as a plain resolver.
- **Fallback chain.** The profile's resolvers go first, then the DNS servers from the connection config itself (their own `domains` / `skipFallback` splits are kept). If every profile resolver is unreachable, resolution falls through to the config's servers.
- **Client support for arrays:** SMProxy from Android 411 / iOS, macOS, tvOS 305 / Windows, Linux 193. Happ, INCY and older SMProxy builds read only the string form — send a string unless you know your users are updated.

### Version guard — `LastUpdated`

When a profile with the same `Name` arrives **automatically** (subscription headers, `UpdateUrl` refresh, a link), it replaces the stored one **only if its `LastUpdated` is greater**. If either side has no timestamp, the profile is replaced unconditionally. Bump the value whenever you change the profile. Manual imports from the app UI always apply.

⚠️ **Which categories work without your own databases.** The apps ship a trimmed RU set, and
a rule pointing at a missing category makes the core **refuse the whole config** — the tunnel
does not come up at all. Available out of the box:

- `geosite:` — `category-ru`, `category-gov-ru`, `category-ads`, `direct`, `private`, `proxy`, `tor`, `torrent`
- `geoip:` — `ru`, `private`, `tor`

Anything else (`geosite:youtube`, `geosite:google`, `geosite:category-ads-all`, `geoip:us`, …)
needs `Geositeurl` / `Geoipurl` — or the matching subscription headers. The app warns the user
when a profile asks for a category it cannot resolve, and offers to connect without routing.

Rules are applied in the order **block → direct → proxy**, and they are placed **ahead of** any rules that came with the server config.

### Handing a profile to the user

**By link** — the natural way, works from a browser, a message or a QR code:

| Link | Effect |
|---|---|
| `smproxy://routing/add/<base64\|url>` | Import the profile, don't switch to it |
| `smproxy://routing/onadd/<base64\|url>` | Import **and activate** |
| `smproxy://autorouting/add/<url>` · `…/onadd/<url>` | Same, plus keep it updated from that URL |
| `smproxy://routing/off` | Turn routing off |

The payload may also be passed as `?data=<base64>`. A URL may return the profile JSON, its base64, or another `smproxy://` link — all three are accepted.

**By subscription header** — the profile arrives with the subscription itself:

| Header | Purpose |
|---|---|
| `routing` | The profile: base64, raw JSON, or a URL to fetch it from. Refreshed together with the subscription. |
| `autorouting` | A URL to fetch the profile from **and keep updating** on its own schedule. |
| `routing-update-url` | Where to update the profile from — when you don't want to put `UpdateUrl` inside the profile itself. |
| `routing-update-interval` | Update interval in hours (12…168). Clamped to that range. |
| `routing-profile` | **Which profile this subscription should use**, by name. See below. |

The `routing` / `autorouting` header values may also be **deep-link commands** — the same forms as the links above, with **any scheme word** (`smproxy://`, `happ://`, `yourapp://` — inside headers the word does not matter):

| Header value | Effect |
|---|---|
| `*://routing/add/<base64\|url>` | Import the profile into the list, **don't** assign it |
| `*://routing/onadd/<base64\|url>` | Import **and assign** to this subscription |
| `*://autorouting/add/<url>` · `…/onadd/<url>` | Same, plus keep the profile updated from that URL |
| `*://routing/off` | **Detach the profile from this subscription** — the provider switches its routing off |

The payload may be `crypt1/<base64>`-encrypted, like any other header value.

The same commands are also accepted as a **bare line in the subscription body**, right among the server links (INCY-compatible):

```
vless://uuid@server1:443?security=tls#Server1
vmess://eyJhZGQiOiAic2VydmVyMi...
incy://routing/onadd/ewogICJOYW1lIjogIl...
```

A real HTTP header or an explicit `#routing:` body header takes precedence over a bare line.

A profile arriving from a subscription is **added to the list but not switched on** — the choice stays with the user. These keys work **with or without a Provider ID**.

### Global vs per-subscription

The user picks one active profile in Settings — that is the **global** choice. A subscription can override it: if it names a profile (in its own settings, or via the `routing-profile` header), connecting to that subscription's server uses **that** profile instead of the global one.

Both are switchable off: globally in Settings (or with `routing/off`), and per subscription with *"Do not apply"* — routing is then skipped for that subscription even if a global profile is selected.

### Which profile wins

When a subscription refreshes, several of the headers above can arrive at once. They are resolved in this order:

1. **`routing` / `autorouting`** — a profile sent inline wins over one fetched from `routing-update-url`. Send the profile itself when you want to be sure exactly which version the client gets.
2. **`routing-update-url` alone** — if no profile came inline, the client fetches one from this URL and imports it. The URL works on its own; it does not need `routing` alongside it.
3. **`routing-profile`** (a name) — decides which profile the subscription *uses*, and it outranks whatever arrived in this refresh. Naming `Corporate` while also sending a profile called `Default` means the subscription uses `Corporate`; `Default` is still imported into the list.

**A name that matches nothing changes nothing.** If `routing-profile: Corporate` arrives and no profile by that name exists on the device, the subscription keeps the routing settings it already had. The client will not fall back to some other profile, and it will not clear the setting — a typo in the header can't silently reroute your users' traffic.

**The global choice is never touched.** Everything above sets the profile *for that subscription*. The profile the user picked in Settings stays as it is, and keeps applying to every other subscription. To change what a subscription uses, use `routing-profile`; there is no header that repoints the user's global selection.

**Changes apply on the next connect.** Profiles are read when the tunnel config is built, so a profile that arrives while connected takes effect after a reconnect — refreshing the subscription mid-session does not reroute live traffic.

### Routing builder

You don't have to write the JSON by hand. The builder on this page assembles a profile from plain fields and gives you three things at once:

- the finished **JSON**, ready to serve from your own URL;
- a **`smproxy://routing/onadd/…` link** that imports and activates the profile in one tap;
- a **QR code** of that link, for handing it out in chats or printing.

Fill in what you need — direct/proxy/block lists, DNS, update URL and interval — and copy the result. Everything the builder produces is the same format described above, so a profile made here can be edited by hand later, or served from your panel as the `routing` header.

## Optimized geo files: useChunkFiles and useTags

Available on iOS/iPadOS, macOS (Mac Catalyst) and tvOS from **2.0.21 (364)**, and Android/Android TV from **2.0.6 (493)**. Windows and Linux are unchanged and use full databases; these fields have no effect there.

```json
{
  "useChunkFiles": true,
  "useTags": ["geoip:ru", "geosite:youtube"]
}
```

| Field | Default | Meaning |
|---|---|---|
| `useChunkFiles` | `false` | Accepts JSON `true`/`false` and strings `"true"`/`"false"`. Enables trimming before passing geo files to Xray. Alias: `UseChunkFiles`. |
| `useTags` | `[]` | An array of additional categories with mandatory `geoip:` or `geosite:` prefixes. Alias: `UseTags`. Adds categories to the selection; does not create routing rules. Ignored when trimming is disabled. |

The client retains the union of categories referenced by the subscription JSON (routing and DNS), its applied routing profile, active user exclusions, and `useTags`. Attributes such as `geosite:google@cn` retain the complete category with its attributes; Xray applies the attribute filter. Standard `ext:geoip.dat:tag`, `ext-ip:geoip.dat:tag`, and `ext:geosite.dat:tag` references are also included.

The prepared set belongs to the subscription. Switching between its servers reuses that set without cutting or parsing geo files again. Switching subscriptions reuses each subscription's cached set. Changed source content or a changed selection triggers preparation of a new set. All configurations retained in the subscription contribute references, so the set remains usable by every server.

Full originals are cached by source URL and shared between subscriptions using the same URL. Original ETags and SHA-256 values are kept separately from derived files. A fresh original cache is reused for 24 hours. During revalidation of a cached original, an optional adjacent `.dat.sha256` file (64 hexadecimal characters) can avoid downloading unchanged content. Otherwise ETag/HTTP 304 is used when available. Trimming never overwrites the original or its HTTP metadata. Without server hashes or ETags, a freshness check may require downloading the original again.

If the provider database cannot be downloaded or lacks a category required by a rule, the client checks its bundled database. If that also lacks required categories, it offers connection without geo rules, requiring user consent. A missing category referenced **only** in `useTags` is skipped with a diagnostic warning. If trimming fails but the selected full databases are valid and complete, the client uses those full databases.
