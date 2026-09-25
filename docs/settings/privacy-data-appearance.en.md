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
