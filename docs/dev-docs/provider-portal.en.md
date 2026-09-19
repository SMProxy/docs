# Provider portal

Self‑service, on **provider.smproxy.io**:

| URL | Purpose |
|---|---|
| `provider.smproxy.io/provider/register` | Register (email + password, or Google) |
| `provider.smproxy.io/provider/login` | Log in |
| `provider.smproxy.io/provider/dashboard` | Your Provider ID + set a custom ID |
| `provider.smproxy.io/provider/stats` | Usage statistics |
| `provider.smproxy.io/provider/messages` | Compose in‑app messages ([Messages / notifications (SMProxy‑exclusive)](messages-notifications-smproxyexclusive.md)) |
| `provider.smproxy.io/provider/hwid-link` | Generate a device‑bound `smproxy://addhw/…` link |
| `provider.smproxy.io/provider/crypto-link` | Generate an encrypted `smproxy://crypt1/…` link |
| `provider.smproxy.io/provider/domains` | Verify your subscription domains ([Domain verification — statistics without a Provider ID](domain-verification-statistics-without-a-provider-id.md)) |
| `provider.smproxy.io/provider/notices` | Notices you receive from us |

**Get statistics in 3 steps:** register → copy your Provider ID (or set a custom one) → put it in your subscription as the `providerid` / `s-providerid` response header. Your users' apps then populate the stats you see in the dashboard.
