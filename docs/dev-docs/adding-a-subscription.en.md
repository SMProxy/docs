---
description: "Add a subscription to SMProxy: supported configuration formats, JSON, URI, WireGuard and AmneziaWG, server import and subscription updates."
---

# Adding a subscription




Three import methods:

🔗

**Subscription link**

Paste an https://… link — the server returns the config body and headers.

📷

**QR code**

Scan a QR encoding a URL or an smproxy:// deep-link.

⚡ **Deep-link**

An smproxy://… link opened from a browser/message or pasted into the add form — resolved on all platforms.

The subscription body can be a list of `vless://…`, base64links, a base64 blob, JSON configs — or a **plain WireGuard / AmneziaWG `.conf`** (`[Interface]` / `[Peer]`, exactly the text the official client takes; all AmneziaWG parameters are honoured). A `.conf` body yields one server; the URL can be anything that serves the text (a panel endpoint, a static file, a paste). All routing, branding and expiry arrive in the **response headers** (section 04).

## Import a Base64-encoded link

**Available in Apple 3.0.13 (399) for iOS, iPadOS, macOS and tvOS; Android 3.0.1 (531); Windows/Linux 2.0.2 (279).**

Paste the complete encoded string into **Add subscription**, either as plain Base64 or with the `base64:` prefix. The decoded content must be a complete subscription URL (`https://…`) or server link (`vless://…`, `vmess://…`, `wireguard://…` and other supported protocols). SMProxy then uses the usual subscription or single-server import flow.

Standard Base64 and URL-safe Base64 are accepted, including omitted `=` padding and line breaks. The actual server parameters are preserved. Base64 is an encoding, not encryption; wrapping a protected SMProxy link does not remove its protection. Invalid strings are not treated as usable links.

You can also paste Base64 containing a complete server list with body metadata (`#profile-title:`, traffic limits and other supported headers). SMProxy imports every server into a local subscription and applies the same metadata rules as for a downloaded subscription. A list pasted without a URL cannot update automatically; its original body is saved locally. A custom name entered in the import dialog takes precedence over the body title.


## Server links: encryption and transport parameters

From Apple 3.0.7 (392), Android 524 and Windows/Linux 273, server-link import preserves VLESS `encryption` (including VLESS Encryption), REALITY `pqv` and `spx`, TLS `alpn`/`ech`/`pcs`/`vcn`, and supported transport parameters. `pqv` maps to `realitySettings.mldsa65Verify`; `spx` maps to `realitySettings.spiderX`. XHTTP `extra` is retained as a complete JSON object, including nested objects and value types. VMess QR `scy`, `fp` and ALPN are preserved; both VMess QR JSON and URI links are accepted. SOCKS credentials and plaintext SIP002 Shadowsocks 2022 userinfo are also retained.

For links that were already imported, update the subscription after installing the new app. Reimport a standalone server link to rebuild its stored configuration. Export still uses the original server link when available.

Only parameters supported by the bundled core can be used. Generic TLS `allowInsecure`, external Shadowsocks plugins and obsolete mKCP seed/header layouts are not enabled by importing their names. Explicit certificate-verification opt-out is supported only for AnyTLS and Hysteria 2. From Apple 3.0.8 (393), Android 525 and Windows/Linux 274, `support-x25519mlkem768=true` in a VLESS link is mapped to `realitySettings.disablePq=false` and takes precedence over subscription/client PQ defaults. The URI parameter itself is not an Xray JSON field. TLS key shares, VLESS Encryption and REALITY ML-DSA verification are separate mechanisms.

<a id="plain-vless"></a>

## VLESS without TLS

From Apple **3.0.46 (462)**, Android / Android TV **598**, and Windows / Linux **2.0.23 (375)**, SMProxy accepts VLESS configurations with `security=none` and `encryption=none` for public IP addresses and domains as well as private endpoints. This restores compatibility with existing providers' plain VLESS configurations; there is no extra switch or subscription header.

The supplied connection settings are preserved: SMProxy does not automatically add TLS, REALITY or VLESS Encryption. TLS certificate verification and the requirements of transports such as XDrive remain unchanged. Existing saved plain VLESS configurations can be used after updating the application; the subscription does not need to be recreated for this core compatibility change.

## Import a configuration file or an image with a QR code

In **Add configuration**, choose **Config file or image with a QR code**. Select one `.conf`, `.json` or `.txt` configuration file, or an image containing a QR code. You can also drag a file into the existing import dialog where the platform supports file dragging.

Text configurations use UTF-8 and are limited to 512 KiB. QR images can be up to 20 MiB; PNG and JPEG are the most portable choices, and other image formats depend on system support. The image is processed locally. Use an image with one QR code. An unreadable image or a missing/ambiguous code produces an error; data is never truncated.

The file text or decoded QR payload appears in the same input field. Review it, optionally enter a name, then select **Add**. Links, subscriptions, Base64 and protected/device-bound links continue through the ordinary importer with the same checks. A file name does not replace the server's own name.

On phones and computers, **View config → Show QR code** exports an open single link. Protected configurations are not exposed. A generated QR supports up to 2300 UTF-8 bytes; larger configurations remain available through Copy or file sharing. Apple TV receives configurations through the existing phone-to-TV pairing flow: import the file or QR image on your phone, then send the configuration to the TV.
