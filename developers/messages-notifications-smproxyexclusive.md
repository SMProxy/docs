# Messages / notifications (SMProxy‑exclusive)

A provider can push **in‑app messages** to their users. Messages ride inside the Provider ID check‑in response and appear in the app's inbox (bell icon + unread badge), optionally firing a system notification. Each message: `id`, `title`, `body`, optional `date`, `type` (info/update/promo/warning), `url`, `notify`, and targeting. Read state is local to each device.

### Targeting

Compose messages at `provider.smproxy.io/provider/messages`. By default a message goes to
everyone; each filter below narrows that down, and they combine.

**Platform and app build.** Tick the platforms that should receive the message. Leave the
build field empty to reach every version of that platform, or set a condition
(`<`, `≤`, `=`, `≥`, `>`) to reach only some of them.

Build numbers are **per‑platform** — iOS 200 and Android 200 are unrelated releases — so a
condition is always tied to a platform. Ticking nothing means "all platforms"; as soon as you
tick one, the others receive nothing. That is how you send "only to users still on an old
iOS build" without touching Android:

| Ticked | Build condition | Who gets it |
|---|---|---|
| nothing | — | everyone |
| iOS | — | every iOS user |
| iOS | `< 200` | iOS users below build 200 |
| iOS, Android | iOS `< 200`, Android `< 300` | old builds on both, nothing elsewhere |

**Subscription domain.** Pick a verified domain ([Domain verification — statistics without a Provider ID](domain-verification-statistics-without-a-provider-id.md)) to reach only the users whose
subscription is served from it — `*.example.com` for the domain and all its subdomains, or a
single host such as `sub.example.com` for that host alone. The list shows how many devices
are currently on each host.

**A single device.** Paste a HWID to send the message to exactly one device — handy when you
are helping one user through a problem.
