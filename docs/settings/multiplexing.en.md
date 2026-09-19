# Multiplexing

Multiplexing carries several logical connections over one physical connection to the server. It can reduce handshake overhead, but it is not automatically better — leave both toggles off unless you have a reason.

**Mux and XMUX are independent mechanisms**, which is why there are two switches. Turning Mux off does not disable XMUX, and vice versa.

### Mux
*All platforms.* Default **off**. Works with any transport.

| Parameter | Default | Meaning |
|---|---|---|
| TCP connections | `8` | Concurrent streams per connection (−1 to 1024) |
| XUDP connections | `8` | Concurrent UDP streams (−1 to 1024) |
| QUIC handling | `reject` | What happens to QUIC inside the Mux tunnel: `reject` / `allow` / `skip` |

### XMUX
*All platforms.* Default **off**. **Applies only to the XHTTP transport** — on any other transport it does nothing.

| Parameter | Default | Meaning |
|---|---|---|
| Streams per connection | `16-32` | How many streams share one HTTP connection (a range is valid) |
| Max connections | `0` | Upper bound on connections; `0` means unlimited |

If the subscription specifies its own multiplexing settings, those always take precedence over these toggles.
