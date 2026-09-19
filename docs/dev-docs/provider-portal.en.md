# Provider portal

Self-service at `provider.smproxy.io` — registration, statistics, messages and link generators.

| URL | Purpose |
|---|---|
| `provider.smproxy.io/provider/register` | Registration (email + password or Google) |
| `provider.smproxy.io/provider/login` | Sign in |
| `provider.smproxy.io/provider/dashboard` | Your Provider ID + set a custom ID |
| `provider.smproxy.io/provider/stats` | Usage statistics |
| `provider.smproxy.io/provider/messages` | Compose in-app messages (section 06) |
| `provider.smproxy.io/provider/hwid-link` | Generate a device-bound smproxy://addhw/… link |
| `provider.smproxy.io/provider/crypto-link` | Generate an encrypted smproxy://crypt1/… link |

Open a provider account

Registration takes a minute and gives you a Provider ID, statistics and message broadcasting. Free.

[Create account →](https://provider.smproxy.io/provider/register?lang=en)
[Sign in](https://provider.smproxy.io/provider/login?lang=en)

Statistics in 3 steps

1Register

2Copy your Provider ID (or set a custom one)

3Add it to the subscription as the response header `providerid` / `s-providerid`

Your users' apps will start populating the statistics you see in the portal.
