# lmdpro-mcp (Open-Source MCP, API, CLI & SDK)

**Version 2.5.0 · MIT License · Compatible with [mcpservers.org](https://mcpservers.org/) & [skills.sh](https://skills.sh/)**

Open-source modular ecosystem powering **LMDpro** (`https://lmdpro.app`):

- **`lmdpro-mcp`** (`mcp_server/server.py` + `server.json` + `mcp.connectors.json`) — Standards-compliant JSON-RPC 2.0 MCP server exposing **18 tools**, `lmdpro://skills/*` resources, and prompt templates.
- **`lmdpro-api`** (`api/app.py`) — FastAPI OpenAPI 3.1 REST gateway (`/health`, `/v1/analyze`, `/v1/curriculum`, `/v1/assessments`, `/v1/diagrams`, `/v1/skill-paths`, `/v1/automate`, `/v1/skills`, `/v1/db/*`, `/v1/connectors/*`, `/v1/odoo/courses`, and HTTP `/mcp`).
- **`lmdpro-cli`** (`cli/main.py` — `lmdpro`) — Terminal automation: `doctor`, `analyze`, `curriculum`, `quiz`, `diagram`, `path`, `automate`, `skills`, `db-stats`, `db-sync`, `db-search`, `connectors`, `serve-mcp`, `serve-api`, `odoo-list`.
- **`lmdpro-sdk`** (`sdk/client.py`) — Typed Python SDK for local mode, remote REST mode, Open-Source DB mode, and Odoo 19 JSON-2 sync.
- **Live Open-Source Database** (`lmdpro_engine/database.py`) — Built-in **SQLite** (`data/lmdpro.db`, seeded with all 61 live LMDpro courses & 5 `skills.sh` skills) + **PostgreSQL** (`DATABASE_URL` for Supabase/Neon/self-hosted VPS) with `mcpservers.org`-style **read-only SQL safety**.
- **Ecosystem Connectors** (`lmdpro_engine/connectors.py`) — Odoo 19 JSON-2, Open-Source DB (SQLite/PostgreSQL), GitHub REST, Web Fetch-to-Markdown, Google Drive public folder enumerator, and Free Agentic AI Router (`OpenRouter :free`, Groq, Gemini AI Studio, Cloudflare Workers AI, Ollama).

## Quickstart

```bash
pip install -e ".[dev]"        # add .[postgres] for PostgreSQL support
cp .env.example .env

lmdpro doctor
lmdpro db-stats
lmdpro connectors
lmdpro serve-mcp               # stdio MCP server
lmdpro serve-api --port 8080   # FastAPI REST + HTTP /mcp
```

## Install Agent Skills (`skills.sh`) & `mcpservers.org` Connectors

```bash
npx skills add shadilytn/lmdpro-mcp
```

See [server.json](server.json) for MCP registry metadata and [mcp.connectors.json](mcp.connectors.json) for drop-in multi-connector configs (`lmdpro-mcp`, `postgres`, `sqlite`, `github`, `fetch`).

## Tests

```bash
pytest -v
```
