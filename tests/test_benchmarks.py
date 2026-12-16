import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("bench",ROOT/"benchmarks/run.py")
bench=importlib.util.module_from_spec(spec)
spec.loader.exec_module(bench)

class BenchTests(unittest.TestCase):
    def test_calibration(self):
        result=bench.self_test()
        self.assertEqual(result["case_count"],5)
        self.assertEqual(result["reference_checks_passed"],28)
        self.assertIn("not_agent_benchmark",result["kind"])

    def test_prepare_conditions(self):
        with tempfile.TemporaryDirectory() as td:
            base=Path(td)/"base"; skill=Path(td)/"skill"
            bench.prepare("career-field","baseline",base)
            bench.prepare("career-field","with-skill",skill)
            self.assertFalse((base/"memory-software.SKILL.md").exists())
            self.assertTrue((skill/"memory-software.SKILL.md").exists())
            self.assertFalse((skill/"check.py").exists())
            self.assertFalse((skill/"reference").exists())
            self.assertIn("Read and apply", (skill/"TASK.md").read_text())
            self.assertEqual((base/"app.py").read_bytes(),(skill/"app.py").read_bytes())
            with self.assertRaises(FileExistsError):
                bench.prepare("career-field","baseline",base)

    def test_compare_missing_observations(self):
        with tempfile.TemporaryDirectory() as td:
            folder=Path(td)/"run"
            bench.prepare("auth-branding","baseline",folder)
            a=bench.score("auth-branding",folder)
            b=bench.score("auth-branding",folder)
            comparison=bench.compare(a,b)
            self.assertEqual(comparison["pass_rate_delta_points"],0)
            self.assertIsNone(comparison["tokens_delta"])
            self.assertIsNone(comparison["seconds_delta"])
            with self.assertRaises(ValueError):
                bench.compare(a,{**b,"case":"pricing-consistency"})

    def test_invalid_case(self):
        with self.assertRaises(ValueError):
            bench.load_case("../other")
