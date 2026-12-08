---
description: "HTTP request headers sent by SMProxy to subscription servers: client and device information, identification and provider panel integration."
---

# Request headers (client → server)

Every native app subscription fetch carries these headers, so a panel can identify the device and bind a subscription to it (a routing-profile download carries only the `User-Agent`; geo-database downloads carry none):

| Header | Value |
|---|---|
| `X-Hwid` | **Stable device id**. Computed once on first launch and never changes afterwards — not on app updates and not on reinstall. Shown in the app’s About screen; it is what `addhw` links compare against. Each client app has its own HWID scheme, so a device bound in another client is a different HWID for the panel. |
| `X-Device-Os` | `Android` · `iOS` · `macOS` · `tvOS` · `Windows` · `Linux` |
| `X-Ver-Os` | OS version string — e.g. `16`, `18.6`, `10.0.26200` |
| `X-Device-Model` | Device model — e.g. `SM-S942B`, `iPhone16,2`, `PC` |
| `X-Device-Locale` | `ru_RU` etc. — device language and region |
| `X-App-Version` | `2.0.5 (422)` — marketing version + build in one string |
| `X-App-Build` | `422` — build number alone — the value to gate on (Android 423+, Apple 313+, desktop 199+; older builds send only `X-App-Version` and the `User-Agent`) |
| `User-Agent` | `SMProxy/<version>/<build>-<OS>` — e.g. `SMProxy/2.0.5/422-Android`. Use it when you want to serve different content to different builds |

All header names are case-insensitive.

## `User-Agent` — one format on every platform

```
SMProxy/<marketing version>/<build>-<OS>
```

| Platform | Example |
|---|---|
| Android | `SMProxy/2.0.5/422-Android` |
| Android TV | `SMProxy/2.0.6/506-AndroidTV` |
| iOS / iPadOS | `SMProxy/2.0.9/312-iOS` |
| macOS | `SMProxy/2.0.9/312-macOS` |
| tvOS | `SMProxy/2.0.9/312-tvOS` |
| Windows | `SMProxy/2.0.2/198-Windows` |
| Linux | `SMProxy/2.0.2/198-Linux` |

It is sent on every subscription fetch and whenever a routing profile is downloaded by URL. **The build number is what you gate on** — the third segment grows on every release and never repeats, while the marketing version can stay the same across several builds. A panel that serves different content to different builds should parse it like this:

```
^SMProxy/[^/]+/(\d+)-(AndroidTV|Android|iOS|macOS|tvOS|Windows|Linux|BrowserChromium|BrowserEdge|BrowserFirefox)$
```

From Android build 506, TVs and TV boxes send the `-AndroidTV` suffix; phones and tablets keep `-Android`. TV detection uses television UI mode or the Leanback/television system features. Older builds also sent `-Android` on TVs. `X-Device-Os` remains `Android`; use `User-Agent` to distinguish TVs.

## Browser extension: User-Agent and installation ID

Starting with extension 0.1.6 (build 6), subscription requests send `X-Hwid: smpb-<UUID>` and `User-Agent: SMProxy/<version>/<build>-BrowserChromium`, `-BrowserEdge`, or `-BrowserFirefox`. External IP checks use this User-Agent too, but do not send `X-Hwid`. Ordinary web pages retain their browser User-Agent and do not receive this identifier.

The extension's `X-Hwid` is a random installation identifier for one browser profile, not a hardware HWID or the SMProxy app's device ID. It survives extension updates and browser restarts. Clearing extension data, uninstalling, or using another profile creates a new ID. It is not synced between browsers. Providers can count installations against subscription limits, but this is not protection against limit evasion. Browsers do not provide a hardware HWID; the extension does not invent a device model or OS version.

Examples: `SMProxy/0.1.6/6-BrowserChromium`, `SMProxy/0.1.6/6-BrowserEdge`, `SMProxy/0.1.6/6-BrowserFirefox`. Extension build numbers are independent of native app builds; compare versions within the same client family. Use `(?i)^SMProxy/` for general detection. Standalone extension support is limited to HTTP/HTTPS and SOCKS; other protocols require a compatible app. These headers do not imply support for all native client features.

Version 0.1.1 used the ordinary browser User-Agent without an installation ID.


### Additional extension headers

Only subscription requests send the browser metadata that is actually available:

| Header | Source and value |
|---|---|
| `X-Device-Os` | `runtime.getPlatformInfo()`: Windows, macOS, Linux, Android, ChromeOS, OpenBSD or iOS, when the browser returns a known OS family. |
| `X-Device-Locale` | Browser UI locale, such as `ru_RU` or `en_US`; a region is not invented when only a language is available. |
| `X-App-Version` | Extension version and build: `0.1.6 (6)`. |
| `X-App-Build` | Extension build number: `6`, independent of native app builds. |
| `X-Device-Model` | Only a nonempty model actually returned by the browser's Client Hints API. Usually absent on desktop browsers. |

`X-Ver-Os` is omitted: the OS family is available, but an exact version is not guaranteed. Unavailable fields are omitted. These fields, like X-Hwid, are not added to ordinary pages or IP checks.
