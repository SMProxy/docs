# Censorship bypass

### TLS fragmentation
*All platforms.* Default **off**.

Splits the TLS handshake so DPI systems cannot match the SNI in a single packet. Parameters:

| Parameter | Default | Meaning |
|---|---|---|
| Packets | `tlshello` | Which packets to fragment |
| Length | `50-100` | Fragment size range, bytes |
| Interval | `10-20` | Delay between fragments, ms |
| Max split | *(empty)* | Optional cap on the number of fragments |

A provider can enable fragmentation for its own users via a subscription header (or via a check-in response). **The provider's value takes precedence over this toggle** — including when the provider turns fragmentation off; your own switch applies only when the provider sends nothing. That is deliberate: these parameters have to match what the server expects. Defaults suit most blocking setups — change them only if a specific network needs it.

### Noise packets
*All platforms.* Default **off**.

Sends junk data before the handshake so DPI cannot recognise the start of the connection. Works alongside fragmentation — the two use the same egress and do not conflict.

| Parameter | Default | Meaning |
|---|---|---|
| Type | `rand` | Junk content: `rand`, `str` or `hex` |
| Packet | `50-100` | Junk packet size range, bytes |
| Delay | `10-20` | Delay before the handshake, ms |

⚠️ As with fragmentation, **the provider's setting takes precedence over yours** — including when the provider turns it off. That is deliberate: noise has to match what the server expects. The same order applies to all four bypass features (`s-fragment`, `s-noise`, `s-dns`, `s-resolve`).

### Server address over DoH
*All platforms.* Default **off**.

Looks up the server's address over HTTPS **before** connecting. Use it where the local DNS returns a forged answer for the server's domain — without it the app would get a wrong address and never connect.

| Parameter | Default | Meaning |
|---|---|---|
| DoH resolver | doh.ffmuc.net | Which resolver to ask |
| Resolver IP | *(empty)* | Address of the resolver itself, for networks where even its domain is poisoned |

If the resolver does not answer within a second and a half, the normal lookup is used — the setting can only help, never block a connection. The provider's setting takes precedence over yours.
