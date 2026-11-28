from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
plan = run_path(str(ROOT / "scripts/engineering_tool_plan.py"))["plan"]


class EngineeringToolPlanTest(unittest.TestCase):
    def test_tools_require_matching_manifest_and_are_never_reported_as_run(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            self.assertEqual(plan(root, "go")["status"], "NOT_APPLICABLE")
            (root / "go.mod").write_text("module example.invalid/test\n", encoding="utf-8")
            declared = plan(root, "go", which=lambda tool: tool)
        self.assertEqual([tool["argv"] for tool in declared["tools"]],
                         [["go", "vet", "./..."], ["go", "test", "-race", "./..."]])
        self.assertTrue(all(tool["available"] and tool["status"] == "NOT_RUN" for tool in declared["tools"]))

    def test_optional_tools_are_not_installed(self):
        with TemporaryDirectory() as directory:
            result = plan(Path(directory), "openapi", which=lambda _: None)
        self.assertEqual(result["status"], "PLAN_ONLY")
        self.assertFalse(result["tools"][0]["available"])
