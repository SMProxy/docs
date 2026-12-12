---
description: "The smproxy:// URL scheme: import subscriptions and servers, open the app and integrate SMProxy with websites and provider panels."
---

# Deep-links (`smproxy://`)

| Form | Meaning |
|---|---|
| `smproxy://add?url=<url-encoded https URL>` | Add a subscription by URL |
| `smproxy://add/<https URL> · add/<base64 URL>` | Same, as a path |
| `smproxy://crypt1/<base64 AES-GCM of the encrypted URL>` | Add an encrypted subscription link (URL hidden) |
| `smproxy://addhw/<base64 AES-GCM {"u":url,"h":hwid}>` | Device-bound subscription — works only on the device with a matching HWID; on others: “link belongs to another device”. |
| `smproxy://addhw/crypt2/<payload>` | Device-bound crypt2 link; requires updated clients, see [compatibility](#addhw-crypt2). |
| `smproxy://import/<data>` | Auto-detect and import: a subscription URL, a server link (vless://, wireguard://, …), base64 of either, or a raw WireGuard/AmneziaWG .conf (INCY form) |
| `smproxy://onadd/<url>` | Short form of routing/onadd/<url> — download a routing profile from the URL and activate it (INCY form) |
| `smproxy://connect · open` | Connect to the selected server (INCY form) |
| `smproxy://disconnect · close` | Disconnect |
| `smproxy://toggle` | Toggle the tunnel |
| `smproxy://status` | Just open the app |

crypt1 uses a shared AES-256-GCM key; crypt2 uses the published public key. `addhw` binds a link to a matching device HWID. Tapping a link goes through the deep-link handler; pasting into the add form accepts the same forms.

**Other clients' links, pasted or scanned.** The forms above are accepted with **any scheme** when the link is pasted into the add form or scanned with the in-app camera: `happ://add/<url>`, `incy://import/<data>`, `v2raytun://import/<url>`, `streisand://import/<url>`, `<anything>://install-sub?url=…`, `sub://<base64 url>` (Shadowrocket). Encrypted links of other clients (`happ://crypt4/`, `incy://crypt1/`) cannot be decoded — the app says so. The app does **not** claim `happ://` / `incy://` system-wide on Android, iOS or macOS; on Windows and Linux it registers them only when no other handler is installed, so an installed Happ or INCY keeps its links.

Besides its own schemes the app is registered for `vpn://` (WireGuard/AmneziaWG links, all platforms) and, on Android 469+ and iOS/macOS/tvOS 2.0.17 (346)+, for `hysteria2://`, `hy2://` and `tuic://` and `tuic5://` — a server link of these kinds opens in SMProxy straight from the browser or a messenger.

`anytls://` links also open directly in SMProxy (Android 557+, Apple 421+, Windows/Linux 310+).

**Encrypted individual servers (Apple 3.0.10 / build 395, Android build 528, Windows/Linux build 276).** The payload of `smproxy://crypt1/…` may also be a supported individual server URI, including WireGuard/AmneziaWG, VLESS, VMess, Trojan, Shadowsocks, SOCKS, Hysteria2, TUIC or AnyTLS (AnyTLS requires Android 557+, Apple 421+ or Windows/Linux 310+). Encrypt the complete server URI using the same AES-GCM envelope as a subscription URL. Import is local; the decoded URI is not fetched as an HTTP subscription. The imported server remains closed: its URI and configuration are hidden, and protected content stays encrypted in backups even without a backup password. Unsupported URI schemes and invalid ciphertext are rejected.

### Local chain configuration snapshots

Android 549+, Windows/Linux 302+ and Apple 3.0.29 (415)+ recognize a generated JSON configuration with `meta.smproxyChain = {version: 1, hops: [...]}`. Each ordered hop records `order`, the visible server name and an optional ISO country code. The outbound array is exit-first: `proxy`, then `smproxy-chain-N` down to `smproxy-chain-0`. Each inner outbound uses `streamSettings.sockopt.dialerProxy` to refer to the preceding hop in connection order. The first server’s DNS and routing rules are retained. Its original proxy target is remapped to `proxy`, the full chain, and a final TCP/UDP catch-all rule targets `proxy`. Auxiliary direct/block/DNS outbounds referenced by the entry rules are retained. `meta.smproxyChain.stripIntermediate` records the checkbox and `sources` carries `geoipURL`, `geositeURL` and `routingProfile` for portable imports and TV pairing. Source encryption, REALITY, TLS and transport settings are copied unchanged; existing dependent configurations are not flattened.

This marked profile is a local snapshot rather than a refreshable subscription URL. It can be imported as JSON and transported through TV pairing. Protected snapshots use the existing `smproxy://crypt1/…` envelope; import recognizes this specific chain structure and preserves the protection flag. Other encrypted link formats keep their existing behavior. A failed hop is not replaced with a direct outbound.



From Android 550, Windows/Linux 303 and Apple 3.0.30 (416), chain envelopes also permit `wireguard` outbounds, including AmneziaWG settings. Intermediate WireGuard endpoint datagrams use `streamSettings.sockopt.dialerProxy`; each WireGuard hop sets `settings.noKernelTun: true` for stack isolation. Endpoint keys, peer settings and obfuscation parameters are preserved. Single-member balancers are normalized only when they select the same sole proxy and have no different fallback; their entry rules are remapped instead of discarded. Multi-member selection is not flattened.


### Local automatic-selection definitions

From Android 551, Windows/Linux 304 and Apple 3.0.31 (417), locally created Auto profiles use the reserved `meta.smproxyAuto` version 2 marker with `scope` (`subscription`, `all`, `favorites`), `subscriptionId` and `interval` (seconds). This is a client-managed reference to subscriptions stored on that device, not a provider HTTP header or an Xray balancer. The unresolved definition is blocked; the client must select a responding complete server config before starting the tunnel. Candidate DNS, routing rules, routing profile and geo sources retain their original subscription ownership. A standalone definition does not carry or recreate its referenced subscriptions; transfer the relevant subscriptions with the application backup/pairing flow.


<a id="windows-companion-import"></a>

### Automatic subscription import from a companion file (Windows)

Starting with Windows 305, place `subscriptions.txt`, `subscriptions.json`, or `subscriptions.conf` beside the SMProxy installer or the installed `SMProxy.exe`. Setup copies companion files beside the installed executable. Import happens when the application next starts, for the Windows user running it; setup itself does not connect to subscription servers. Installing without launching leaves import until the first launch.

`subscriptions.txt` can contain one subscription URL per line (HTTP, HTTPS, or an SMProxy link), a Base64-encoded link/list with or without `base64:`, or a server list. A server list stays a single group. JSON and WireGuard/AmneziaWG configuration files use the regular import parser. Use UTF-8; a BOM is accepted. The maximum is 4 MiB per file. Only these three names are read; other neighboring files are ignored.

Successful entries are recorded separately for each Windows user and are not imported again on restart, even if the user later deletes the imported subscription. New entries in a changed file are imported; failed entries are retried on the next launch. Existing subscriptions with the same stored source are skipped. Imports show the usual success or error messages. Source files are not deleted. Do not distribute a file containing private subscription links or keys to unintended recipients.


### Selection progress and profile creation

On Android 553, Windows/Linux 306 and Apple 3.0.32 (418), + imports subscriptions and servers. Create Auto and chain profiles under Subscriptions → ⋮ → Create profile. The action is hidden without subscriptions; clicking outside closes the menu. Apple TV offers Auto creation and supports ready-made chains.

Initial selection shows checked candidates and offers Cancel. Sequential checks stop after three successful responses or a 25-second window. The lowest latency among completed checks wins; the entire source is not necessarily tested on every attempt. An in-flight network call may finish later, but a cancelled attempt cannot start a tunnel. Source traversal rotates between checks. The chosen server keeps its DNS, routing and geo sources.


### Connection status after selecting a server

From Android 554 and Apple 3.0.33 (419), choosing a server opens Home with the connection status. Android scrolls to the connection control; Apple TV focuses it. Windows/Linux 307 also show the connection state and selected server above the list. Selection does not change favorites or automatically start a disconnected VPN. Existing switching behavior is preserved while connected.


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


<a id="crypt2"></a>

<a id="addhw-crypt2"></a>

## Device-bound crypt2 links (addhw)

**Supported by Android / Android TV 597+, Apple 461+, Windows / Linux 374+. Android and desktop builds are published; Apple 461 is uploaded to App Store Connect; TestFlight availability and store release depend on Apple review.** Earlier clients must use the legacy crypt1 form. Ordinary crypt2 links have their separate, earlier minimum versions below.

- Legacy/default: `smproxy://addhw/<crypt1-payload>` — unchanged.
- New: `smproxy://addhw/crypt2/<crypt2-payload>`.
- Updated clients also accept explicit `smproxy://addhw/crypt1/<crypt1-payload>`; use the legacy form when supporting older clients.
- The legacy `smartvpn://` scheme accepts the same forms. Foreign schemes do not unlock HWID links.

Encrypt the UTF-8 JSON **object** `{"u":"https://example.com/sub/abc","h":"DEVICE_HWID"}`. `u` must be an HTTP(S) subscription URL; `h` is the HWID shown by SMProxy on the target device. The crypt2 payload uses exactly the public key/envelope documented below, without a nested `smproxy://crypt2/` prefix inside the payload.

The client decrypts first, checks the HWID case-insensitively, then imports the URL through the existing device-bound path. A wrong HWID, invalid JSON/URL or failed authentication tag is rejected; there is no unbound fallback. Import via clicking, QR and pasting follows the same check. This is a client-side binding, not server-side authentication.

For local generation, pass `JSON.stringify({u: url, h: hwid})` to the published crypt2 encoder, then replace only its leading `smproxy://crypt2/` with `smproxy://addhw/crypt2/`. Do not encrypt the subscription URL alone: the binding requires both fields.

### HWID generator API

`POST https://provider.smproxy.io/public/hwid-link` — no authentication; JSON and form-urlencoded are supported.

| Request field | Required | Meaning |
|---|---|---|
| `url` | Yes | HTTP(S) subscription URL. |
| `hwid` | Yes | Target SMProxy device HWID. |
| `type` | No | `crypt1` or `crypt2`; defaults to **crypt1**. |

Default request: `{"url":"https://example.com/sub/abc","hwid":"DEVICE_HWID"}`.

Default response:

```json
{"type":"crypt1","link":"smproxy://addhw/<payload>","cryptedPart":"<payload>"}
```

For crypt2:

```sh
curl -X POST https://provider.smproxy.io/public/hwid-link \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com/sub/abc","hwid":"DEVICE_HWID","type":"crypt2"}'
```

```json
{"type":"crypt2","link":"smproxy://addhw/crypt2/<payload>","cryptedPart":"<payload>"}
```

```sh
curl -X POST https://provider.smproxy.io/public/hwid-link \
  --data-urlencode 'url=https://example.com/sub/abc' \
  --data-urlencode 'hwid=DEVICE_HWID' \
  --data-urlencode 'type=crypt2'
```

`type` in the response identifies the encryption actually used. `cryptedPart` is only the encrypted JSON, without `addhw/` or `crypt2/`. Use `link` unchanged for import/QR. Invalid type returns HTTP 400. The website [HWID generator](https://smproxy.io/link-hwid.html) also has a type selector, defaulting to crypt1.

## crypt2: local public-key encryption

Available from Apple (iOS, macOS, tvOS) **3.0.45 (460)**, Android / Android TV **3.0.1 (596)** and Windows / Linux **2.0.21 (373)**. Older clients do not support `crypt2`; use `crypt1` for those versions. Existing `crypt1` links and the current API remain compatible.

A panel or provider can generate `crypt2` entirely locally with the public key below. There is no API call, registration or Provider ID requirement for encryption/import. Provider-gated metadata retains its normal active-Provider-ID requirements after decryption.

- Import / QR: `smproxy://crypt2/<payload>` (legacy `smartvpn://crypt2/` also accepted).
- Encrypted response-header or body-metadata value: `crypt2/<payload>`; `crypt2:<payload>` is also accepted for metadata.
- Routing: `smproxy://routing/onadd/crypt2/<payload>`; encrypt the routing JSON or source URL as the plaintext.
- The plaintext is the original UTF-8 value, not its Base64 representation. Subscription URLs, supported individual server links, lists and routing payloads follow the same import checks as `crypt1`.
- Encrypted subscriptions retain the same hidden-URL/config behavior as `crypt1`, including backup and TV transfer. This is independent of the existing provider-authorized `hide-settings: 0` override.

The website generators let you choose **crypt1** or **crypt2** when encrypting. **crypt1 remains selected by default** and calls the existing SMProxy API. **crypt2 encrypts locally in your browser** with the published public key; the input is not uploaded. This choice is available in the encrypted-link, Base64 and WireGuard/AmneziaWG generators. Device-bound `addhw` generation still uses its existing API. crypt2 requires Android/Android TV build 596+, Windows/Linux 2.0.21 (373)+ or Apple 3.0.45 (460)+. See [crypt2 format and examples](deep-links-smproxy.md#crypt2-local-public-key-encryption).

### Public key

Save this complete SPKI PEM as `crypt2-public.pem`. It is safe to distribute; **do not generate your own replacement key pair**: clients need the matching private key. Key ID: `b9e3c20a4eaedb4d` (first eight raw bytes of SHA-256 of the DER SPKI).

```pem
-----BEGIN PUBLIC KEY-----
MIIBojANBgkqhkiG9w0BAQEFAAOCAY8AMIIBigKCAYEA0er4HtHHZXM0LV3XUyoi
26NdshuR/ypxRQpFGpwBXI6l4VWr6Leln+VG16OH1FaHLNhrSX3bPTlEi0ZsLiH1
D3WQsi7pFJsYl3/zBXHo/ExEfbJDcHWL+iW/xw2W5vCfAikKH0Rcikc4UpwE0Isp
v7PiAMHsBEBz6ymFIW8XGeWEJk/m9y3ve+TalimHXukQSiR9TrdRCHaoihi+PvxS
QZt0CVmiaLye3kEeZ0cP6SP8DQVA3FOLmrhv9Q9zoEn9w2bMFsZlpSQ4+sO9ekFJ
yv9lTc5vXATlNqrWw+yPlJFK9x6mRslVwfG8w6KfsEts2ywRgGifX/aWjGYBZ02K
6anJIAnr9EfXe/lzN5+mRfWGeR8cPO8tXB3RGrvpFfsL8v//xGoYAr38m93CIDIT
UQd3LvFgTo9xh1PAaSpQAziZZznPADqhH0SvYNbnWumbpGdk/yZjvxSsZfriavf3
4qIgAxdLrdXVp98f7cXiRR95bhoCPRyS+QaRZAP/pGlbAgMBAAE=
-----END PUBLIC KEY-----
```

Only the public key is published here. The matching private key is embedded in the clients and must not be included in panel examples. This enables local encryption without distributing the decryption key to panel code; it does not make a client-held private key impossible to extract, and encryption does not authenticate the provider.

### Exact interoperable format

1. Generate a fresh random 32-byte AES key and a fresh random 12-byte nonce for every encryption.
2. Encrypt the AES key with RSA-3072 OAEP: digest **SHA-256**, MGF1 digest **SHA-256**, empty label. The wrapped key is exactly 384 bytes. Do not use OAEP's SHA-1 defaults.
3. Encrypt the original UTF-8 text with AES-256-GCM, that key and nonce, a 16-byte tag and the exact 14-byte ASCII additional authenticated data `SMProxy crypt2` (no newline/NUL).
4. Concatenate **raw bytes**: `keyId[8] || wrappedKey[384] || nonce[12] || ciphertext[N] || tag[16]`. Total: `N + 420` bytes. Key ID is bytes `b9 e3 c2 0a 4e ae db 4d`, not its hexadecimal ASCII spelling.
5. Encode with URL-safe Base64 without padding and prefix with `smproxy://crypt2/` for an import link or `crypt2/` for a metadata value. Clients also accept standard Base64 and padding. Do not percent-encode or Base64-wrap the plaintext before encryption.

Never reuse the AES key/nonce. Unknown key IDs, malformed or modified envelopes, failed OAEP/GCM validation and invalid UTF-8 are rejected. Generated links are intentionally different on each invocation; compare their decrypted plaintext, not byte-for-byte ciphertext. `crypt2` is not a signature.

### Local encryption examples

All examples below read only `crypt2-public.pem`, print a complete import link and require no private key or network request. For a metadata value replace the leading `smproxy://crypt2/` with `crypt2/`; for routing append that value after `smproxy://routing/onadd/`.

### Node.js (standard library)

```javascript
// Node.js standard library; reads only the public key.
const crypto = require('node:crypto');
const fs = require('node:fs');
function encryptCrypt2(text, publicPem) {
  const publicKey = crypto.createPublicKey(publicPem);
  const spki = publicKey.export({ type: 'spki', format: 'der' });
  const keyId = crypto.createHash('sha256').update(spki).digest().subarray(0, 8);
  const key = crypto.randomBytes(32), nonce = crypto.randomBytes(12);
  const wrapped = crypto.publicEncrypt({ key: publicKey, padding: crypto.constants.RSA_PKCS1_OAEP_PADDING, oaepHash: 'sha256' }, key);
  if (wrapped.length !== 384) throw new Error('SMProxy crypt2 requires its RSA-3072 public key');
  const cipher = crypto.createCipheriv('aes-256-gcm', key, nonce);
  cipher.setAAD(Buffer.from('SMProxy crypt2', 'utf8'));
  const body = Buffer.concat([cipher.update(text, 'utf8'), cipher.final()]);
  return 'smproxy://crypt2/' + Buffer.concat([keyId, wrapped, nonce, body, cipher.getAuthTag()]).toString('base64url');
}
module.exports = { encryptCrypt2 };
if (require.main === module) {
  if (process.argv.length !== 4) throw new Error('Usage: node encrypt-crypt2.js crypt2-public.pem "https://example.com/sub/abc"');
  console.log(encryptCrypt2(process.argv[3], fs.readFileSync(process.argv[2], 'utf8')));
}
```

```sh
node encrypt-crypt2.js crypt2-public.pem "https://example.com/sub/abc"
```

### Python 3 + cryptography

```python
# pip install cryptography
import base64, hashlib, os, sys
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def encrypt_crypt2(text, public_pem):
    public = serialization.load_pem_public_key(public_pem)
    spki = public.public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    kid = hashlib.sha256(spki).digest()[:8]
    key, nonce = os.urandom(32), os.urandom(12)
    wrapped = public.encrypt(key, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
    if len(wrapped) != 384:
        raise ValueError('SMProxy crypt2 requires its RSA-3072 public key')
    sealed = AESGCM(key).encrypt(nonce, text.encode('utf-8'), b'SMProxy crypt2')
    payload = base64.urlsafe_b64encode(kid + wrapped + nonce + sealed).decode().rstrip('=')
    return 'smproxy://crypt2/' + payload

if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('Usage: python encrypt-crypt2.py crypt2-public.pem "https://example.com/sub/abc"')
    with open(sys.argv[1], 'rb') as f:
        print(encrypt_crypt2(sys.argv[2], f.read()))
```

```sh
python -m pip install cryptography
python encrypt-crypt2.py crypt2-public.pem "https://example.com/sub/abc"
```

### Go (standard library)

```go
package main

import (
    "crypto/aes"
    "crypto/cipher"
    "crypto/rand"
    "crypto/rsa"
    "crypto/sha256"
    "crypto/x509"
    "encoding/base64"
    "encoding/pem"
    "fmt"
    "io"
    "os"
)

func encryptCrypt2(text string, publicPEM []byte) (string, error) {
    block, _ := pem.Decode(publicPEM)
    if block == nil { return "", fmt.Errorf("invalid public key") }
    parsed, err := x509.ParsePKIXPublicKey(block.Bytes)
    if err != nil { return "", err }
    public, ok := parsed.(*rsa.PublicKey)
    if !ok || public.Size() != 384 { return "", fmt.Errorf("RSA-3072 public key required") }
    kid := sha256.Sum256(block.Bytes)
    key, nonce := make([]byte, 32), make([]byte, 12)
    if _, err = io.ReadFull(rand.Reader, key); err != nil { return "", err }
    if _, err = io.ReadFull(rand.Reader, nonce); err != nil { return "", err }
    wrapped, err := rsa.EncryptOAEP(sha256.New(), rand.Reader, public, key, nil)
    if err != nil { return "", err }
    blockCipher, err := aes.NewCipher(key)
    if err != nil { return "", err }
    gcm, err := cipher.NewGCM(blockCipher)
    if err != nil { return "", err }
    out := append([]byte{}, kid[:8]...)
    out = append(out, wrapped...)
    out = append(out, nonce...)
    out = gcm.Seal(out, nonce, []byte(text), []byte("SMProxy crypt2"))
    return "smproxy://crypt2/" + base64.RawURLEncoding.EncodeToString(out), nil
}

func main() {
    if len(os.Args) != 3 { panic("Usage: go run encrypt-crypt2.go crypt2-public.pem URL") }
    public, err := os.ReadFile(os.Args[1]); if err != nil { panic(err) }
    link, err := encryptCrypt2(os.Args[2], public); if err != nil { panic(err) }
    fmt.Println(link)
}
```

```sh
go run encrypt-crypt2.go crypt2-public.pem "https://example.com/sub/abc"
```

### PHP 8.5+ + OpenSSL

```php
<?php
// PHP 8.5+ with OpenSSL: the final parameter explicitly selects OAEP SHA-256.
function encryptCrypt2(string $text, string $publicPem): string {
    $public = openssl_pkey_get_public($publicPem);
    if ($public === false) throw new RuntimeException('Invalid public key');
    $details = openssl_pkey_get_details($public);
    if ($details === false || $details['type'] !== OPENSSL_KEYTYPE_RSA || $details['bits'] !== 3072) {
        throw new RuntimeException('RSA-3072 public key required');
    }
    $spki = base64_decode(preg_replace('/-----[^-]+-----|\s/', '', $details['key']), true);
    $kid = substr(hash('sha256', $spki, true), 0, 8);
    $key = random_bytes(32); $nonce = random_bytes(12);
    if (!openssl_public_encrypt($key, $wrapped, $public, OPENSSL_PKCS1_OAEP_PADDING, 'sha256')) {
        throw new RuntimeException('RSA encryption failed');
    }
    $body = openssl_encrypt($text, 'aes-256-gcm', $key, OPENSSL_RAW_DATA, $nonce, $tag, 'SMProxy crypt2', 16);
    if ($body === false) throw new RuntimeException('AES encryption failed');
    return 'smproxy://crypt2/' . rtrim(strtr(base64_encode($kid . $wrapped . $nonce . $body . $tag), '+/', '-_'), '=');
}
if ($argc !== 3) throw new RuntimeException('Usage: php encrypt-crypt2.php crypt2-public.pem URL');
echo encryptCrypt2($argv[2], file_get_contents($argv[1])) . PHP_EOL;
```

```sh
php encrypt-crypt2.php crypt2-public.pem "https://example.com/sub/abc"
```

PHP before 8.5 cannot select the required OAEP digest with this built-in function: use a library with explicit OAEP SHA-256/MGF1 SHA-256 support instead of changing the padding. [PHP API reference](https://www.php.net/manual/en/function.openssl-public-encrypt.php).


[crypt2-public.pem](../assets/crypt2/crypt2-public.pem) · [Node.js](../assets/crypt2/encrypt-crypt2.js) · [Python](../assets/crypt2/encrypt-crypt2.py) · [Go](../assets/crypt2/encrypt-crypt2.go) · [PHP](../assets/crypt2/encrypt-crypt2.php) · [Test vectors](../assets/crypt2/test-vectors.json)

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
