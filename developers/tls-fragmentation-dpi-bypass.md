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
