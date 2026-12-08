---
description: "WireGuard and AmneziaWG in SMProxy subscriptions: configuration formats, supported parameters and protocol versions for providers."
---

# WireGuard/AmneziaWG

WireGuard and AmneziaWG servers behave like any others: they sit in the same list next to VLESS/Trojan/Shadowsocks and the user picks them the same way. There is no separate mode and no extra setup. It runs on the stock Xray core (a `wireguard` outbound) — nothing new is required on the provider side beyond the config itself.

## Option A — in a JSON subscription

A normal Xray config whose outbound has `"protocol": "wireguard"`:

```
{
  "remarks": "🇳🇱 Netherlands — WG",
  "outbounds": [{
    "tag": "proxy",
    "protocol": "wireguard",
    "settings": {
      "secretKey": "<client private key>",
      "address": ["10.0.0.2/32"],
      "mtu": 1420,
      "peers": [{
        "publicKey": "<server public key>",
        "preSharedKey": "<optional>",
        "endpoint": "example.com:51820",
        "allowedIPs": ["0.0.0.0/0", "::/0"],
        "keepAlive": 25
      }]
    }
  }]
}
```

The server address shown in the app comes from `peers[0].endpoint`. WireGuard has no `vnext` or `servers` block — the endpoint string is the only place the host lives.

**AmneziaWG fields.** The same outbound accepts obfuscation parameters — add them next to the usual ones. They are **only for AmneziaWG**; for plain WireGuard leave them out entirely (any zero value is ignored and the connection behaves exactly as before).

```
{
  "protocol": "wireguard",
  "settings": {
    "secretKey": "…",
    "address": ["10.66.66.17/32"],
    "mtu": 1420,
    "jc": 4, "jmin": 40, "jmax": 70,
    "s1": 15, "s2": 25, "s3": 0, "s4": 0,
    "h1": 1111111, "h2": 2222222, "h3": 3333333, "h4": 4444444,
    "peers": [
      { "publicKey": "…", "endpoint": "1.2.3.4:51820", "allowedIPs": ["0.0.0.0/0"] }
    ]
  }
}
```

| Field | Meaning |
|---|---|
| `jc` | How many junk packets to send before the handshake (4–12) |
| `jmin / jmax` | Junk packet size bounds, bytes (about 8–80) |
| `s1 / s2` | Prefix size for the init and response packets (15–150) |
| `s3 / s4` | Prefix size for the cookie and transport packets; optional — omit when the server does not set them |
| `h1–h4` | Rewritten header types — without them the packets are recognised by signature. A single number or, for AmneziaWG 3.1 servers, a range "a-b" as a string ("h1": "1000-2000"); ranges are applied from Android 428, iOS/macOS/tvOS 2.0.10 (315) and desktop 203 — older builds accept numbers only |

⚠ `s1`–`s4` and `h1`–`h4` **must be identical on the server and in the client config**, otherwise the connection silently fails: the tunnel comes up but no traffic passes. `jc`, `jmin` and `jmax` do not have to match — each side sends its own junk.

**Server version — 3.1 and older.** The app is built on the AmneziaWG 3.1 branch and stays compatible with every earlier one, so there is nothing to upgrade on your side. Send only the parameters your server actually uses; anything you leave out keeps its default and is ignored.

| Added in | Parameters |
|---|---|
| 0.2.11 and earlier | `jc, jmin, jmax, s1, s2, h1–h4` |
| 0.2.13 | `s3, s4` |
| 0.2.16 | `i1–i5` |
| 3.0 | `header_protection_key, content_padding_addition, rekey_after_time, rekey_timeout, reject_after_time, keepalive_timeout, max_handshake_attempts` |
| 3.1 | `random_trailers, disable_cookies, ranges a-b for h1–h4 and PersistentKeepalive` |

A 3.1-only parameter sent to an older server is simply not understood by it, so keep the two sides in step: configure the client with exactly what the server runs.

## Option B — a wireguard:// link

`wireguard://<base64 of a standard .conf>` — the base64 holds an **ordinary WireGuard configuration file**, exactly the text you hand to the official client. An optional `#Name` anchor sets the displayed title:

```
wireguard://W0ludGVyZmFjZV0K…#🇳🇱%20Netherlands
```

The decoded payload is simply:

```
[Interface]
PrivateKey = <client private key>
Address = 10.0.0.2/32
DNS = 1.1.1.1

[Peer]
PublicKey = <server public key>
PresharedKey = <optional>
Endpoint = example.com:51820
AllowedIPs = 0.0.0.0/0, ::/0
```

This form works everywhere the other share links do: pasting into the add form, inside an encrypted `crypt1` link, or as a line in the subscription body.

**Build a link without writing code**

Paste a `.conf` into the helper page — it assembles the `wireguard://` link and a QR code right in your browser, with no outbound requests.
[Open the link builder →](https://smproxy.io/wireguard-link.html)

Keys are passed to the core as-is — the app does not re-encode them.

## Client-side import

From Android 379, iOS/macOS 2.0.3 (277+) and desktop 169 the add screen takes a WireGuard/AmneziaWG config in four ways — you can hand configs to users in any of them:

1. **A `.conf` file** — the “Choose config file” button (Android, iOS, macOS, Windows, Linux; Apple TV has no file picker — it adds configs from the phone).
2. **Raw config text** — the `[Interface]…[Peer]` body pasted straight into the add field, on every platform.
3. **A link that serves the config** — an https address returning the `.conf` text itself. Many panels hand out configs exactly this way.
4. **A scheme link or QR** — `wireguard://` / `amneziawg://` / `awg://` / `wg://` / `vpn://` carrying base64 of the config, as described above.

AmneziaWG obfuscation parameters (`Jc`, `Jmin`, `Jmax`, `S1`, `S2`, `H1`–`H4`) are picked up from `[Interface]` in all four. Older builds accept the scheme link and QR only.

## C. AmneziaWG — WireGuard with obfuscation

**AmneziaWG** is the same WireGuard plus obfuscation: junk packets and rewritten header types that keep DPI from recognising a WireGuard handshake.

**Link schemes.** `wireguard://`, `amneziawg://`, `awg://`, `wg://` and `vpn://` are all accepted and parsed the same way — the payload is base64 of a standard `.conf`, with an optional `#Name` fragment.

```
amneziawg://<base64url of the .conf>#Germany
```

**Obfuscation parameters** live in `[Interface]` of that `.conf`, next to the usual keys:

```
[Interface]
PrivateKey = …
Address = 10.66.66.17/32
MTU = 1420
Jc = 4            ; how many junk packets to send before the handshake
Jmin = 40         ; junk packet size, lower bound
Jmax = 70         ; junk packet size, upper bound
S1 = 15           ; init packet prefix size
S2 = 25           ; response packet prefix size
S3 = 0            ; cookie packet prefix size — optional, omit unless the server sets it
S4 = 0            ; transport packet prefix size — same
H1 = 1111111      ; rewritten header types — otherwise recognised by signature (3.1 servers may use a range: H1 = 1000-2000)
H2 = 2222222
H3 = 3333333
H4 = 4444444

[Peer]
PublicKey = …
Endpoint = 194.61.120.25:57932
AllowedIPs = 0.0.0.0/0,::/0
```

Leave them out and you get plain WireGuard — the app and the core behave exactly as before. The same applies field by field: send only what your server runs. Any AmneziaWG version works, 3.1 and older — see the version table in section A.
[🛠️ — **Build the link from a .conf** — The generator takes AmneziaWG configs too — obfuscation parameters carry over as-is. Everything runs in your browser. — Link generator →](https://smproxy.io/wireguard-link.html)

**Several locations in one file.** A subscription URL may return a JSON container instead of links:

```
{
  "type": "amneziawg",
  "version": 1,
  "servers": [
    { "name": "Germany",     "config": "<base64url of the .conf>" },
    { "name": "Netherlands", "config": "<base64url of the .conf>" }
  ]
}
```

`type` is accepted as `amneziawg`, `awg`, `wireguard` or `wg`. A malformed entry is skipped without taking the rest of the list down with it.

## Notes for operators

- **IPv6 endpoints** are supported, written the standard way: `[2606:4700:d0::a29f:c001]:2408`.

- **`keepAlive`** (seconds) — persistent keepalive. Starting with Android654, Windows/Linux425, Apple505 and SMProxy Lite7, the client uses 25 seconds when the field is absent. Explicit values, including `0` to disable it and supported AmneziaWG ranges, are preserved. The default is added only to the runtime configuration at tunnel startup.

- **MTU in the config controls what the client sends.** What the server sends is set by the MTU of the `wg0` interface on the node — configure both, otherwise a path that can't carry full-size packets will pass the handshake and then stall.

- **Routing on the node matters:** `ip route get <client ip>` must resolve via `wg0`. If it points at the default gateway the handshake still succeeds (the daemon answers it directly) but data never reaches the client. Looks like blocking — it isn't.

## WireGuard / AmneziaWG URI-shaped links

Android 573, Apple 439 and Windows/Linux 332 also accept `amneziawg://PRIVATE_KEY@host:port?publickey=PUBLIC_KEY&address=10.0.0.2%2F32#Name` and the equivalent `wireguard://`, `awg://` and `wg://` forms. Percent-encode keys, query values and the name; the default port is 51820. This is an additional format: existing Base64 `.conf` links remain supported.

The URI is normalized through the same `.conf` parser. Supported fields include `publickey`, `presharedkey`, `address`, `dns`, `mtu`, `allowedips`, `keepalive`/`persistentkeepalive`; AWG options `jc`, `jmin`, `jmax`, `s1`–`s4`, `h1`–`h4` (including ranges), `headerprotectionkey`, `contentpaddingaddition`, the rekey/reject/keepalive timers, `maxhandshakeattempts`, `i1`–`i5`, `disablecookies` and `randomtrailers`. Query field names are case-insensitive; hyphen/underscore spelling variants normalize to the same field. IPv6 endpoints are supported. The existing `.conf` option rules apply. Native Amnezia WG/AWG containers are described below.


## Native Amnezia containers

Starting with Android 574, Apple 440 and Windows/Linux 334, WG/AmneziaWG imports also accept native Amnezia JSON containers packed as **Base64URL(uint32 big-endian uncompressed size + zlib(JSON))** (Qt `qCompress`). The same container is recognized for `vpn://`, `wireguard://`, `amneziawg://`, `awg://` and `wg://`; this is content-based decoding, not a special case limited to `vpn://`. A Base64-encoded uncompressed JSON container is accepted too. Existing plain Base64 `.conf` links and URI-shaped links continue to work.

The importer selects the container named by `defaultContainer`, reads `awg.last_config` or `wireguard.last_config` (JSON string or object), and extracts its `config` INI text. A direct INI string in `last_config` is accepted. The original configuration goes through the existing WG/AWG parser, preserving its keys, ranges and obfuscation fields; `description` supplies the name unless the link has a `#Name` fragment. An unsupported selected container is rejected rather than silently selecting another VPN. This support covers WG/AWG payloads; it does not add OpenVPN or other unsupported native protocols.

The compressed input is limited to 1 MiB of Base64 text and 4 MiB after decompression. Invalid size, corrupted zlib data and containers without a complete `[Interface]`/`[Peer]` configuration are rejected. Outer SMProxy encrypted links, Base64 wrappers and QR import continue through the same import pipeline.
