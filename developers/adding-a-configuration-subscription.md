# Adding a configuration / subscription

Three ways to import:
- **Subscription URL** — paste an `https://…` link (returns a config body + headers).
- **QR code** — scan a QR that encodes the URL or a `smproxy://` deep‑link.
- **Deep‑link** — a `smproxy://…` link opened from a browser/message, or pasted into the add form (resolved on every platform).

The subscription body may be a list of `vless://…` links, or a base64 blob, or JSON configs. All routing/branding/expiry comes from the **response headers** ([Subscription response headers (reference)](subscription-response-headers-reference.md)).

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
