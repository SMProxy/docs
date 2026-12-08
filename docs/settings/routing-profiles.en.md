---
title: "Routing profiles — app settings"
description: "Choose a routing profile in SMProxy: site access rules, geo databases, DNS settings and profiles supplied by your subscription."
---

# Routing profiles

**All platforms · default off (none selected)**

A **routing profile** is a complete rule set — what goes straight out, what goes through the tunnel and what is blocked, plus optional DNS. Where the routing rules above are a short list of addresses you keep by hand, a profile is a ready-made set, usually supplied by your provider.

**Where profiles come from.** You import one by a link (from a message or a QR code), or it arrives with your subscription. A profile is only *added* to the list — switching it on stays your decision.

**Choosing one.** Settings → Routing → *Routing profiles*: pick a profile, or **Off** to use none. A profile marked ↻ updates itself from its source on its own schedule.

**When changes take effect.** On all platforms, choosing, disabling, editing or updating a routing profile applies the next time the tunnel starts. The current connection keeps its routing rules, DNS and geo databases. Saving a profile does not restart VPN or download its geo databases immediately. Disconnect and connect again when you want to apply the new profile.

**Per subscription.** A subscription can use its own profile regardless of the global choice — set it while editing that subscription:

| Choice | Effect |
|---|---|
| **Use the global one** | The profile selected in Settings applies (default) |
| **Do not apply** | No routing profile for this subscription, even if a global profile is on |
| **A profile name** | That profile applies whenever you connect to this subscription's servers |

The routing rules above keep working independently of profiles. The profile format and how providers hand them out are in the [developer docs → routing profiles](../dev-docs/routing-profiles.md).
