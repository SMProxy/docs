---
description: "SMProxy privacy and appearance settings: logs, app data, themes and branding display."
---

# Privacy, data & appearance

## Data encryption on Windows and Linux

From **2.0.52 (404)**, saved subscriptions, app settings and routing profiles are encrypted using the system key store. Windows protects them with the Windows user account; Linux requires an available, unlocked keyring such as GNOME Keyring or KWallet. The insecure `basic_text` backend is not used.

Existing data migrates automatically. If the key is unavailable or a file cannot be decrypted, the app displays an error and preserves the original file. Unlock the system keyring and reopen the app. To move data to another device, export a backup instead of copying internal app files; a password for the entire backup is a separate choice.

The runtime VPN configuration is passed to the core through stdin without temporary JSON files. Cleaning Temp cannot remove a required launch configuration. Logs and files explicitly exported by the user are not automatically encrypted by this storage protection.

### Diagnostics

off · opt-in

**iOS, tvOS, macOS only**

Apple platforms ask for consent before sending any diagnostic check-in. This gate is intentionally Apple-only, to satisfy App Store requirements.

### Traffic statistics

off

**All platforms**

Counts uploaded/downloaded bytes locally. Nothing is transmitted.

With statistics on, two more toggles decide what the badge under the server name shows: **Show speed** — the current speed in Mbit/s; **Show session traffic** — bytes moved in this session. Both are off by default, so the badge is hidden until you enable one (Android 471+, iOS/macOS/tvOS 2.0.17 (348)+, Windows/Linux 241+). On desktop the toggles take effect immediately.


### Signature check

off

**All platforms**

Requires subscriptions to carry a valid provider signature; unsigned subscriptions are rejected.

### Logs

From Android 569, Apple 3.0.39 (436) and Windows/Linux 326, open a log and select **Search log** to find a word or phrase, ignoring case. The arrows move to the previous or next match and wrap around; the counter shows the current position and total matches. Matches are highlighted, with the current match marked separately. Search covers the loaded text: select **Show full log** first to search the entire saved file. Closing search clears the highlights without deleting the log. On mobile, the compact search bar opens only when requested. tvOS does not provide an in-app text log viewer.

Since **Apple 3.0.9 (394), Android 526 and Windows/Linux 275**, logs use a default storage limit of **512 KiB per file**. Open **Settings → Advanced → Log file size, KiB** next to the timeout fields to change it. Values from **128 to 16384 KiB** are accepted; leave the field empty to restore the default. This preference is included in settings backups.

A log initially displays only its last **128 KiB**. Press **Show full log** to read the entire saved file. **Share/Export always includes the entire saved file**, even while the preview is displayed. The log list loads names, dates and sizes rather than every file's contents. Export copies the file in small blocks.

**All platforms**

Connection/core, application and subscription logs can be viewed, copied and cleared in the app. Trimmed automatically (oldest first) and never grow without bound. Nothing is uploaded.

### Theme

System

**All platforms**

System (default), light, or dark.

### Language

**All platforms**

Russian and English. Follows the system language and can be changed in-app; the interface updates immediately.

### Reset

**Android, iOS, tvOS, macOS**

Removes every subscription, setting and log, returning the app to a freshly installed state.

## Log actions

Every individual log has its own actions, so you don't have to wipe everything to get rid of one entry.

| Action | What it does |
|---|---|
| **Copy** | Puts the log text on the clipboard |
| **Share** | Hands the log to the system share sheet as a .log file, so you can send it via any app — messenger, mail, cloud storage. On Windows and Linux there is no share sheet, so it saves the file wherever you choose instead |
| **Clear this log** | Deletes just this one log, leaving the rest untouched |

Sharing sends a file rather than pasted text, so long logs arrive as an attachment instead of an unreadable wall of text. Logs are shared only when you choose to — the app never sends them anywhere on its own.


## Appearance — subscription text sizes

Available from Android 562, Apple 3.0.35 (427), and Windows/Linux 313. Four sizes can be adjusted independently from **60–120%**: general card text, subscription names, server names, and protocol labels. The selected server label on Home also follows the server-name size. Defaults: general text 100%, names 90%, protocol labels 95%.

Providers can supply these values in metadata for **that subscription only**. An **active Provider ID** is required. Overrides never write to the user's global preferences or change another subscription.

```http
s-fonts: {"text":80,"subscription-name":85,"server-name":80,"protocol":70}
```

In a server-list body use the same value after `#s-fonts: `. Plain responses, Base64 lists and `crypt1`-encrypted metadata values are supported like other headers. Provider-panel delivery uses the same key in provider-panel settings.

| JSON field | Scope |
|---|---|
| `text` | General text in this subscription's card and server rows, including traffic, expiry, update time and contacts |
| `subscription-name` | Subscription name |
| `server-name` | Server names in lists and the selected server label on Home |
| `protocol` | Protocol and transport labels |

Values must be **numeric percentages**, such as `80`, not `0.8` or the string `"80"`. The inclusive range is 60–120. Unknown fields, wrong types, out-of-range values and malformed JSON are ignored. Missing fields inherit the user's local preference. `text` sets the general scale; the other fields additionally scale their respective labels. System font enlargement remains respected and touch targets do not shrink.

When the subscription response stops sending `s-fonts`, local preferences apply again unless the value belongs to provider-panel delivery. provider-panel settings follows the existing ownership rule: the panel clears only values it set. Overrides are not applied while the Provider ID is absent or inactive.


## Appearance — density and spacing

Available from Android 562, Apple 3.0.35 (427), and Windows/Linux 314. **Settings → Appearance → Density and spacing** contains global card layout preferences. Values use **dp**, Android logical units that scale with screen density, rather than physical pixels or font-size percentages.

Density: `compact`, `normal` (default), or `comfortable`. Selecting a preset resets individual spacing to that preset; each spacing value can then be adjusted separately. Reset spacing restores the normal preset.

| Parameter | Range, dp | Compact / normal / comfortable | Purpose |
|---|---|---|---|
| `card-padding-x` | 6–24 | 6 / 10 / 16 | Left and right padding inside the subscription header |
| `card-padding-y` | 0–16 | 0 / 2 / 8 | Top and bottom padding inside the subscription header |
| `info-gap` | 0–12 | 0 / 1 / 6 | Space between contact, traffic, expiry and update-time rows |
| `server-padding-y` | 2–16 | Android: 4 / 9 / 12; Apple 449+ / Windows/Linux 343+: 2 / 4 / 12 | Padding inside each server row above and below its name/protocol |
| `server-gap` | 0–12 | 0 / 6 / 8 | Additional spacing between server rows |
| `card-gap` | 0–24 | 6 / 10 / 16 | Additional spacing between subscription cards |

Font sizes are separate (`s-fonts`). Touch targets do not shrink: server rows retain a minimum height of 48 dp, so reducing padding further may stop reducing the row's height.

### Provider delivery — `s-layout`

```http
s-layout: {"density":"compact","card-padding-x":8,"info-gap":2,"server-gap":0}
```

In a subscription body:

```text
#s-layout: {"density":"compact","card-padding-x":8,"info-gap":2,"server-gap":0}
vless://…
```

Plain server lists, whole-list Base64, `crypt1`-encrypted values and provider-panel settings delivery are supported. HTTP headers take priority over body lines. An **active Provider ID** is required. Overrides apply **only to that subscription**, never write global preferences and never change another subscription.

A supplied `density` selects the base preset; explicit numeric JSON fields override it. Without `density`, the user's global layout is the base. Unknown fields are ignored for future extension. Wrong types, out-of-range numbers and unknown preset names are ignored. Removal follows existing header ownership: a subscription clears its own values, while panel delivery clears only its own. Inactive providers use local preferences. Units follow the platform: Android dp, iOS/macOS pt, and Windows/Linux CSS px. tvOS scales the base spacing grid by 1.5 and retains a minimum row focus height of 66 pt. Older app versions ignore the optional parameter.

## About and Home statistics

**About** includes **GitLab** and **Release history** links. Release history opens in the app’s language; Apple TV shows QR codes to open the links on a phone.

Home does not reserve an empty statistics area while the VPN is disconnected. Connection progress and enabled statistics retain their own area during a connection; speed and session traffic are shown only when their respective settings are enabled.


### Server panel on Windows and Linux

From Windows/Linux 2.0.2 (328), **Hide servers** in the top bar narrows the native window to the connection screen while preserving its right edge. Expanding restores the previous width or maximized state. Other pages, such as Settings, temporarily use the normal width. The connection button and other content stay centered in the available area. **Show servers** remains visible in the top bar to restore the list. The app remembers this choice across launches. Importing a subscription opens the panel and scrolls to the imported group.

Windows/Linux 2.0.2 (327): language selection is next to the theme selector. Text sizes and spacing are in separate collapsible sections; click a section heading to expand its controls.

Windows/Linux 2.0.2 (328): System, containing launch at login, auto-connect and its delay, is directly after Connection. Diagnostics is collapsed by default. Expanded sections have a distinct background and heading color. Check for updates is a separate button without a duplicate heading. The preferred IP type is a plain label above the selector.

## Copying the device ID

In About, tapping the device ID copies the complete value and shows “ID copied to clipboard” (Android 572, Apple 438, Windows/Linux 331). On desktop and Apple platforms the confirmation appears over the content without moving the rows; repeated taps renew it. tvOS has no device-ID clipboard action. On Windows/Linux, Statistics is collapsed by default alongside the other optional settings; startup controls, update checking and reset remain visible.


On iOS, macOS and Apple TV, text sizes and density/spacing are separate collapsible sections under Appearance. Both start closed; opening or closing them does not change saved sizes or spacing. On iOS and macOS, language is immediately below the theme selector, above both sections.

## Action controls

First choose an action under Action to customize. Its name, location in the app and preview appear above the controls. Only the selected action’s settings are shown.

Open **Settings → Appearance → Action controls** to configure **Check**, **Account** and **Support** separately.

By default, actions keep their existing appearance. Only **text size** is adjusted, from **75% to 150%**, with **100%** as the default. Changing text size does not automatically turn links into buttons.

Enable **Show as button** for an action to reveal additional options: The initial button size is Compact, with smaller inner padding; text size is controlled separately. Choose Regular or Large for a more spacious button.

| Setting | Options |
|---|---|
| Button size | Compact, regular, large |
| Button style | Glass, filled, outline |

The preview updates immediately. Reset this action restores the original appearance and 100% text size for the selected action only; the other actions keep their settings. Turning Show as button off restores the original appearance while keeping the selected text size. Settings are stored on the device and apply wherever that action appears. They do not add a missing account link or enable support: in-app support still requires an active Provider ID and provider enablement.

Available on Android, iOS/iPadOS, macOS, Windows/Linux and Apple TV. On Apple TV, choose the percentage with the remote; settings affect actions available in that interface. These controls do not change server-list density.


Providers can style their own subscription actions via [s-actions](../dev-docs/subscription-appearance.md), without changing local preferences or other subscriptions.

### Glass surfaces

Subscription cards, filters and action panels use translucent fills, bright edges and soft highlights. The active subscription is green; the disconnected connect button is graphite and the connected button is green. List density, hit target sizes and action order stay the same. Light mode uses light surfaces and dark text. System reduced motion is respected; Apple Reduce Transparency keeps an opaque base.


### Liquid glass intensity

**Settings → Appearance → Liquid glass** offers **Off**, **Moderate** and **Strong** (default **Strong**). Changes immediately affect app cards, navigation and the new connection-button highlights, and are saved locally. Explicit subscription action button styles supplied through `s-actions` remain independent. Support stays at the right edge of its card in both link and button modes.

An active provider may override only its own card/orb glass using `s-appearance`; navigation and saved local preferences remain unchanged. Orb `connect-scale`:75–125%, default100%. Supported starting with Android619 / Apple479 / Desktop391; availability depends on channel and review.
