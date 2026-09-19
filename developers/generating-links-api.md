# Generating links (API)

Two public endpoints on **provider.smproxy.io** turn a subscription URL into a ready‑to‑share `smproxy://` link. Both accept **form‑urlencoded or JSON**; both return `{ "link": "…" }`.

### Encrypted link — `crypt1`
Hides the real subscription URL inside an encrypted `smproxy://crypt1/…` link (anyone can import it; the URL stays private).

`POST https://provider.smproxy.io/public/crypto-link`

| Param | Required | Meaning |
|---|---|---|
| `url` | yes | Full subscription / config URL |

Response `200`: `{ "link": "smproxy://crypt1/<encrypted>" }` · Error `400`: `{ "error": "url required" }`

```bash
curl -X POST https://provider.smproxy.io/public/crypto-link \
     -d 'url=https://your-panel.example.com/sub/happ?token=…'
```

### Device‑bound link — `addhw`
Binds a subscription to one device's HWID — it opens only on that device (anti‑sharing).

`POST https://provider.smproxy.io/public/hwid-link`

| Param | Required | Meaning |
|---|---|---|
| `hwid` | yes | Target device HWID (from the app's About screen) |
| `url` | yes | Full subscription / config URL |

Response `200`: `{ "link": "smproxy://addhw/<encrypted {u,h}>" }` · Error `400`: `{ "error": "hwid and url required" }`

```bash
curl -X POST https://provider.smproxy.io/public/hwid-link \
     -d 'hwid=<HWID>' -d 'url=https://…'
```

Logged‑in providers can also generate these from the portal pages **`/provider/crypto-link`** and **`/provider/hwid-link`** (a form: paste the URL → get the link + a QR code).
