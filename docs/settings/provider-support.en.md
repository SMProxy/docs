---
description: "Encrypted provider support tickets in SMProxy: enabling support, messages, attachments and conversation history."
---

# In-app provider support

From Apple build 465, Android 601 and Windows/Linux 379, the subscription **Support** button can open tickets inside SMProxy. The provider must have an active Provider ID and enable in-app support in their dashboard. **Account** remains a separate action. If in-app support is not enabled, the provider's ordinary contact link is retained.

Open Support → New ticket, enter a subject and message, optionally choose attachments, then select Send. On Apple TV, support is available from subscription management; use a phone or computer to send and save files.

- Conversations and attachments are encrypted in transit. The provider reads tickets in their dashboard; this does not mean the support service itself cannot read the text.
- A new ticket includes the SMProxy version/build, platform, OS version, device model, language and HWID for diagnostics. HWID does not grant access to another device's conversation. Configurations, keys and personal subscription URLs are not attached automatically. Files are selected by the user.
- Attach up to 4 PNG, JPEG, WebP or text files: up to 10 MiB per image, 5 MiB per text file and 20 MiB total per message. Images are re-encoded without their original metadata before upload.
- Replies refresh while the support screen is open. Read messages, close a ticket or reopen it. After a network failure, pending sends are stored securely and retried with the same identifier to avoid duplicate messages.
- Disabling support or deactivating the provider prevents new tickets and messages. An already-open conversation may remain available as read-only history. The ordinary provider contact remains available as Other contact method when supplied.
- History belongs to the device and provider. Settings backups do not transfer support credentials to another phone. The 7-day retention for read notifications does not apply to support conversations.

Linux requires a working system keyring for persistent secure storage. If it is unavailable, the app shows an error instead of saving secrets in plaintext.



## Unread replies

From Apple build 468, Android 606 and Windows/Linux 382, a badge beside Support shows the number of unread replies from that provider. It updates after messages are read. Conversations with another provider do not affect this badge. Checks run while the app is open; on TV the badge is also visible in subscription management.

## Support reply notifications

Starting with Apple 489, Android 637 and Windows/Linux 400, a new support reply triggers a notification. Tap it to open the conversation. Apple TV shows the notice inside the app. System notifications require OS permission.

The same reply does not notify again after another check or an app restart. Old, own and already read messages do not trigger a new notification. Once reading is acknowledged, the notification card is removed.

Replies are checked about every 20 seconds while the conversation is open, and about once a minute outside it. Windows/Linux can check replies while the app runs in the system tray. Mobile background checks follow the OS schedule and do not guarantee immediate delivery when the app is fully closed. Server push delivery is not implemented yet.

## Conversation cache

History is kept locally in secure storage and survives restarts. Previously downloaded conversations can be opened offline; sending and receiving new messages requires a connection to support.

Opening a ticket for the first time loads its latest 100 messages. Earlier messages loads the previous page. Subsequent checks fetch changes and new messages instead of downloading the entire conversation again. Attachments are downloaded separately when selected. Replies are checked approximately every 20 seconds while the chat is open; outside chat, the unread count is checked approximately once a minute while the app is open.

## Enable support for your subscribers

In your provider dashboard, enable in-app support for the Provider ID supplied by your subscriptions. An active Provider ID alone does not enable chat. The setting applies separately to each provider; enabling a different Provider ID does not change your subscriptions. Your support team handles tickets in the provider dashboard.

## Why does Support open Telegram?

If in-app support is disabled for the subscription’s provider, SMProxy opens the ordinary contact link supplied with that subscription, such as Telegram. Check the Provider ID configured in your subscription and enable support for that exact provider. Updating SMProxy alone does not enable a provider’s support service.

## Telegram for operators

Providers can connect their own bot to receive SMProxy tickets and attachments in Telegram. Operator replies are saved in the shared ticket history and appear in the app. Subscribers can keep using SMProxy without switching to Telegram.

### Connect a bot and link a chat

1. Open the [provider dashboard](https://provider.smproxy.io/provider/support) → Customer support → Telegram for operators. Enable in-app support for the active Provider ID used by your subscription.
2. Prepare a dedicated Telegram bot created through [@BotFather](https://t.me/BotFather). Enter its token in the Bot token field. Connecting replaces the bot's webhook: do not use a bot that already serves another integration.
3. Confirm that this is a dedicated bot and allow replacing its webhook and forwarding conversations to Telegram, then select Connect bot. The token is stored encrypted and is not displayed after saving.
4. Once the bot is ready, select Get binding code. The dashboard displays a command such as `/bind <code>`.
5. Send that command to the connected bot in a private chat, or in a private group where both you and the bot are administrators. The code is single-use and valid for 10 minutes. Request a new code if it expires.
6. Check the linked chat and allowed operator list in the dashboard. The operator who links the chat is added automatically.

Linking forwards conversations and attachments to Telegram. Consider who can access the chosen group: the operator list restricts replies and ticket actions, not who can view messages in the group.

### Operator access and replies

Enter **numeric user IDs separated by commas** in Allowed Telegram operators, then select Save operators. Keep existing operators in the list when adding others. Up to 50 IDs are supported. `@username` handles, group IDs and bot IDs are not accepted.

To find their ID, each operator opens [@userinfobot](https://t.me/userinfobot), selects Start and sends the administrator the number from the `Id` field. This numeric ID stays the same when the username changes.

To send a reply to the subscriber, use **Reply on the bot message for the correct ticket**. Ordinary text sent without replying is not delivered to the subscriber. Only allowed operators can reply and use ticket buttons. Delivery to Telegram does not itself mark a message as read.

Use Disconnect bot in the same section to disable the integration. This is a separate action from the in-app support switch.

This integration is separate from the subscription's ordinary support link and the Telegram contact in the provider profile. Adding a bot link alone does not enable ticket forwarding.

## Your own support system (CRM/API)

Connect your server or CRM using the operator API. The dashboard, Telegram and API share the same tickets, replies, attachments and read state. Create scoped, expiring keys under “API for your support system”; keep them on your server. Signed webhooks or event polling can notify your integration about changes. [Full integration guide](../dev-docs/support-operator-api.en.md) · [OpenAPI JSON](../assets/support-operator-api.openapi.json).
