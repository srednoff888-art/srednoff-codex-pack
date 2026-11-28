import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import container_oracle as oracle
import run_codex_benchmark as benchmark


class ContainerOracleTest(unittest.TestCase):
    def test_command_has_no_mounts_host_env_or_network(self):
        argv = oracle.container_command((("docker", "--host", "test-local"), "sha256:" + "a" * 64), "case")
        for flag in ("--pull=never", "--network=none", "--read-only", "--cap-drop=ALL",
                     "--user=65534:65534", "--pids-limit=32", "--log-driver=none"):
            self.assertIn(flag, argv)
        for flag in ("--mount", "--volume", "--env", "--env-file", "--privileged"):
            self.assertNotIn(flag, argv)

    def test_missing_engine_does_not_fall_back(self):
        with patch.object(oracle.shutil, "which", return_value=None):
            with self.assertRaisesRegex(oracle.OracleUnavailable, "unavailable"):
                oracle.configure("sha256:" + "c" * 64)
        with self.assertRaisesRegex(ValueError, "local sha256"):
            oracle.configure("python:latest")

    @unittest.skipUnless(sys.platform.startswith("linux"), "requires Linux descriptor-relative reads")
    def test_source_reader_accepts_regular_file_and_refuses_link(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            regular = root / "solution.py"
            regular.write_bytes(b"known fixture")
            self.assertEqual(oracle.source_bytes(root, "solution.py"), b"known fixture")
            (root / "log_metrics.py").symlink_to(regular)
            with self.assertRaises(OSError):
                oracle.source_bytes(root, "log_metrics.py")

    def test_grade_sends_only_source_and_one_input_not_answers(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "solution.py").write_text("not executed by grader", encoding="utf-8")
            with patch.object(oracle, "source_bytes", return_value=b"synthetic source"), patch.object(
                oracle, "run_case", side_effect=[False, 1]
            ) as worker:
                success, message = oracle.grade(root, "solution.py", "f", [[2], [3]], [False, True], object())
            self.assertFalse(success)
            self.assertIn("case 2", message)
            self.assertNotIn("True", message)
            self.assertEqual([call.args[3] for call in worker.call_args_list], [[2], [3]])

    def test_worker_discriminates_benign_fixture_that_mutates_inputs(self):
        # Exercise the protocol only with known test code; not a sandbox check.
        for source, expected in (
            ("def num_islands(grid): return 1", 0),
            ("def num_islands(grid):\n grid.clear()\n return 1", 20),
        ):
            receipt = subprocess.run([sys.executable, "-I", "-c", oracle.WORKER], check=False,
                                     input=json.dumps({"source": source, "function": "num_islands",
                                                       "input": [[["1"]]]}),
                                     capture_output=True, text=True, timeout=5)
            self.assertEqual(receipt.returncode, expected, receipt.stderr)
            if expected == 0:
                self.assertEqual(json.loads(receipt.stdout), 1)

    def test_oracle_failure_does_not_create_hidden_fixture_in_candidate_workspace(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            with patch.object(benchmark, "grade", return_value=(False, "generic")) as implementation:
                passed, _, _ = benchmark.run_oracle(root, benchmark.CLI_TASK_ID, None)
            self.assertFalse(passed)
            self.assertEqual(list(root.iterdir()), [])
            self.assertEqual(implementation.call_args.args[1], "log_metrics.py")
            self.assertIsNone(implementation.call_args.args[3][1])
            self.assertEqual(implementation.call_args.args[4][1]["exit"], 2)

    def test_volume_declaring_image_is_rejected(self):
        image = "sha256:" + "a" * 64
        metadata = {"Id": image, "Os": "linux", "Config": {"Volumes": {"/x": {}}}}
        with patch.object(oracle.shutil, "which", return_value="docker"), patch.object(
            oracle.subprocess, "run", return_value=type("Result", (), {"stdout": json.dumps(metadata)})()
        ):
            with self.assertRaisesRegex(oracle.OracleUnavailable, "without declared volumes"):
                oracle.configure(image)

    @unittest.skipUnless(os.environ.get("SREDNOFF_ORACLE_TEST_IMAGE"), "reviewed Linux Docker image not configured")
    def test_live_sandbox_process_and_environment(self):
        config = oracle.configure(os.environ["SREDNOFF_ORACLE_TEST_IMAGE"])
        candidate = b"def inspect():\n import os\n return [os.getuid(), sorted(os.environ), sorted(os.listdir('/tmp'))]\n"
        result = oracle.run_case(config, candidate, "inspect", [], timeout=30)
        self.assertEqual(result, [65534, ["LC_CTYPE", "PATH"], []]
                         if "LC_CTYPE" in result[1] else [65534, ["PATH"], []])
