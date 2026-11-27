import importlib.util
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "engineering_evidence", ROOT / "scripts" / "engineering_evidence.py"
)
evidence = importlib.util.module_from_spec(spec)
spec.loader.exec_module(evidence)


@unittest.skipUnless(shutil.which("git"), "Git required")
class EngineeringEvidenceTest(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.git("init", "-q")
        self.file = self.root / "test.txt"
        self.file.write_text("base\n", encoding="utf-8")
        self.git("add", "test.txt")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "-c", "commit.gpgsign=false", "commit", "-qm", "base")

    def git(self, *args):
        return evidence.git(self.root, *args)

    def state(self):
        return evidence.snapshot(self.root)

    def test_scope_checks_untracked_and_staged_even_if_worktree_matches_head(self):
        self.file.write_text("staged\n", encoding="utf-8")
        self.git("add", "test.txt")
        self.file.write_text("base\n", encoding="utf-8")
        (self.root / "unrelated.txt").touch()
        state = self.state()
        self.assertEqual(evidence.scope(state, ["test.txt"])["unexpected"], ["unrelated.txt"])
        self.assertEqual(evidence.scope(state, ["unrelated.txt"])["unexpected"], ["test.txt"])
        self.assertEqual(evidence.scope(state, ["test.txt", "unrelated.txt"])["status"], "PASS")

    def test_handoff_detects_changed_bytes_with_same_path(self):
        self.file.write_text("patch A\n", encoding="utf-8")
        record = {"schema_version": 1, "git": self.state()}
        self.assertEqual(evidence.verify_handoff(record, self.state())["status"], "PASS")
        self.file.write_text("patch B\n", encoding="utf-8")
        self.assertEqual(evidence.verify_handoff(record, self.state())["status"], "FAIL")

    def test_handoff_blocks_unverified_untracked_content(self):
        (self.root / "new.txt").touch()
        state = self.state()
        self.assertEqual(
            evidence.verify_handoff({"schema_version": 1, "git": state}, state)["status"], "BLOCKED"
        )

    def test_handoff_rejects_different_schema(self):
        self.assertEqual(
            evidence.verify_handoff({"schema_version": True, "git": self.state()}, self.state())["status"],
            "FAIL",
        )

    def test_scope_detects_staged_gitlink_despite_ignore_all(self):
        first = self.git("rev-parse", "HEAD").decode("ascii").strip()
        self.git("update-index", "--add", "--cacheinfo", f"160000,{first},vendor")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "-c", "commit.gpgsign=false", "commit", "-qm", "gitlink")
        second = self.git("rev-parse", "HEAD").decode("ascii").strip()
        self.git("config", "diff.ignoreSubmodules", "all")
        self.git("update-index", "--cacheinfo", f"160000,{second},vendor")
        self.assertEqual(evidence.scope(self.state(), [])["unexpected"], ["vendor"])

    def test_snapshot_blocks_used_external_filter(self):
        self.git("config", "filter.external.clean", "unused-test-command")
        self.assertEqual(self.state()["paths"], [])
        (self.root / ".gitattributes").write_text("test.txt filter=external\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "external Git filters"):
            self.state()


class JUnitEvidenceTest(unittest.TestCase):
    def test_new_failure_takes_precedence_over_unverified_cases(self):
        before = {("", "stale"): "failure", ("", "removed"): "passed", ("", "green"): "passed"}
        after = {("", "stale"): "skipped", ("", "green"): "error"}
        result = evidence.compare_junit(before, after)
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["new_failures"], [("", "green")])
        self.assertEqual(result["newly_skipped"], [("", "stale")])
        self.assertEqual(result["removed"], [("", "removed")])
        self.assertEqual(result["recovered"], [])
        self.assertEqual(evidence.compare_junit(before, {("", "green"): "passed"})["status"], "BLOCKED")

    def test_junit_failure_to_pass_and_duplicate_rejection(self):
        with TemporaryDirectory() as directory:
            report = Path(directory) / "results.xml"
            report.write_text(
                '<testsuite><testcase classname="suite" name="case"><failure/></testcase></testsuite>',
                encoding="utf-8",
            )
            before = evidence.junit_cases(report)
            report.write_text(
                '<testsuite><testcase classname="suite" name="case"/></testsuite>', encoding="utf-8"
            )
            result = evidence.compare_junit(before, evidence.junit_cases(report))
            self.assertEqual(result["recovered"], [("suite", "case")])
            self.assertEqual(result["status"], "PASS")
            report.write_text(
                '<testsuite><testcase name="case"/><testcase name="case"/></testsuite>', encoding="utf-8"
            )
            with self.assertRaisesRegex(ValueError, "ambiguous"):
                evidence.junit_cases(report)
