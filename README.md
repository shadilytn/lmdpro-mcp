# lmdpro-mcp (Open-Source MCP, API, CLI, SDK, Studio & Sandbox)

**Version 2.6.0 · MIT License · Compatible with [mcpservers.org](https://mcpservers.org/) & [skills.sh](https://skills.sh/)**

Open-source modular ecosystem powering **LMDpro** (`https://lmdpro.app`):

| Component | Path | Summary |
|---|---|---|
| **MCP Server** | `mcp_server/server.py`, `server.json`, `mcp.connectors.json` | JSON-RPC 2.0 (`stdio` & HTTP `/mcp`) exposing **26 tools**, `lmdpro://skills/*` resources, and prompt templates |
| **REST API** | `api/app.py` | FastAPI OpenAPI 3.1 gateway (`/health`, `/v1/analyze`, `/v1/curriculum`, `/v1/assessments`, `/v1/diagrams`, `/v1/skill-paths`, `/v1/automate`, `/v1/skills`, `/v1/db/*`, `/v1/connectors/*`, `/v1/lms/presets`, `/v1/research/deep-crawl`, `/v1/blog/export`, `/v1/notebooklm/*`, `/v1/video/*`, `/v1/sandbox/*`, `/v1/odoo/courses`, `/mcp`) |
| **CLI** | `cli/main.py` (`lmdpro`) | `doctor`, `analyze`, `curriculum`, `quiz`, `diagram`, `path`, `automate`, `skills`, `db-stats`, `db-sync`, `db-search`, `connectors`, `research-lms`, `export-blog`, `notebooklm`, `video-render`, `sandbox-status`, `sandbox-run`, `serve-mcp`, `serve-api`, `odoo-list` |
| **Python SDK** | `sdk/client.py` | Typed `LMDproClient` (local, REST, Open-Source DB, Odoo 19 JSON-2, NotebookLM, Video, Sandbox) |
| **NotebookLM Studio** | `lmdpro_engine/notebooklm_studio.py` | Citation-grounded **Nashmi & Petra** two-host scripts, Briefing Docs, FAQs, Study Guides, Glossaries, and `[S#]` Q&A |
| **Video Explainer Engine** | `lmdpro_engine/video_explainer.py` | 5-scene storyboards, WebVTT subtitles & local Pillow + `ffmpeg` **1280×720 H.264 MP4** renderer (sample: [lmdpro_ai_explainer.mp4](exports/lmdpro_ai_explainer.mp4)) |
| **Hardened Sandbox** | `lmdpro_engine/sandbox.py`, `sandbox_server/app.py` | Static AST allowlist, `python3 -I -S`, stripped env, CPU/RAM/FD/FSIZE rlimits, hard timeout kill, standalone `:8090` microservice |
| **20-LMS Research Engine** | `lmdpro_engine/deep_crawler.py` | Deep-crawl & Bloom analysis across Moodle, Chamilo, Open edX, Totara Learn, Canvas, Forma, Effectus, ILIAS, OpenOLAT, Opigno, .LRN, ATutor, Edu-Sharing, LatitudeLearning, eFront, NexusComply, SolutionOLAT, Opentute, Percolate, and Sakai |
| **Free Agentic AI Router** | `lmdpro_engine/providers.py` | Automatic fallback across OpenRouter `:free`, Groq, Google Gemini AI Studio, Cloudflare Workers AI, and local Ollama |
| **Agent Skills (`skills.sh`)** | `skills/` | 5 progressive-disclosure `SKILL.md` skills (`npx skills add shadilytn/lmdpro-mcp`) |

## Live Open-Source Database (`data/lmdpro.db` & `data/db_schema.sql`)

Supports **SQLite** (built-in default) and **PostgreSQL** (`DATABASE_URL=postgresql://...`) with read-only SQL safety (`SELECT`/`WITH` only). Current synced snapshot:

| Table | Rows | Purpose |
|---|---:|---|
| `courses` | **61** | Live published Odoo 19 courses (152 indexed slides, 35.95h) |
| `blog_posts` | **60** | Live `/blog/*` SEO-optimized study guides & metadata |
| `lms_sources` | **20** | Indexed open-source & enterprise LMS ecosystems |
| `researched_paths` | **3** | Synthesized tiered Learning Paths (`2,250 XP` each) |
| `skills` | **5** | `skills.sh` progressive-disclosure Agent Skills |
| `notebooks` | **1** | Persisted NotebookLM Studio packs & citations |
| `system_capabilities` | **6** | Live capability & MCP tool registry snapshot |
| `agent_runs` | **3** | Audit log of autonomous operations |

## Deployment (Local, Docker Compose, Cloud & VPS)

```bash
# Local Python install
pip install -e ".[dev]"        # add .[postgres] for PostgreSQL
cp .env.example .env
lmdpro doctor && lmdpro db-stats

# Isolated 4-service Docker Compose stack (postgres + sandbox + api + nginx)
docker compose up -d --build
```

- **Hardened Sandbox Container:** `Dockerfile.sandbox` (`internal: true`, `read_only: true`, `cap_drop: [ALL]`, `no-new-privileges`, `pids_limit: 64`, `mem_limit: 256m`, `cpus: 0.50`)
- **VPS Systemd Unit:** `deploy/lmdpro-api.service`
- **Nginx Reverse Proxy:** `nginx/lmdpro.conf`
- **CI Template:** `deploy/ci.yml.example` (copy to `.github/workflows/ci.yml`)

## Tests

```bash
pytest -v   # 14/14 passing
```
