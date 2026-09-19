# App settings

Every setting inside SMProxy: what it does, its default, and which platforms have it — plus system requirements per platform.

## What is configured where

SMProxy has two independent layers of configuration, and they should not be confused:

| Layer | Controlled by | Documented in |
|---|---|---|
| **Subscription / routing / branding** | The **provider**, via subscription response headers and the config body | `DEVDOCS.md` |
| **App settings** | The **user**, in the app's Settings screen | this document |

The provider's configuration always owns routing, chains, balancers and DNS rules. App settings only adjust how the **client** behaves around that configuration.
