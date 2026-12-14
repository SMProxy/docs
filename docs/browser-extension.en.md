---
description: "SMProxy browser extension for Chrome, Edge and Firefox: installation, standalone proxies, subscriptions, app mode and installation identifiers."
---
# Browser extension

## Install from a store

[Chrome Web Store](https://chromewebstore.google.com/detail/smproxy/cjoagcphajeoichphainpmheoeadjlkp) · [Microsoft Edge Add-ons](https://microsoftedge.microsoft.com/addons/detail/maobknkefpdflopnmebianppkclfbbbi) · [Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/smproxy/)

Choose your browser’s store. Updates are installed through the store. [Website guide](https://smproxy.io/browser-extension.html).

## Two modes

**Browser only** needs no app and configures the browser proxy. It supports HTTP/HTTPS and passwordless SOCKS4/SOCKS5. Firefox also supports authenticated SOCKS5 with remote DNS. Chromium requires the app for password-protected SOCKS. Other device apps are unaffected.

**Through SMProxy** needs a compatible desktop client and a separately installed Native Messaging bridge. It lists the client's servers and subscriptions and executes explicit user commands. Existing or starting app VPN sessions are only observed: opening the popup or refreshing a list never restarts them. Disconnect the current connection before starting another. The bridge is included in compatible Windows/Linux desktop packages. macOS uses the separately installed signed Native Messaging helper and a compatible client. ShadowQUIC and Hysteria2 Gecko imports require desktop 432 / Apple 511 or newer; their URL options are preserved.

From 0.1.10, ShadowQUIC and Hysteria2 Gecko links are handed to the app with all URL options preserved. Browser only mode supports HTTP/HTTPS/SOCKS.

## One proxy, no file needed

Open **Add proxy**, choose HTTP, HTTPS or SOCKS5, and enter address and port. Add login and password only when required. Paste `host:port`, `user:password@host:port`, `host:port:user:password` or a complete proxy URI into Address to fill the fields automatically. The password stays hidden.

**Add and connect** saves the proxy and connects the browser; **Save only** changes no connection. Adding the same proxy again reuses its saved entry. HTTPS means TLS to the proxy itself; an ordinary HTTP proxy can also carry HTTPS websites.

Authenticated SOCKS5 works without the app in Firefox. Chrome/Edge offer import into SMProxy instead. An existing or starting app VPN is not replaced. List, file, link and subscription imports remain separate.

## Import and connection

1. Install from the store and open the extension from the browser toolbar.
2. Add a server/subscription. Paste a link, configuration list, or select a text file.
3. Choose Browser only, select a server and connect.
4. Check exit IP and latency. Use explicit Disconnect to finish.

Ordinary `http://` and `https://` URLs remain subscriptions. Individual proxies use `http-proxy://USER:PASSWORD@proxy.example:8080` or `https-proxy://USER:PASSWORD@proxy.example:443`. SOCKS5: `socks5://USER:PASSWORD@proxy.example:1080`.

Imports include individual links, text and Base64 lists, simple JSON proxies and compatible Xray configurations. Browser-incompatible protocols and options are marked app-required instead of silently rewritten. Custom TLS certificates, special SNI settings and complex chains require the app. A failed subscription refresh preserves the old list and never changes the active proxy snapshot.

## Verification and exceptions

The check is an HTTPS IP lookup through the selected proxy with a five-second timeout, not an ICMP ping. A failed check keeps the proxy in place without an automatic direct fallback. Only explicit domain exceptions connect directly, and edited exceptions apply on the next connection. If the check endpoint is excluded, verification refuses a direct request. Browser-internal traffic and loopback bypass remain subject to browser rules; this is not a system-wide kill switch.

## Installation ID and storage

Subscription requests send `X-Hwid: smpb-<UUID>` and `User-Agent: SMProxy/0.1.14/10-BrowserChromium`, `-BrowserEdge`, or `-BrowserFirefox`. This is a random installation ID in a browser profile, not a hardware HWID or the desktop app's HWID. It survives updates and restarts; clearing data or using another profile creates a new ID. IP checks do not send X-Hwid. Ordinary websites do not receive the ID and keep their browser User-Agent.

Servers and credentials are stored locally with AES-256-GCM and a non-extractable IndexedDB key in the same profile. This is not the system keychain or protection against a compromised browser. There is no cloud sync or browsing-history analytics. [Privacy policy](https://smproxy.io/extension-privacy.html).

## ZIP for manual installation and testing

Use the Chrome, Edge or Firefox store links above for normal installation. The archives below remain available for manual installation, testing and development.

- [Chromium ZIP · 0.1.14](https://gitlab.com/api/v4/projects/85891243/packages/generic/browser-extension/0.1.14/SMProxy-Browser-Chromium-Store-0.1.14.zip)
- [Firefox ZIP · 0.1.14](https://gitlab.com/api/v4/projects/85891243/packages/generic/browser-extension/0.1.14/SMProxy-Browser-Firefox-Store-0.1.14.zip)
- [SHA-256](https://gitlab.com/api/v4/projects/85891243/packages/generic/browser-extension/0.1.14/SHA256SUMS-browser-0.1.14.txt)

GitHub mirror (primary packages remain on GitLab):

- [Chromium ZIP](https://github.com/SMProxy/smproxy-binary/releases/download/browser-extension-0.1.14/SMProxy-Browser-Chromium-Store-0.1.14.zip)
- [Firefox ZIP](https://github.com/SMProxy/smproxy-binary/releases/download/browser-extension-0.1.14/SMProxy-Browser-Firefox-Store-0.1.14.zip)
- [SHA-256](https://github.com/SMProxy/smproxy-binary/releases/download/browser-extension-0.1.14/SHA256SUMS-browser-0.1.14.txt)


### Additional extension headers

Only subscription requests send the browser metadata that is actually available:

| Header | Source and value |
|---|---|
| `X-Device-Os` | `runtime.getPlatformInfo()`: Windows, macOS, Linux, Android, ChromeOS, OpenBSD or iOS, when the browser returns a known OS family. |
| `X-Device-Locale` | Browser UI locale, such as `ru_RU` or `en_US`; a region is not invented when only a language is available. |
| `X-App-Version` | Extension version and build: `0.1.14 (12)`. |
| `X-App-Build` | Extension build number: `10`, independent of native app builds. |
| `X-Device-Model` | Only a nonempty model actually returned by the browser's Client Hints API. Usually absent on desktop browsers. |

`X-Ver-Os` is omitted: the OS family is available, but an exact version is not guaranteed. Unavailable fields are omitted. These fields, like X-Hwid, are not added to ordinary pages or IP checks.


## Server filters

From extension **0.1.7**, filter the server list in order: **Country → Protocol → Transport**. Countries come from names, flags and provider descriptions. **No country** selects unrecognised locations. Choices narrow with the preceding filter and reset when no longer available. Filtering does not change the active browser proxy or device VPN.

From 0.1.14, a slow subscription download does not block connecting to a saved proxy. A completed refresh preserves the active connection; a subscription removed while downloading is not restored.
