# Pricing — everything is free right now

SMProxy App is in active development and open testing, so **all features are free right now** and will stay that way for a long time: subscription import, all section-04 headers, device-bound (`addhw`) and encrypted (`crypt1`) links, auto-update, kill-switch, split-tunnel, themes, statistics and messages/push. There are no paid plans and no locked features.

✓Subscription import

✓All response headers

✓addhw & crypt1

✓Auto-update

✓Kill-switch

✓Split-tunnel

✓Themes

✓Statistics

✓Messages / push

🌱
In the future, once the project leaves the testing stage, some features may change. We'll announce any changes openly and in advance — what's available now will stay free for the whole beta period.

## 🔒Fields gated by `provider_active`

Locked keys are provider-controlled branding/behaviour (site/Telegram buttons, renewal UI, `fallback-url`, migration and `hide-settings`). They apply only when the response contains `providerid` and it has `provider_active == true`.

If the provider is not active (no `providerid`, unknown, or `provider_active == false`), these fields are force-reset on every update (so a foreign/stale provider can't swap buttons or fallback). They're restored as soon as the provider is active again.

**Not gated** (always work): `profile-title`, `s-title`, `profile-update-interval`, `subscription-userinfo`, `announce`, `support-url`, `profile-web-page-url`, `providerid`, `geoipurl`/`geositeurl`.
