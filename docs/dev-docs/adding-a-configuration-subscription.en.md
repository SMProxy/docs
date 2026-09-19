# Adding a configuration / subscription

Three ways to import:
- **Subscription URL** — paste an `https://…` link (returns a config body + headers).
- **QR code** — scan a QR that encodes the URL or a `smproxy://` deep‑link.
- **Deep‑link** — a `smproxy://…` link opened from a browser/message, or pasted into the add form (resolved on every platform).

The subscription body may be a list of `vless://…` links, or a base64 blob, or JSON configs. All routing/branding/expiry comes from the **response headers** ([Subscription response headers (reference)](subscription-response-headers-reference.md)).
