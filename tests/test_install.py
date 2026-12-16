import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("installer",ROOT/"scripts/install.py")
installer=importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)

class InstallerTests(unittest.TestCase):
    def test_all_agent_paths(self):
        with tempfile.TemporaryDirectory() as td:
            target=Path(td)
            for agent,rel in installer.LOCATIONS.items():
                installer.install(agent,target)
                actual=target/rel/"memory-software"/"SKILL.md"
                self.assertEqual(actual.read_bytes(),(ROOT/"SKILL.md").read_bytes())

    def test_dry_run_no_writes(self):
        with tempfile.TemporaryDirectory() as td:
            target=Path(td)
            result=installer.install("claude",target,dry_run=True)
            self.assertIn("Would install",result)
            self.assertEqual(list(target.iterdir()),[])

    def test_refuses_overwrite_and_backup(self):
        with tempfile.TemporaryDirectory() as td:
            target=Path(td)
            file=target/".agents/skills/memory-software/SKILL.md"
            file.parent.mkdir(parents=True)
            file.write_text("custom")
            with self.assertRaises(FileExistsError):
                installer.install("codex",target)
            self.assertEqual(file.read_text(),"custom")
            installer.install("codex",target,force=True)
            self.assertEqual(file.with_suffix(".md.bak").read_text(),"custom")
            self.assertEqual(file.read_bytes(),(ROOT/"SKILL.md").read_bytes())

    def test_idempotent(self):
        with tempfile.TemporaryDirectory() as td:
            target=Path(td)
            installer.install("gemini",target)
            self.assertIn("Already installed",installer.install("gemini",target))

    def test_external_symlink_rejected(self):
        with tempfile.TemporaryDirectory() as td, tempfile.TemporaryDirectory() as external:
            target=Path(td)
            try:
                (target/".claude").symlink_to(external,target_is_directory=True)
            except OSError:
                self.skipTest("Symlinks not supported")
            with self.assertRaises(ValueError):
                installer.install("claude",target)
            self.assertEqual(list(Path(external).iterdir()),[])
