# Privacy, data & appearance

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

**All platforms**

Grouped into tabs — connections, subscriptions and statistics (plus per-connection core logs) — each viewable, copyable and clearable in the app. Trimmed automatically (oldest first) and never grow without bound. Nothing is uploaded.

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


### Server panel on Windows and Linux

Use **Hide servers** in the top bar to give the connection screen the full window width. The connection button and other content stay centered in the available area. **Show servers** remains visible in the top bar to restore the list. The app remembers this choice across launches. Importing a subscription opens the panel and scrolls to the imported group.


On iOS, macOS and Apple TV, text sizes and density/spacing are collapsible and initially closed; opening them does not change saved values. On iOS and macOS, language is immediately below the theme selector.

### Glass surfaces

Subscription cards, filters and action panels use translucent fills, bright edges and soft highlights. The active subscription is green; the disconnected connect button is graphite and the connected button is green. List density, hit target sizes and action order stay the same. Light mode uses light surfaces and dark text. System reduced motion is respected; Apple Reduce Transparency keeps an opaque base.

### Liquid glass intensity

Off / Moderate / Strong (default Strong), under Settings → Appearance → Liquid glass. Changes apply immediately and persist locally. Subscription action styles stay independent. Support remains right-aligned in link and button modes.

Subscription-only glass and connection orb overrides are supplied using s-appearance. App navigation and saved user choices remain unchanged.
