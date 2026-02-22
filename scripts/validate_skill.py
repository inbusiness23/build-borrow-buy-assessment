#!/usr/bin/env python3
"""Validate required skill files exist and SKILL frontmatter is sane."""

from __future__ import annotations

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skill"

required_files = [
    SKILL / "SKILL.md",
    SKILL / "agents" / "openai.yaml",
    SKILL / "references" / "scoring-model.md",
    SKILL / "references" / "report-template.md",
    SKILL / "scripts" / "search_borrow_candidates.py",
    SKILL / "scripts" / "implementation_accelerator.py",
    SKILL / "scripts" / "production_guardrail_check.py",
]

missing = [str(p.relative_to(ROOT)) for p in required_files if not p.exists()]
if missing:
    print("Missing required files:")
    for m in missing:
        print(f"- {m}")
    sys.exit(1)

skill_md = (SKILL / "SKILL.md").read_text(encoding="utf-8")
m = re.match(r"^---\n(.*?)\n---", skill_md, re.DOTALL)
if not m:
    print("SKILL.md missing valid YAML frontmatter")
    sys.exit(1)

frontmatter = m.group(1)
if "name:" not in frontmatter or "description:" not in frontmatter:
    print("SKILL.md frontmatter must include name and description")
    sys.exit(1)

print("Skill validation passed")
