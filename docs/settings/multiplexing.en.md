---
description: "Multiplexing in SMProxy: Mux settings, connection sharing and server compatibility considerations."
---

# Multiplexing

Multiplexing carries several logical connections over one physical connection to the server. It can reduce handshake overhead, but it is not automatically better — leave both toggles off unless you have a reason.

★ **Mux and XMUX are independent mechanisms**, which is why there are two switches. Turning Mux off does not disable XMUX, and vice versa.

## Mux

**All platforms · default off**

| Parameter | Default · meaning |
|---|---|
| **TCP connections** | 8 — concurrent streams per connection (−1 to 1024) |
| **XUDP connections** | 8 — concurrent UDP streams (−1 to 1024) |
| **QUIC handling** | reject — what happens to QUIC inside the Mux tunnel: reject / allow / skip |

For VLESS Vision, locally enabled Mux uses `concurrency: -1`: TCP connections are sent without Mux, while XUDP remains available. Vision does not support TCP inside Mux. Explicit Mux settings in a subscription retain priority; the client does not rewrite them.

## XMUX

**All platforms · default off · applies only to the XHTTP transport**

On any transport other than XHTTP it does nothing.

| Parameter | Default · meaning |
|---|---|
| **Streams per connection** | 16-32 — how many streams share one HTTP connection (a range is valid) |
| **Max connections** | 0 — upper bound on connections; 0 means unlimited |

If the subscription specifies its own multiplexing settings, those always take precedence over these toggles.

Open **Settings → Multiplexing**. Leave both switches off unless your provider recommends Mux or XMUX. Change one option, reconnect and compare the same sites. If performance worsens, restore the previous value and reconnect.
