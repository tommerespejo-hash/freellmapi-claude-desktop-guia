# FreeLLMAPI + Claude Desktop on Windows

Step-by-step guide to connect [FreeLLMAPI](https://github.com/tashfeenahmed/freellmapi) (a local proxy that spreads your requests across free AI models) to **Claude Desktop on Windows** as a local MCP server, so Claude can hand heavy tasks to other models without using up your own limit.

[Versión en español](README.md) · [Troubleshooting (Spanish)](docs/solucion-de-problemas.md) · [Security (Spanish)](docs/seguridad.md)

> Independent project. Not affiliated with FreeLLMAPI, Anthropic, Google, OpenRouter or Cloudflare. Free tiers and limits change: always check each provider's official page.

## Problem

There are many free models, but each one has its own key, its own limits and its own outages. Connecting them to Claude Desktop on Windows adds pitfalls that are rarely documented: a different port depending on how you install, `npx` failing without `cmd /c`, `localhost` resolving to IPv6, and models answering 404, 429 or empty responses.

## Solution

1. Install FreeLLMAPI on your PC (it listens on your machine only).
2. Load 2 or 3 free keys (Gemini, OpenRouter, Cloudflare), no credit card.
3. Register an MCP bridge in `claude_desktop_config.json`.
4. Ask Claude to use the `ask_freellmapi`, `list_models`, `healthcheck` tools, etc.

## Requirements

- Windows 10 or 11.
- Claude Desktop installed.
- Node.js LTS (includes `npx`): <https://nodejs.org>. Check with `node -v` in PowerShell.
- An account with each provider whose key you want (see step 2).
- A text editor (Notepad works).

## Step 1. Install FreeLLMAPI

Pick **one** option.

**Option A (recommended on Windows): Microsoft Store app.** Search for FreeLLMAPI in the Microsoft Store and install it. According to the upstream README it is signed (Smart App Control lets it run) and updates itself. The app listens on `http://127.0.0.1:31415`. Installers from outside the Store are unsigned: SmartScreen may warn you; use "More info" and "Run anyway" only if you downloaded from the official repository.

**Option B: Docker or source.** The server listens on `http://localhost:3001`.

```powershell
# With Docker (per the upstream README)
curl -fsSL https://freellmapi.co/install.sh | bash

# From source
git clone https://github.com/tashfeenahmed/freellmapi
cd freellmapi
npm install && npm run dev
```

Note your port: **31415 (Store)** or **3001 (Docker/source)**. The rest of this guide uses 31415; change it if you chose B.

## Step 2. Get free keys (no credit card)

One key is enough to start; three give you a fallback when one runs out. Limits as published by each provider in November 2026 (they change: confirm on their page).

| Provider | Where to create the key | Free limit (reference) | Card |
|---|---|---|---|
| Google Gemini (AI Studio) | <https://aistudio.google.com/apikey> | 5 to 15 requests per minute, 20 to 1,500 per day depending on model | No |
| OpenRouter | <https://openrouter.ai/keys> | 20 per minute and 50 per day on `:free` models (1,000 per day after a US$ 10 top-up) | No |
| Cloudflare Workers AI | <https://dash.cloudflare.com> > Workers AI: copy your **Account ID** and create an **API token** with Workers AI permission | 10,000 neurons per day | No |

Rules:

- A key is shown only once: copy it right then.
- Paste it **only** in the FreeLLMAPI dashboard (Keys), never in this repository. See [docs/seguridad.md](docs/seguridad.md).
- Avoid providers that now require payment: Mistral's Free plan no longer includes API access (creating keys requires prepaid billing) and GitHub Models was retired on 2026-07-30.

## Step 3. Load the keys into FreeLLMAPI

1. Open the dashboard: `http://127.0.0.1:31415` (Store) or `http://localhost:3001` (Docker/source).
2. Go to **Keys**, add each provider and paste its key (Cloudflare also needs the Account ID).
3. Order the **Fallback Chain**: put the models you will use most first (see [recommended models](#recommended-models)).
4. Copy the **unified key** from the Keys page header: it is what your local tools use, different from the provider keys.

## Step 4. Configure Claude Desktop (MCP)

Claude Desktop reads local MCP servers from `claude_desktop_config.json`, which run a command (stdio). FreeLLMAPI exposes MCP over HTTP at the `/mcp` path, so the `mcp-remote` bridge is used.

1. In Claude Desktop: **Settings > Developer > Edit Config**. The folder `%APPDATA%\Claude\` opens.
2. Edit `claude_desktop_config.json` (if it already has servers, just add the `freellmapi` block inside `mcpServers`):

```json
{
  "mcpServers": {
    "freellmapi": {
      "command": "cmd",
      "args": [
        "/c",
        "npx",
        "-y",
        "mcp-remote",
        "http://127.0.0.1:31415/mcp",
        "--allow-http"
      ]
    }
  }
}
```

Points that avoid real errors (details in [troubleshooting](docs/solucion-de-problemas.md)):

- `"command": "cmd"` with `"/c", "npx"`: on Windows `npx` is a `.cmd` script and Claude Desktop does not always run it directly.
- `127.0.0.1`, not `localhost`: `localhost` may resolve to IPv6 (`::1`) and fail.
- Port 31415 (Store) or 3001 (Docker/source).
- The URL has **no `/v1`**: `/v1` is for OpenAI-compatible clients; MCP uses `/mcp`.
- Never put keys or tokens inside the URL or this file if you share it.
- A ready example is in [ejemplos/claude_desktop_config.example.json](ejemplos/claude_desktop_config.example.json).

3. Quit Claude Desktop **completely** (system tray > Quit) and open it again. Changes apply only after a restart.

Alternative: FreeLLMAPI ships a config generator for other clients (`npx freellmapi setup-claude --url http://localhost:3001 --api-key <unified-key> --dry-run`); review its output before applying it, and use it as a reference for Claude Code.

## Step 5. Verify (healthcheck)

1. In Claude Desktop, open the chat tools menu: `freellmapi` should be listed.
2. Type: `Use freellmapi healthcheck`.
3. Expected result (real example from 2026-12-04, 6 providers):

```json
{
  "status": "ready",
  "mcp_enabled": true,
  "default_model": "auto",
  "available_models": 52,
  "configured_providers": 6,
  "healthy_providers": 5
}
```

`status: ready` and `healthy_providers >= 1` mean Claude can now delegate. The healthcheck does not spend provider quota.

Available tools: `healthcheck`, `provider_list`, `provider_health`, `list_models`, `ask_freellmapi`, `routing_info`, `set_routing_strategy`, `quota_outlook`, `usage_summary`, `cache_stats`, `clear_cache`, `compression_stats`, `web_search`.

## Step 6. Use it from Claude

Example prompts:

- `With freellmapi, summarize this text in 5 bullets` (long, cheap task: another model does it).
- `Use freellmapi list_models and tell me which ones work now`.
- `Ask freellmapi to classify these 20 sentences as positive or negative, max_tokens 10`.

Practical rules learned by testing:

- Ask for **short jobs, in parts** (3 to 6 rows per call). Long answers get cut off.
- **Verify every number and fact** a free model returns: they get arithmetic wrong and sometimes invent figures, clients or programs.
- Never let a model write text for third parties unreviewed (for example `@user` mentions that would notify a real person).

## Recommended models

Results from the author's own tests, 2026-11-27 to 2026-11-29. Catalogs change: confirm with `list_models`.

| Use | Model (provider) | Why | Watch out |
|---|---|---|---|
| Main, writing and reasoning | `gpt-oss-120b` (Cloudflare) | Most stable: answered in most runs when others gave 429 or timeouts | Spends 640 to 800 tokens reasoning: use `max_tokens` 900 to 1500 and ask in parts |
| Classification and labels | `mistral-small-3.1-24b` (Cloudflare) | 5 of 5 classifications with `max_tokens 10` and temperature 0 | Do not use for arithmetic |
| General fallback | `llama-3.3-70b` (OVH), `mistral-small-3.2-24b` (OVH) | Answer when not over quota | Hit 429 for hours; the id must be complete |
| Reasoning with a large budget | `qwen3.8-27b` | Answers well with headroom | Returns its reasoning: `max_tokens` at least 800 |
| Avoid as the only fallback | `gemini-flash` | Failed 3 runs in a row | Single route, runs out: "All models exhausted, 1 route" |

## Known limits

- Low per-minute and per-day quotas; a 429 can last 2 to 24 hours.
- Long answers cut by `max_tokens` (`finish_reason: length`).
- Variable quality: arithmetic errors and invented facts.
- Free models and providers come and go; this repository is dated in the [CHANGELOG](CHANGELOG.md).
- Written and tested on Windows; macOS and Linux may differ.

## Verification status

- Checked against a real FreeLLMAPI install: `healthcheck` and `provider_list` on 2026-12-04; `ask_freellmapi` in the 2026-11-27 to 2026-11-29 runs.
- The JSON block in step 4 uses the `mcp-remote` bridge and must be confirmed on your machine. If something fails, open an issue with the bug template.

## Result

After following the guide, Claude Desktop delegates long tasks to free models, with automatic fallback between providers and no key ever leaving your PC.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Look for issues labeled `good first issue`. Everyone agrees to the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

[MIT](LICENSE) © 2026 Andy Espejo.
