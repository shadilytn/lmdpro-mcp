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
    assert init["result"]["serverInfo"]["name"] == "lmdpro-elearning-mcp"

    listed = srv.handle_jsonrpc({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
    tool_names = {t["name"] for t in listed["result"]["tools"]}
    assert "agentic_automate" in tool_names and "odoo_list_courses" in tool_names

    called = srv.handle_jsonrpc({
        "jsonrpc": "2.0",
        "id": 3,
        "method": "tools/call",
        "params": {"name": "generate_skill_path", "arguments": {"role_goal": "Cloud Architect", "current_level": 1}},
    })
    assert called["result"]["isError"] is False

    res_list = srv.handle_jsonrpc({"jsonrpc": "2.0", "id": 4, "method": "resources/list"})
    assert len(res_list["result"]["resources"]) >= 5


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
