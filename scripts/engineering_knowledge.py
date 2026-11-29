"""Local EKT workflow. No model calls, remote writes, or publication authority."""

import argparse
from contextlib import closing, contextmanager
from datetime import date, timedelta
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import tempfile

from engineering_evidence import git, local_file, read_json, repository_root, snapshot, unique_object


MODES = {"quick": 5, "standard": 15, "deep": 45, "interview": 30, "blind-debug": 45}
INTERVALS = (1, 3, 7, 14, 30, 60)
SECTIONS = (
    "problem", "invariants", "cause_and_execution_path", "affected_symbols",
    "before_after", "solution_and_alternatives", "tradeoffs", "regression_risks",
    "tests_and_limitations", "principles", "english_vocabulary", "oral_beginner",
    "oral_intermediate", "oral_interview", "exercises",
)
KINDS = {"verified", "developer_claim", "hypothesis", "synthetic"}
ID = re.compile(r"[a-z0-9][a-z0-9-]{0,63}", re.ASCII)
SHA = re.compile(r"[0-9a-f]{64}", re.ASCII)


def fingerprint(project, base):
    root = repository_root(project)
    state = snapshot(root)
    if state["untracked"] or state["conflicts"]:
        raise ValueError("stage relevant new files and resolve conflicts before binding evidence")
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", base):
        raise ValueError("base must be a full commit object ID")
    git(root, "merge-base", "--is-ancestor", base, state["revision"])
    inventories = [git(root, "ls-files", "--stage", "-z")]
    inventories.extend(git(root, "ls-tree", "-r", "-z", rev) for rev in {base, state["revision"]})
    if any(item.startswith(b"160000 ") for listing in inventories for item in listing.split(b"\0")):
        raise ValueError("submodule contents cannot be attested by this workflow")
    args = ("--binary", "--no-ext-diff", "--no-textconv", "--no-renames", "--ignore-submodules=dirty")
    patch = git(root, "diff", *args, base, "--")
    changed = git(root, "diff", *args, "--name-only", "-z", base, "--")
    if snapshot(root) != state:
        raise ValueError("Git state changed while capturing evidence")
    return {
        "base": base, "revision": state["revision"],
        "staged_sha256": state["staged_sha256"], "unstaged_sha256": state["unstaged_sha256"],
        "patch_sha256": hashlib.sha256(patch).hexdigest(),
        "paths": sorted(os.fsdecode(name) for name in changed.split(b"\0") if name),
    }


def private_root(home, project):
    project = repository_root(project).resolve()
    home = home.resolve()
    root = home / "srednoff-os" / "human-learning"
    if root.resolve() != root or root.is_relative_to(project):
        raise ValueError("learning state must be outside the repository and must not be redirected")
    check = subprocess.run(
        ["git", "-C", str(next(p for p in (root, *root.parents) if p.is_dir())),
         "rev-parse", "--is-inside-work-tree"],
        capture_output=True, check=False,
    )
    if check.returncode == 0:
        raise ValueError("learning state must not be inside any Git working tree")
    return root


def database_path(root):
    root.mkdir(mode=0o700, parents=True, exist_ok=True)
    path = root / "progress.sqlite3"
    if path.is_symlink() or path.resolve() != path or (path.exists() and path.stat().st_nlink != 1):
        raise ValueError("learning database must be an ordinary private file")
    return path


@contextmanager
def database(root):
    path = database_path(root)
    fd = os.open(path, os.O_CREAT | os.O_RDWR, 0o600)
    os.close(fd)
    conn = sqlite3.connect(path, isolation_level=None)
    try:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("PRAGMA secure_delete = ON")
        conn.execute("BEGIN IMMEDIATE")
        version = conn.execute("PRAGMA user_version").fetchone()[0]
        if version == 1:
            backup_database(root, expected=1)
        if version == 0:
            if conn.execute("SELECT 1 FROM sqlite_master WHERE type='table'").fetchone():
                raise ValueError("unrecognized unversioned database")
            conn.execute("""CREATE TABLE lesson (
                id TEXT PRIMARY KEY, competency TEXT NOT NULL, patch TEXT NOT NULL,
                mode TEXT NOT NULL, created TEXT NOT NULL, delivered TEXT,
                revision TEXT NOT NULL, base TEXT NOT NULL, evidence TEXT NOT NULL)""")
            conn.execute("""CREATE TABLE attempt (
                id INTEGER PRIMARY KEY, lesson TEXT NOT NULL REFERENCES lesson(id) ON DELETE CASCADE,
                attempted TEXT NOT NULL, result TEXT NOT NULL CHECK(result IN ('pass','practice')),
                verification TEXT NOT NULL CHECK(verification IN ('self_reported','deterministic')),
                assistance TEXT NOT NULL CHECK(assistance IN ('unknown','assisted','claimed-unassisted')),
                next_review TEXT NOT NULL)""")
            conn.execute("""CREATE TABLE assessment (
                lesson TEXT PRIMARY KEY REFERENCES lesson(id) ON DELETE CASCADE,
                level INTEGER NOT NULL CHECK(level BETWEEN 1 AND 5),
                digest TEXT NOT NULL, assessed TEXT NOT NULL)""")
            conn.execute("PRAGMA user_version = 1")
            version = 1
        if version == 1:
            conn.execute("""CREATE TABLE completion_task (
                project TEXT PRIMARY KEY, base TEXT NOT NULL, competency TEXT NOT NULL)""")
            conn.execute("""CREATE TABLE completion_artifact (
                lesson TEXT PRIMARY KEY REFERENCES lesson(id) ON DELETE CASCADE, body TEXT NOT NULL)""")
            conn.execute("PRAGMA user_version = 2")
        elif version != 2:
            raise ValueError("unsupported learning database version")
        yield conn
        conn.commit()
    finally:
        conn.close()


def require_id(value):
    if not isinstance(value, str) or not ID.fullmatch(value):
        raise ValueError("invalid competency ID")
    return value


def verify_refs(project, evidence):
    if not isinstance(evidence, list) or not 1 <= len(evidence) <= 32:
        raise ValueError("one to 32 evidence references required")
    root = repository_root(project)
    refs = []
    for ref in evidence:
        if not isinstance(ref, dict) or set(ref) != {"path", "sha256"} or not isinstance(ref["sha256"], str) or not SHA.fullmatch(ref["sha256"]):
            raise ValueError("invalid evidence reference")
        file = local_file(root, ref["path"])
        with file.open("rb") as stream:
            data = stream.read(4_000_001)
        if not 0 < len(data) <= 4_000_000 or hashlib.sha256(data).hexdigest() != ref["sha256"]:
            raise ValueError("evidence bytes do not match reference")
        refs.append(ref)
    return refs


def lesson(project, identity, competency, requested, risk, novel, sections, evidence, known=False):
    require_id(competency)
    if not identity["paths"] or not any(
        Path(p).suffix.lower() not in {".md", ".rst", ".txt"} for p in identity["paths"]
    ):
        return {"status": "NOT_APPLICABLE", "reason": "no non-documentation changes"}
    mode = requested or ("deep" if risk == "high" or len(identity["paths"]) > 8
                         else "standard" if novel or not known or risk == "medium" else "quick")
    if not isinstance(sections, dict) or set(sections) != set(SECTIONS):
        raise ValueError("incomplete lesson sections")
    refs = verify_refs(project, evidence)
    for part in sections.values():
        if not isinstance(part, dict) or set(part) != {"kind", "text"} or part["kind"] not in KINDS:
            raise ValueError("invalid lesson classification")
        if not isinstance(part["text"], str) or not part["text"].strip() or len(part["text"]) > 3000:
            raise ValueError("empty or oversize lesson section")
        if part["kind"] == "verified":
            raise ValueError("narrative cannot be verified by byte integrity; mark it as a claim")
    return {"schema_version": 1, "status": "GENERATED", "competency": competency, "mode": mode,
            "target_minutes": MODES[mode], "git": identity, "sections": sections,
            "evidence": refs, "evidence_scope": "file bytes checked; narrative and execution not attested"}


def next_review(today, streak):
    return (today + timedelta(days=INTERVALS[min(max(streak, 0), len(INTERVALS) - 1)])).isoformat()


def backup_database(root, expected=None):
    """Copy one consistent SQLite snapshot to a new private file."""
    path = database_path(root)
    if not path.is_file():
        raise ValueError("learning database not found")
    fd, name = tempfile.mkstemp(prefix="progress-backup-", suffix=".sqlite3", dir=root)
    os.close(fd)
    target = Path(name)
    try:
        with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as source:
            with closing(sqlite3.connect(target)) as copied:
                source.backup(copied, pages=128, sleep=0.05)
                version = copied.execute("PRAGMA user_version").fetchone()[0]
                if (version not in {1, 2} or (expected is not None and version != expected)
                        or copied.execute("PRAGMA quick_check").fetchone() != ("ok",)):
                    raise ValueError("backup integrity check failed")
    except BaseException:
        target.unlink(missing_ok=True)
        raise
    return target.name


def identity_digest(identity):
    return hashlib.sha256(json.dumps(identity, sort_keys=True).encode("utf-8")).hexdigest()


def progress(conn, today):
    conn.row_factory = sqlite3.Row
    lessons = [dict(row) for row in conn.execute("SELECT * FROM lesson ORDER BY created,id")]
    attempts = [dict(row) for row in conn.execute("SELECT * FROM attempt ORDER BY id")]
    recent = {a["lesson"]: a for a in attempts}
    assessed = {row["lesson"]: row["level"] for row in conn.execute("SELECT lesson,level FROM assessment")}
    competencies = {}
    for row in lessons:
        competency = row["competency"]
        competencies[competency] = max(competencies.get(competency, 0), assessed.get(row["id"], 0))
        row.pop("evidence")
    return {"schema_version": 1, "lessons": lessons, "attempts": attempts, "recorded_levels": competencies,
            "pending": [row["id"] for row in lessons if row["id"] not in recent],
            "due": [key for key, row in recent.items() if row["next_review"] <= today.isoformat()],
            "proficiency": "L0 unless independently assessed; practice does not establish proficiency"}


QUESTIONS = {
    "async-lifecycle": "Draw the events for two operations, a drain request and shutdown. Predict which events may overlap and design a regression.",
    "contract-compatibility": "Explain in English how you would demonstrate a change preserves observable behavior for existing callers.",
    "regression-design": "Predict what happens for the borderline input. Describe a test that fails before the change and passes after it.",
}

# Assessor-only; never include in candidate output or route as skill context.
PREDICTIONS = {
    "async-lifecycle": (
        "Synthetic: a flush snapshots two pending tasks; a third task starts after that snapshot. How many tasks belong to that flush?",
        2,
    ),
}


def candidate_question(competency, mode):
    if mode == "interview":
        return "Defend the change in English in three minutes: invariant, evidence, trade-off. What observation would make you reverse the decision?"
    if mode == "blind-debug":
        return "Without opening the lesson, capture an observation, propose competing causes, and design a differentiating regression. Report any assistance honestly."
    return PREDICTIONS[competency][0] if competency in PREDICTIONS else QUESTIONS.get(
        competency, "Explain the observable contract in your own words and design one differentiating test.")


def signed_statement(root, kind, signers):
    signed = local_file(root, f"{kind}.json")
    signature = local_file(root, f"{kind}.json.sig")
    with signed.open("rb") as stream:
        payload = stream.read(4097)
    if len(payload) > 4096:
        raise ValueError("oversize signed statement")
    document = json.loads(payload, object_pairs_hook=unique_object)
    if not isinstance(document, dict) or type(document.get("schema_version")) is not int:
        raise ValueError("invalid signed statement")
    result = subprocess.run(
        ["ssh-keygen", "-Y", "verify", "-f", str(signers), "-I", "ekt-publisher",
         "-n", f"srednoff-ekt-{kind}-v1", "-s", str(signature)],
        input=payload, capture_output=True, timeout=10, check=False,
    )
    if result.returncode:
        raise ValueError("untrusted statement signature")
    return document, hashlib.sha256(payload).hexdigest()


def trusted_signers(project, home, path):
    if path is None or not path.is_absolute():
        raise ValueError("an external, absolute supervisor trust path is required")
    signers = path.resolve(strict=True)
    if not signers.is_file() or signers.is_relative_to(home.resolve()) or signers.is_relative_to(repository_root(project).resolve()):
        raise ValueError("trust anchor must be external to the checkout and learning home")
    return signers


def assessment_statement(root, lesson_id, identity, conn, today, signers):
    if conn.execute("SELECT 1 FROM attempt WHERE lesson=? LIMIT 1", (lesson_id,)).fetchone() is None:
        raise ValueError("assessment attempt missing")
    document, digest = signed_statement(root, "assessment", signers)
    level = document.get("level")
    expected = {
        "schema_version": 1, "lesson_id": lesson_id, "revision": identity["revision"],
        "git_fingerprint": identity_digest(identity), "method": "independently-supervised",
        "level": level, "day": today.isoformat(),
    }
    if type(level) is not int or not 1 <= level <= 5 or document != expected:
        raise ValueError("invalid supervised assessment")
    return level, digest


def publication_gate(root, lesson_id, identity, conn, today, signers, destination, remote_before=None):
    pattern = (r"https://[a-z0-9][a-z0-9.-]{0,252}(?::[0-9]{1,5})?"
               r"/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+#refs/(heads|tags)/[A-Za-z0-9_./-]{1,180}")
    if len(destination or "") > 600 or not re.fullmatch(pattern, destination or ""):
        raise ValueError("explicit HTTPS host, repository and destination ref required")
    level, digest = assessment_statement(root, lesson_id, identity, conn, today, signers)
    document, _ = signed_statement(root, "publication", signers)
    expected = {
        "schema_version": 1, "lesson_id": lesson_id, "revision": identity["revision"],
        "git_fingerprint": identity_digest(identity), "assessment_sha256": digest,
        "action": "publish", "destination": destination, "day": today.isoformat(),
    }
    if remote_before is not None:
        expected["remote_before"] = remote_before
        nonce = document.get("approval_nonce")
        if not isinstance(nonce, str) or not SHA.fullmatch(nonce):
            raise ValueError("pre-push approval requires an externally issued nonce")
        expected["approval_nonce"] = nonce
    if document != expected or level < 3:
        raise ValueError("approval scope or independently assessed level insufficient")
    return {"status": "PASS", "assessment": "signed supervisor assertion",
            "authorization": "explicit signed publication approval",
            "scope": "valid only under the externally managed signers trust policy"}, expected.get("approval_nonce")


def prepush_scope(project, identity, destination, remote_url, stream):
    """Validate Git's stdin ref tuple; do not invoke a network operation."""
    raw = stream.read(4097)
    rows = raw.splitlines()
    if len(raw) > 4096 or len(rows) != 1:
        raise ValueError("one update ref per approval is required")
    fields = rows[0].split()
    if len(fields) != 4 or not destination or "#" not in destination:
        raise ValueError("malformed publication scope")
    _, local_oid, remote_ref, old_oid = fields
    target, ref = destination.rsplit("#", 1)
    if (remote_url != target or remote_ref != ref
            or local_oid != identity["revision"] or not re.fullmatch(r"[0-9a-f]+", old_oid)
            or len(old_oid) != len(local_oid)
            or snapshot(project)["paths"]):
        raise ValueError("remote, ref, expected commit or clean checkout does not match")
    try:
        redirects = git(project, "config", "--get-urlmatch", "http.followRedirects", target).strip().lower()
    except subprocess.CalledProcessError as exc:
        raise ValueError("redirect policy is missing") from exc
    if redirects != b"false" or "GIT_SSL_NO_VERIFY" in os.environ:
        raise ValueError("verified HTTPS with redirects disabled is required")
    try:
        tls = git(project, "config", "--type=bool", "--get-urlmatch", "http.sslVerify", target).strip()
    except subprocess.CalledProcessError as exc:
        if exc.returncode != 1:
            raise ValueError("could not check TLS verification policy") from exc
    else:
        if tls != b"true":
            raise ValueError("Git TLS verification must remain enabled")
    return old_oid


def consume_approval(project, home, directory, nonce):
    if directory is None or not directory.is_absolute():
        raise ValueError("an absolute publisher-owned replay directory is required")
    ledger = directory.resolve(strict=True)
    if (not ledger.is_dir() or ledger.is_relative_to(home.resolve())
            or ledger.is_relative_to(repository_root(project).resolve())):
        raise ValueError("replay directory must be outside the project and learning home")
    path = ledger / nonce
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)
    if os.name != "nt":
        parent_fd = os.open(ledger, os.O_RDONLY)
        try:
            os.fsync(parent_fd)
        finally:
            os.close(parent_fd)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--home", type=Path, default=Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex"))
    actions = parser.add_subparsers(dest="action", required=True)
    generate = actions.add_parser("lesson")
    generate.add_argument("--base", required=True)
    generate.add_argument("--competency", required=True)
    generate.add_argument("--input", type=Path, required=True, help="Private JSON; never place in the repository")
    generate.add_argument("--mode", choices=MODES)
    generate.add_argument("--risk", choices=("low", "medium", "high"), default="low")
    generate.add_argument("--novel", action="store_true")
    generate.add_argument("--render", action="store_true", help="Print private lesson text in a private terminal only")
    for name in ("status", "review", "export", "delete", "backup"):
        command = actions.add_parser(name)
        if name == "delete":
            command.add_argument("--confirm-id", required=True)
    for name in ("exercise", "submit", "attest", "gate", "pre-push"):
        command = actions.add_parser(name)
        command.add_argument("id")
        if name in {"attest", "gate", "pre-push"}:
            command.add_argument("--trusted-signers", type=Path)
        if name in {"gate", "pre-push"}:
            command.add_argument("--destination")
        if name == "pre-push":
            command.add_argument("--remote-url", required=True)
            command.add_argument("--replay-directory", type=Path, required=True)
        if name == "submit":
            response = command.add_mutually_exclusive_group(required=True)
            response.add_argument("--completed", action="store_true", help="Self-report completion; no proficiency attributed")
            response.add_argument("--prediction", type=int, help="Submit the integer result of a deterministic exercise")
            command.add_argument("--assistance", choices=("unknown", "assisted", "claimed-unassisted"), default="unknown")
    args = parser.parse_args(argv)
    today = date.today()
    try:
        root = private_root(args.home, args.project)
        if args.action == "backup":
            print(json.dumps({"status": "PASS", "backup": backup_database(root)}))
            return 0
        with database(root) as conn:
            if args.action == "lesson":
                if not args.input.resolve().is_relative_to(root):
                    raise ValueError("lesson input must be inside the private learning directory")
                raw = read_json(args.input)
                if not isinstance(raw, dict) or set(raw) != {"sections", "evidence"}:
                    raise ValueError("invalid lesson input")
                identity = fingerprint(args.project, args.base)
                known = conn.execute(
                    "SELECT 1 FROM assessment JOIN lesson ON lesson.id=assessment.lesson WHERE competency=? AND level>=3 LIMIT 1",
                    (args.competency,),
                ).fetchone() is not None
                obj = lesson(args.project, identity, args.competency, args.mode, args.risk,
                             args.novel, raw["sections"], raw["evidence"], known)
                if obj["status"] == "GENERATED":
                    key_data = json.dumps(obj, sort_keys=True).encode("utf-8")
                    key = hashlib.sha256(key_data).hexdigest()
                    obj["id"] = key
                    conn.execute("INSERT OR IGNORE INTO lesson VALUES (?, ?, ?, ?, ?, NULL, ?, ?, ?)",
                                 (key, args.competency, identity_digest(identity), obj["mode"],
                                  today.isoformat(), identity["revision"], identity["base"], json.dumps(obj["evidence"])))
                    if not args.render:
                        obj = {k: v for k, v in obj.items() if k not in {"sections", "evidence", "git"}}
            elif args.action in {"status", "review", "export"}:
                obj = progress(conn, today)
                if args.action != "export":
                    obj = {k: v for k, v in obj.items() if k not in {"lessons", "attempts"}}
            elif args.action == "delete":
                if not SHA.fullmatch(args.confirm_id):
                    raise ValueError("invalid lesson ID")
                removed = conn.execute("DELETE FROM lesson WHERE id=?", (args.confirm_id,)).rowcount
                obj = {"deleted": bool(removed)}
            else:
                if not SHA.fullmatch(args.id):
                    raise ValueError("invalid lesson ID")
                row = conn.execute("SELECT competency, delivered, patch, revision, base, mode, evidence FROM lesson WHERE id=?",
                                   (args.id,)).fetchone()
                if row is None:
                    raise ValueError("unknown lesson ID")
                competency, delivered, patch, revision, base, mode, evidence = row
                current = fingerprint(args.project, base)
                if current["revision"] != revision or identity_digest(current) != patch:
                    raise ValueError("lesson is stale for the current Git state")
                refs = json.loads(evidence)
                if refs:
                    verify_refs(args.project, refs)
                elif conn.execute("SELECT 1 FROM completion_artifact WHERE lesson=?", (args.id,)).fetchone() is None:
                    raise ValueError("lesson has neither files nor a generated artifact")
                if args.action == "exercise":
                    conn.execute("UPDATE lesson SET delivered=COALESCE(delivered,?) WHERE id=?",
                                 (today.isoformat(), args.id))
                    obj = {"id": args.id, "mode": mode, "question": candidate_question(competency, mode),
                           "scope": "exercise issued; receipt and independent work not verified"}
                elif args.action == "submit":
                    if delivered is None:
                        raise ValueError("issue the exercise before recording completion")
                    verification = "self_reported"
                    result = "practice"
                    streak = 0
                    if args.prediction is not None:
                        if competency not in PREDICTIONS or mode in {"interview", "blind-debug"}:
                            raise ValueError("exercise is not machine-gradable")
                        verification = "deterministic"
                        if args.prediction == PREDICTIONS[competency][1]:
                            result = "pass"
                            for (previous,) in conn.execute(
                                "SELECT result FROM attempt WHERE lesson=? AND verification='deterministic' ORDER BY id DESC",
                                (args.id,),
                            ):
                                if previous != "pass":
                                    break
                                streak += 1
                    due = next_review(today, streak)
                    conn.execute("INSERT INTO attempt(lesson,attempted,result,verification,assistance,next_review) VALUES (?,?,?,?,?,?)",
                                 (args.id, today.isoformat(), result, verification, args.assistance, due))
                    obj = {"status": "RECORDED", "verification": verification, "result": result,
                           "next_review": due, "proficiency": "L0"}
                elif args.action == "attest":
                    signers = trusted_signers(args.project, args.home, args.trusted_signers)
                    level, digest = assessment_statement(root, args.id, current, conn, today, signers)
                    conn.execute("INSERT OR REPLACE INTO assessment VALUES (?, ?, ?, ?)",
                                 (args.id, level, digest, today.isoformat()))
                    obj = {"status": "RECORDED", "verification": "signed supervisor assertion", "level": level}
                else:
                    try:
                        signers = trusted_signers(args.project, args.home, args.trusted_signers)
                        old_oid = (prepush_scope(args.project, current, args.destination, args.remote_url, sys.stdin)
                                   if args.action == "pre-push" else None)
                        obj, nonce = publication_gate(root, args.id, current, conn, today, signers, args.destination, old_oid)
                        if fingerprint(args.project, base) != current:
                            raise ValueError("patch changed during verification")
                        if nonce is not None:
                            consume_approval(args.project, args.home, args.replay_directory, nonce)
                    except (OSError, ValueError, TypeError, subprocess.SubprocessError):
                        obj = {"status": "BLOCKED", "reason": "no independently trusted assessment or publication approval"}
        print(json.dumps(obj, ensure_ascii=True, indent=2))
        return 2 if obj.get("status") == "BLOCKED" else 0
    except (OSError, ValueError, TypeError, KeyError, AttributeError, sqlite3.Error, subprocess.SubprocessError) as exc:
        print(json.dumps({"status": "FAIL", "error_type": type(exc).__name__}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
