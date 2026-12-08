---
description: "Integrate your CRM with SMProxy support: scoped API keys, shared tickets, attachments, event polling and signed webhook verification."
---

# Connect your support system to SMProxy

[Download OpenAPI 3.1 (JSON)](../assets/support-operator-api.openapi.json) · [In-app support](../settings/provider-support.en.md)

Operator API v1. Updated 30 November 2026. This guide is for provider owners and CRM developers.

## What this integration does

Subscribers open support conversations inside SMProxy. Your team can reply from the provider dashboard, Telegram or your own software. All interfaces use the same tickets, messages, attachments, status and read counters. This API does not create a separate history or require an app update.

This is a server-to-server operator API. A key can access your provider's conversations, including messages, attachments and diagnostic context. Never ship it in SMProxy, mobile applications, public JavaScript or URLs. Use a separate key for each integration.

## 1. Create a key

- Sign into your provider dashboard and open Support. Enable in-app support. Your Provider ID must be active and included in the subscriber's subscription.

- Expand “API for your support system”. Choose a descriptive name, such as “Production CRM”, and a lifetime of 1–365 days. The default is 90 days; up to 10 active keys are allowed.

- Select the required scopes and click Create key. Copy the secret immediately: it is shown once. Only its SHA-256 hash is stored on the server.

- Save the key in your server's secret manager or environment, then hide the secret in the dashboard. Do not commit it or log request headers.

Scopes are independent:

- read: ticket list/details, messages, events and capabilities.

- reply: send messages to existing tickets.

- manage: mark read, close and reopen tickets.

- files: upload and read attachments.

A full CRM normally needs all four; monitoring needs read. A key cannot create other keys, change support settings or Telegram, or create a ticket on behalf of a customer.

## 2. Endpoint and authentication

Use the same hostname as your provider dashboard followed by /provider/support/api/v1/rpc. For example:

```text
https://provider.smproxy.io/provider/support/api/v1/rpc

```

Only HTTPS is supported. Authenticate with a server-side Bearer key. Provider identity comes from the key, never from request payload.

Every request is POST with Content-Type: application/json and Authorization: Bearer <key>. Query strings and unknown fields are rejected. Maximum request body: 2 MiB. The body contains op and payload. Include every required payload field, including null and empty arrays in the examples.

```bash
export SUPPORT_BASE='https://provider.smproxy.io'
# Load SUPPORT_API_KEY from your secret manager. Do not enable set -x.
curl --fail-with-body "$SUPPORT_BASE/provider/support/api/v1/rpc" \
  -H "Authorization: Bearer $SUPPORT_API_KEY" \
  -H 'Content-Type: application/json' \
  --data '{"op":"capabilities.get","payload":{}}'

```

Success:

```json
{"ok":true,"request_id":"SERVER_UUID","result":{"read":true,"send":true,"create":false,"attachments":true,"reason":null}}

```

request_id is a server-generated diagnostic reference, not an idempotency key. Business errors include error.code. Some transport failures may have an empty body. Never treat a 200 response with missing or invalid JSON as a successful operation.

## 3. List and open tickets

```json
{"op":"ticket.list","payload":{"cursor":null,"limit":20,"status":null}}

```

status is null for all tickets, awaiting_support, awaiting_customer or closed. limit: 1–50.

result contains items, next_cursor and sync_cursor. Repeat ticket.list with next_cursor and the same status until next_cursor is null. Save the first sync_cursor for events.poll, so changes during initial synchronization are not missed. Cursors are opaque and bound to the provider, API key and filter. Snapshot cursors expire after 10 minutes; restart with null on CURSOR_EXPIRED.

A ticket includes id, subject, status, created_at, updated_at, last_message_seq, customer_read_seq, operator_read_seq, unread_count, last_message, customer_reference and context. API dates are UTC ISO8601 strings ending in Z. Diagnostic context may include app/OS version, platform, device model, locale and HWID. HWID is not an identity credential and cannot be used to access another customer's history.

```json
{"op":"ticket.get","payload":{"ticket_id":"TICKET_UUID"}}

```

result contains ticket. UUID values in this guide are placeholders; replace them with actual IDs. Missing or foreign IDs return NOT_FOUND.

## 4. Read messages and acknowledge them

```json
{"op":"message.list","payload":{"ticket_id":"TICKET_UUID","after_seq":0,"limit":50}}

```

result contains items, next_after_seq and has_more. Continue with next_after_seq until has_more is false. limit: 1–100. A message has id, ticket_id, seq, author, text, attachments and created_at. seq increases within its ticket; do not substitute timestamps or array indexes.

Listing or reading messages does not mark them as read. After your team has processed messages, acknowledge the last processed sequence:

```json
{"op":"ticket.read","payload":{"mutation_id":"NEW_UUID","ticket_id":"TICKET_UUID","through_seq":12}}

```

through_seq is a message sequence, not an unread count. Operator read state is shared with the dashboard and Telegram.

## 5. Send a reply safely

```json
{"op":"message.send","payload":{"mutation_id":"NEW_UUID","ticket_id":"TICKET_UUID","text":"Hello! We are checking your connection.","attachment_ids":[]}}

```

Text is limited to 10,000 characters. Empty text is allowed when attachments are present. An operator reply changes the state to awaiting_customer. Closed tickets reject new messages; reopen first.

All mutations except repeatable chunk upload require mutation_id, a UUID for one logical action. Generate and persist it before sending. On a timeout, lost connection or 5xx, retry the exact same payload with the same mutation_id. A new UUID can create a duplicate reply. Reusing an ID with different content returns IDEMPOTENCY_CONFLICT.

Idempotency is scoped to provider, API key and operation. message.send results have no automatic expiry; other mutation results last 7 days. After rotating keys, do not blindly retry uncertain old sends: inspect the conversation first.

## 6. Close and reopen

```json
{"op":"ticket.close","payload":{"mutation_id":"NEW_UUID","ticket_id":"TICKET_UUID"}}

```

```json
{"op":"ticket.reopen","payload":{"mutation_id":"ANOTHER_UUID","ticket_id":"TICKET_UUID"}}

```

These require manage. History remains readable and tickets can be closed when support is disabled. Replies, reopening and new attachments require enabled support and an active provider. Disabling support does not erase history.

## 7. Upload an attachment

Uploading requires files; attaching it to a reply requires reply. Use the same key for upload and send. A different key cannot take over an unfinished upload.

Allowed: PNG, JPEG, WebP and UTF-8 text/plain. Up to 4 files and 20 MiB total per message, 10 MiB per file, or 5 MiB for text/plain. Images must not contain EXIF/XMP or extra metadata. Normalize them before upload; the server validates exact bytes and SHA-256, it does not silently rewrite them. Filenames are 1–255 characters without slash or backslash.

1. Compute lowercase hex SHA-256 of the exact file bytes.

```json
{"op":"attachment.begin","payload":{"mutation_id":"NEW_UUID","ticket_id":"TICKET_UUID","filename":"diagnostic.txt","mime":"text/plain","size":123,"sha256":"64_LOWERCASE_HEX_CHARACTERS"}}

```

The result contains upload_id, chunk_size=262144 and expires_at. An unfinished upload lasts 24 hours.

2. Split the file into 262144-byte chunks, except for the final shorter chunk. index starts at zero. data is unpadded Base64URL, not standard Base64.

```json
{"op":"attachment.chunk","payload":{"upload_id":"UPLOAD_UUID","index":0,"data":"BASE64URL_BYTES"}}

```

Repeating identical bytes at the same index is safe. Different bytes return CHUNK_CONFLICT.

3. Complete the upload; the server validates its size, SHA-256 and format.

```json
{"op":"attachment.complete","payload":{"mutation_id":"NEW_UUID","upload_id":"UPLOAD_UUID"}}

```

The result contains attachment metadata.

4. Put upload_id in message.send attachment_ids. Only a successful send makes the file permanent. The same upload cannot be attached twice.

## 8. Download an attachment

Read id, chunk_count, size and sha256 from message items[].attachments. Fetch each part in index order:

```json
{"op":"attachment.read","payload":{"attachment_id":"ATTACHMENT_UUID","index":0}}

```

result contains attachment_id, index, data, chunk_sha256 and has_more. Decode unpadded Base64URL, verify each chunk hash, join bytes and verify the complete size and SHA-256. Never use a supplied filename as a filesystem path or execute received files. There are no public download URLs; each part requires a valid key.

## 9. Poll for events

```json
{"op":"events.poll","payload":{"cursor":null,"limit":100}}

```

For initial synchronization, use sync_cursor from ticket.list. cursor:null starts at the current moment and does not return old history. Save next_cursor and poll every 20 seconds. When has_more is true, fetch the next page immediately. Results contain events, next_cursor, has_more and unread_total.

Event types include ticket.created, message.created, ticket.read, ticket.state_changed and capabilities.changed. Tolerate new event types; reload the current ticket when ticket_id is present. Event cursors last 30 days. On expiry, synchronize ticket.list and start a new event cursor. Do not busy-loop when there are no events.

## 10. Configure signed webhooks

In the API section of the dashboard, enter your HTTPS handler URL and confirm replacement. Only port 443 and public destinations are supported. URL credentials, query strings, localhost, private/link-local/reserved addresses, DNS resolving to such addresses and redirects are rejected. Point to the final handler URL.

Copy the signing secret immediately. Saving the URL creates a new secret and generation. Only future events are delivered; the previous queue is not forwarded to a different destination. Payloads contain event metadata only, without message text, files or context. Fetch details through the API.

```json
{"v":1,"id":"DELIVERY_UUID","provider_id":"YOUR_PROVIDER_ID","event":{"id":"EVENT_UUID","type":"message.created","ticket_id":"TICKET_UUID","message_seq":2,"at":"2026-11-30T12:00:00.000000000Z"}}

```

The delivery ID equals event.id and remains stable on retries.

```text
Content-Type: application/json
X-SMProxy-Delivery: UUID
X-SMProxy-Timestamp: UNIX_SECONDS
X-SMProxy-Signature: sha256=LOWERCASE_HEX

```

Compute HMAC-SHA256 using the issued secret string as UTF-8 bytes and the signed message timestamp + "." + exact raw HTTP body bytes. Do not Base64-decode the secret. Timestamps and signatures may change on retries; the event identity does not.

```python
import hashlib, hmac, time

def verify(raw_body: bytes, headers, secret: str) -> bool:
    timestamp = headers.get("X-SMProxy-Timestamp", "")
    try:
        if abs(int(time.time()) - int(timestamp)) > 300:
            return False
    except (ValueError, TypeError):
        return False
    expected = "sha256=" + hmac.new(
        secret.encode(), timestamp.encode() + b"." + raw_body,
        hashlib.sha256,
    ).hexdigest()
    return hmac.compare_digest(expected, headers.get("X-SMProxy-Signature", ""))

```

Verify before parsing JSON or taking action. Store delivery IDs with a unique constraint. In one transaction, register the event and enqueue your internal work; return 200/204 only after commit. Return 2xx for a duplicate already durably accepted ID too.

Delivery is at-least-once: retries may happen even after your handler accepted an event, for example when its response was lost. Handlers must be idempotent. The HTTP timeout is 10 seconds. Non-2xx, redirects, DNS/TLS failures and timeouts trigger exponential retries, up to 8 attempts; jobs expire after 7 days. Ordering is not guaranteed; reload current state.

The dashboard shows the latest 20 delivery jobs with attempts, done, error and updated_at. done=true with a nonempty error means permanently stopped, not success. Disabling stops new events and queued old-generation delivery. An HTTP request already in flight may finish. Reconcile via ticket.list/events.poll after exhausted delivery.

## 11. Errors and limits

- 401 UNAUTHORIZED: invalid, revoked or expired key. Replace it; revocation applies immediately to subsequent operations.

- 403 FORBIDDEN: missing scope or operation not exposed by this API. Even an administrator provider's key is restricted to its own tenant.

- 403 SUPPORT_DISABLED / PROVIDER_INACTIVE: replies and new uploads are unavailable.

- 404 NOT_FOUND: missing object or a different provider's object.

- 409 TICKET_CLOSED / IDEMPOTENCY_CONFLICT / CHUNK_CONFLICT: inspect state and the original action, do not blindly retry with a new mutation ID.

- 400 VALIDATION_ERROR: unknown/missing fields, invalid UUID, format, length or limits.

- 400 CURSOR_EXPIRED / UPLOAD_EXPIRED: restart the list or upload.

- 413: request body exceeds 2 MiB.

- 429 RATE_LIMITED: honor Retry-After when present; otherwise use exponential backoff with jitter. Key RPC, messages, upload bytes and IP safety limits still apply.

- 500/503: service, storage or migration issue; retry later with unchanged mutation_id and payload.

Some transport failures may have no JSON body. Keep the request_id, UTC timestamp, operation and HTTP status for diagnostics. Do not put keys, signing secrets, complete conversations or attachment data in public logs.

## 12. Rotate or revoke keys

Create a replacement with minimal scopes, update your CRM and test capabilities.get and ticket.list. Then revoke the old key in the dashboard. Its cursors and unfinished uploads do not transfer; start them again. Shared history, statuses and read state remain intact.

Do not rotate midway through an uncertain send. Check its outcome in message.list first. If a key was exposed, revoke it promptly and review your integration's activity.

## 13. Acceptance checklist

- A subscriber's test ticket appears in ticket.list.

- Your reply is visible in SMProxy/dashboard, and an identical mutation retry creates no duplicate.

- Messages become read only after ticket.read; closing/reopening synchronizes across interfaces.

- Attachments round-trip with matching size and SHA-256.

- Foreign provider keys cannot read the ticket; a read-only key cannot reply.

- Expired/revoked keys are rejected; rotation does not delete history.

- Webhook signatures/timestamps are checked and duplicate delivery IDs are harmless.

- Temporary handler failure produces retries, not silent loss.

- Only your operators and server can access keys and conversation data.
