import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]


class MemoryTest(unittest.TestCase):
    def test_promotion_binds_record_and_fixture_and_never_rewrites_skill(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("registry", ".codex/skills/staff-debugger-agent", "evals"):
                (root / name).mkdir(parents=True)
            skill = root / ".codex/skills/staff-debugger-agent/SKILL.md"
            skill.write_text("original", encoding="utf-8")
            fixture = root / "evals/principal_contracts.py"
            fixture.write_text("class DrainRaceTest:\n    def test_concurrent_snapshot_boundaries(self): pass\n",
                               encoding="utf-8")
            record = json.loads((ROOT / "registry/engineering-failures.json").read_text(encoding="utf-8"))
            record["failures"] = record["failures"][:1]
            (root / "registry/engineering-failures.json").write_text(json.dumps(record), encoding="utf-8")
            review = root / "registry/engineering-failure-promotions.json"

            def run(hashes):
                review.write_text(json.dumps({"schema_version": 1, "reviewed_hashes": hashes}), encoding="utf-8")
                result = subprocess.run([sys.executable, str(ROOT / "scripts/engineering_memory.py"),
                                         "--package", str(root)], capture_output=True, check=False)
                return result.returncode, json.loads(result.stdout)

            _, candidate = run({})
            entry, = candidate["review_required"]
            hashes = {entry["id"]: entry["review_digest"]}
            self.assertEqual(run(hashes)[1]["promoted"], [entry["id"]])
            self.assertEqual(skill.read_text(encoding="utf-8"), "original")
            fixture.write_text(fixture.read_text(encoding="utf-8") + "# changed\n", encoding="utf-8")
            self.assertEqual(run(hashes)[0], 1)
            fixture.write_text("# no declared case\n", encoding="utf-8")
            self.assertEqual(run({})[0], 1)
