# Routing rules (exclusions)

*All platforms.*

Decides which traffic goes through the tunnel and which goes straight out. Three modes:

| Mode | What it does |
|---|---|
| **Off** | Everything goes through the tunnel. The provider's own routing rules still apply |
| **Bypass list** | Everything goes through the tunnel **except** the entries you list — those go direct |
| **Only list** | **Only** the entries you list go through the tunnel; everything else goes direct |

Two kinds of entry:

- **Domain** — a hostname pattern (see below)
- **IP / CIDR** — a single address (`1.2.3.4`) or a subnet (`10.0.0.0/8`). One field takes both

### Domain patterns — how they actually match

⚠️ **`*.example.com` does NOT work.** Wildcards are not part of the syntax; the asterisk is treated as a literal character and the rule silently never matches. This is the single most common mistake, because the wildcard form looks like it should work.

The entry is passed to the routing engine as-is, and it understands four forms:

| You write | What it matches |
|---|---|
| `example.com` | **Substring** — matches `example.com` and `sub.example.com`, but also `notexample.com.somewhere.net` |
| `domain:example.com` | The domain **and all its subdomains** — this is what people mean by `*.example.com` |
| `full:example.com` | **Exact match only**, no subdomains |
| `regexp:^.*\.example\.com$` | A regular expression |

**In short:** to cover a domain together with its subdomains, write `domain:example.com`. Plain `example.com` usually works too — it's a substring search, so subdomains are included — but it can match unrelated hosts that happen to contain that string.

Regular expressions are supported via the `regexp:` prefix, though for the subdomain case they are unnecessary.

### What is always tunnelled

Regardless of mode, two things are forced through the tunnel: the app's own service domains and the hosts of your subscriptions. Otherwise a subscription refresh would go out over the direct connection, and providers that filter by tunnel address would simply refuse to hand over the config.

Changing the mode or the list requires reconnecting — the app says so rather than silently restarting the tunnel.
