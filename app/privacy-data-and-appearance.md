# Privacy, data and appearance

### Diagnostics
*iOS, tvOS, macOS only.* Default **off** — explicit opt-in.

Apple platforms ask for consent before sending any diagnostic check-in. This gate is intentionally Apple-only, to satisfy App Store requirements.

### Traffic statistics
*All platforms.* Default **off**. Counts uploaded/downloaded bytes locally. Nothing is transmitted.

### Signature check
*All platforms.* Default **off**. Requires subscriptions to carry a valid provider signature; unsigned subscriptions are rejected.

### Logs
Logs are grouped into separate tabs — **connections**, **subscriptions** and **statistics** (plus per-connection core logs) — each viewable, copyable and clearable in the app. Logs are trimmed automatically (oldest entries first) and never grow without bound. Nothing is uploaded.

Every individual log has its own actions, so you don't have to wipe everything to get rid of one entry:

| Action | What it does |
|---|---|
| Copy | Puts the log text on the clipboard |
| Share | Hands the log to the system share sheet as a `.log` file, so you can send it via any app — messenger, mail, cloud storage. On Windows and Linux there is no share sheet, so it saves the file wherever you choose instead |
| Clear this log | Deletes just this one log, leaving the rest untouched |

Sharing sends a file rather than pasted text, so long logs arrive as an attachment instead of an unreadable wall of text. Logs are shared only when you choose to — the app never sends them anywhere on its own.

### Theme
*All platforms.* System (default), light, or dark.

### Language
Russian and English. Follows the system language and can be changed in-app; the interface updates immediately.

### Reset
*Android, iOS, tvOS, macOS.* Removes every subscription, setting and log, returning the app to a freshly installed state.
