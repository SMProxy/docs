---
title: "App settings guide"
description: "SMProxy settings: what users configure, what comes from subscriptions and which options are controlled by the provider."
---

# App settings

Open **Settings** in SMProxy. This guide explains what each option does and how to use it. Names and availability can differ slightly between platforms. Reconnect after changing network settings; appearance settings take effect immediately.

Your subscription may supply its own connection and routing rules. Where it does, changing a local option may not replace those rules. If a setting is hidden or unavailable, ask your provider whether it is managed by the subscription.

## Choose a topic

- [Connection](connection.md)
- [Quick toggle](quick-toggle.md)
- [DNS](dns.md)
- [Censorship bypass](censorship-bypass.md)
- [Split routing](split-routing.md)
- [Routing profiles](routing-profiles.md)
- [Subscriptions](subscriptions.md)
- [Backups](backups.md)
- [Local proxy](local-proxy.md)
- [Multiplexing](multiplexing.md)
- [Privacy, data and appearance](privacy-data-appearance.md)
- [System requirements](system-requirements.md)
- [What SMProxy does not do](what-smproxy-does-not-do.md)


## Application updates

In Settings, check for updates and choose Update when a new build is available.

- APK installations on Android and Android TV download inside SMProxy with progress, then open the system installer after validating the package and signing certificate. Android may ask you to allow installation from SMProxy.
- Google Play installations on phones and tablets use the in-app Google Play update dialog. The available version follows your Google account's release track. Android TV opens the native Play Store instead.
- **Windows, from 2.0.66 (418):** install the signed SMProxy package once to add or repair the update service. Later updates download and verify a signed package, replace the application files and restart SMProxy without installer windows or an update-related UAC prompt. Downloads can be paused or cancelled before installation starts. If the service update fails or is unavailable, SMProxy starts the verified installer for the new version instead of silently reopening an older version; Windows may request administrator approval for this recovery installation. A successful installation launches the new application without a final confirmation page. Installation errors remain visible. Subscriptions and settings are preserved. Installation uses the standard Program Files\SMProxy folder. The update service does not change the separate administrator approval used by the VPN helper. If an older build keeps reopening after an update, run the current signed installer once to repair the legacy service and launch shortcuts. When needed, Windows VPN-helper permission is requested when SMProxy starts, before connecting. Connections reuse the approved helper and do not open another UAC prompt. If approval is declined, the interface remains available but VPN connections require restarting SMProxy and granting permission. During an update, a status window shows installation and application-start stages; repeated service failures switch to the verified normal installer.
- **Linux:** download progress appears inside SMProxy. The package checksum is verified before launching the installer. Administrator confirmation may be needed. If downloading fails, retry in SMProxy.
- iPhone, iPad, Apple TV and the Mac App Store version open the native App Store for installation.


### Pausing update downloads (Windows/Linux)

From Windows/Linux 309, clicking the download button again on Home or in Settings pauses the transfer. Resume continues the download. Settings also offers cancellation, including while paused. Downloading does not change VPN state; subsequent installation restarts the app and interrupts the tunnel, so connections using it may drop.

Subscription updates show the subscription name. For the internal SMProxy placeholder that was not set by the user, Android 556 and Windows/Linux 309 show “Updating subscription server list…”. Protected subscription addresses are not revealed as a fallback name.


Android 556 and iOS/macOS 3.0.34 (420) keep the main connection controls in place as connection progress, cancellation and the session timer appear. Route names use reserved space.


### Geo database loading and cancellation

Android 558+, Apple 3.0.35 (421+) and Windows/Linux 310+ keep geo preparation cancellable. The normal network path (including an already working VPN) and physical-interface fallback are tried within a bounded request window. GeoIP and GeoSite load in parallel. Apple downloads before requesting a new VPN tunnel, preventing a tunnel from depending on its own unfinished network path. Cancelling connection preparation returns control immediately and prevents the old attempt from later starting the VPN.

A network failure preserves a valid original cached for that exact source. Bundled databases are used only when they contain the required categories; missing required geo rules produce an explicit error instead of silently changing routing. Updates never disable certificate verification for geo databases.


### Text size and the active subscription

Appearance offers overall text size and a separate protocol label size. Subscription and server names default to 90%, and protocol labels to 95%. Subscription names, server names and protocol labels have separate controls, independently of the overall text size. Name controls are available from Android 561, Apple 424 and Windows/Linux 312. System text enlargement is respected. A collapsed subscription containing the connected server has a green outline, which disappears when disconnected. Available from Android 559, Apple 422, and Windows/Linux 311.


## Windows window and Settings navigation {#windows-window-and-navigation}

Windows 2.0.2 (320) shows its window when launched, including at login. Launching again opens the running client and restores a minimized window. Login startup retains its 30-second delay; auto-connect waits for network readiness.

Returning from Exclusions or another settings subpage preserves the Settings scroll position and expanded groups. Setting values are reloaded to reflect changes made in subpages.

In Windows 2.0.2 (321), Auto-connect is in System, immediately below Launch at login. It is configured separately from login startup.
