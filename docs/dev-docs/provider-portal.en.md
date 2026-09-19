# Provider portal

The portal at **[provider.smproxy.io](https://provider.smproxy.io/provider/register)** is
self-service: registration, your Provider ID, usage statistics, in-app messages and link
generators. It is free and takes a minute to set up.

[Create an account](https://provider.smproxy.io/provider/register) ·
[Sign in](https://provider.smproxy.io/provider/login)

## What you get

- **Provider ID** — your identifier; you can set a custom one instead of the generated value.
- **Statistics** — how many devices use your subscriptions.
- **Messages** — in-app broadcasts, see [Messages & notifications](messages-notifications.md).
- **Link generators** — encrypted and device-bound links, see [Link generators](tools.md).
- **Domain verification** — statistics without a Provider ID, see [Domain verification](domain-verification-statistics-without-a-provider-id.md).

Portal sections change along with the app — the current list is always in the portal itself.

## Statistics in three steps

1. Register.
2. Copy your Provider ID, or set your own.
3. Send it with the subscription as the `providerid` or `s-providerid` response header.

Your users' apps then start filling in the statistics you see in the portal. More about the
identifier in [Provider ID](provider-id.md), and about what it unlocks in
[What needs an active Provider ID](what-needs-an-active-provider-id.md).
