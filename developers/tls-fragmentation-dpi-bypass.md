# TLS fragmentation (DPI bypass)

Deep‑packet‑inspection (DPI) systems commonly block by reading the **SNI** (the destination domain) from the **TLS ClientHello** — the first packet of every TLS/Reality handshake. **Fragmentation** splits that ClientHello into many small TCP segments sent with tiny delays, so the DPI box can't reassemble the SNI and therefore can't cut the connection by domain. It runs entirely on the stock Xray core (a `freedom` outbound with `fragment` settings) — no extra server or infrastructure.

**The app wires it for you.** You do **not** add a `fragment` outbound to your config by hand: when fragmentation is enabled, the app inserts the `fragment` outbound and re‑routes every direct TLS/Reality egress through it automatically, on **any** config — and it leaves chained (multi‑hop) servers intact, fragmenting only the hop the DPI actually sees.

### Enabling it — the `s-fragment` header
| Value | Effect |
|---|---|
| *absent* or `off` | Off (an absent header leaves any previous value as‑is) |
| `on` | On, with the app's default parameters |
| `packets=tlshello;length=50-100;interval=10-20;maxsplit=100-200` | On, with these parameters |

Sent as an HTTP response header `s-fragment:` or as a body comment `#s-fragment: packets=tlshello;length=50-100;interval=10-20`.

Parameter names are **case-insensitive** (`maxsplit` and `maxSplit` are the same key), and the packets key is **plural** — `packets=`, not `packet=`. `packet=` belongs to `s-noise`, where it means the payload.

> **Requires an active provider id.** Like every provider‑driven field, `s-fragment` is honored only while your provider id is **active**. An inactive or unknown provider cannot drive fragmentation on users' devices.

### Parameters
| Param | Format | Default | Meaning |
|---|---|---|---|
| `packets` | `tlshello` or `N-M` | `tlshello` | Which packets to fragment. `tlshello` = only the TLS ClientHello (the packet that carries the SNI) — recommended, lowest overhead. `1-3` = the first 1–3 outgoing packets. |
| `length` | `min-max` (bytes) | `50-100` | Size of each fragment, chosen at random within the range. Smaller = harder to reassemble but more overhead. |
| `interval` | `min-max` (ms) | `10-20` | Delay between consecutive fragments, random within the range. Timing jitter defeats buffer‑and‑reassemble. |
| `maxsplit` | `min-max` | *(unset)* | Optional (newer cores only). Caps the number of fragments; omit to leave it unbounded. Older cores ignore it. |

The defaults suit most networks. Tune only for a specific DPI: heavier blocking → smaller `length` and/or larger `interval`; if throughput suffers → larger `length` and smaller `interval`.

### User override
A user can also enable fragmentation and edit these same parameters themselves, in the app under **Settings → Censorship bypass → TLS fragmentation**. That switch applies **only when you send no `s-fragment` at all** — whenever you do send it, your value wins, `off` included (see §4, «Bypass features: your setting wins over the user's»). The same order applies to `s-dns`, `s-noise` and `s-resolve`.

## REALITY: disable post-quantum key exchange

**Available starting with iOS/macOS/tvOS 2.0.39 (375), Android 2.0.6 (502), Windows/Linux 2.0.2 (258).** Off by default. Open **Settings → Censorship bypass → REALITY: disable post-quantum key exchange**. Reconnect to apply changes.

### Why this exists

Modern Chrome, Firefox and Safari presets can include the hybrid `X25519MLKEM768` group with a 1216-byte key share in TLS ClientHello. This often makes ClientHello span more than one TCP segment. On some networks, DPI or intermediate equipment may interfere with that handshake: the VPN appears connected but requests stall, or connections time out. This is only one possible cause of stalls.

When enabled, SMProxy keeps the selected fingerprint, removes **only `X25519MLKEM768` from supported_groups and key_share**, and rebuilds ClientHello, matching sing-box's REALITY client behavior. Other preset extensions remain. This does not select an older `hellochrome_120` fingerprint and is independent of TLS fragmentation. Presets without ML-KEM, such as `ios`, need no such modification.

Only outbound **REALITY** connections are affected, including REALITY outbounds in chains. Ordinary TLS, WireGuard/AmneziaWG, Hysteria2 and TUIC are unchanged. REALITY ML-DSA authentication is not disabled. Conventional X25519 key exchange remains, but hybrid post-quantum protection for key agreement is disabled. ClientHello size also depends on the fingerprint, SNI and other extensions: a single TCP segment and successful bypass are **not guaranteed**.

### Subscription control — `s-reality-disable-pq`

No active Provider ID is required. Applies only to servers belonging to that subscription, never to other subscriptions.

| Value | Effect |
|---|---|
| `true`, `1`, `on` | Remove the REALITY ML-KEM group and key share |
| `false`, `0`, `off` | Keep the original preset, even when the local toggle is on |
| Absent | Inherit the local toggle (off by default) |

Values are case-insensitive; quoted `"true"` and `"false"` also work. Invalid values do not enable the setting. Standard `crypt1/…` header-value decryption is supported.

**HTTP response header on the subscription URL:**

```http
s-reality-disable-pq: true
```

**First lines of a text file containing share links (local import or server response):**

```text
#s-reality-disable-pq: true
vless://UUID@vpn.example.com:443?security=reality&fp=chrome&...
```

**Subscription URL or direct-link query parameter:**

```text
https://panel.example.com/subscription?s-reality-disable-pq=true
vless://UUID@vpn.example.com:443?security=reality&fp=firefox&s-reality-disable-pq=true&...
```

Source precedence: **HTTP header → file/body comment → URL query → local toggle**. Explicit `false` has the same priority as `true`. Removing the subscription value restores the local setting after refresh unless a separately managed provider header still supplies it. For a full JSON configuration, use an HTTP header or URL query rather than putting a comment before JSON. Our engine receives `streamSettings.realitySettings.disablePq` as a JSON boolean.

### Verification

Reconnect to the same server. The connection log records whether disabling PQ is enabled or disabled, its source (subscription or local settings), and the number of affected REALITY outbounds. Toggle changes are logged with a reconnect reminder. Zero outbounds means the current configuration was not affected.

Compare on the same network and server; first disable TLS fragmentation and change only this setting. Server-side tcpdump shows TCP sizes and segmentation; the application log shows the effective setting and handshake errors. If connections still stall without PQ, further investigation is required: a small ClientHello alone proves neither the network nor the server is healthy.
