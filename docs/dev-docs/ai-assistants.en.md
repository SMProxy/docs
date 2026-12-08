---
description: "Connect SMProxy documentation to Claude, Cursor and other AI assistants through the public MCP server, llms.txt and llms-full.txt."
---

# Documentation for AI

You can connect the SMProxy documentation to an AI assistant, and it will answer questions
about headers, deep links and parameters from the real pages instead of inventing them. No
registration, the server is public.

## Connect in one command

The server address is `https://provider.smproxy.io/provider/mcp?lang=en`.

=== "Claude Code"

    ```bash
    claude mcp add --transport http smproxy-docs "https://provider.smproxy.io/provider/mcp?lang=en"
    ```

=== "Claude Desktop"

    In **Settings → Developer → Edit config**, file `claude_desktop_config.json`:

    ```json
    {
      "mcpServers": {
        "smproxy-docs": {
          "command": "npx",
          "args": ["-y", "mcp-remote", "https://provider.smproxy.io/provider/mcp?lang=en"]
        }
      }
    }
    ```

=== "Cursor"

    In `~/.cursor/mcp.json`, or `.cursor/mcp.json` inside the project:

    ```json
    {
      "mcpServers": {
        "smproxy-docs": { "url": "https://provider.smproxy.io/provider/mcp?lang=en" }
      }
    }
    ```

=== "VS Code"

    In `.vscode/mcp.json` inside the project:

    ```json
    {
      "servers": {
        "smproxy-docs": { "type": "http", "url": "https://provider.smproxy.io/provider/mcp?lang=en" }
      }
    }
    ```

=== "Codex CLI"

    In `~/.codex/config.toml`:

    ```toml
    [mcp_servers.smproxy-docs]
    command = "npx"
    args = ["-y", "mcp-remote", "https://provider.smproxy.io/provider/mcp?lang=en"]
    ```

=== "Windsurf"

    In `~/.codeium/windsurf/mcp_config.json`:

    ```json
    {
      "mcpServers": {
        "smproxy-docs": { "serverUrl": "https://provider.smproxy.io/provider/mcp?lang=en" }
      }
    }
    ```

Restart your editor after connecting.

## What the server can do

| Tool | What it does |
|---|---|
| `search_docs` | Search the documentation, with snippets around each match |
| `get_page` | One page in full, as Markdown |
| `list_pages` | Table of contents: every page with its section and description |

## Choose the documentation language

Select the default documentation language in the MCP server URL:

- English: `https://provider.smproxy.io/provider/mcp?lang=en`
- Russian: `https://provider.smproxy.io/provider/mcp?lang=ru`

Example connection using English documentation:

```sh
claude mcp add --transport http smproxy-docs "https://provider.smproxy.io/provider/mcp?lang=en"
```

For Russian documentation, replace `lang=en` with `lang=ru`.
In other MCP clients, use the selected URL in the existing HTTP server URL field.
For an existing connection, update its URL in the client settings and reconnect.

The URL language is used when `search_docs`, `get_page`, or `list_pages` is called
without a `lang` argument, or with an empty/null argument. Override it for one call
by providing a tool argument: for example, `"lang":"ru"` overrides `?lang=en`.
With no URL language and no tool language argument, the default is Russian.

Priority: tool argument `lang` → URL parameter `lang` → URL alias `l` → Russian.
An empty URL `lang` falls back to `l`. Supported values are `ru` and `en`;
an unknown non-empty URL value falls back to Russian.
The short form `?l=en` is supported, but use `?lang=en` in documentation examples.

Language is resolved independently for every HTTP request. Clients must preserve
the URL query string for subsequent MCP requests. Search queries can be written
in Russian or English regardless of the response language.
If a page has no translation in the selected language, the available version is
returned; `get_page` marks this fallback in a response comment.
This setting selects the documentation language, not the AI assistant's reply language.

Opening the endpoint in a browser returns HTTP405 with connection instructions:
it is an HTTP MCP endpoint, not an HTML page. Use an MCP client that sends JSON-RPC
requests over POST.

Example tool call overriding the URL default for a single request:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "get_page",
    "arguments": {
      "path": "settings/provider-support",
      "lang": "en"
    }
  }
}
```

## What to ask

- "which subscription response headers does SMProxy support?"
- "what stops working without an active Provider ID?"
- "show me the deep-link format for importing a subscription"
- "which AmneziaWG version introduced the i1–i5 parameters?"

The last one doubles as a check: the correct answer is **0.2.16**. That fact is not in a
model's general knowledge, so a correct answer means the assistant is really reading the docs.

## Without MCP

If your assistant has no MCP support, point it at the whole documentation in one file:

```
https://docs.smproxy.io/llms-full.txt
```

A page index lives at [llms.txt](https://docs.smproxy.io/llms.txt). Any page is available as
Markdown by adding `.md` to its address.
