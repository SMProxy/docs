# Adding a subscription

Three import methods:

🔗
Subscription linkPaste an https://… link — the server returns the config body and headers.

📷
QR codeScan a QR encoding a URL or an smproxy:// deep-link.

⚡
Deep-linkAn smproxy://… link opened from a browser/message or pasted into the add form — resolved on all platforms.

The subscription body can be a list of `vless://…`, base64links, a base64 blob or JSON configs. All routing, branding and expiry arrive in the **response headers** (section 04).
