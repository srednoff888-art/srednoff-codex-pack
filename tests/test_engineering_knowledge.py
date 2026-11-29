import contextlib
from datetime import date
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import engineering_knowledge as ekt


class KnowledgeTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name).resolve()
        self.project = self.root / "project"
        self.project.mkdir()
        self.home = self.root / "local"
        self.git("init", "-q")
        self.source = self.project / "example.py"
        self.source.write_text("value = 1\n")
        self.git("add", "example.py")
        self.git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "baseline")
        self.base = self.git("rev-parse", "HEAD")
        self.source.write_text("value = 2\n")
        self.private = ekt.private_root(self.home, self.project)
        self.private.mkdir(parents=True)
        self.payload = self.private / "draft.json"
        self.payload.write_text(json.dumps({
            "sections": {name: {"kind": "hypothesis", "text": "private narrative"} for name in ekt.SECTIONS},
            "evidence": [{"path": "example.py", "sha256": hashlib.sha256(self.source.read_bytes()).hexdigest()}],
        }))

    def git(self, *args):
        result = subprocess.check_output(["git", "-C", str(self.project), *args], text=True)
        return result.strip()

    def invoke(self, *args):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = ekt.main(["--project", str(self.project), "--home", str(self.home), *args])
        return code, json.loads(buffer.getvalue())

    def generate(self, *args):
        return self.invoke("lesson", "--base", self.base, "--competency", "async-lifecycle",
                           "--input", str(self.payload), *args)

    def test_private_lifecycle_due_review_and_deletion(self):
        code, generated = self.generate()
        self.assertEqual(code, 0)
        self.assertEqual(generated["mode"], "standard")
        self.assertNotIn("sections", generated)
        key = generated["id"]
        self.assertEqual(self.invoke("submit", key, "--prediction", "2")[0], 1)
        question = self.invoke("exercise", key)[1]
        self.assertNotIn("answer", question)
        self.assertNotIn("private narrative", json.dumps(question))
        self.assertEqual(self.invoke("submit", key, "--prediction", "3")[1]["result"], "practice")
        first = self.invoke("submit", key, "--prediction", "2")[1]
        second = self.invoke("submit", key, "--prediction", "2")[1]
        self.assertLess(first["next_review"], second["next_review"])
        self.assertEqual(second["proficiency"], "L0")
        self.assertEqual(self.invoke("gate", key)[0], 2)
        export = self.invoke("export")[1]
        self.assertEqual(len(export["attempts"]), 3)
        self.assertNotIn("private narrative", json.dumps(export))
        self.assertEqual(self.invoke("delete", "--confirm-id", key), (0, {"deleted": True}))
        self.assertEqual(self.invoke("export")[1]["attempts"], [])

    def test_staging_and_untracked_changes_invalidate(self):
        key = self.generate()[1]["id"]
        self.git("add", "example.py")
        self.assertEqual(self.invoke("exercise", key)[0], 1)
        (self.project / "untracked").write_text("opaque")
        self.assertEqual(self.generate()[0], 1)

    def test_wrong_evidence_and_fabricated_narrative_rejected(self):
        data = json.loads(self.payload.read_text())
        data["sections"]["problem"]["kind"] = "verified"
        self.payload.write_text(json.dumps(data))
        self.assertEqual(self.generate()[0], 1)
        data["sections"]["problem"]["kind"] = "developer_claim"
        data["evidence"][0]["sha256"] = "0" * 64
        self.payload.write_text(json.dumps(data))
        self.assertEqual(self.generate()[0], 1)

    def test_unsafe_store_and_unrecognized_schema_rejected(self):
        with self.assertRaises(ValueError):
            ekt.private_root(self.project, self.project)
        with ekt.database(self.private) as db:
            db.execute("PRAGMA user_version=99")
        self.assertEqual(self.invoke("status")[0], 1)

    @unittest.skipUnless(shutil.which("pwsh") or shutil.which("powershell"), "PowerShell unavailable")
    def test_hook_only_escalates_for_opted_in_repository(self):
        import os
        shell = shutil.which("pwsh") or shutil.which("powershell")
        hook = Path(ekt.__file__).with_name("srednoff-os-hook.ps1")
        child = self.project / "nested"
        child.mkdir()
        payload = json.dumps({"cwd": str(child), "tool_input": {"command": "git push origin main"}})
        command = [shell, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(hook), "-Mode", "PreToolUse"]
        def decision():
            output = subprocess.check_output(command, input=payload, text=True, timeout=20,
                                             env={**os.environ, "CODEX_HOME": str(self.home)})
            return json.loads(output)["decision"]
        self.assertEqual(decision(), "ask")
        marker = self.project / ".agent" / "EKT_PUBLICATION_REQUIRED"
        marker.parent.mkdir()
        marker.touch()
        self.assertEqual(decision(), "block")

    @unittest.skipUnless(shutil.which("ssh-keygen"), "OpenSSH unavailable")
    def test_external_signature_and_stale_approval(self):
        key = self.generate()[1]["id"]
        self.invoke("exercise", key)
        self.invoke("submit", key, "--completed")
        signer = self.root / "test-signer"
        subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(signer)], check=True)
        trust = self.root / "allowed-signers"
        trust.write_text("ekt-publisher " + signer.with_suffix(".pub").read_text())
        destination = "https://github.example/owner/repo#refs/heads/main"
        gate = ("gate", key, "--trusted-signers", str(trust), "--destination", destination)
        common = {
            "schema_version": 1, "lesson_id": key, "revision": self.base,
            "git_fingerprint": ekt.identity_digest(ekt.fingerprint(self.project, self.base)),
            "day": date.today().isoformat(),
        }
        assessment = self.private / "assessment.json"
        assessment.write_text(json.dumps(dict(common, method="independently-supervised", level=3)))
        statement = self.private / "publication.json"
        statement.write_text(json.dumps(dict(common, action="publish", destination=destination,
                                              assessment_sha256=hashlib.sha256(assessment.read_bytes()).hexdigest())))
        self.assertEqual(self.invoke(*gate)[0], 2)
        subprocess.run(["ssh-keygen", "-Y", "sign", "-f", str(signer), "-n",
                        "srednoff-ekt-assessment-v1", str(assessment)], check=True, capture_output=True)
        self.assertEqual(self.invoke("attest", key, "--trusted-signers", str(trust))[1]["level"], 3)
        self.assertEqual(self.invoke("status")[1]["recorded_levels"], {"async-lifecycle": 3})
        self.assertEqual(self.invoke(*gate)[0], 2)
        subprocess.run(["ssh-keygen", "-Y", "sign", "-f", str(signer), "-n",
                        "srednoff-ekt-publication-v1", str(statement)], check=True, capture_output=True)
        self.assertEqual(self.invoke(*gate)[1]["status"], "PASS")
        self.assertEqual(self.invoke(*gate[:-1], "https://github.example/other/repo#refs/heads/main")[0], 2)
        self.assertEqual(self.invoke(*gate[:-1], "https://other.example/owner/repo#refs/heads/main")[0], 2)
        local_trust = self.private / "allowed-signers"
        shutil.copyfile(trust, local_trust)
        self.assertEqual(self.invoke("gate", key, "--trusted-signers", str(local_trust),
                                     "--destination", destination)[0], 2)
        statement.write_text(statement.read_text() + "\n")
        self.assertEqual(self.invoke(*gate)[0], 2)
        self.source.write_text("value = 3\n")
        self.assertEqual(self.invoke(*gate)[0], 1)

    def test_gitlink_is_not_attested(self):
        self.git("update-index", "--add", "--cacheinfo", f"160000,{self.base},nested")
        self.assertEqual(self.generate()[0], 1)
