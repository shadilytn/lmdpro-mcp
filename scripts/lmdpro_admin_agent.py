#!/usr/bin/env python3
"""Autonomous LMDpro Backend Admin Agent.

Uses free agentic AI APIs (OpenRouter :free, Groq, Gemini AI Studio, Cloudflare AI, Ollama)
plus Odoo 19 JSON-2 bearer API to audit, maintain, update, enrich, and publish eLearning courses.

Zero hardcoded secrets — configure via environment variables:
  ODOO_URL=https://lmdpro.odoo.com
  ODOO_API_KEY=<odoo-api-key>
  OPENROUTER_API_KEY=<openrouter-key>
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lmdpro_engine.odoo_connector import OdooELearningConnector
from lmdpro_engine.pedagogy import analyze_source_material, generate_tiered_curriculum
from lmdpro_engine.providers import FreeAgenticAIRouter


def audit_live_catalog(odoo: OdooELearningConnector) -> dict:
    courses = odoo.list_courses(published_only=False, limit=200)
    published = [c for c in courses if c.get("is_published")]
    missing_desc = [c["id"] for c in published if not (c.get("description") or "").strip()]
    empty_slides = [c["id"] for c in published if (c.get("total_slides") or 0) == 0]
    return {
        "total_courses": len(courses),
        "published_courses": len(published),
        "meets_min_58_target": len(published) >= 58,
        "missing_descriptions": missing_desc,
        "empty_courses": empty_slides,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="LMDpro Autonomous Backend Admin Agent")
    parser.add_argument("--audit", action="store_true", help="Audit live Odoo catalog health")
    parser.add_argument("--enrich-topic", default=None, help="Generate a new Levels 1–5 course outline via free AI router")
    parser.add_argument("--major", default="AI & Data Science")
    parser.add_argument("--dry-run", action="store_true", help="Do not write changes to Odoo")
    args = parser.parse_args()

    router = FreeAgenticAIRouter()
    odoo = OdooELearningConnector()

    if args.audit:
        if not odoo.configured:
            print(json.dumps({"error": "Set ODOO_URL and ODOO_API_KEY to audit live Odoo."}))
            return 1
        print(json.dumps(audit_live_catalog(odoo), indent=2))
        return 0

    if args.enrich_topic:
        pkg = generate_tiered_curriculum(args.enrich_topic, major=args.major, router=router)
        analysis = analyze_source_material(args.enrich_topic)
        print(json.dumps({"curriculum": pkg, "analysis": analysis}, indent=2, ensure_ascii=False))
        return 0

    print(json.dumps({
        "status": "ready",
        "odoo_configured": odoo.configured,
        "providers": router.available_providers(),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
