# LMDpro Open-Source eLearning MCP, CLI, SDK & API

**Version 2.4.0 · MIT License**

A complete, open-source, agent-ready eLearning engine combining:

- **MCP Server (`mcp_server/server.py`)** — Standards-compliant JSON-RPC 2.0 over `stdio` (and HTTP `/mcp`) exposing 10 tools, `skills.sh` resources, and prompt templates.
- **FastAPI REST API (`api/app.py`)** — OpenAPI 3.1 gateway (`/docs`, `/openapi.json`) for analysis, Levels 1–5 curricula, assessments, Mermaid diagrams, role-based skill paths, autonomous automation, skills, and Odoo 19 sync.
- **Python SDK (`sdk/client.py`)** — Typed `LMDproClient` supporting embedded local mode, remote REST mode, and Odoo JSON-2 mode.
- **CLI (`cli/main.py` — `lmdpro`)** — Subcommands: `doctor`, `analyze`, `curriculum`, `quiz`, `diagram`, `path`, `automate`, `skills`, `serve-mcp`, `serve-api`, `odoo-list`.
- **Free Agentic AI Router (`lmdpro_engine/providers.py`)** — Zero-lock-in routing across **Groq**, **Google Gemini AI Studio**, **OpenRouter `:free`**, **Cloudflare Workers AI**, and local **Ollama**, with automatic deterministic academic fallback when offline.
- **`skills.sh` Agent Skills (`skills/`)** — 5 progressive-disclosure `SKILL.md` skills installable with `npx skills add shadilytn/lmdpro-elearning-mcp`.

Aligned with pedagogy from **Coursera** (specializations, rubrics, capstones), **edX** (modular units, mastery thresholds), **Microsoft Learn** (role-based paths, XP/badges, guided labs), and **Google Cloud Skills Boost** (skill badges, competency verification).

## Quickstart

```bash
pip install -e ".[dev]"
cp .env.example .env  # optional: add free Groq / Gemini / OpenRouter / Cloudflare / Ollama keys

# Diagnostics
lmdpro doctor

# Autonomous end-to-end course package + QA Bloom audit
lmdpro automate --file src/data/parsed/module1.md --major "AI & Data Science"

# Start MCP Server (stdio) for Claude Code / Gemini CLI / Cursor / VS Code
lmdpro serve-mcp

# Start Open-Source REST + MCP-over-HTTP API
lmdpro serve-api --port 8080
```

## Install Agent Skills (`skills.sh`)

```bash
npx skills add shadilytn/lmdpro-elearning-mcp
npx skills add shadilytn/lmdpro-elearning-mcp --skill curriculum-architect
```

## Tests

```bash
pytest -v
```

## Related Repositories

- Live platform: https://lmdpro.app
- Full-stack web app: https://github.com/shadilytn/LMDpro-2.3.1
