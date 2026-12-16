#!/usr/bin/env python3
"""Validate the standalone skill and public release structure without dependencies."""
from pathlib import Path
import re, sys, json

ROOT = Path(__file__).resolve().parents[1]

def validate():
    errors = []
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    parts = skill.split("---", 2)
    if len(parts) != 3 or parts[0] != "":
        errors.append("SKILL.md is missing frontmatter")
    else:
        metadata = dict(re.findall(r"^([a-z_]+):\s*(.+)$", parts[1], flags=re.M))
        if metadata.get("name") != "memory-software":
            errors.append("Skill name must be memory-software")
        if not (0 < len(metadata.get("description", "")) <= 1024):
            errors.append("Description must be 1–1024 characters")
    for marker in ("Mandatory field lifecycle check", "completion gate", "Field lifecycle checklist", "Impact patterns"):
        if marker.lower() not in skill.lower():
            errors.append(f"Missing workflow: {marker}")
    for name in ("README.md", "LICENSE", "CONTRIBUTING.md", "SECURITY.md", "CHANGELOG.md", "ROADMAP.md", "assets/logo.png", "assets/banner.png", "assets/demo.gif", "docs/installation.md", "docs/architecture.md", "docs/use-cases.md", "docs/benchmarks.md", "docs/publishing.md", "benchmarks/run.py"):
        if not (ROOT/name).is_file():
            errors.append(f"Missing {name}")
    for path in (ROOT/"benchmarks/cases").glob("*/case.json"):
        data = json.loads(path.read_text())
        if path.parent.name != data["id"] or not data["prompt"]:
            errors.append(f"Invalid benchmark metadata: {path}")
        for sub in ("fixture", "reference"):
            if not (path.parent/sub).is_dir():
                errors.append(f"Missing {sub}: {path.parent}")
        if not (path.parent/"check.py").is_file():
            errors.append(f"Missing verifier: {path.parent}")
    return errors

if __name__ == "__main__":
    errors = validate()
    for e in errors: print(e, file=sys.stderr)
    if errors: sys.exit(1)
    print("Release structure and standalone skill validated.")
