---
description: "SMProxy subscription link formats: plain URLs, addhw device binding and crypt1 encrypted links, with examples for providers."
---

# Link formats

Everything the client accepts, in one place. All schemes are case-insensitive.

## Server links

| Scheme | Payload |
|---|---|
| `vless:// vmess:// trojan:// ss:// socks://` | Standard share links, as issued by any panel |
| `wireguard:// · amneziawg:// · awg:// · wg:// · vpn://` | base64 of a plain WireGuard .conf — the same text the official client takes — or base64 of xray-style JSON settings |
| `hysteria2:// · hy2://` | Hysteria 2: `hysteria2://<auth>@host:port?sni=…&insecure=0&obfs=salamander&obfs-password=…#name`. TLS over QUIC (ALPN h3) is implied; `obfs=salamander` with `obfs-password` enables Salamander obfuscation. `pinSHA256` (comma-separated SHA-256 of the certificate DER) pins the certificate. From Android 582, Apple 3.0.39 (447) and Windows/Linux 339, explicit `insecure=1` disables certificate verification for this Hysteria 2 server; verification stays enabled by default. JSON uses `streamSettings.tlsSettings.allowInsecure: true`. `ech` (base64 ECHConfigList) and `fp` (uTLS fingerprint) are passed through. Port hopping (`mport`) is supported in Android 566+, Apple 3.0.37 (432)+ and Windows/Linux 319+, including Salamander obfuscation. Android 469+, Apple 2.0.17 (344)+, Windows/Linux 238+. |
| `tuic:// · tuic5://` | TUIC v5: `tuic://<uuid>:<password>@host:port?sni=…&alpn=h3&congestion_control=bbr&udp_relay_mode=native&pinSHA256=…#name` (the v2rayN / sing-box share format). TLS over QUIC; `congestion_control`: bbr · cubic · new_reno; `udp_relay_mode`: native (QUIC datagrams) · quic (streams). `pinSHA256` pins a self-signed certificate — `allow_insecure=1` alone is not supported by the core. TCP and UDP (with fragmentation) are relayed. Android 469+, Windows/Linux 240+, iOS/macOS/tvOS 2.0.17 (346)+; `tuic5://` alias and pasting into the “Add servers” form on iOS: Android 475+, Windows/Linux 246+, Apple 2.0.18 (355)+. |
| `anytls://` | AnyTLS over TLS: `anytls://PASSWORD@vpn.example.com:443/?sni=vpn.example.com&insecure=0#AnyTLS`. Default port: 443. Percent-encode the password and name. Certificate verification is enabled; `insecure=1` disables it only for this AnyTLS server. JSON, Base64, crypt1 and QR import are supported. [Parameters and JSON example](#anytls-and-xray-26119). |
| `naive:// · naive+https://` | NaiveProxy / HTTPS / HTTP/2 |
| `mieru:// · mierus://` | Mieru / TCP / UDP |
| `http-proxy:// · https-proxy://` | HTTP CONNECT / TLS |

**Base64 is read leniently** — standard and URL-safe alphabets, with or without padding.

A `#fragment` sets the display name (percent-encoded). It may also carry a server description — see section 04a.

## What “View config” shows

The client applies one simple rule: **if the link carries base64, it shows the decoded content; otherwise it shows the link as it is**. So `wireguard://<base64>` displays the readable `.conf`, while `vless://uuid@host:443?…` stays a link — there is nothing to decode. JSON payloads are pretty-printed.

## Subscriptions

A subscription URL may return:

- **plain text** — one link per line;

- **base64** of that same list;

- **JSON** — a full xray config, or a container with several WireGuard/AmneziaWG servers:

```
{"type":"amneziawg","version":1,"servers":[
  {"name":"Germany","config":"<base64 of .conf>"}]}
```

`type` is accepted as `amneziawg`, `awg`, `wireguard` or `wg`. A broken entry is skipped rather than failing the whole subscription.

## Encrypted header values

Header values can be sent in a closed form, so links and settings don't travel around in the open. **Any** subscription header may carry its value encrypted, using the same `crypt1/` prefix as the deep links:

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

The client strips the prefix, decrypts the payload and then treats the result exactly as if it had arrived in the clear. **Without the prefix nothing changes** — existing subscriptions keep working untouched. Encryption is **optional and per-header**: a single response can freely mix encrypted and plain values.

**The encryption is exactly the one used by `smproxy://crypt1/…` links** — AES-256-GCM, `nonce || ciphertext || tag`, base64-encoded, under the same shared key. A panel that already issues those links needs no new code: encrypt the value, prefix it with `crypt1/`, and put it in the header.

### Public encryption API

`POST https://provider.smproxy.io/public/crypto-link` — no authentication; accepts JSON or form-urlencoded.

| Request field | Required | Meaning |
|---|---|---|
| `url` | Yes | Original UTF-8 value to encrypt. |
| `type` | No | `crypt1` or `crypt2`. Omit it to use **crypt1**. |

The response contains `type` (the format actually used), `link` (complete import link), and `cryptedPart` (ciphertext only). For a metadata value, concatenate `type + "/" + cryptedPart`. An unknown type returns HTTP 400.

Default request and response:

```http
POST /public/crypto-link
Content-Type: application/json

{"url":"https://example.com/routing.json"}
```

```json
{"type":"crypt1","link":"smproxy://crypt1/<payload>","cryptedPart":"<payload>"}
```

Explicit crypt2:

```sh
curl -X POST https://provider.smproxy.io/public/crypto-link \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com/routing.json","type":"crypt2"}'
```

```json
{"type":"crypt2","link":"smproxy://crypt2/<payload>","cryptedPart":"<payload>"}
```

The equivalent form request is:

```sh
curl -X POST https://provider.smproxy.io/public/crypto-link \
  --data-urlencode 'url=https://example.com/routing.json' \
  --data-urlencode 'type=crypt2'
```

For example, use `routing-update-url: crypt2/<payload>` with the crypt2 response. Local public-key encryption is also available; it does not require the API.

[Encrypted link generator →](https://smproxy.io/link-crypto.html) — public, no sign-in needed. All tools: [Link generators](tools.md).

Both separators are accepted — `crypt1/<base64>` and `crypt1:<base64>` — but **use the slash**: it matches the deep links, so there is one format to remember.

⚠ **This is obfuscation, not secrecy.** The key ships inside every client, so anyone who takes the app apart can read these values. It keeps the profile URL out of plain sight — away from a casual glance at traffic, or from being pasted into a chat — and nothing more. Do not put anything genuinely sensitive behind it.

## Deep links

Two schemes are accepted: **`smproxy://`** (current) and `smartvpn://` (pre-rename, kept working for links already handed out). That applies to **clickable links only** — the OS hands a link to the app registered for its scheme. Inside the `routing` / `autorouting` headers any scheme word is accepted (section 07a).

| Link | Effect |
|---|---|
| `smproxy://add?url=<encoded URL>` | Add a subscription |
| `smproxy://add/<https://…> · add/<base64 URL>` | Same, path form |
| `smproxy://crypt1/<base64>` | Add from an encrypted payload |
| `smproxy://crypt2/<base64>` | Local public-key encrypted import (Apple460+, Android596+, desktop373+); see crypt2 below. |
| `smproxy://routing/add/<base64\|url>` | Import a routing profile, don't switch to it |
| `smproxy://routing/onadd/<base64\|url>` | Import and activate |
| `smproxy://autorouting/add\|onadd/<url>` | Same, plus keep it updated from that URL |
| `smproxy://routing/off` | Turn routing off |

The payload may also be passed as `?data=<base64>`. For routing links the target may hold the profile JSON, its base64, or another `smproxy://` link — all three resolve.

**Encrypted individual servers (Apple 3.0.10 / build 395, Android build 528, Windows/Linux build 276).** The payload of `smproxy://crypt1/…` may also be a supported individual server URI, including WireGuard/AmneziaWG, VLESS, VMess, Trojan, Shadowsocks, SOCKS, Hysteria2, TUIC or AnyTLS (AnyTLS requires Android 557+, Apple 421+ or Windows/Linux 310+). Encrypt the complete server URI using the same AES-GCM envelope as a subscription URL. Import is local; the decoded URI is not fetched as an HTTP subscription. The imported server remains closed: its URI and configuration are hidden, and protected content stays encrypted in backups even without a backup password. Unsupported URI schemes and invalid ciphertext are rejected.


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

## WireGuard / AmneziaWG URI-shaped links

Android 573, Apple 439 and Windows/Linux 332 also accept `amneziawg://PRIVATE_KEY@host:port?publickey=PUBLIC_KEY&address=10.0.0.2%2F32#Name` and the equivalent `wireguard://`, `awg://` and `wg://` forms. Percent-encode keys, query values and the name; the default port is 51820. This is an additional format: existing Base64 `.conf` links remain supported.

The URI is normalized through the same `.conf` parser. Supported fields include `publickey`, `presharedkey`, `address`, `dns`, `mtu`, `allowedips`, `keepalive`/`persistentkeepalive`; AWG options `jc`, `jmin`, `jmax`, `s1`–`s4`, `h1`–`h4` (including ranges), `headerprotectionkey`, `contentpaddingaddition`, the rekey/reject/keepalive timers, `maxhandshakeattempts`, `i1`–`i5`, `disablecookies` and `randomtrailers`. Query field names are case-insensitive; hyphen/underscore spelling variants normalize to the same field. IPv6 endpoints are supported. The existing `.conf` option rules apply. Native Amnezia WG/AWG containers are described below.


## Native Amnezia containers

Starting with Android 574, Apple 440 and Windows/Linux 334, WG/AmneziaWG imports also accept native Amnezia JSON containers packed as **Base64URL(uint32 big-endian uncompressed size + zlib(JSON))** (Qt `qCompress`). The same container is recognized for `vpn://`, `wireguard://`, `amneziawg://`, `awg://` and `wg://`; this is content-based decoding, not a special case limited to `vpn://`. A Base64-encoded uncompressed JSON container is accepted too. Existing plain Base64 `.conf` links and URI-shaped links continue to work.

The importer selects the container named by `defaultContainer`, reads `awg.last_config` or `wireguard.last_config` (JSON string or object), and extracts its `config` INI text. A direct INI string in `last_config` is accepted. The original configuration goes through the existing WG/AWG parser, preserving its keys, ranges and obfuscation fields; `description` supplies the name unless the link has a `#Name` fragment. An unsupported selected container is rejected rather than silently selecting another VPN. This support covers WG/AWG payloads; it does not add OpenVPN or other unsupported native protocols.

The compressed input is limited to 1 MiB of Base64 text and 4 MiB after decompression. Invalid size, corrupted zlib data and containers without a complete `[Interface]`/`[Peer]` configuration are rejected. Outer SMProxy encrypted links, Base64 wrappers and QR import continue through the same import pipeline.


## crypt2 local encryption

From Apple3.0.45(460), Android596 and desktop2.0.21(373), every encrypted-header value can also use `crypt2/<payload>` and encrypted imports can use `smproxy://crypt2/<payload>`. Unlike crypt1 generation through the API, crypt2 is generated locally with the public key. See [the exact format, public key and Node.js/Python/Go/PHP examples](deep-links-smproxy.md#crypt2-local-public-key-encryption).

<a id="plain-vless"></a>

## VLESS without TLS

From Apple **3.0.46 (462)**, Android / Android TV **598**, and Windows / Linux **2.0.23 (375)**, SMProxy accepts VLESS configurations with `security=none` and `encryption=none` for public IP addresses and domains as well as private endpoints. This restores compatibility with existing providers' plain VLESS configurations; there is no extra switch or subscription header.

The supplied connection settings are preserved: SMProxy does not automatically add TLS, REALITY or VLESS Encryption. TLS certificate verification and the requirements of transports such as XDrive remain unchanged. Existing saved plain VLESS configurations can be used after updating the application; the subscription does not need to be recreated for this core compatibility change.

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

## Sudoku, Snell 6 and TrustTunnel

These additions are prepared for the next client release. Use the same import from clipboard, file, QR image or encrypted SMProxy link as other server configurations. The browser extension delegates these protocols to the SMProxy app; it does not implement them in browser-only mode.

| Protocol | Link | Supported mode |
|---|---|---|
| TrustTunnel | `tt://?BASE64URL_TLV` | Official v0/v1/v2 share format; TLS with HTTP/2 or HTTP/3 CONNECT and UDP2. Certificate validation is enabled. |
| Snell 6 | `snell://EXAMPLE_PSK_CHANGE_ME@server.example:443?version=6&mode=default#Name` | TCP with authenticated encryption; UDP carried within the connection. `mode=unshaped` is also supported and retains encryption. |
| Sudoku | `sudoku://BASE64URL_JSON` | TCP, HTTP/HTTPS (legacy, stream, poll, auto) and WebSocket masking; builtin ASCII/entropy/directional appearance, pure or packed downlink, TCP and UDP-over-TCP. ChaCha20-Poly1305 or AES-128-GCM. |

The Snell URL is SMProxy's explicit link format. Percent-encode the PSK and name, and put IPv6 hosts in brackets. Snell4/5 links and unsafe/raw encryption modes are not accepted.

A Sudoku link contains URL-safe Base64 without padding, encoding a JSON object such as:

```json
{"n":"Example Sudoku","h":"server.example","p":443,"k":"EXAMPLE_SHARED_KEY_CHANGE_ME","a":"entropy","e":"chacha20-poly1305","x":true,"hd":true}
```

`x:true` means packed downlink; false or absent means pure Sudoku downlink. `hd:true` selects raw TCP. Otherwise `hm` selects `legacy` (default), `stream`, `poll`, `auto` or `ws`. For stream/poll/auto/ws, `ht:true` enables HTTPS/WSS with certificate validation; `hh` sets the HTTP host and `hy` sets the path root (one segment, letters/digits/underscore/hyphen). Legacy is an HTTP prelude, not a CDN tunnel. `auto` tries stream for up to 5 seconds, then poll, within a total 15-second opening timeout; it never falls back to raw or bypasses TLS. `a` may be `ascii`, `entropy`, `up_ascii_down_entropy` or `up_entropy_down_ascii`. Custom layouts and session multiplexing currently return an unsupported-setting error.

For a verified HTTPS tunnel, an example payload is:

```json
{"n":"Example Sudoku HTTPS","h":"server.example","p":443,"k":"EXAMPLE_SHARED_KEY_CHANGE_ME","hm":"auto","ht":true,"hh":"server.example","hy":"vpn","x":true}
```

The server must enable the matching HTTP mode and path root; TLS requires a valid certificate for the selected hostname. Legacy mode does not support `ht:true`.

TrustTunnel supports HTTP/2 and HTTP/3 (UDP/QUIC to the server), selected by the official share field. HTTP/3 uses standard TLS and does not accept a custom TLS fingerprint. Anti-DPI/client-random options, unsupported TLS profiles and subscription-only `tt` references are rejected. Use a server link with the required credentials. Unsupported settings cause a visible error; they are not silently discarded and do not enable direct traffic.

Country/protocol/transport filters, automatic selection, chains and provider technical-caption privacy use the same rules as other protocols. Readiness and manual checks run through the selected tunnel. New protocol imports do not introduce a separate VPN service.

## ShadowQUIC and Hysteria 2 Gecko

First builds supporting ShadowQUIC and Hysteria 2 Gecko: Android/Android TV **660**, iOS/macOS/tvOS **511**, Windows/Linux **432**. Custom ALPN in ShadowQUIC links is supported from Android/Android TV **662**, Apple **513**, Windows/Linux **435**. Panels must only send default `h3` links without an `alpn` parameter to earlier builds; newer builds can also omit it for default `h3`. These are capability thresholds by build number, not statements about availability in a particular store.

ShadowQUIC is a separate QUIC proxy with JLS authentication. Import SMProxy's explicit URI format:

```text
shadowquic://USER:PASSWORD@server.example:443?sni=cover.example&alpn=h3&udp-over-stream=1#Name
```

The `alpn` parameter selects the server ALPN, for example `alpn=custom-quic` or an ordered list `alpn=custom%2F1%2Ch3`. If omitted, it defaults to `h3`; an explicit empty value is rejected.

Percent-encode credentials and the name; bracket IPv6 hosts. `sni` is the server's camouflage hostname; `server-name` is an alias. `udp-over-stream=1` carries UDP through QUIC streams; `0` or an omitted option selects datagrams. `over-stream` is an alias. Datagram mode permits up to 1100 payload bytes; use streams for larger packets. Unknown/duplicate parameters and enabled `zero-rtt` are rejected. SMProxy disables 0-RTT. Working UDP is required; this is not HTTP/3 CONNECT.

Gecko is experimental Hysteria 2 obfuscation, not a separate protocol. Use the normal Hysteria 2 URI:

```text
hysteria2://PASSWORD@server.example:443?sni=server.example&obfs=gecko&obfs-password=EXAMPLE_OBFS_PASSWORD#Name
```

Both endpoints must use Gecko and the same obfuscation password. Gecko adds fragmentation and random padding for QUIC handshake packets on top of Salamander. SMProxy uses a 512–1200-byte size range. `obfs=salamander` retains the existing mode; unsupported obfuscation and empty passwords are not silently ignored. TLS certificate verification remains enabled. Links use the common subscription, file, QR-image and encrypted import paths, connection checks and routing.
