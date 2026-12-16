#!/usr/bin/env python3
"""Install the standalone Memory Software skill locally; no network calls."""
import argparse
from pathlib import Path
import sys
import tempfile
import os

ROOT = Path(__file__).resolve().parents[1]
LOCATIONS = {
    "claude": ".claude/skills",
    "codex": ".agents/skills",
    "gemini": ".gemini/skills",
    "cursor": ".cursor/skills",
    "agents": ".agents/skills",
}

def install(agent, project, force=False, dry_run=False):
    source = (ROOT / "SKILL.md").read_bytes()
    dest = project.resolve() / LOCATIONS[agent] / "memory-software" / "SKILL.md"
    # Resolve symlinks before writing so a project path cannot redirect the install.
    if not dest.resolve().is_relative_to(project.resolve()) or dest.is_symlink():
        raise ValueError("Refusing installation through a symlink outside the selected directory.")
    if dest.exists():
        if dest.read_bytes() == source:
            return f"Already installed: {dest}"
        if not force:
            raise FileExistsError(f"Different skill exists: {dest}. Review it or use --force.")
    if dry_run:
        return f"Would install: {dest}"
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        backup = dest.with_suffix(".md.bak")
        n = 1
        while backup.exists() or backup.is_symlink():
            backup = dest.with_suffix(f".md.bak{n}")
            n += 1
        backup.write_bytes(dest.read_bytes())
    with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as tmp:
        tmp.write(source)
        tmp_path = Path(tmp.name)
    try:
        os.replace(tmp_path, dest)
    finally:
        if tmp_path.exists():
            tmp_path.unlink()
    return f"Installed: {dest}"

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--agent", choices=sorted(LOCATIONS), required=True)
    p.add_argument("--project", type=Path, default=Path.cwd(), help="Existing project directory (default: current directory)")
    p.add_argument("--global", dest="user_wide", action="store_true", help="Install under your home directory instead")
    p.add_argument("--force", action="store_true", help="Back up and replace an existing different skill")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    project = Path.home() if args.user_wide else args.project
    if not project.is_dir():
        p.error("Target must be an existing directory")
    try:
        print(install(args.agent, project, args.force, args.dry_run))
    except (OSError, ValueError) as exc:
        print(f"Installation stopped: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
