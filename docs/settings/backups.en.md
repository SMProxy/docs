---
title: "Backups"
description: "Save and restore SMProxy settings and subscriptions, transfer backups between platforms and protect them with a password."
---

# Backups

Open **Settings → Backups**. Available from **3.0.1 on iOS, macOS, tvOS and Android**, and **Windows/Linux build 264**. The same `.smproxybackup` file can be restored on another supported platform.

## Create a backup

1. Select **Settings**, **Subscriptions**, or both.
2. All subscriptions are selected initially. Clear the subscriptions you do not want to include. Single servers in **My servers** are included in this selection too.
3. Optionally enable **Protect the entire backup with a password** and enter the password twice.
4. Choose **Save to file** and save the `.smproxybackup` file, or choose **Share backup**.

**Share backup** opens the system file-sharing menu on iOS, macOS and Android. On Windows/Linux it copies the generated backup file for pasting into a messenger or email client. The same subscription selection, password and encryption apply to both export actions. File sharing is available from Apple build **382**, Android **511** and desktop **265**.

Settings include connection options, DNS, censorship bypass, local proxies, appearance, subscription refresh, routing profiles and exclusions. Where supported, the selected servers for automatic Wi-Fi/mobile connections are retained. Settings can be restored only on the exact source platform: Android, iOS, macOS, tvOS, Windows and Linux are separate. Windows settings cannot be restored on Linux, or vice versa. On another platform, restore subscriptions only; the app disables settings restoration before changing any data. Appearance backups include text scales, density, padding and spacing overrides. Device identity/HWID is never transferred.

Subscriptions remain transferable between platforms. Their full configurations, keys, protocol and transport parameters, provider metadata and favorites are preserved. Restoring subscriptions without settings imports their linked routing profiles only, leaving unrelated global profiles and settings unchanged.

Subscriptions include the URL, downloaded configuration, single servers, favorites, provider identifier, linked routing profiles and subscription options received in response headers. An internet connection is not required just to read the saved configurations; refreshing a subscription still requires access to its provider.

**Protected subscriptions remain encrypted inside every backup**, including a backup without an overall password. Their URLs, configurations and header options are encrypted together. Routing profile contents are also encrypted. An optional backup password adds protection to the entire file, including settings and ordinary subscriptions. Keep that password: there is no password recovery.

## Restore a backup

1. Choose **Open backup** and select the file.
2. If the backup has a password, enter it. An incorrect password or a damaged encrypted file is rejected before restoration.
3. Review the source platform, creation time and subscription list. Choose whether to restore settings, subscriptions, or both, if present.
4. Choose a subscription restore mode:
   - **Add / update matching subscriptions** preserves other subscriptions. A matching URL or subscription identifier updates the existing entry instead of creating a duplicate.
   - **Replace all subscriptions** removes the current subscription list and replaces it with the backup. Explicit confirmation is required.
5. Choose **Restore**. Reconnect the VPN to use restored network settings. On Android, close and reopen Settings to see all restored values.

Restoring a backup does not unlock a protected subscription or grant access to hidden configurations. Platform permissions, such as VPN permission, still need to be granted on the destination device.

## Transfer over Wi-Fi

Available from Apple build **454**, Android **589** and Windows/Linux **349**. Both devices must have a version with Wi-Fi transfer support to use the app scanner. No internet or third-party app is required: connect both devices to the same local network. A computer may use Ethernet; a phone hotspot also works if devices can reach each other. Guest-network isolation may prevent a connection.

1. On the sending device, select the backup contents and choose **Send over Wi-Fi**.
2. Scan the QR with the receiving phone’s normal camera or the SMProxy QR scanner. The normal camera opens a local web page: choose **Open in SMProxy** or download the backup file.
3. Without a camera, enter the displayed local address and eight-digit code in **Backups → Wi-Fi transfer → Connect**.
4. The receiving app shows a preview. Enter the backup password if needed, choose the contents and confirm **Restore**. Opening a QR never adds a subscription or restores data automatically.

For the reverse direction, choose **Receive over Wi-Fi** on the destination. Scan its QR on the sending device, select the contents and choose **Send over Wi-Fi**. The local browser page also lets you upload an existing `.smproxybackup` file. Password entry and restoration confirmation remain on the receiving device. Apple TV and Android TV use these same **Send over Wi-Fi** and **Receive over Wi-Fi** buttons.

The QR contains a temporary local address, not the backup itself. A session lasts ten minutes and stops when you leave the backup screen or choose **End transfer**. Files travel directly between devices; they are not uploaded to a backup service. Only subscriptions transfer between different platforms; the app blocks incompatible settings.

## Backup filenames

Saved, shared and transferred files use `SMProxy_YYYY-MM-DD.smproxybackup`. When exactly one subscription is selected, its name is included: `SMProxy_SmartVPN_2026-11-21.smproxybackup`. This also applies to settings plus one subscription. Emoji, flags and special characters are removed, spaces become underscores, and letters and digits are retained. If the cleaned name is empty, the generic name is used. The date is always last.

## Apple TV and Android TV (older builds)


TV devices transfer backup files through a browser on a phone or computer in the same local network:

- To export, select the backup contents and choose **Save to file** on the TV. Open the displayed address in your browser and choose **Download backup**.
- To restore, choose **Open backup** on the TV, open its displayed address in your browser, select a backup file and choose **Upload**. Enter the password and confirm restoration **on the TV**.

The address is temporary and specific to that session. Transfer stops when you leave the backup screen or after ten minutes. Files are transferred directly over the local network; this feature does not upload them to a backup service.
