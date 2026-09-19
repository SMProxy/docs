# Server description

A per‑server caption displayed under the server name **instead of** the default protocol label (`VLESS | TCP | Reality`). Use it to say something the label can't — `Netflix / streaming`, `для игр`, `10 Гбит/с`. Unlike the headers above it is not sent per subscription: it rides with each individual server.

**Honored only while the provider id is active** — the same gating as `s-fragment` and `s-dns`. Without an active provider id the app falls back to the protocol label.

| Rule | Value |
|---|---|
| Field name | `serverDescription` |
| Encoding | **base64** |
| Max length | **30 characters** (longer values are truncated with `…`) |

**In share links** — inside the `#fragment`, after the title, separated by `?`:

```
vless://uuid@host:443?security=reality&type=tcp#🇳🇱 Netherlands?serverDescription=0J3QsNC00ZHQttC90YvQuQ==
```

The same syntax works for `vless://`, `trojan://`, `ss://` and `socks://`.

**In vmess links** — a field inside the base64‑encoded JSON body:

```json
{ "ps": "🇳🇱 Netherlands", "add": "host", "port": "443", "serverDescription": "0J3QsNC00ZHQttC90YvQuQ==" }
```

**In JSON configs** — inside a `meta` object next to `remarks`:

```json
{
  "remarks": "🇳🇱 Netherlands",
  "meta": { "serverDescription": "0J3QsNC00ZHQttC90YvQuQ==" },
  "outbounds": [ … ]
}
```

A value that isn't valid base64, or decodes to nothing, is ignored — the server keeps its protocol label rather than showing broken text.
