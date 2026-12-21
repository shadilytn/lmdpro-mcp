"""Automated test suite for LMDpro MCP, CLI, SDK, FastAPI API, Skills & Pedagogy Engine."""

from fastapi.testclient import TestClient

from api.app import app
from lmdpro_engine.pedagogy import (
    analyze_source_material,
    generate_assessment,
    generate_explainer_diagram,
    generate_skill_path,
    generate_tiered_curriculum,
    run_agentic_automation,
)
from lmdpro_engine.skills_loader import get_skill, list_skills
from mcp_server.server import LMDproMCPServer
from sdk.client import LMDproClient

SAMPLE_MD = """# Autonomous AI Agents & MCP

## Learning Objectives
- Explain how Model Context Protocol connects AI assistants to external tools.
- Design secure agent loops with least-agency permissions.
- Evaluate agent reliability using pass^k benchmarks.

```python
def run_agent(goal: str) -> dict:
    return {"goal": goal, "status": "ok"}
```
"""


def test_analyze_source_material():
    res = analyze_source_material(SAMPLE_MD)
    assert res["status"] == "success"
    assert res["metrics"]["word_count"] > 20
    assert res["metrics"]["code_blocks"] == 1
    assert "Explain" or "Understand" in res["bloom_alignment"]["primary_levels"]


def test_arabic_rtl_detection():
    res = analyze_source_material("# مقدمة في مبادئ الأعمال والإدارة\nتهدف هذه الوحدة إلى شرح المفاهيم الأساسية.")
    assert res["metrics"]["has_arabic_rtl"] is True


def test_tiered_curriculum_and_assessment_fallback():
    curr = generate_tiered_curriculum(SAMPLE_MD, major="AI & Data Science")
    assert curr["status"] == "success"
    assert len(curr["modules"]) == 5
    assert curr["total_xp"] > 0

    quiz = generate_assessment(SAMPLE_MD, num_questions=4)
    assert quiz["status"] == "success"
    assert len(quiz["questions"]) == 4
    assert quiz["mastery_threshold_percent"] == 80


def test_diagram_and_skill_path():
    diag = generate_explainer_diagram("Agentic AI Track", diagram_type="learning_path")
    assert "flowchart TD" in diag["mermaid"]
    seq = generate_explainer_diagram("Agentic AI Track", diagram_type="sequence")
    assert "sequenceDiagram" in seq["mermaid"]

    path = generate_skill_path("AI Architect", current_level=2)
    assert path["starting_tier"] == 2
    assert len(path["stages"]) == 4


def test_agentic_automation_pipeline():
    res = run_agentic_automation(SAMPLE_MD, major="AI & Data Science")
    assert res["status"] == "success"
    assert res["qa_audit"]["score_percent"] == 100
    assert len(res["trace"]) == 6


def test_skills_loader():
    skills = list_skills()
    names = {s["name"] for s in skills}
    assert {"elearning-designer", "curriculum-architect", "assessment-builder", "agentic-tutor-automation", "odoo-elearning-sync"}.issubset(names)
    detail = get_skill("curriculum-architect")
    assert detail is not None and "Level 5" in detail["instructions"]


def test_mcp_jsonrpc_protocol():
    srv = LMDproMCPServer()
    init = srv.handle_jsonrpc({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    assert init["result"]["serverInfo"]["name"] == "lmdpro-mcp"

    listed = srv.handle_jsonrpc({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
    tool_names = {t["name"] for t in listed["result"]["tools"]}
    assert {"agentic_automate", "odoo_list_courses", "db_stats", "db_query_readonly", "connector_status", "fetch_web_page"}.issubset(tool_names)

    called = srv.handle_jsonrpc({
        "jsonrpc": "2.0",
        "id": 3,
        "method": "tools/call",
        "params": {"name": "generate_skill_path", "arguments": {"role_goal": "Cloud Architect", "current_level": 1}},
    })
    assert called["result"]["isError"] is False

    res_list = srv.handle_jsonrpc({"jsonrpc": "2.0", "id": 4, "method": "resources/list"})
    assert len(res_list["result"]["resources"]) >= 5


def test_open_source_db_and_connectors():
    from lmdpro_engine.database import OpenSourceDatabase
    import tempfile, pathlib, pytest
    with tempfile.TemporaryDirectory() as td:
        db = OpenSourceDatabase(db_path=pathlib.Path(td) / "test.db", database_url="")
        db.upsert_courses([{"id": 101, "name": "Test AI Course", "description": "MCP and Agents", "website_url": "/slides/test-101", "total_slides": 4, "total_time": 1.5, "is_published": True, "tag_ids": [1]}])
        assert db.stats()["courses_count"] == 1
        assert len(db.search_courses("Agents")) == 1
        ro = db.read_only_query("SELECT id, name FROM courses")
        assert ro["row_count"] == 1
        with pytest.raises(ValueError):
            db.read_only_query("DROP TABLE courses")


def test_fastapi_endpoints():
    client = TestClient(app)
    r_health = client.get("/health")
    assert r_health.status_code == 200
    assert r_health.json()["mcp_tools"] >= 10

    r_auto = client.post("/v1/automate", json={"source_text": SAMPLE_MD, "major": "Cybersecurity"})
    assert r_auto.status_code == 200
    assert r_auto.json()["qa_audit"]["score_percent"] == 100

    r_mcp = client.post("/mcp", json={"jsonrpc": "2.0", "id": 9, "method": "tools/list"})
    assert r_mcp.status_code == 200
    assert len(r_mcp.json()["result"]["tools"]) >= 10

    r_skills = client.get("/v1/skills")
    assert r_skills.status_code == 200
    assert len(r_skills.json()["skills"]) >= 5


def test_sdk_local_mode():
    sdk = LMDproClient()
    assert sdk.analyze(SAMPLE_MD)["status"] == "success"
    assert sdk.build_skill_path("CISO")["total_xp"] > 0
    assert sdk.create_course_asset(SAMPLE_MD, output_format="assessment")["status"] == "success"


def test_lms_deep_research_engine():
    import tempfile, pathlib
    from lmdpro_engine.database import OpenSourceDatabase
    from lmdpro_engine.deep_crawler import OPEN_LMS_PRESETS, run_autonomous_lms_research
    assert len(OPEN_LMS_PRESETS) == 20
    with tempfile.TemporaryDirectory() as td:
        db = OpenSourceDatabase(db_path=pathlib.Path(td) / "research.db", database_url="")
        res = run_autonomous_lms_research(db=db, live_crawl=False, limit=20)
        assert res["status"] == "success"
        assert res["sources_indexed"] == 20
        assert res["learning_paths_synthesized"] == 3
        assert "lms_sources" in db.list_tables()
        assert "researched_paths" in db.list_tables()


def test_blog_engine_and_export_endpoint():
    from lmdpro_engine.blog_engine import generate_seo_blog_record
    rec = generate_seo_blog_record("Autonomous AI Agents Guide", "Explain MCP, Least Agency, and evaluation rubrics.", category="AI Agents", slug_suffix=1)
    assert rec["json_ld"]["@type"] == "BlogPosting"
    assert "LMDpro" in rec["keywords"]

    client = TestClient(app)
    r = client.get("/v1/blog/export?limit=10")
    assert r.status_code == 200
    assert r.json()["count"] >= 1
    r_lms = client.get("/v1/lms/presets")
    assert r_lms.status_code == 200
    assert r_lms.json()["count"] == 20


def test_notebooklm_studio_and_video_explainer():
    import tempfile, pathlib
    from lmdpro_engine.notebooklm_studio import ask_notebook, generate_notebooklm_studio
    from lmdpro_engine.video_explainer import generate_video_storyboard, render_explainer_mp4

    sources = [{"title": "MCP Guide", "content": SAMPLE_MD}]
    pack = generate_notebooklm_studio("MCP & Autonomous AI Agents", sources, persist=False)
    assert pack["status"] == "success"
    assert len(pack["studio"]["audio_overview"]["dialogue"]) >= 4
    assert pack["studio"]["audio_overview"]["hosts"] == ["Nashmi", "Petra"]

    qa = ask_notebook("What does Model Context Protocol do?", sources)
    assert qa["status"] == "success"
    assert len(qa["citations"]) >= 1

    sb = generate_video_storyboard("MCP & AI Agents", SAMPLE_MD, target_seconds=25)
    assert sb["scene_count"] == 5
    assert "WEBVTT" in sb["webvtt"]

    if sb["ffmpeg_available"]:
        with tempfile.TemporaryDirectory() as td:
            out_mp4 = pathlib.Path(td) / "explainer.mp4"
            out_vtt = pathlib.Path(td) / "explainer.vtt"
            rendered = render_explainer_mp4(sb, out_mp4, out_vtt)
            assert rendered["status"] == "rendered"
            assert out_mp4.exists() and out_mp4.stat().st_size > 5000
            assert out_vtt.exists()


def test_sandbox_isolation_and_policy():
    from sandbox_server.app import app as sbx_app
    from lmdpro_engine.sandbox import execute_python_sandboxed, sandbox_status

    assert sandbox_status()["status"] == "ok"

    ok = execute_python_sandboxed("import math\nprint(round(math.sqrt(144), 2))")
    assert ok["status"] == "ok"
    assert ok["stdout"].strip() == "12.0"

    # Block dangerous imports & builtins
    blocked_imp = execute_python_sandboxed("import os\nprint(os.environ)")
    assert blocked_imp["status"] == "blocked"
    blocked_open = execute_python_sandboxed("open('/etc/passwd').read()")
    assert blocked_open["status"] == "blocked"
    blocked_dunder = execute_python_sandboxed("print((1).__class__.__mro__)")
    assert blocked_dunder["status"] == "blocked"

    # Enforce hard wall-clock timeout
    to = execute_python_sandboxed("while True:\n    pass", timeout_sec=0.8)
    assert to["status"] == "timeout"

    # Test isolated FastAPI sandbox server endpoints
    sc = TestClient(sbx_app)
    assert sc.get("/health").status_code == 200
    assert sc.post("/execute", json={"code": "print(sum([1, 2, 3, 4]))"}).json()["stdout"].strip() == "10"
    assert sc.post("/execute", json={"code": "import subprocess"}).json()["status"] == "blocked"


def test_colab_notebook_generator():
    import tempfile, pathlib, json
    from lmdpro_engine.colab_connector import colab_status, generate_colab_notebook
    st = colab_status()
    assert st["nbformat_version"] == "4.5"
    assert st["official_hosted_mcp"] == "https://colaboratory.googleapis.com/mcp"
    assert st["official_cli_package"] == "google-colab-cli"
    assert "google.colab.userdata" in st["python_helpers"]
    assert "google.colab.ai" in st["python_helpers"]
    assert "google.colab.drive" in st["python_helpers"]
    with tempfile.TemporaryDirectory() as td:
        out = pathlib.Path(td) / "demo.ipynb"
        res = generate_colab_notebook("AI Gradient Descent Lab", SAMPLE_MD, output_path=out)
        assert res["status"] == "success"
        assert res["official_hosted_mcp"] == "https://colaboratory.googleapis.com/mcp"
        nb = json.loads(out.read_text(encoding="utf-8"))
        assert nb["nbformat"] == 4 and nb["nbformat_minor"] == 5
        assert len(nb["cells"]) >= 9
        full_src = "\n".join("".join(c["source"]) for c in nb["cells"])
        assert "google.colab.userdata" in full_src
        assert "google.colab.ai" in full_src
        assert "https://colaboratory.googleapis.com/mcp" in full_src
        assert "google-colab-cli" in full_src
