---
description: "Server descriptions in SMProxy: how providers supply labels and additional text for server rows in the app."
---

# Server description

A per-server caption shown under the server name **in addition to** the default protocol label (`VLESS | TCP | Reality`). Use it to say something the label can't — *Netflix / streaming*, *for gaming*, *10 Gbps*. Unlike the keys above it is not sent per subscription: it rides with each individual server.

🔒 **Honored only while the provider id is active** — the same gating as `s-fragment` and `s-dns`. Without an active provider id the app falls back to the protocol label.

| Rule | Value |
|---|---|
| `serverDescription` | Field name |
| **base64** | Encoding in links (plain text in JSON configs) |

## In share links

Inside the `#fragment`, after the title, separated by `?`:

```
vless://uuid@host:443?security=reality&type=tcp#🇳🇱 Netherlands?serverDescription=TmV0ZmxpeCAvIHN0cmVhbWluZw==
```

The same syntax works for `vless://`, `trojan://`, `ss://` and `socks://`.

## In vmess links

A field inside the base64-encoded JSON body:

```
{ "ps": "🇳🇱 Netherlands", "add": "host", "port": "443", "serverDescription": "TmV0ZmxpeCAvIHN0cmVhbWluZw==" }
```

## In JSON configs

Inside a `meta` object next to `remarks` — here the value is **plain text**, not base64:

```
{
  "remarks": "🇳🇱 Netherlands",
  "meta": { "serverDescription": "Netflix / streaming" },
  "outbounds": [ … ]
}
```

In links, a value that isn't valid base64, or decodes to nothing, is ignored — the server keeps its protocol label rather than showing broken text.

## Hiding technical captions — `s-hide-protocol`

Default: protocol and transport are visible; `serverDescription` supplements rather than replaces them. An **active Provider ID** can send `s-hide-protocol: 1` to hide technical captions for the subscription, including automatic selection, chain catalogues and app-mode browser integration. The server stays available by name and country, but does not match protocol/transport searches or filtered selections, and its technical categories are excluded from filter choices. This is display/search policy; connection configuration, DNS and routing are unchanged. It is not encryption of the configuration.

Send `s-hide-protocol: 0` to show the captions again. Only literal `1` and `0` are accepted; missing or invalid values leave the saved choice unchanged. The setting is per subscription and persists until an explicit change. Accepted as an HTTP response header, a `#s-hide-protocol: 1` body header, or the same key in the provider account / telemetry `sub-headers`. The existing active-provider and header-decryption rules apply. Standalone browser-only mode has no provider telemetry account; native app mode respects the native client's visibility policy.

```http
s-hide-protocol: 1
```

